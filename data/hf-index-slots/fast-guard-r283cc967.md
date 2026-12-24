# hf-index-slots/fast-guard-r283cc967

## Resumen

`fast-guard-r283cc967` es un modelo de clasificacion binaria de secuencias publicado por el espacio de indice `hf-index-slots` en Hugging Face. Su proposito declarado en la model card es detectar intentos de *prompt injection* en entradas de texto: la salida `0` indica entrada benigna y `1` indica inyeccion, aplicando un umbral de probabilidad softmax de 0,5 sobre la clase `INJECTION`.

El modelo se presenta como un encoder multilingue afinado a partir de `microsoft/Multilingual-MiniLM-L12-H384`, con cobertura de seis idiomas (ingles, aleman, frances, espanol, hindi y japones). Sus pesos suman 117.654.530 parametros segun los metadatos del Hub y el repositorio ocupa 0,5 GB. La model card indica que se carga estandar con `AutoModelForSequenceClassification` y `AutoTokenizer`, sin codigo personalizado, y que los pesos se distribuyen exclusivamente en formato safetensors.

Es relevante ahora porque los detectores de inyeccion de prompts se han convertido en un componente de seguridad habitual en pipelines de agentes y aplicaciones con tool calling. La contribucion concreta de esta ficha es que el modelo sigue una interfaz estandar de `transformers`, lo que facilita la integracion en filtros previos a la inferencia; sin embargo, no se dispone de datos publicados de rendimiento, licencia ni evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (fine-tuning de `microsoft/Multilingual-MiniLM-L12-H384`) |
| Parametros totales | 117.654.530 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | Ingles, aleman, frances, espanol, hindi y japones |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia BERT, obtenido mediante fine-tuning de `microsoft/Multilingual-MiniLM-L12-H384`. El total de parametros indicado en los metadatos del Hub es 117.654.530; el prefijo `L12` de la base sugiere 12 capas de transformer. El problema formulado es clasificacion binaria de secuencias: la etiqueta `0` corresponde a entrada benigna y `1` a intento de inyeccion, con decision a partir de una probabilidad softmax de 0,5.

La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos, la estrategia de ajuste (RLHF, DPO u otros) ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se indica la longitud maxima de secuencia soportada, un dato relevante para un detector de prompts que suele operar sobre entradas largas.

## Capacidades

- Clasificacion binaria de secuencias para deteccion de prompt injection, con salida de probabilidad softmax por clase.
- Multilingue: cubre ingles, aleman, frances, espanol, hindi y japones.
- Interfaz estandar de `transformers`: carga mediante `AutoModelForSequenceClassification` y `AutoTokenizer`, sin codigo personalizado.
- Distribucion en safetensors, con compatibilidad directa con librerias de inferencia que soportan este formato.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni modo de pensamiento.

## Casos de uso

- Filtro de entrada en aplicaciones con LLM: ejecutar el clasificador sobre el prompt del usuario antes de enviarlo al modelo generativo y bloquear o registrar la peticion cuando la probabilidad de la clase `INJECTION` sea mayor o igual que 0,5.
- Proteccion de agentes con tool calling: inspeccionar los argumentos y la instruccion de cada paso del agente para evitar que contenido inyectado redirija llamadas a herramientas sensibles.
- Moderation de contenido generado por terceros: clasificar mensajes de formularios, correos o comentarios antes de incorporarlos a un flujo RAG, reduciendo el riesgo de instrucciones maliciosas en la base de conocimiento.
- Enrutado en pipelines multi-idioma: al cubrir seis idiomas, el mismo clasificador puede aplicar una politica de seguridad uniforme en aplicaciones europeas y asiaticas sin desplegar varios modelos.
- Etiquetado masivo y auditoria: procesar lotes de registros historicos para marcar intentos de inyeccion y generar un conjunto etiquetado que sirva para analizar incidentes o entrenar filtros adicionales.
- Servicio de seguridad via API: exponer el clasificador como microservicio con `AutoModelForSequenceClassification` o dentro de un pipeline de `transformers`, consumido por varios productos antes de la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en precision completa (117,7 millones de parametros en float32), cifra coherente con el tamano de 0,5 GB del repositorio; en float16 o bfloat16 el peso se reduce a alrededor de 0,25 GB.
- GPU recomendadas: cualquiera con 1 GB o mas de VRAM, incluidas GPU consumer como RTX 3060, RTX 4070 o RTX 4090; tambien es viable en A10, L4, T4, A100 y H100.
- Cabe en GPU consumer: si, con holgura; tambien es ejecutable en CPU para volumenes moderados, aunque la latencia no se ha medido.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `AutoTokenizer`; TGI y vLLM para clasificacion de secuencias si se configura el modelo; llama.cpp y Ollama no aplican sin conversion a GGUF, no disponible en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados para este modelo ni de evaluaciones frente a alternativas de deteccion de prompt injection.

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fast-guard-r283cc967 | 117.654.530 | No disponible | No disponible | No disponible | Hugging Face, safetensors |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La licencia no aparece declarada en la model card, por lo que no puede confirmarse el uso comercial sin contacto previo con el autor.
- Procede del espacio `hf-index-slots`, con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de uso en produccion ni de validacion independiente.
- No se han publicado metricas de precision, recall, F1 ni tasa de falsos positivos; fijar el umbral de 0,5 tal como sugiere la model card no esta respaldado por un analisis de calibracion en la informacion disponible.
- Los detectores de prompt injection son sensibles a manipulaciones de formato, codificacion, traducciones y variantes adversariales; el repositorio no documenta resistencias a ataques de evasion.
- La longitud maxima de contexto no esta declarada, lo que impide conocer el comportamiento con prompts largos o con contenido truncado.
- Al ser un modelo de clasificacion, su unica salida es la probabilidad de la clase `INJECTION`; no explica ni localiza el fragmento malicioso, por lo que conviene combinarlo con heuristica adicional o registro manual.
- El modelo base `Multilingual-MiniLM-L12-H384` es multilingue y puede heredar sesgos de idioma o de dominio; la model card no describe analisis de sesgos.
- No se especifica el dataset de entrenamiento, por lo que dominios muy alejados de las entradas originales pueden producir falsos negativos o positivos.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/fast-guard-r283cc967
- Modelo base citado en la model card: https://huggingface.co/microsoft/Multilingual-MiniLM-L12-H384
