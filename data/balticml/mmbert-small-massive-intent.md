# balticml/mmbert-small-massive-intent

## Resumen
`balticml/mmbert-small-massive-intent` es un clasificador de intenciones multilingue derivado de `jhu-clsp/mmBERT-small`, un modelo ModernBERT de 84 millones de parametros. Lo desarrolla el usuario balticml y esta afinado sobre el dataset MASSIVE 1.1 (AmazonScience/massive), que cubre 60 intenciones en 52 locales (idiomas y variantes regionales). Anade una clase 61, `out_of_scope`, para detectar enunciados que no son ordenes de asistente.

El modelo se distribuye como ONNX cuantizado en int8 (weight-only) con vocabulario podado a 108.659 filas, pensado para ejecutarse en el navegador o en el servidor mediante transformers.js. Su relevancia actual radica en que un clasificador de 84M de parametros iguala o supera a modelos generativos mucho mayores en deteccion de intenciones zero-shot: obtiene una precision media de 85,1% en los 52 locales de MASSIVE frente al 81,5% de Gemini 3.5 Flash-Lite y el 50,5% de Qwen2.5-7B-Instruct Q4_K_M, con una latencia de 4,2 ms por enunciado en ONNX Runtime sobre cuatro hilos de CPU.

La tarea resuelta es el enrutado de ordenes cortas de asistente hacia una de 61 etiquetas, con un requisito particular: las entradas deben convertirse a minusculas y eliminar la puntuacion antes de la tokenizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder con atencion y MLP optimizados para secuencias largas) |
| Parametros totales | 84M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 weight-only (ONNX cuantizado); exportacion ONNX tambien en fp32 segun la comparacion de paridad del autor |
| Idiomas soportados | 52 locales de MASSIVE (multilingue; incluye en-US, pl-PL, de-DE, fr-FR, ja-JP, entre otros) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 88 MB) y configuracion/tokenizer de transformers.js (34 MB) |

## Arquitectura y entrenamiento
El backbone es `jhu-clsp/mmBERT-small`, una variante ModernBERT con 84M de parametros orientada a clasificacion de texto. Sobre el se ha anadido una cabeza de clasificacion de 61 clases (60 intenciones de MASSIVE 1.1 mas `out_of_scope`). La exportacion a ONNX incluye una poda del vocabulario a 108.659 filas con reasignacion de IDs dentro del grafo, reduciendo el peso cuantizado a 88 MB; los tokens fuera del vocabulario podado se mapean a UNK.

El entrenamiento uso todos los splits de entrenamiento de MASSIVE para los 52 locales, mas 1.500 frases no-orden por locale procedentes de FLORES-200 dev y Tatoeba (con peso de perdida 0,3). Se introdujo aumento de datos: un error tipografico o una palabra intercambiada en el 30% de los enunciados. Hiperparametros: 4 epocas, learning rate 5e-5, batch 64, dropout 0,1, label smoothing 0,1, weight decay 0,05, precision bf16 y semilla 42, quedandose con la mejor epoca de validacion.

La innovacion practica destaca por la eficiencia: un clasificador discriminativo de 84M supera en la metrica de precision a LLMs generativos de miles de millones de parametros usados zero-shot con la lista de etiquetas en el prompt. Como contrapartida, el modelo exige un preprocesado estricto (minusculas y sin puntuacion) y no admite entradas de texto libre sin ese tratamiento.

## Capacidades
- Clasificacion de intenciones en 61 clases (60 de MASSIVE + `out_of_scope`) sobre ordenes cortas de asistente.
- Deteccion de enunciados que no son ordenes de asistente: recall de 94,8% en frases FLORES-200 y Tatoeba (media de los 52 locales), con solo 1,5% de ordenes de MASSIVE rechazadas.
- Cobertura multilingue amplia: 52 locales de MASSIVE con precision media de 85,1%.
- Inferencia en navegador y servidor via transformers.js y ONNX Runtime.
- Ejecucion muy ligera: 4,2 ms por enunciado en ONNX Runtime con cuatro hilos de CPU.
- No soporta generacion de texto, razonamiento libre, tool calling ni modo thinking: es un modelo exclusivamente de clasificacion.
- No dispone de la intencion de temporizador porque MASSIVE no la incluye.

## Casos de uso
- Enrutado de comandos en asistentes de voz o chat: clasificar cada enunciado en una de las 60 intenciones de MASSIVE y descartar lo que no sea orden mediante `out_of_scope`, lo que permite derivar a un LLM solo los casos no reconocidos.
- Asistente embebido en navegador: gracias al paquete ONNX de 88 MB y a transformers.js, se puede ejecutar en el cliente sin enviar audio o texto a un servidor, reduciendo coste y latencia.
- Control de dispositivos y automatizacion del hogar: la etiqueta de intencion (alarmas, musica, listas, calendario, etc.) se enlaza directamente con acciones del sistema.
- Filtrado previo de peticiones en pipelines de atencion al cliente: detectar rapidamente si una consulta es una orden operable o queda fuera de alcance antes de invocar a un modelo mayor.
- Moderacion de entrada en agentes conversacionales: usar `out_of_scope` y la intencion predicha para limitar el dominio de actuacion del agente y evitar acciones no solicitadas.
- Analitica de intenciones en produccion: clasificar lotes de enunciados de usuarios en 52 idiomas para medir volumen por intencion y priorizar mejoras del asistente.
- Benchmarking de clasificadores ligeros: servir como referencia de rendimiento multilingue con la precision media de 85,1% en los 52 locales de MASSIVE frente a alternativas generativas.

## Benchmarks y rendimiento

Precision (%) en el split de test de MASSIVE. Las filas de LLM usan la lista de etiquetas en el prompt y 200 enunciados de test por locale (los mismos 200 en todos los locales), por lo que no son estrictamente comparables con la primera fila:

| Modelo | en-US | pl-PL | de-DE | fr-FR | ja-JP | Media 52 locales |
|---|---|---|---|---|---|---|
| Este modelo (84M) | 88,4 | 86,2 | 86,3 | 87,3 | 87,2 | 85,1 |
| Gemini 3.5 Flash-Lite, zero-shot | 84,5 | 85,0 | 83,5 | 81,5 | 82,0 | 81,5 |
| Qwen2.5-7B-Instruct Q4_K_M, zero-shot | 63,0 | 60,5 | 62,0 | 62,0 | 63,0 | 50,5 |

Metricas adicionales publicadas por el autor:
- Recall de frases no-orden en FLORES-200 y Tatoeba held-out: 94,8% (media 52 locales).
- Tasa de rechazo de ordenes validas de MASSIVE: 1,5%.
- Paridad int8 frente a fp32: coinciden en 399 de 400 enunciados.
- Latencia: 4,2 ms por enunciado en ONNX Runtime sobre cuatro hilos de CPU.

## Requisitos de hardware
- VRAM estimada para inferencia: el artefacto cuantizado int8 pesa 88 MB; el conjunto con tokenizer y configuraciones ocupa 0,2 GB. Cabe ampliamente en memoria de GPU o CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 4090) ejecuta la inferencia con holgura, pero no es necesaria.
- Cabe en consumer GPU y en portatil/movil: si, con 88 MB en int8 y ejecucion en CPU con ONNX Runtime.
- Opciones de despliegue: transformers.js (libreria nativa del repositorio), ONNX Runtime, y pipelines de Hugging Face espues de cargar los archivos ONNX. No se ofrecen pesos safetensors ni GGUF en la informacion disponible.
- Latencia y throughput: 4,2 ms por enunciado en ONNX Runtime con cuatro hilos de CPU; throughput agregado no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media (MASSIVE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| balticml/mmbert-small-massive-intent | 84M | no disponible | 85,1 (52 locales) | Apache-2.0 | Hugging Face + ONNX |
| Gemini 3.5 Flash-Lite (zero-shot) | no disponible | no disponible | 81,5 (52 locales) | propietaria | API |
| Qwen2.5-7B-Instruct Q4_K_M (zero-shot) | 7B | no disponible | 50,5 (52 locales) | Apache-2.0 (segun el modelo base) | Hugging Face / GGUF |

Comparativa con modelos especificos de clasificacion de intenciones multilingue (por ejemplo, variantes de XLM-R o mBERT afinadas): no disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos: no se documenta analisis de sesgos; el entrenamiento depende de los datos de MASSIVE, por lo que hereda la distribucion y sesgos del dataset.
- Riesgo de alucinacion: no aplica como generador de texto; aqui el riesgo es de clasificacion erronea (1,5% de ordenes rechazadas y aproximadamente 15% de error medio en MASSIVE).
- Limitacion de idioma y dominio: construido para ordenes cortas de asistente en los 52 locales de MASSIVE; otros dominios y idiomas obtendran puntuaciones mas bajas. MASSIVE no contiene intencion de temporizador.
- Preprocesado obligatorio: la entrada debe pasar a minusculas y eliminar la puntuacion antes de la tokenizacion; no hacerlo degrada la precision.
- Vocabulario podado: los tokens fuera de las 108.659 filas se mapean a UNK, lo que puede afectar a texto con tokens raros o fuera de dominio.
- Uso comercial: la licencia Apache-2.0 permite uso comercial; atencion a las licencias de los datos de entrenamiento (MASSIVE CC BY 4.0, FLORES-200 CC BY-SA 4.0, Tatoeba CC BY 2.0 FR por defecto), que pueden imponer condiciones de atribucion o comparticion.
- Estado de la demo: la demo para la que se construyo el modelo esta retirada, por lo que no hay entorno interactivo oficial asociado.
- No apto para tareas generativas ni de razonamiento de multiples pasos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/balticml/mmbert-small-massive-intent
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset: https://huggingface.co/datasets/AmazonScience/massive
- Codigo, configuraciones y benchmark: https://github.com/balticml/intent-detection
- Libreria de ejecucion: https://cdn.jsdelivr.net/npm/@huggingface/transformers@4.3.1/dist/transformers.min.js
