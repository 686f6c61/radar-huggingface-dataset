# Devolnyx/classifier_rosberta_mlp

## Resumen

`Devolnyx/classifier_rosberta_mlp` es un clasificador de intenciones para dialogos de cajero automatico (ATM) desarrollado por el usuario Devolnyx y publicado en Hugging Face. El modelo combina los embeddings de RoSBERTa (un modelo de lenguaje en ruso basado en BERT) con una MLP de 64 unidades entrenada para distinguir 16 intenciones distintas en conversaciones multi-turno. El artefacto se distribuye en formato ONNX y funciona exclusivamente en CPU, sin necesidad de acceso a red durante la inferencia.

El modelo resuelve un problema concreto de enrutamiento de conversaciones: dado un dialogo con turnos etiquetados (`user`, `assistant`, `tool`, `system`), identifica la intencion de la ultima intervencion del usuario y devuelve una distribucion de probabilidad sobre 16 clases. La arquitectura procesa por separado la replica actual y el historial (excluyendo los turnos `system`), cada uno con un limite de 256 tokens, y combina ambos embeddings antes de pasar por la MLP. El repo ocupa 1,6 GB, lo que sugiere pesos en precision alta o multiples componentes empaquetados en un unico fichero ONNX.

Es relevante para desarrolladores que necesiten un clasificador de intenciones ligero, determinista y desplegable en entornos sin GPU, con una curva de calibracion de confianza bien documentada que permite derivar automaticamente las predicciones dudosas a un humano o a un modelo mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoSBERTa (encoder tipo BERT) + pooling de dos embeddings + MLP de 64 unidades |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 256 tokens para la replica actual y 256 tokens para el historial (limites separados) |
| Tipos de cuantizacion | no disponible (se distribuye en formato ONNX) |
| Idiomas soportados | no disponibles (el modelo card esta en ruso y los ejemplos de uso tambien) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`classifier.onnx`) + `tokenizer.json` |
| Numero de clases | 16 intenciones |
| Libreria | onnx |
| Tamano del repositorio | 1,6 GB |
| Fecha de creacion | 2026-12-24 |
| Ultima actualizacion | 2026-12-24 |

## Arquitectura y entrenamiento

El pipeline de inferencia documentado consta de tres etapas: tokenizacion con `tokenizer.json`, extraccion de embeddings con RoSBERTa para dos entradas independientes (la ultima replica `user` no vacia y todo el historial previo excluyendo turnos `system`), y concatenacion o union de ambos embeddings seguida de una MLP de 64 unidades que proyecta a 16 clases. Cuando el historial esta vacio se utiliza un vector nulo como segundo embedding. La salida se normaliza con softmax y se devuelve `confidence` como el maximo de la distribucion junto con las probabilidades de las 16 clases.

El model card no detalla el corpus de entrenamiento, el numero de tokens, si hubo ajuste fino con RLHF o DPO, ni la composicion del dataset. La unica referencia a evaluacion es una validacion sobre un conjunto denominado "Gold" de 405 dialogos, donde las predicciones coincidieron con una ejecucion de referencia en el 100% de los casos. El modelo acepta dialogos con turnos marcados con prefijos `user:`, `assistant:`, `tool:`, `system:` o marcadores equivalentes tipo `<|user|>`, y tambien una unica replica de cliente sin etiqueta. La inferencia se ejecuta en CPU sin conexion de red porque el modelo y el tokenizador se distribuyen juntos en la carpeta del repositorio.

## Capacidades

- Clasificacion de intenciones en dialogos multi-turno de cajero automatico con 16 clases: `advisor`, `approval`, `auth`, `balance`, `blacklist`, `cancel`, `cashin`, `cashout`, `clarify`, `dialog`, `goodbye`, `health_check`, `health_consult`, `hello`, `how_r_u`, `offtop`.
- Manejo de roles mediante prefijos (`user:`, `assistant:`, `tool:`, `system:`) o marcadores tipo `<|user|>`.
- Separacion explicita entre replica actual y historial, con vectores independientes y limite de 256 tokens cada uno.
- Devuelve la clase predicha, la confianza (maximo tras softmax) y las probabilidades de las 16 clases.
- Inferencia en CPU sin acceso a red.
- Compatible con umbrales de confianza para derivar automaticamente predicciones dudosas a revision humana u otro modelo.
- No soporta generacion de texto libre, razonamiento generativo, tool calling nativo, vision, audio ni agentes.

## Casos de uso

- Enrutamiento de intenciones en un bot de atencion al cliente para banca: el clasificador determina si la ultima intervencion del usuario corresponde a `balance`, `cashout`, `cancel`, `auth` u otra intencion y el orquestador selecciona el flujo correspondiente.
- Derivacion selectiva a revision humana: aplicando el umbral `confidence >= 0.95` se acepta automaticamente el 59,51% de los dialogos con Macro-F1 de 0,9549, y el resto se deriva a un agente o a un modelo mas grande; util en produccion con SLA estrictas.
- Filtrado de ruido y conversacion fuera de dominio: las clases `offtop`, `hello`, `how_r_u`, `goodbye` permiten decidir si se responde con un flujo generico o se cierra la sesion.
- Triaje previo a un LLM: usar el clasificador como primera etapa para decidir si merece la pena invocar un modelo generativo, reduciendo coste y latencia.
- Monitorizacion de calidad en produccion: al devolver distribucion completa, se pueden monitorizar derivas en la confianza y detectar cambios de distribucion en las intenciones de los usuarios.
- Validacion offline de conjuntos de dialogos anotados: ejecutar el clasificador sobre un corpus historico para comparar etiquetas y medir el rendimiento por intencion, replicando el analisis de 405 dialogos documentado en el model card.
- Integracion en sistemas embebidos o entornos sin GPU: al ser un ONNX con inferencia en CPU, puede desplegarse en contenedores ligeros, cajas de cajero o backends sin aceleracion.
- Deteccion de intenciones relacionadas con salud (`health_check`, `health_consult`) en el dominio concreto del ATM para derivar a protocolos especificos.

## Benchmarks y rendimiento

El model card publica una evaluacion sobre el conjunto "Gold" de 405 dialogos. No hay benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los resultados reportados son:

| Metrica | Valor |
|---|---|
| Dialogos evaluados | 405 |
| Coincidencia con ejecucion de referencia | 405 / 405 (100%) |
| Macro-F1 sin umbral | 0,7927 |
| Cobertura con umbral de confianza 0,95 | 59,51% (241 dialogos) |
| Macro-F1 en la parte aceptada con umbral 0,95 | 0,9549 |

Calibracion por umbral (extracto; cobertura expresada como fraccion de 405 dialogos):

| Umbral de confianza | Cobertura | Macro-F1 |
| ---: | ---: | ---: |
| 0,00 | 1,0000 | 0,7927 |
| 0,50 | 0,9457 | 0,8229 |
| 0,70 | 0,8494 | 0,8671 |
| 0,85 | 0,7333 | 0,8949 |
| 0,90 | 0,6790 | 0,9117 |
| 0,95 | 0,5951 | 0,9549 |

Las intenciones con peor F1 al umbral 0,00 son `clarify` (0,4348) y `offtop` (0,6667); las mejores son `cashin` (1,0000) y `cashout` (0,9744).

## Requisitos de hardware

- Inferencia exclusivamente en CPU segun el model card; no se documenta un requisito de VRAM concreto.
- El repositorio ocupa 1,6 GB, por lo que el fichero ONNX requiere al menos ese espacio en disco y una cantidad de RAM del mismo orden para cargarlo.
- No se recomienda GPU especifica; el modelo esta disenado para ejecutarse en CPU.
- Opciones de despliegue: ONNX Runtime (via Python con `classifier.py` y `requirements.txt`) o cualquier runtime capaz de ejecutar el `.onnx` junto con `tokenizer.json`.
- No se publican datos de latencia ni throughput; el coste depende del hardware CPU y de dos inferencias de RoSBERTa por peticion (replica actual e historial).
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos y no a clasificadores ONNX.

## Comparativa con modelos similares

No hay informacion disponible sobre modelos comparables publicados por el mismo autor ni sobre clasificadores equivalentes evaluados en el mismo conjunto "Gold". Los modelos tipo BERT/RoSBERTa de los que deriva no son comparables directamente porque esta variante sustituye la cabeza de clasificacion estandar por una MLP de 64 unidades entrenada sobre 16 intenciones y separa la entrada en actual + historial.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `Devolnyx/classifier_rosberta_mlp` | no disponible | 256 tokens x 2 entradas | no disponible | ONNX en Hugging Face |
| RoSBERTa base | no disponible en la informacion | no disponible | no disponible | no disponible |
| Alternativas comerciales de NLU (Dialogflow, Lex) | no aplica | variable | propietaria | servicio gestionado |

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial libre sin contacto con el autor.
- El idioma de la model card y de los ejemplos es ruso; no se declara lista oficial de idiomas soportados.
- Las metricas provienen de un unico conjunto "Gold" de 405 dialogos del autor, sin validacion cruzada ni conjunto de test independiente reportado.
- La clase `clarify` tiene un F1 de 0,4348 sin umbral, lo que indica dificultad para reconocer solicitudes de aclaracion.
- El modelo devuelve siempre una etiqueta para cada dialogo valido; los dialogos con intencion desconocida o fuera de dominio deben filtrarse con el umbral de confianza o con la clase `offtop`, que no la cubre necesariamente.
- La ventana efectiva es de 256 tokens para la replica actual y 256 para el historial; dialogos largos perderan informacion aunque el prefijo de rol sea correcto.
- No hay informacion sobre sesgos del modelo ni sobre su comportamiento con ruido tipografico, errores ortograficos o mezcla de idiomas.
- El repositorio ocupa 1,6 GB para una tarea de clasificacion con 16 clases y una MLP de 64 unidades; conviene revisar si los pesos estan en precision alta y si se puede reducir con cuantizacion.
- El pipeline de Hugging Face figura como "no disponible", lo que sugiere que no esta integrado con `transformers` ni con `Inference API` de Hugging Face de forma automatica.

## Enlaces

- Hugging Face: https://huggingface.co/Devolnyx/classifier_rosberta_mlp
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
