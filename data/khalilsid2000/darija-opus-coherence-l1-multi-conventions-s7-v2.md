# KhalilSid2000/darija-opus-coherence-l1-multi-conventions-s7-v2

## Resumen

`darija-opus-coherence-l1-multi-conventions-s7-v2` es un modelo de traduccion automatica de tipo seq2seq obtenido por ajuste fino (*fine-tuning*) de `Helsinki-NLP/opus-mt-ar-en`, un modelo Marian preentrenado para traduccion arabe-ingles. Lo publica el usuario KhalilSid2000 en Hugging Face y su nombre sugiere un objetivo de traduccion desde darija (arabe marroqui) hacia ingles, con enfasis en coherencia y convenciones multiples, aunque la model card no documenta explicitamente la tarea ni el conjunto de datos empleado.

El modelo tiene 76.372.338 parametros de pesos y un repositorio de 7,4 GB. Se distribuye en formato safetensors bajo licencia Apache 2.0 y es compatible con la libreria transformers y con endpoints de inferencia. En la evaluacion declarada por el autor alcanza BLEU 31,59 y chrF 49,03 con una perdida de validacion de 1,7228, tras 10 epocas de entrenamiento con semilla 7.

Su relevancia practica es limitada pero concreta: ofrece un punto de partida reproducible para experimentar con traduccion de variedades arabes dialectales al ingles, con hiperparametros y curvas de entrenamiento documentadas de forma explicita. Al ser un modelo recien subido (24 de diciembre de 2026) y con solo 4 descargas, debe considerarse un artefacto experimental y no un modelo validado en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Marian (seq2seq) |
| Parametros totales | 76.372.338 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al ser un modelo safetensors de transformers, admite cuantizacion generica a 8 y 4 bits mediante frameworks de inferencia |
| Idiomas soportados | no disponible en los metadatos; el modelo base es arabe-ingles y el nombre del modelo indica darija-ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Helsinki-NLP/opus-mt-ar-en`, un transformer encoder-decoder de la familia Marian entrenado originalmente para traduccion arabe-ingles en el marco del proyecto OPUS. El ajuste fino se realizo con el Trainer de transformers: tasa de aprendizaje 5e-05, AdamW con betas (0,9; 0,999) y epsilon 1e-08, planificador lineal con 609 pasos de calentamiento, 10 epocas, tamano de lote de 32 en entrenamiento y evaluacion, semilla 7 y precision mixta con AMP nativo. El ultimo paso registrado antes de la evaluacion final es el 9752 (epoca 8,0), lo que sugiere unos 1219 pasos por epoca.

La model card no detalla la composicion del conjunto de datos ("on the None dataset") ni si hubo tecnicas de alineacion como RLHF o DPO, algo por otra parte poco habitual en modelos de traduccion. Las curvas de entrenamiento muestran una bajada sostenida de la perdida de entrenamiento (de 2,2901 a 0,9138) mientras la perdida de validacion se estanca y repunta ligeramente entre las epocas 5 y 8 (de 1,6892 a 1,7228), lo que apunta a un sobreajuste moderado que conviene tener en cuenta. El mejor chrF se obtiene en la epoca 6 (49,2715) y el mejor BLEU en la epoca 6 (31,9395), mientras que la evaluacion final publicada corresponde a la epoca 8 (BLEU 31,5899, chrF 49,0313).

## Capacidades

- Traduccion automatica texto a texto, heredada del pipeline de Marian: recibe una secuencia en el idioma origen y genera la traduccion en el idioma destino.
- Generacion condicionada con los tokenizadores y la configuracion del modelo base `Helsinki-NLP/opus-mt-ar-en`.
- Compatibilidad con `transformers` (version usada en el entrenamiento: 5.24.1) y con endpoints de inferencia del Hub (`endpoints_compatible`).
- Entrenado con metrica BLEU registrada en la model card.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso ni modo de razonamiento con etiquetas think.
- No dispone de capacidades de vision, audio ni multimodalidad.
- Cobertura multilingue: no disponible; los metadatos no enumeran idiomas.

## Casos de uso

- Traduccion experimental de darija a ingles: el modelo puede usarse para convertir mensajes o frases en arabe marroqui a ingles en prototipos de investigacion sobre dialectos arabes, aprovechando su ajuste fino sobre una base arabe-ingles.
- Normalizacion de contenido multilingue en pipelines de datos: dado un corpus mixto de arabe estandar y darija, el modelo puede generar traducciones al ingles como paso previo a analisis de sentimiento o clasificacion, siempre con revision humana por la falta de validacion externa.
- Evaluacion comparativa de tecnicas de coherencia: el nombre del modelo y las curvas de entrenamiento publicadas lo hacen util como referencia reproducible en estudios que comparan estrategias de ajuste fino con distintas convenciones de anotacion.
- Traduccion de soporte al cliente en entornos de bajo riesgo: para chats o tickets en darija donde no haya penalizacion severa por errores, puede servir como primera pasada de traduccion antes de la revision por un humano.
- Generacion de subtitulos o descripciones en ingles a partir de audio transcrito en darija: combinado con un sistema de reconocimiento de voz para arabe marroqui, puede producir texto en ingles para catalogo interno o busqueda.
- Base para un segundo ajuste fino: al estar bajo Apache 2.0 y en formato transformers, es adecuado como checkpoint inicial para equipos que quieran entrenar su propio traductor darija-ingles con datos propios y comparar contra las metricas aqui publicadas.

## Benchmarks y rendimiento

Los unicos datos disponibles son los resultados declarados por el autor en la model card; el campo `model-index` no incluye resultados adicionales.

| Metrica | Valor (evaluacion final, epoca 8) | Mejor valor registrado |
|---|---|---|
| Loss (validacion) | 1,7228 | 1,6892 (epoca 5) |
| chrF | 49,0313 | 49,2715 (epoca 6) |
| BLEU | 31,5899 | 31,9395 (epoca 6) |

Evolucion por epoca segun la model card:

| Epoca | Paso | Training loss | Validation loss | chrF | BLEU |
|---|---|---|---|---|---|
| 1,0 | 1219 | 2,2901 | 2,0051 | 41,1485 | 23,0871 |
| 2,0 | 2438 | 1,8195 | 1,7864 | 44,7198 | 27,4648 |
| 3,0 | 3657 | 1,5657 | 1,7143 | 46,9415 | 29,5330 |
| 4,0 | 4876 | 1,3577 | 1,6961 | 47,5695 | 30,6089 |
| 5,0 | 6095 | 1,2224 | 1,6892 | 48,4819 | 30,8784 |
| 6,0 | 7314 | 1,0724 | 1,6942 | 49,2715 | 31,9395 |
| 7,0 | 8533 | 1,0015 | 1,7103 | 49,2421 | 31,0222 |
| 8,0 | 9752 | 0,9138 | 1,7228 | 49,0313 | 31,5899 |

No se han publicado comparaciones con otros modelos ni resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en precision completa con 76,4 millones de parametros: aproximadamente 0,3 GB en fp32 (unos 0,15 GB en fp16 o bf16) solo para pesos, mas el estado de decodificacion y los tensores de activacion.
- Cabe con holgura en cualquier GPU de consumo: RTX 3060 (12 GB), RTX 4070, RTX 4090, asi como en CPU.
- GPU de centro de datos (A100, H100, L40S) son utiles para procesar lotes grandes, no por requisito de memoria sino por throughput.
- Al ser un modelo seq2seq de 76M de parametros, el cuello de botella en produccion suele ser la generacion autoregresiva y no la memoria.
- Opciones de despliegue: `transformers` con pipeline de traduccion, servidores tipo TGI, y conversiones a ONNX o CTranslate2 para optimizar latencia y throughput. No se proporcionan datos de latencia ni throughput medidos.
- El repositorio ocupa 7,4 GB, por lo que conviene descargar solo los archivos safetensors necesarios si se despliega en local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| darija-opus-coherence-l1-multi-conventions-s7-v2 | 76,4 M | no disponible | Apache 2.0 | Ajuste fino de opus-mt-ar-en; BLEU 31,59 y chrF 49,03 en evaluacion declarada |
| Helsinki-NLP/opus-mt-ar-en | no disponible | no disponible | Apache 2.0 | Modelo base generalista arabe-ingles del proyecto OPUS; no centrado en darija |
| Modelos especificos para darija en Hugging Face | no disponible | no disponible | variable | Existen modelos de traduccion de darija (por ejemplo, variantes inspiradas en Helsinki-NLP) y modelos de lenguaje con cobertura de darija; conviene consultar el Hub para localizar candidatos comparables |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que no se puede confirmar si este ajuste fino supera al base en el mismo conjunto de evaluacion.

## Limitaciones y advertencias

- La model card es un borrador autogenerado: las secciones de descripcion, usos previstos y datos de entrenamiento figuran como "More information needed", y el conjunto de datos aparece como `None`. No hay documentacion sobre composicion, tamano ni procedencia de los datos de entrenamiento.
- Las metricas BLEU y chrF proceden exclusivamente del autor y no han sido verificadas por terceros; no se indica el conjunto de evaluacion ni si es representativo de darija real.
- Las curvas de entrenamiento muestran sobreajuste moderado: la perdida de validacion minima se alcanza en la epoca 5 y empeora en las siguientes, y el modelo publicado (epoca 8) no es el checkpoint con mejor BLEU ni mejor chrF.
- No hay informacion sobre sesgos linguisticos ni sobre el equilibrio entre arabe estandar, darija y transcripcion latina (arabizi), un aspecto critico si se va a usar con texto real de redes sociales.
- No hay datos de longitud de contexto; en modelos Marian el limite viene determinado por la posicion del encoder y la configuracion del tokenizador, y las frases largas pueden truncarse sin aviso si no se gestiona manualmente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se publica sin garantias y sin documentacion de calidad en produccion; cualquier despliegue deberia acompanarse de evaluacion propia y revision humana.
- El numero de descargas (4) y los likes (0) indican ausencia de adopcion y validacion por la comunidad.
- No se aportan datos de latencia, throughput ni comportamiento con lotes grandes; el directorio de 7,4 GB para un modelo de 76M de parametros sugiere la presencia de checkpoints intermedios que conviene revisar antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KhalilSid2000/darija-opus-coherence-l1-multi-conventions-s7-v2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ar-en
- Repositorio del proyecto OPUS-MT (referencia del modelo base): no disponible en la informacion proporcionada
