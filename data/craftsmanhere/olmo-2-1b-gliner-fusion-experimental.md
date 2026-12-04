# craftsmanHere/OLMo-2-1B-GLiNER-Fusion-Experimental

## Resumen

OLMo 2 1B Shared-Backbone GLiNER Fusion Experimental es un checkpoint de investigación publicado por CraftsmanLabs.net que explora una arquitectura poco habitual: un único backbone transformer (OLMo 2 1B Instruct de Ai2) que alterna entre modo bidireccional y modo causal mediante dos adaptadores LoRA independientes. En lugar de encadenar un encoder GLiNER separado con un modelo generativo, el paquete reutiliza los mismos pesos base para extracción de spans y para generación de texto, con una cabeza de extracción de estilo GLiNER (span, label, record y relationship) montada sobre el backbone.

El modelo está orientado a extracción de entidades, pares clave-valor y relaciones en el dominio de reclamaciones de seguros, con un esquema por defecto de 21 etiquetas. Acepta etiquetas libres definidas por el usuario en la API, pero el autor advierte explícitamente de que no se entrenó con un corpus NER abierto amplio y que la calidad zero-shot no está establecida.

Se trata de un artefacto experimental que, según la propia model card, no superó cuatro de las seis puertas de calidad predeclaradas en el test congelado, por lo que no debe considerarse un modelo listo para producción. Su interés es fundamentalmente arquitectónico: demuestra que un solo backbone puede conmutar entre extracción bidireccional y generación causal con adaptadores aislados y un único despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (OLMo 2) con adaptadores LoRA y cabeza de extracción de spans tipo GLiNER; conmutación bidireccional/causal |
| Parametros totales | 1B (backbone base OLMo 2 1B Instruct, congelado) más dos adaptadores LoRA de rango 16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el paquete se distribuye como adaptadores PEFT en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (adaptado al dominio de reclamaciones) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); los pesos base no se duplican y se descargan desde allenai/OLMo-2-0425-1B-Instruct, revisión 48d788eca847d4d7548f375ad03d3c9312f6139e |

## Arquitectura y entrenamiento

El núcleo es un OLMo 2 1B Instruct congelado sobre el que se montan dos adaptadores LoRA de rango 16: uno de extracción y otro de generación causal. El adaptador de extracción se usa en modo bidireccional con una cabeza GLiNER que produce spans, etiquetas, registros y relaciones; el adaptador de generación opera en modo causal para producir texto o salida estructurada. El grafo de inferencia no contiene un segundo encoder GLiNER: todo el cómputo pasa por el mismo backbone. El paquete incluye tokenizador, plantilla de chat, esquema de dominio de reclamaciones con umbrales seleccionados en validación, un runtime Python autocontenido en `fusion_runtime/` y metadatos completos de entrenamiento, selección y procedencia.

El entrenamiento consistió en una época de MLM bidireccional en el dominio de reclamaciones, cinco épocas iniciales de extracción más refinamiento, y cinco épocas de generación causal con selección por validación. El corpus de entrenamiento son 202 páginas de 61 documentos y el de validación 118 páginas de 21 documentos disjuntos, con fuentes convertidas de FieldBench y LongListBench. Se usó una sola semilla, sin intervalos de confianza. La generación estructurada aplica un guardián de grounding que elimina valores no respaldados por los spans extraídos del texto fuente.

## Capacidades

- Extracción de entidades nombradas con etiquetas libres definidas por el usuario mediante una API de diccionario etiqueta-descripción.
- Extracción de pares clave-valor y de relaciones dentro del dominio de reclamaciones y formularios.
- Extracción de spans con offsets de caracteres sobre el texto fuente literal.
- Generación causal de texto y de salida estructurada (JSON estricto) a partir del mismo backbone.
- Salida estructurada con guardián de grounding que descarta valores no soportados por los spans extraídos.
- Serialización determinista para tareas de copia y agrupación exacta.
- Esquema por defecto de 21 etiquetas de reclamaciones y formularios.
- Conmutación entre modo bidireccional y causal con adaptadores aislados en un único despliegue.

## Casos de uso

- Extracción de campos de formularios de reclamaciones: el modelo recibe el texto de una página y un diccionario de etiquetas (número de póliza, fecha de siniestro, referencia) y devuelve spans con offsets verificables, lo que encaja con pipelines de digitalización documental donde se exige trazabilidad al texto original.
- Enriquecimiento de expedientes con pares clave-valor: para documentos con estructura variable, la extracción de registros y relaciones permite poblar bases de datos sin definir un parser ad hoc por plantilla.
- Investigación sobre backbones compartidos: sirve como banco de pruebas para estudiar la conmutación bidireccional/causal y el aislamiento de adaptadores en un solo modelo base, con métricas y artefactos de evaluación incluidos.
- Prototipado de salida estructurada con grounding: el guardián que elimina valores no respaldados por spans es útil para experimentar con generación JSON anclada al documento fuente en tareas de extracción.
- Evaluación de latencia en extracción determinista: la ruta de extracción más serialización determinista mide 0,045 s de p50 y 0,103 s de p95 en una RTX 4070 Ti SUPER, lo que permite estudiar viabilidades de despliegue en hardware de consumo.
- Docencia y reproducción de experimentos: el paquete incluye runtime, metadatos de procedencia y scripts de smoke test, lo que facilita reproducir el pipeline completo en un entorno controlado.
- Extracción de relaciones en documentos multi-página: aunque el recall de relaciones es el principal cuello de botella según el autor, el modelo permite explorar la extracción de vínculos entre entidades (por ejemplo, póliza y siniestro) en corpus pequeños de dominio.

## Benchmarks y rendimiento

Test congelado disjunto por documento, ejecutado una sola vez sobre 77 páginas de 21 documentos. El checkpoint falló cuatro de las seis puertas de calidad predeclaradas.

| Modelo/ruta | KV F1 | Relationship F1 | Exact pages | Strict JSON | Text F1 | Grounded values |
|---|---:|---:|---:|---:|---:|---:|
| Baseline causal OLMo 2 1B sin adaptadores | 64,61% | 61,51% | 42,86% | 100,00% | 96,77% | 99,14% |
| Fusión con backbone compartido, salida determinista seleccionada | 41,50% | 42,83% | 10,39% | 100,00% | 59,83% | 100,00% |

Mediciones en NVIDIA GeForce RTX 4070 Ti SUPER:

| Medición | Resultado |
|---|---:|
| Extracción/serialización determinista p50 | 0,045 s |
| Extracción/serialización determinista p95 | 0,103 s |
| Memoria de inferencia máxima asignada | 3,116 GiB |
| Carga del paquete por etapas (smoke) | 2,373 s |
| Smoke del paquete, ruta estructurada causal | 0,804 s |
| Smoke del paquete, ruta de texto causal | 0,151 s |

La ruta de 0,045 s corresponde a extracción más serialización determinista, no a una medición de latencia de decodificación causal.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,2 GiB libres según el autor; el pico medido de memoria asignada es de 3,116 GiB.
- GPU recomendadas: cualquier GPU con al menos 4 GiB de VRAM efectiva; el autor validó en una RTX 4070 Ti SUPER. Para lotes mayores o mayor throughput, A100 o H100 con margen amplio.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GiB o más (por ejemplo, RTX 3050, RTX 4060, RTX 4070 y superiores).
- Opciones de despliegue: el paquete se instala como módulo Python (`pip install ./olmo2-gliner-fusion`) y expone `FusionPipeline` con `device="cuda"`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 0,045 s y p95 de 0,103 s en la ruta de extracción más serialización determinista; 0,151 s en la ruta de texto causal y 0,804 s en la ruta estructurada causal, medidas en la RTX 4070 Ti SUPER.
- La primera carga requiere acceso a red o caché local, porque el runtime descarga el modelo base fijado desde Hugging Face.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OLMo 2 1B GLiNER Fusion Experimental | 1B (base congelada) + dos LoRA rango 16 | No disponible | Backbone compartido bidireccional/causal con cabeza GLiNER | Apache 2.0 | Hugging Face, experimental, 0 descargas |
| Baseline causal OLMo 2 1B Instruct | 1B | No disponible | Generación causal pura | Apache 2.0 | Hugging Face (allenai) |
| GLiNER (encoder bidireccional dedicado) | Variable según variante | No disponible | Extracción de spans zero-shot con encoder | Varía según variante | Hugging Face |

La comparación directa con GLiNER no está disponible en la información proporcionada, más allá de la referencia arquitectónica. El único contraste numérico publicado es contra el baseline causal de OLMo 2 1B, que obtiene mejores métricas de extracción (KV F1 64,61% frente a 41,50%) pero no ofrece modo bidireccional ni cabeza de extracción dedicada.

## Limitaciones y advertencias

- Checkpoint rechazado contra las puertas de calidad del proyecto: falló cuatro de seis en el test congelado. No es apto para producción.
- Adaptación limitada al dominio de reclamaciones; no hubo currículo amplio de NER, PII o DocQA. La calidad zero-shot con etiquetas arbitrarias no está establecida.
- El recall de relaciones es el principal cuello de botella según el autor.
- Una sola semilla y sin intervalos de confianza; los resultados no son estadísticamente robustos.
- La generación causal se entrenó con distribuciones candidatas más limpias que las que encuentra en inferencia.
- El test congelado de 77 páginas es histórico y no debe usarse para seleccionar la V2.
- Entrada exclusivamente de texto: no incluye OCR ni encoder visual.
- Idioma principal inglés; no se documenta soporte multilingüe.
- El paquete no duplica los pesos base: requiere descargar el modelo de Ai2 y aceptar su licencia Apache 2.0.
- Los offsets de los spans deben verificarse antes de usarse en procesos posteriores.
- La licencia Apache 2.0 permite uso comercial, pero el estado experimental y las métricas publicadas desaconsejan cualquier despliegue en producción sin una reevaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/craftsmanHere/OLMo-2-1B-GLiNER-Fusion-Experimental
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct
- Dataset FieldBench: https://huggingface.co/datasets/fieldbench/corpus
- Dataset LongListBench: https://huggingface.co/datasets/kaydotai/LongListBench
- Sitio del desarrollador: https://CraftsmanLabs.net
