# L3Digital/Agnes-3.1-Pro-DERISKED-NVFP4-DQ8-MTP-Basalt-Extended

## Resumen

Agnes 3.1 Pro DERISKED NVFP4-DQ8-MTP Basalt-Extended es un empaquetado cuantizado de un solo archivo del modelo multimodal Agnes 3.1 Pro en su edición DERISKED, publicada por Blackfrost-Research a partir del modelo original de Agnes AI. La edición DERISKED reduce los rechazos del modelo original; sobre ella, L3Digital aplica cuantización NVFP4 a los expertos enrutados y Q8_0 al resto de matrices grandes, e incorpora una capa MTP (multi-token prediction) tomada de Qwen3.8-Flash-Next para decodificación especulativa.

El modelo es de tipo image-text-to-text, con 56 capas, y piensa por defecto (modo thinking activable o desactivable). El paquete ocupa 144,8 GB en disco y está pensado para ejecutarse exclusivamente en el fork Basalt-Extended de L3Digital, sobre GPU NVIDIA Blackwell. Su relevancia radica en que permite ejecutar localmente un modelo multimodal de gran tamaño con ventana de contexto configurable hasta 1.000.000 de tokens (262.144 en la configuración recomendada) en una única GPU de 96 GB, algo poco habitual en modelos de esta escala.

No se han publicado resultados de benchmarks ni mediciones de velocidad en la información disponible; solo se documentan comprobaciones de carga, drafting y casos funcionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), 56 capas, con capa MTP de Qwen3.8-Flash-Next para drafting; expertos enrutados (MoE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens en la configuración recomendada; límite configurable de 1.000.000; prompt más largo probado: 245.282 tokens |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, sin calibración) + Q8_0 (casi todas las matrices grandes restantes) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | Basalt (archivo único `.basalt`, 134,9 GiB / 144,8 GB) |

## Arquitectura y entrenamiento

El modelo base Agnes 3.1 Pro cuenta con 56 capas y capacidad de lectura de texto e imágenes, con modo thinking activado por defecto. La edición DERISKED de Blackfrost-Research modifica el modelo para reducir sus rechazos. Sobre esa base, L3Digital aplica una cuantización mixta: NVFP4 sin calibración para los expertos enrutados en BF16 y Q8_0 para el resto de matrices grandes, además de incluir el encoder de visión en el mismo archivo.

La innovación técnica destacable es la capa MTP (multi-token prediction) añadida como draft layer: no fue entrenada ni adaptada para Agnes, sino tomada de Qwen3.8-Flash-Next y almacenada en los formatos de drafting de Basalt. Esta capa solo propone tokens y los pesos principales los validan. En pruebas greedy con 10 prompts, la decodificación produjo los mismos 3.779 tokens con y sin drafting, con 2.640 de 3.969 tokens propuestos aceptados. No se han publicado detalles sobre datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto e imágenes como entrada (pipeline image-text-to-text), con encoder de visión incluido.
- Modo thinking por defecto, con parámetro `reasoning_effort` que acepta `none`, `low`, `medium` y `xhigh`; se puede desactivar con `enable_thinking: false`.
- Procesamiento de prompts muy largos: se probaron códigos plantados en prompts de 32.042, 131.172 y 245.282 tokens.
- Soporte de tool calling y argumentos de herramientas, verificado en las comprobaciones funcionales.
- Streaming de respuestas y caché de prompt.
- Soporte de clips de vídeo y de imágenes en las comprobaciones funcionales (10 de 10 superadas).
- Decodificación especulativa mediante capa MTP.
- Comportamiento "uncensored": menos rechazos que el modelo original, según el autor de la edición DERISKED.

## Casos de uso

- Atención al cliente automatizada: el modelo admite conversaciones multi-turno con contexto de hasta 262.144 tokens (ampliable a 1.000.000), suficiente para mantener el historial completo de una sesión con documentos adjuntos.
- Análisis de documentos extensos con imágenes: permite introducir informes, contratos o manuales con figuras y tablas, ya que el encoder de visión está integrado en el mismo archivo y el contexto soporta cientos de miles de tokens.
- Generación y asistencia de código: el soporte de tool calling verificado permite integrarlo en flujos de CI/CD o en asistentes que consultan herramientas externas.
- Investigación sobre alineación y seguridad: la edición DERISKED y la etiqueta "uncensored" lo hacen útil para estudios comparativos sobre tasas de rechazo frente al modelo original.
- Evaluación de cuantización extrema: el empaquetado NVFP4+Q8_0 sobre un modelo multimodal de 56 capas sirve como referencia para medir la degradación de calidad de NVFP4 sin calibración en expertos enrutados.
- Procesamiento de vídeo e imágenes en local: las comprobaciones funcionales cubren clips e imágenes; adecuado para prototipos de visión por computador en entornos con una sola GPU Blackwell de 96 GB.
- Experimentación con decodificación especulativa: la capa MTP permite estudiar la aceptación de drafts en un modelo para el que no existe drafter entrenado específicamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las pruebas estándar del autor (GPQA Diamond, GSM8K, HumanEval, tool calling, rechazos y velocidad) no habían terminado en el momento de publicar la página.

Únicas mediciones publicadas (comprobaciones de configuración):

| Comprobacion | Resultado |
|---|---|
| Carga del archivo | 21 s |
| Drafting MTP (10 prompts, greedy) | mismos 3.779 tokens con y sin drafting; 2.640 de 3.969 tokens propuestos aceptados |
| Comprobaciones funcionales (imágenes, clips, herramientas, niveles de thinking, caché) | 10 de 10 superadas |
| Casos extremos y prompts largos | 10 de 11 superadas, 1 sin confirmar |
| Velocidad con un usuario | no medida |
| Memoria tras carga | 82.964 MiB en GPU; 90.364 MiB tras las comprobaciones; 24,1 GiB adicionales en RAM |

## Requisitos de hardware

- VRAM estimada: inferencia en una RTX PRO 6000 Blackwell de 96 GB; el autor midió 82.964 MiB tras la carga y 90.364 MiB tras las comprobaciones, con 24,1 GiB en RAM. Requiere equipos con 125 GiB de RAM en la configuración probada.
- GPU recomendadas: NVIDIA Blackwell (RTX PRO 6000 de 96 GB, única probada). No hay datos de funcionamiento en otras GPU; el motor exige CUDA 13.
- No cabe en GPU de consumo convencionales: el archivo es de 144,8 GB y la arquitectura objetivo es Blackwell con NVFP4.
- Opciones de despliegue: únicamente el fork Basalt-Extended de L3Digital (commit `ddb3ec0495ea871c41bf69f71511ae10235bd4e3`), mediante `bin/basalt serve` con `--max-context 262144 --kv fp16 --vision dynamic --max-running 1`. No es compatible con Basalt upstream.
- Almacenamiento: 144,8 GB en SSD NVMe rápido, porque el motor lee la tabla de n-gramas del archivo en tiempo de ejecución.
- Compilación: toolkit CUDA 13, CMake 3.30 o superior y GCC 13 o superior en Linux.
- Latencia y throughput: no medidos.

## Comparativa con modelos similares

| Modelo | Tamano del repo | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| Agnes 3.1 Pro DERISKED NVFP4-DQ8-MTP (este) | 144,8 GB | 262.144 (hasta 1.000.000) | Basalt, solo fork Basalt-Extended | qwen-community-1.0 | Draft MTP de Qwen3.8-Flash-Next; 0 descargas |
| Agnes 3.1 Pro NVFP4-DQ8-MTP (L3Digital) | no disponible | no disponible | Basalt-Extended | no disponible | Versión sin editar, mismo formato |
| Agnes 3.1 Flash abliterated NVFP4-DQ8 (L3Digital) | no disponible | no disponible | Basalt-Extended | no disponible | Modelo más pequeño, abliterado |
| Agnes 3.1 Pro DERISKED (Blackfrost-Research) | no disponible | no disponible | Peso sin cuantizar del que deriva este paquete | no disponible | Edición base sin cuantizar |

No se dispone de datos de parámetros ni de rendimiento de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la edición DERISKED y la etiqueta "uncensored" implican que los rechazos son menores, lo que puede aumentar la exposición a contenido sensible.
- Riesgo de alucinación: no evaluado; no hay benchmarks de fiabilidad publicados.
- La capa MTP no fue entrenada para Agnes, por lo que su efecto real sobre la velocidad no está medido; la aceptación observada fue de 2.640 de 3.969 tokens propuestos.
- Licencia qwen-community-1.0: no se detallan en la información disponible las restricciones de uso comercial; revisar el archivo LICENSE antes de desplegar.
- Exclusividad de motor: el paquete solo carga en el fork Basalt-Extended en un commit concreto; no funciona en Basalt upstream ni previsiblemente en vLLM, llama.cpp u Ollama.
- El autor no comparó este empaquetado con la edición DERISKED ni con el modelo original mediante acuerdo de next-token.
- Comprobaciones incompletas: una de las once pruebas de casos extremos quedó sin confirmar y las pruebas estándar (GPQA Diamond, GSM8K, HumanEval, rechazos, velocidad) no habían finalizado al publicarse.
- El chat template del checkpoint añade un turno de sistema propio antes del usuario, lo que puede interferir con prompts de sistema personalizados.
- Sin datos de idiomas soportados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/L3Digital/Agnes-3.1-Pro-DERISKED-NVFP4-DQ8-MTP-Basalt-Extended
- Repositorio Basalt-Extended: https://github.com/L3DigitalNet/basalt-extended
- Basalt upstream: https://github.com/jesdga95/basalt
- Modelo base editable: https://huggingface.co/Blackfrost-Research/Agnes-3.1-Pro-DERISKED
- Agnes 3.1 Pro original: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
- Versión sin editar en el mismo formato: https://huggingface.co/L3Digital/Agnes-3.1-Pro-NVFP4-DQ8-MTP-Basalt-Extended
- Versión Flash abliterated: https://huggingface.co/L3Digital/Agnes-3.1-Flash-abliterated-NVFP4-DQ8-Basalt-Extended
- Tabla comparativa de ediciones uncensored: https://huggingface.co/datasets/L3Digital/uncensored-local-model-tests
- Explicación de la conversión: https://gist.github.com/chrisdpurcell/2e140d29a9b5c1bf84763e2d65b3934e
- Resultados de pruebas: https://huggingface.co/L3Digital/Agnes-3.1-Pro-DERISKED-NVFP4-DQ8-MTP-Basalt-Extended/blob/main/TESTS.md
