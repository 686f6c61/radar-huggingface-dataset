# MouseWurX/Qwen4-35B-A3B-Uncensored-WickTrim-GGUF

## Resumen

Wicked Qwen4 35B A3B GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B de Alibaba, realizada por MouseWurX mediante su método propio WickTrim, que combina imatrix y precisión mixta para reducir el tamaño de los pesos manteniendo la fidelidad respecto al modelo original. El modelo base es un Mixture of Experts (MoE) de 35B parámetros totales con 3B parámetros activos por token, diseñado para generar texto de forma eficiente en hardware de consumo.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 35B parámetros en GPU de gama alta de consumo (a partir de 12 GB de VRAM en la cuantización más agresiva) gracias a los 3B parámetros activos por token de la arquitectura MoE y a las cuantizaciones mixtas de WickTrim, que según la model card superan a las cuantizaciones estándar de llama.cpp en fidelidad al original a igual tamaño de archivo. Se distribuye bajo licencia Apache 2.0 y soporta visión mediante un archivo adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer |
| Parámetros totales | 35B (56.376.690.560 según metadatos del Hub) |
| Parámetros activos | 3B (según denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ2_M, Q2_K, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M (con imatrix y precisión mixta WickTrim) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con soporte de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts de 35B parámetros totales y 3B activos por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamaño. Los datos de entrenamiento del modelo base (composición del dataset, número de tokens, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La innovación destacada de esta versión es el método WickTrim del autor, que genera cuantizaciones GGUF con precisión mixta e imatrix. Según la model card, cada archivo producido con este método queda más cerca del modelo original que la receta estándar de llama.cpp al mismo tamaño: por ejemplo, en la cuantización Q4_K_M la coincidencia de siguiente token con el modelo completo es del 92,1% en Wikipedia y 96,2% en código, frente a 88,9% y 94,8% respectivamente con la receta de llama.cpp. El modelo soporta capacidades de visión mediante un archivo adicional.

## Capacidades

- Generación de texto conversacional en formato multi-turno.
- Razonamiento y generación de código, con alta fidelidad en cuantizaciones de código (hasta 96,6% de coincidencia de siguiente token con el original en Q5_K_M).
- Soporte de tool calling y function calling según los tags del Hub (`endpoints_compatible`, compatibilidad con endpoints de texto generativo).
- Capacidades de visión mediante un archivo adicional, según la model card.
- Capacidades multilingües no disponibles en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso no disponibles en la información proporcionada.

## Casos de uso

- Ejecución local de un modelo MoE de 35B en GPU de consumo: con las cuantizaciones IQ2_M o Q2_K (12-13 GB de VRAM) se puede ejecutar un modelo de 35B en una RTX 4090 o similar, y con `--cpu-moe` en llama.cpp solo los expertos se mantienen en memoria principal.
- Generación de código asistida en local: las cuantizaciones Q4_K_M y Q5_K_M mantienen una fidelidad de hasta 96,6% al original en código, adecuada para completar y revisar código en entornos con requisitos de privacidad.
- Prototipado de aplicaciones conversacionales con tool calling: la compatibilidad con endpoints y el formato GGUF permiten integrarlo en pipelines existentes de llama.cpp y servidores compatibles con OpenAI.
- Despliegue en entornos con memoria limitada: la arquitectura MoE con 3B parámetros activos reduce el coste por token frente a un modelo denso de 35B, permitiendo latencias menores a igual hardware.
- Evaluación de técnicas de cuantización: los datos comparativos de fidelidad (Wikipedia y código) permiten usar este modelo como referencia para estudiar el impacto de las cuantizaciones mixtas frente a las estándar.
- Inferencia con visión en local: con el archivo adicional de visión, el modelo puede procesar imágenes junto con texto para tareas de descripción y análisis de imagen.
- Experimentación en investigación sobre eficiencia de modelos MoE cuantizados: la documentación del método WickTrim (paper técnico y repositorios) permite reproducir y adaptar la metodología.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card proporciona, en su lugar, una tabla de fidelidad frente al modelo original (porcentaje de coincidencia del siguiente token con el modelo completo):

| Archivo | Descarga | VRAM | Wikipedia (WickTrim) | Wikipedia (llama.cpp) | Código (WickTrim) | Código (llama.cpp) |
|---|---|---|---|---|---|---|
| 24.1GB-IQ2_M | 24 GB | 12 GB | 83,3% | 75,3% | 91,6% | 88,6% |
| 25.1GB-Q2_K | 25 GB | 13 GB | 85,6% | 76,4% | 92,5% | 88,9% |
| 26.1GB-IQ3_XXS | 26 GB | 14 GB | 86,9% | 80,8% | 93,4% | 90,4% |
| 27.2GB-IQ3_S | 27 GB | 15 GB | 88,3% | 83,3% | 94,0% | 92,2% |
| 29.4GB-Q3_K_M | 29 GB | 17 GB | 90,4% | 84,6% | 95,1% | 92,8% |
| 31.1GB-IQ4_XS | 31 GB | 19 GB | 91,3% | 87,9% | 95,5% | 94,5% |
| 33.7GB-Q4_K_M | 34 GB | 21 GB | 92,1% | 88,9% | 96,2% | 94,8% |
| 37.0GB-Q5_K_M | 37 GB | 25 GB | 92,9% | 91,4% | 96,6% | 96,1% |

## Requisitos de hardware

- VRAM estimada para inferencia (solo archivo, expertos en GPU): entre 12,3 GB (IQ2_M) y 25,2 GB (Q5_K_M).
- Modo CPU offload (`--cpu-moe` en llama.cpp): la VRAM mínima baja a 2,0-2,5 GB según el archivo, manteniendo los expertos en memoria principal.
- GPU recomendadas: RTX 4090 (24 GB) o superiores para cuantizaciones Q4_K_M y menores; A100/H100 para cuantizaciones mayores y mayor rendimiento.
- Cabe en GPU de consumo: sí, desde RTX 3090/4090 con IQ2_M o Q2_K; las cuantizaciones Q4_K_M y Q5_K_M requieren 21-25 GB y pueden necesitar modo CPU offload en tarjetas de 24 GB.
- Opciones de despliegue: llama.cpp (formato nativo), servidores compatibles con GGUF (p. ej. endpoints compatibles según tags). vLLM, TGI y Ollama no se mencionan explícitamente en la información disponible.
- Latencia y throughput estimados: no disponibles; la model card indica que el rendimiento con expertos en CPU no está cronometrado para todos los archivos.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Cuantizaciones | Licencia |
|---|---|---|---|---|---|
| Wicked Qwen4 35B A3B GGUF (WickTrim) | 35B | 3B | no disponible | IQ2_M a Q5_K_M, WickTrim | Apache 2.0 |
| Qwen4-35B-A3B (original) | 35B | 3B | no disponible | safetensors originales | Apache 2.0 |
| Cuantizaciones GGUF estándar de llama.cpp del mismo modelo | 35B | 3B | no disponible | receta llama.cpp | Apache 2.0 |

La comparativa detallada con otros modelos de la misma categoría no está disponible en la información proporcionada. La diferencia clave documentada es la fidelidad de las cuantizaciones WickTrim frente a las de llama.cpp al mismo tamaño, con mejoras de entre 1,2 y 8,0 puntos porcentuales según el archivo y la tarea.

## Limitaciones y advertencias

- Es una versión no oficial: Alibaba no respalda este modelo, según indica la propia model card.
- La cuantización modifica las respuestas respecto al original; incluso la mejor cuantización (Q5_K_M) presenta una coincidencia del 92,9% en Wikipedia y 96,6% en código, no del 100%.
- Riesgo de alucinación presente como en cualquier modelo de lenguaje; no hay datos publicados de benchmarks de razonamiento o matemáticas.
- Idiomas soportados no disponibles: no se puede verificar el rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0, uso comercial permitido según la licencia del modelo base.
- La model card advierte que el rendimiento con expertos en CPU (`--cpu-moe`) no está cronometrado en todos los archivos.
- El tamaño del repositorio (444,9 GB) implica descargas parciales: hay que seleccionar el archivo concreto deseado.

## Enlaces

- Hugging Face: https://huggingface.co/MouseWurX/Qwen4-35B-A3B-Uncensored-WickTrim-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Paper técnico: https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Código WickTrim: https://github.com/MouseWurX/WickTrim
- Repositorio Lamplight: https://github.com/MouseWurX/lamplight
- Repositorio Lightsmith: https://github.com/MouseWurX/Lightsmith
- Perfil del autor: https://huggingface.co/MouseWurX
- Vídeo explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Paper Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Anuncio de Qwen: https://x.com/Alibaba_Qwen/status/2128672205282435077
- Historial de subidas del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/commits/main
- Historial de subidas del autor: https://huggingface.co/MouseWurX/Wicked-Qwen4-35B-A3B-GGUF/commits/main
