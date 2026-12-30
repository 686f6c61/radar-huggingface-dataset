# mradermacher/ablation-150-finaldpo-shisa-v2-llama-3.3-70b-GGUF

## Resumen

`mradermacher/ablation-150-finaldpo-shisa-v2-llama-3.3-70b-GGUF` es una recopilacion de cuantizaciones GGUF estaticas del modelo `shisa-ai/ablation-150-finaldpo-shisa-v2-llama-3.3-70b`, un ajuste fino (fine-tuning) sobre Llama 3.3 70B desarrollado por Shisa AI. La publicacion la firma mradermacher, conocido por convertir modelos de formato Hugging Face (safetensors) a GGUF para su uso en entornos de inferencia local como llama.cpp, Ollama o LM Studio.

El modelo subyacente tiene 70.553.706.560 parametros y esta etiquetado como conversacional y de uso en ingles. La denominacion "ablation-150-finaldpo" sugiere que se trata de una variante experimental de la linea Shisa v2, entrenada con RLHF/DPO (Direct Preference Optimization) sobre Llama 3.3, aunque los detalles concretos de ese proceso no estan documentados en la informacion disponible.

Su relevancia practica reside en que ofrece el modelo en 11 cuantizaciones GGUF distintas, desde Q2_K (26,5 GB) hasta Q8_0 (75,1 GB), lo que permite desplegar un modelo de 70B en GPUs de consumo con 24-48 GB de VRAM mediante cuantizaciones agresivas, o en servidores con A100/H100 a precision casi completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.3 70B, segun el nombre del modelo base; detalles no disponibles) |
| Parametros totales | 70.553.706.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas) |
| Tamano del repositorio | 481,3 GB |
| Libreria | transformers |
| Descargas / likes | 107 / 0 |
| Fecha de creacion | 2025-04-07 |

### Tabla de cuantizaciones disponibles

| Enlace | Tipo | Tamano (GB) | Notas |
|---|---|---|---|
| GGUF | Q2_K | 26,5 | - |
| GGUF | Q3_K_S | 31,0 | - |
| GGUF | Q3_K_M | 34,4 | calidad inferior |
| GGUF | Q3_K_L | 37,2 | - |
| GGUF | IQ4_XS | 38,4 | - |
| GGUF | Q4_K_S | 40,4 | rapida, recomendada |
| GGUF | Q4_K_M | 42,6 | rapida, recomendada |
| GGUF | Q5_K_S | 48,8 | - |
| GGUF | Q5_K_M | 50,0 | - |
| GGUF (2 partes) | Q6_K | 58,0 | muy buena calidad |
| GGUF (2 partes) | Q8_0 | 75,1 | rapida, mejor calidad |

## Arquitectura y entrenamiento

El modelo base `shisa-ai/ablation-150-finaldpo-shisa-v2-llama-3.3-70b` es un ajuste fino de Llama 3.3 70B, segun indica el nombre del identificador. Llama 3.3 70B es un transformer denso con 70,5 mil millones de parametros. No se dispone de informacion adicional sobre numero de tokens de entrenamiento, composicion del dataset ni configuraciones de atencion especificas.

El sufijo "finaldpo" indica que el ajuste fino incluyo una fase de DPO (Direct Preference Optimization), un metodo de alineamiento preferido frente a RLHF clasico por su simplicidad y estabilidad. El prefijo "ablation-150" apunta a que se trata de una variante de experimento de ablation dentro de la serie Shisa v2, cuyo objetivo concreto de investigacion no esta documentado en la informacion proporcionada.

mradermacher ha generado cuantizaciones estaticas (sin imatrix ni quantizaciones ponderadas, segun la model card) a partir del modelo en formato Hugging Face. Las cuantizaciones Q6_K y Q8_0 estan divididas en dos partes por superar el limite de tamano de fichero.

## Capacidades

- Generacion de texto conversacional en ingles (los tags incluyen "conversational").
- Razonamiento y generacion de codigo: no documentado explicitamente, pero heredado de la base Llama 3.3 70B.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos (`language: en`).
- Capacidades especiales (thinking mode, vision, audio): no disponible.
- Integracion con endpoints compatibles con inferencia estandar (tag `endpoints_compatible`).

## Casos de uso

- Inferencia local en estaciones de trabajo con una o dos GPU de 24 GB: la cuantizacion Q2_K (26,5 GB) o Q3_K_S (31 GB) permite cargar el modelo completo en 2x RTX 4090 o en una RTX 6000 Ada de 48 GB, adecuado para pruebas y prototipado de aplicaciones conversacionales en ingles.
- Despliegue en servidores de produccion con A100 80 GB o H100: las cuantizaciones Q5_K_M (50 GB) y Q6_K (58 GB) ofrecen calidad muy cercana al modelo original y caben en una sola GPU, con margen para KV cache y contexto extendido.
- Chatbot conversacional en ingles para atencion al cliente: el modelo esta etiquetado como conversacional y su ajuste DPO probablemente favorece respuestas alineadas con preferencias humanas.
- Evaluacion de calidad de cuantizaciones: el rango de 11 cuantizaciones permite comparar sistematicamente el impacto de la compresion en tareas concretas de razonamiento y generacion, algo habitual en pipelines de investigacion.
- Fine-tuning adicional sobre el modelo base en formato safetensors: la publicacion GGUF no es la fuente original, pero el modelo base `shisa-ai/ablation-150-finaldpo-shisa-v2-llama-3.3-70b` sirve para continuar el entrenamiento; las cuantizaciones GGUF quedan para desplegar resultados.
- Integracion en entornos sin acceso a la nube: despliegue con llama.cpp u Ollama en redes aisladas, evitando dependencias de API externas, aprovechando el formato GGUF y la compatibilidad con endpoints.
- Experimentos de ablation comparando variantes Shisa v2: al ser una de las variantes "ablation" del proyecto Shisa, puede emplearse en estudios comparativos frente a otras versiones de la familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones propias. Tampoco se han facilitado resultados del modelo base Shisa v2 en los datos recibidos.

## Requisitos de hardware

- VRAM estimada para inferencia (dentro del rango de cuantizaciones disponibles):
  - Q2_K (26,5 GB) y Q3_K_S (31,0 GB): 2x RTX 4090 (48 GB combinados), RTX 6000 Ada 48 GB o A100 40 GB con margen reducido.
  - Q4_K_M (42,6 GB) y Q5_K_M (50,0 GB): A100 80 GB, H100 80 GB o 2x RTX 4090 penalizado por comunicacion entre GPUs.
  - Q6_K (58,0 GB) y Q8_0 (75,1 GB): A100 80 GB o H100 80 GB recomendado; Q8_0 requiere margen para contexto largo y KV cache.
- No cabe en una sola GPU de consumo de 24 GB (RTX 4090, RTX 3090) sin offloading a RAM o uso de cuantizaciones inferiores a Q4 que degradan la calidad.
- Opciones de despliegue: llama.cpp (nativo para GGUF), Ollama, LM Studio, text-generation-webui, y servidores GGUF compatibles con endpoints; tambien vLLM si se dispone del modelo en safetensors.
- Latencia y throughput estimados: no disponibles. La model card no incluye mediciones.
- Los ficheros Q6_K y Q8_0 estan divididos en dos partes (`part1of2`, `part2of2`); hay que concatenarlos antes de usarlos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (mradermacher GGUF de shisa-ai Llama 3.3 70B) | 70,5B | no disponible | no disponible | GGUF | Publico en Hugging Face |
| Llama 3.3 70B Instruct (Meta) | 70B | 128K (segun documentacion publica de Meta) | Llama 3.3 Community License | safetensors, GGUF | Publico en Hugging Face |
| Shisa v2 Llama 3.3 70B (variante completa, no ablation) | 70B | no disponible | no disponible | safetensors | Publico en Hugging Face (shisa-ai) |
| Otras variantes Shisa v2 "ablation" | 70B | no disponible | no disponible | safetensors | Publico en Hugging Face (shisa-ai) |

La comparativa con modelos de la misma familia es limitada porque no se dispone de datos de benchmarks ni de licencia de este modelo concreto en la informacion proporcionada. En tamano y arquitectura, Llama 3.3 70B Instruct es la referencia natural, pero las diferencias de ajuste (DPO, ablation) y de rendimiento no pueden cuantificarse sin evaluaciones publicadas.

## Limitaciones y advertencias

- Licencia no disponible en la informacion proporcionada: no se puede confirmar si el uso comercial esta permitido; hay que consultar la model card del modelo base (`shisa-ai/ablation-150-finaldpo-shisa-v2-llama-3.3-70b`) y la licencia de Llama 3.3 antes de desplegar en produccion.
- Solo ingles: los metadatos indican `language: en`; el rendimiento en espanol u otros idiomas debe validarse.
- Riesgo de alucinacion: como todo LLM de 70B ajustado con DPO, puede inventar datos en tareas de conocimiento factual; no se han publicado evaluaciones de calibracion.
- Variante experimental ("ablation-150"): al tratarse de un modelo de ablation, su comportamiento puede diferir significativamente de otros ajustes Shisa v2 y de Llama 3.3 Instruct; no hay documentacion publica del objetivo de dicha ablation en los datos disponibles.
- Cuantizaciones agresivas (Q2_K, Q3_K) degradan notablemente la calidad; la propia model card senala Q3_K_M como "lower quality". Para produccion conviene Q4_K_M o superior.
- Ficheros partidos: Q6_K y Q8_0 requieren unir las dos partes antes de la carga; algunos clientes GGUF gestionan esto automaticamente y otros no.
- Sin imatrix: la model card indica que no hay cuantizaciones ponderadas ni imatrix en el momento de la publicacion, por lo que las cuantizaciones IQ disponibles (IQ4_XS) pueden no aprovechar las tecnicas habituales de imatrix.
- El repositorio pesa 481,3 GB en total; descargar el conjunto completo no es practico: descargar solo la cuantizacion necesaria.

## Enlaces

- Identificador GGUF: https://huggingface.co/mradermacher/ablation-150-finaldpo-shisa-v2-llama-3.3-70b-GGUF
- Modelo base: https://huggingface.co/shisa-ai/ablation-150-finaldpo-shisa-v2-llama-3.3-70b
- Pagina de conveniencia del autor (listado de cuantizaciones): https://hf.tst.eu/model#ablation-150-finaldpo-shisa-v2-llama-3.3-70b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Entidad autora de las cuantizaciones: https://huggingface.co/mradermacher
- nethype GmbH (patrocinador del autor): https://www.nethype.de/
