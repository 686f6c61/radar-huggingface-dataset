# AbsentTraceX/ATX-Specialist-2B-GGUF

## Resumen

ATX Specialist 2B es un modelo de lenguaje compacto derivado de la arquitectura Qwen3.5, desarrollado por el colectivo ATX AI a partir del modelo base huihui-ai/Huihui-Qwen3.5-2B-abliterated. Se distribuye exclusivamente en formato GGUF (37 archivos que cubren desde cuantizaciones de 1 bit hasta F32) y está pensado para inferencia local en CPU, asistencia a la programación, comunicación multilingüe (inglés, ruso y armenio experimental) y análisis de imágenes mediante proyectores de visión separados.

El modelo incorpora un ajuste fino LoRA denominado ATX Coding V3 orientado a tareas de programación y depuración, y añade soporte opcional de Multi-Token Prediction (MTP) mediante un modelo borrador F16 independiente, además de dos proyectores de visión (F16 y F32). La arquitectura declara 1.881.825.088 parámetros en pesos de texto (aproximadamente 1,9B) y una configuración de contexto máxima de 262.144 tokens, si bien el propio autor advierte que esa longitud no se ha probado de forma exhaustiva.

La relevancia del modelo reside en su propuesta de "IA local sin dependencia de la nube": un paquete de cuantizaciones que abarca desde 0,581 GiB (Q1_0) hasta 7,021 GiB (F32), lo que permite desplegarlo en hardware de consumo muy modesto. Es un lanzamiento experimental (RC1) con verificación de integridad SHA256 y compatibilidad con llama.cpp b12833, orientado a desarrolladores que priorizan la operación offline y el control total del entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (derivado de Huihui-Qwen3.5-2B) |
| Parametros totales | 1.881.825.088 (texto); arquitectura base completa ~2,2B |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 262.144 tokens configurados (no probados exhaustivamente) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_0, Q5_1, Q4_K_M, Q4_K_S, Q4_0, Q4_1, IQ4_NL, IQ4_XS, Q3_K_M, Q3_K_L, Q3_K_S, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q2_0, Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q1_0, IQ1_S, IQ1_M, TQ1_0, TQ2_0, F16, BF16, F32 |
| Idiomas soportados | Ingles, ruso; armenio en fase experimental |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (37 archivos: 34 de texto, 2 proyectores de vision, 1 borrador MTP) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3.5 con una dimensión de embedding de 2.048, 8 cabezas de atención y 2 cabezas KV, lo que configura un esquema de atención con agrupación de cabezas (GQA) que reduce el coste de memoria del KV cache. Sobre esta base se aplica un ajuste fino mediante LoRA identificado como ATX Coding V3, orientado a tareas de programación y depuración. El modelo base es la variante "abliterated" de Huihui, un proceso de eliminación de la dirección de rechazo en el espacio de activaciones que persigue reducir las negativas del modelo ante determinadas peticiones.

El paquete añade dos componentes opcionales: proyectores de visión en F16 (0,622 GiB) y F32 (1,235 GiB) para el procesamiento de imágenes, y un modelo borrador MTP en F16 (1,071 GiB) que habilita la decodificación especulativa con Multi-Token Prediction. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO más allá del ajuste LoRA declarado. El runtime de referencia es llama.cpp b12833.

## Capacidades

- Generación de texto conversacional y asistencia a la programación (el ajuste ATX Coding V3 está orientado a código y depuración).
- Reconocimiento de imágenes mediante proyectores de visión dedicados (F16 y F32), descrito por el autor como "reconocimiento de imágenes funcional".
- Multi-Token Prediction opcional mediante modelo borrador separado, con tasas de aceptación declaradas del 60,29% en texto y del 39,39% en visión.
- Comunicación multilingüe en inglés y ruso, con soporte experimental de armenio.
- Operación completamente offline en hardware local.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en Hugging Face).
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Asistencia a la programación en local: el ajuste LoRA ATX Coding V3 y las cuantizaciones Q4_K_M (1,197 GiB) o Q5_K_M (1,319 GiB) permiten integrar el modelo en editores o terminales sin conexión, con tiempos de respuesta adecuados en CPU (46,02 tok/s de pico en Q4_K_M sobre Ryzen 9 9950X3D).
- Despliegue en equipos con recursos muy limitados: las variantes IQ1_S (0,699 GiB) e IQ2_XXS (0,757 GiB) permiten ejecutar el modelo en máquinas con poca RAM, útil para prototipos y entornos embebidos.
- Análisis de imágenes offline: con el proyector Vision-F16 (0,622 GiB) el modelo puede procesar capturas, diagramas o documentos escaneados en un flujo local, manteniendo los datos fuera de servicios externos.
- Comunicación multilingüe inglés-ruso: adecuado para atención o documentación bilingüe en entornos donde no se desea enviar texto a APIs de terceros.
- Generación de código en pipelines de CI/CD: al ser un GGUF ejecutable con llama.cpp, puede incorporarse como paso de revisión o generación de parches en servidores de integración sin GPU dedicada.
- Experimentación con decodificación especulativa: el borrador MTP-F16 (1,071 GiB) permite evaluar el impacto de Multi-Token Prediction en latencia y throughput sobre distintas cargas de trabajo.
- Educación e investigación sobre modelos "abliterated": sirve como caso de estudio de las implicaciones de eliminar mecanismos de rechazo en modelos pequeños.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son mediciones de throughput en hardware concreto, no resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.).

| Prueba | Resultado |
|---|---|
| Pico inicial Q4_K_M (CPU, Ryzen 9 9950X3D, 16 hilos) | 46,02 tok/s |
| Q8_0 sin MTP | 30,69 tok/s |
| Q8_0 con MTP | 29,67 tok/s |
| Decodificación combinada de texto | 30,88 tok/s |
| Decodificación combinada con visión | 24,03 tok/s |
| Aceptación MTP en texto | 60,29% |
| Aceptación MTP en visión | 39,39% |

No se han publicado resultados de benchmarks académicos en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia según cuantización: Q1_0 0,581 GiB; IQ1_S 0,699 GiB; IQ2_XXS 0,757 GiB; Q3_K_S 0,950 GiB; Q4_K_M 1,197 GiB; Q5_K_M 1,319 GiB; Q6_K 1,449 GiB; Q8_0 1,874 GiB; F16/BF16 3,516 GiB; F32 7,021 GiB. Añadir 0,622 GiB (Vision-F16) o 1,235 GiB (Vision-F32) si se usa visión, y 1,071 GiB si se usa MTP.
- GPU recomendadas: no se especifican en la información disponible. El rendimiento publicado corresponde a inferencia en CPU (AMD Ryzen 9 9950X3D, 16 núcleos/32 hilos, 64 GB de RAM, 16 hilos de inferencia).
- Cabe en GPU de consumo: por tamaño, las cuantizaciones Q4 a Q8 caben holgadamente en GPUs de consumo con 4-8 GB de VRAM; las variantes IQ1/IQ2 son aptas incluso para sistemas con muy poca memoria. No se aportan mediciones en GPU.
- Opciones de despliegue: llama.cpp (versión de referencia b12833); el formato GGUF es compatible con otros runners basados en llama.cpp (Ollama, llama-cpp-python, etc.), aunque no se confirman explícitamente en la documentación.
- Latencia y throughput: 46,02 tok/s de pico en Q4_K_M y ~30 tok/s en Q8_0 sobre la plataforma CPU indicada. El uso de MTP no mejora el throughput en la medición publicada (29,67 frente a 30,69 tok/s), aunque la aceptación del 60,29% sugiere margen de optimización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ATX Specialist 2B | ~1,9B (texto) | 262.144 configurados | Apache 2.0 | GGUF | Ajuste LoRA de código, visión y MTP opcionales; base abliterated |
| Huihui-Qwen3.5-2B-abliterated (base) | ~2B | no disponible | Apache 2.0 (según base) | safetensors | Modelo base sin el ajuste LoRA ni los componentes de visión/MTP |
| Qwen3.5-2B (upstream) | ~2B | no disponible | Apache 2.0 (según familia Qwen) | safetensors/GGUF | Modelo original sin modificación abliterated ni ajuste específico de código |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental (RC1): el propio autor indica que no todas las cuantizaciones han sido evaluadas de forma independiente y que la longitud máxima de contexto (262.144 tokens) no se ha probado exhaustivamente.
- El proceso "abliterated" elimina la dirección de rechazo del modelo base, lo que reduce las salvaguardas frente a contenido sensible; debe revisarse el uso en producción y en aplicaciones expuestas a usuarios finales.
- Riesgo de alucinación inherente a un modelo de ~2B parámetros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Cobertura lingüística limitada a inglés y ruso, con armenio en estado experimental; no se declara soporte de español.
- El soporte de visión se describe como "funcional", sin métricas de calidad publicadas.
- El uso de MTP no mejora el throughput en las mediciones publicadas y añade 1,071 GiB de memoria.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus restricciones deben verificarse de forma independiente.
- No se documentan mecanismos de tool calling ni de razonamiento agéntico, lo que limita su uso en pipelines que dependan de function calling.
- El repositorio ocupa 52,1 GB por incluir todas las cuantizaciones; conviene descargar solo los archivos necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/AbsentTraceX/ATX-Specialist-2B-GGUF
- Archivos GGUF: https://huggingface.co/AbsentTraceX/ATX-Specialist-2B-GGUF/tree/main
- Documentación de uso: https://huggingface.co/AbsentTraceX/ATX-Specialist-2B-GGUF/blob/main/USAGE.md
- Benchmarks: https://huggingface.co/AbsentTraceX/ATX-Specialist-2B-GGUF/blob/main/BENCHMARKS.md
- Entrenamiento: https://huggingface.co/AbsentTraceX/ATX-Specialist-2B-GGUF/blob/main/TRAINING.md
- Seguridad: https://huggingface.co/AbsentTraceX/ATX-Specialist-2B-GGUF/blob/main/SAFETY.md
- Changelog: https://huggingface.co/AbsentTraceX/ATX-Specialist-2B-GGUF/blob/main/CHANGELOG.md
- Licencia: https://huggingface.co/AbsentTraceX/ATX-Specialist-2B-GGUF/blob/main/LICENSE
- Sumas SHA256: https://huggingface.co/AbsentTraceX/ATX-Specialist-2B-GGUF/blob/main/SHA256SUMS.txt
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-2B-abliterated
- Telegram del autor: https://t.me/AbsentTraceX
