# MouseWurX/Wicked-Cascade3-30B-Nvidia-GGUF

## Resumen

Wicked-Cascade3-30B-Nvidia-GGUF es una cuantización en formato GGUF del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, publicada por el usuario MouseWurX el 21 de diciembre de 2026 (primera subida) y completada el 23 de diciembre de 2026. El modelo base es un Mixture of Experts (MoE) de aproximadamente 31,58 mil millones de parámetros, orientado a generación de texto, razonamiento agéntico y código. Esta versión se distribuye en varios tamaños y formatos (MXFP4, IQ4_NL, Q5_0) para ejecutarse con llama.cpp en hardware de consumo.

El elemento diferenciador de esta publicación es el método de cuantización propio, denominado WickTrim, que aplica cuantización de precisión mixta con matrices de importancia (imatrix) para reducir la degradación respecto al modelo original. Según los datos de la model card, la variante de 14,3 GB conserva un 84,7% de coincidencia de siguiente token con el modelo completo en Wikipedia y un 94,2% en código, frente al 69,1% y 87,2% respectivamente del método estándar de llama.cpp.

La relevancia actual reside en que permite ejecutar un modelo MoE de 30B (con 3B activos) en tarjetas gráficas domésticas de 16 GB, algo que el modelo original en su formato nativo no facilita. No es una publicación oficial de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), basada en la familia Nemotron H |
| Parametros totales | 31.577.940.288 (31,58B) |
| Parametros activos | 3B (según el sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (14,3 / 15,2 / 16,0 / 17,0 / 18,0 GB), IQ4_NL (18,9 GB), Q5_0 (22,6 GB), con imatrix y precisión mixta |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de la serie Nemotron Labs Cascade 3 de NVIDIA, con 31,58 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token (indicado por la nomenclatura 30B-A3B). NVIDIA publicó el anuncio original el 18 de diciembre de 2026 y los archivos en Hugging Face el mismo día a las 23:14 UTC. No se dispone de detalles sobre número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

Esta publicación no entrena un modelo nuevo, sino que cuantiza el original mediante WickTrim: cuantización de precisión mixta con matrices de importancia, orientada a minimizar la divergencia entre las predicciones del archivo cuantizado y las del modelo completo. La cuantización preserve los expertos o los descarga a memoria del sistema con `--cpu-moe` en llama.cpp (alrededor de 2 GB en VRAM con los expertos fuera de la GPU). Los archivos son solo de texto; no hay capacidades de visión.

## Capacidades

- Generación de texto conversacional (pipeline: text-generation, conversational).
- Razonamiento agéntico y codificación agéntica (el autor etiqueta el proyecto como "agentic-coding").
- Soporte de múltiples cuantizaciones con precisión mixta y matrices de importancia.
- Ejecución local mediante llama.cpp con opción `--cpu-moe` para descargar expertos.
- Solo texto: la model card indica explícitamente "Text Only" y aclara que no ve imágenes.
- No se documentan tool calling, function calling, modo thinking ni idiomas específicos en la información disponible.

## Casos de uso

- Asistencia de código en local: un desarrollador con una GPU de 16 GB puede cargar la variante de 14,3 GB MXFP4 y usarla como copiloto de código; la coincidencia del 94,2% con el modelo completo en código indica que las predicciones se mantienen próximas al original.
- Sistemas de agentes en estación de trabajo: el modelo está orientado a "agentic-coding", por lo que se puede usar para orquestar tareas multi-paso con bucles de tool calling si el modelo base lo soporta (no confirmado en la información).
- Experimentación en investigación reproductible: las métricas de coincidencia de siguiente token por archivo permiten a un investigador elegir el punto de la curva tamaño/calidad en función de su presupuesto de VRAM.
- Inferencia en equipos sin GPU: con `--cpu-moe` los expertos se cargan en memoria del sistema, lo que permite ejecutar el modelo en CPU con una GPU pequeña o inexistente (solo ~2 GB de VRAM con expertos fuera).
- Servicio de generación de texto conversacional autoalojado: el archivo GGUF puede servirse con llama.cpp o endpoints compatibles para dar un endpoint de chat interno en la organización.
- Evaluación comparativa de cuantización: las siete variantes (14,3 a 22,6 GB) permiten hacer un barrido de calidad frente a tamaño para estudiar el efecto de la cuantización MXFP4 frente a IQ4_NL y Q5_0.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Lo único que se documenta es la coincidencia de siguiente token con el modelo completo, medida en Wikipedia y en código.

| Archivo | Tamaño descarga | VRAM ocupada | Wikipedia (WickTrim) | Wikipedia (llama.cpp estándar) | Código (WickTrim) | Código (llama.cpp estándar) |
|---|---|---|---|---|---|---|
| 14.3GB-MXFP4 | 14,3 GB | 13,9 GB | 84,7% | 69,1% | 94,2% | 87,2% |
| 15.2GB-MXFP4 | 15,2 GB | 14,8 GB | 85,6% | — | 94,5% | — |
| 16.0GB-MXFP4 | 16,0 GB | 15,6 GB | 86,4% | — | 94,8% | — |
| 17.0GB-MXFP4 | 17,0 GB | 16,6 GB | 87,9% | — | 95,5% | — |
| 18.0GB-MXFP4 | 18,0 GB | 17,6 GB | 89,9% | 88,3% | 96,2% | 95,8% |
| 18.9GB-IQ4_NL | 18,9 GB | 18,5 GB | 91,9% | 91,3% | 97,1% | 97,0% |
| 22.6GB-Q5_0 | 22,6 GB | 22,2 GB | 92,5% | 92,5% | 97,4% | 97,3% |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada con expertos en GPU: entre 13,9 GB (14,3 GB MXFP4) y 22,2 GB (Q5_0).
- VRAM con expertos descargados (`--cpu-moe`): ~2,0 GB en GPU; el resto en memoria del sistema.
- Recomendación del autor: la variante de 14 GB es la adecuada para tarjetas de 16 GB.
- GPU de consumo: cabe en RTX 4090 (24 GB) con todas las variantes; en 16 GB solo hasta la MXFP4 de 14,3–16,0 GB aproximadamente, dejando margen para la conversación.
- GPU de datacenter (A100, H100) evidentemente sobradas; no se requieren para este tamaño.
- Despliegue: llama.cpp (formato GGUF), compatible con endpoints; no se documentan vLLM ni TGI para GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Wicked-Cascade3-30B (esta ficha) | 31,58B | ~3B (A3B) | no disponible | OpenMDW 1.1 | GGUF | Cuantización no oficial con WickTrim |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 31,58B | ~3B (A3B) | no disponible | OpenMDW 1.1 | nativo (no disponible) | Modelo base, publicación oficial de NVIDIA |
| Alternativa de 30B MoE | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la búsqueda |

## Limitaciones y advertencias

- Es una cuantización no oficial: NVIDIA no respalda esta publicación, aunque el modelo base es suyo.
- La cuantización altera las respuestas: la coincidencia con el modelo completo es del 84,7%–92,5% en Wikipedia y 94,2%–97,4% en código, por lo que habrá divergencias en la generación.
- Los archivos son solo de texto; no hay soporte de visión ni de imágenes.
- No se documentan idiomas soportados; el soporte multilingüe del base no está verificado en la información disponible.
- Licencia OpenMDW 1.1 (other): es necesario revisar sus condiciones antes de uso comercial. No se detallan restricciones en la información.
- Riesgo de alucinación inherente a modelos de lenguaje; no hay benchmarks publicados para dimensionarlo.
- El tamaño del repo (151,9 GB) implica descargar varios archivos si se quiere probar la gama completa de cuantizaciones.
- Las métricas de coincidencia de siguiente token no sustituyen a benchmarks de tarea (MMLU, HumanEval, GSM8K); no hay datos de rendimiento en tareas reales.

## Enlaces

- [Hugging Face: MouseWurX/Wicked-Cascade3-30B-Nvidia-GGUF](https://huggingface.co/MouseWurX/Wicked-Cascade3-30B-Nvidia-GGUF)
- [Modelo base: nvidia/Nemotron-Labs-Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)
- [Página de NVIDIA sobre Nemotron Cascade 3](https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/)
- [Informe técnico de WickTrim](https://huggingface.co/spaces/MouseWurX/WickTrim-paper)
- [Código de WickTrim en GitHub](https://github.com/MouseWurX/WickTrim)
- [Repositorio Lamplight](https://github.com/MouseWurX/lamplight)
- [Repositorio Lightsmith](https://github.com/MouseWurX/Lightsmith)
- [Paper Lightwell](https://huggingface.co/spaces/MouseWurX/Lightwell-paper)
- [Vídeo explicativo](https://www.youtube.com/watch?v=_x4YjVZVz5Q)
- [Licencia OpenMDW 1.1](https://openmdw.ai/license/1-1/)
- [Perfil de MouseWurX en Hugging Face](https://huggingface.co/MouseWurX)
- [Historial de subidas del modelo base](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B/commits/main)
- [Historial de subidas de esta cuantización](https://huggingface.co/MouseWurX/Wicked-Cascade3-30B-A3B-GGUF/commits/main)
