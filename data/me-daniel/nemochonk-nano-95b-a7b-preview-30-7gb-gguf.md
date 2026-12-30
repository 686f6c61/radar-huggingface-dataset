# Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-30.7GB-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje Mixture-of-Experts (MoE) de 95.192 millones de parámetros totales con 6,7B de parámetros activos por token, desarrollado por Mistral junto a NVIDIA. Este repositorio concreto, publicado por el usuario Me-Daniel, contiene cuatro cuantizaciones GGUF del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` orientadas a equipos con GPU de 32, 40 o 48 GB y Apple Silicon de 48 o 64 GB. El fichero principal que da nombre al repo (30,7 GB, tipo Q2_K) es una cuantización mixta de 2,55 bits por peso de media.

El modelo destaca por combinar una arquitectura híbrida (8 capas de atención y 32 capas recurrentes) con capacidades de entrada de imagen mediante un proyector multimodal GGUF de 1,8 GB compartido. La ventaja de las capas recurrentes es que mantienen un estado de tamaño fijo, de modo que el contexto de 128K solo requiere unos 1,1 GiB adicionales respecto a 32K. Las cuantizaciones están calibradas con imatrix y presentan divergencias KL medidas frente al modelo original, lo que permite elegir el compromiso entre tamaño en disco y fidelidad.

Con más de 98.000 descargas y una licencia open weight de Mistral, es relevante para desarrolladores que quieren ejecutar un modelo de escala 95B en hardware de gama alta de consumo o en Macs sin recurrir a cuantizaciones extremadamente agresivas, así como para quienes necesitan entrada de imagen dentro del ecosistema llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts hibrida: 8 capas de atencion y 32 capas recurrentes (estado de tamano fijo) |
| Parametros totales | 95.192.439.439 (95.192B) segun metadatos del Hub |
| Parametros activos | 6,7B por token (67.000.000.000 aprox.) |
| Longitud de contexto | Hasta 128K tokens (medidas de memoria reportadas para 32K y 128K) |
| Tipos de cuantizacion | GGUF mixtas: DMix-IQ2_XXS (26,8 GB), DMix-Q2_K (30,7 GB), DMix-IQ3_XXS (36,3 GB), DMix-Q3_K_S (41,4 GB), calibradas con imatrix |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF (llama.cpp) + proyector multimodal mmproj Q8_0 de 1,8 GB |

## Arquitectura y entrenamiento

La arquitectura es un Transformer Mixture-of-Experts híbrido con 40 capas en total: 8 capas de atención convencional (con caché KV que crece con el contexto) y 32 capas recurrentes que mantienen un estado de tamaño fijo por secuencia. Esta combinación explica el bajo coste de memoria de contexto largo (unos 1,1 GiB adicionales entre 32K y 128K). El modelo activa 6,7B de parámetros por token, lo que lo sitúa en la familia de MoE de gran tamaño total y pequeño cómputo activo.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras. El repositorio destaca únicamente el método de cuantización: cuantizaciones GGUF "DMix" calibradas con imatrix, con métricas KL frente al modelo original de 0,0460 (41,4 GB), 0,0590 (36,3 GB), 0,0924 (30,7 GB) y 0,127 (26,8 GB). El fichero de 26,8 GB se compara favorablemente con la cuantización UD-IQ2_XXS de Unsloth de igual tamaño (KL 0,168), siendo un 24 % más cercano al original.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline tag `conversational`).
- Razonamiento y matemáticas (capacidad intrínseca del modelo base; no se aportan benchmarks).
- Generación de código (no se aportan benchmarks específicos).
- Entrada de imagen: soporta image-text-to-text mediante el proyector `mmproj-NemoChonk-Nano-95B-A7B-Preview-Q8_0.gguf` de 1,8 GB; permite consultar fotos, capturas de pantalla y gráficos.
- Longitud de contexto extensa: hasta 128K tokens con coste reducido gracias a las capas recurrentes.
- No se indica soporte explícito de tool calling ni de agentes en la información disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Análisis de documentos largos en local: con hasta 128K tokens de contexto y solo ~1,1 GiB extra de memoria entre 32K y 128K, el modelo puede resumir, extraer información o responder preguntas sobre contratos, informes o libros completos en una workstation con GPU de 48 GB.
- Consulta de gráficos y capturas: la entrada multimodal permite subir una gráfica o una captura de pantalla y pedir explicaciones, extracción de datos o análisis de tendencias, usando el fichero de 26,8 GB en una GPU de 32 GB.
- Asistente conversacional en Mac: con el fichero de 30,7 GB en un Mac de 48 GB (o el de 26,8 GB si se necesita más memoria libre), se puede desplegar un asistente privado con `llama-server` y ~22 tokens/s reportados en un M5 Pro de 48 GB.
- Prototipado de I+D sobre MoE en hardware de consumo: permite experimentar con un MoE de 95B activando solo 6,7B por token en una RTX 5090 de 32 GB, evaluando calidad frente a coste de cuantización.
- Procesamiento offline de lotes de texto en estaciones con GPU de 40 GB (A100 40GB) usando el fichero de 36,3 GB, con buena fidelidad (KL 0,0590) sin necesidad de clúster.
- Análisis de imágenes técnicas (documentación, diagramas) con privacidad total, ejecutando todo en local mediante llama.cpp sin envío de datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni comparaciones de calidad del modelo base en el README). Como métrica de degradación por cuantización, se reportan las divergencias KL frente al modelo original:

| Cuantizacion | Tamano | KL vs original | Equipo recomendado |
|---|---|---|---|
| DMix-Q3_K_S | 41,4 GB | 0,0460 | GPU 48 GB+ / Mac 64 GB+ |
| DMix-IQ3_XXS | 36,3 GB | 0,0590 | GPU 40 GB |
| DMix-Q2_K | 30,7 GB | 0,0924 | Mac 48 GB / GPU 32 GB dedicada |
| DMix-IQ2_XXS | 26,8 GB | 0,127 | GPU 32 GB / GPU 24 GB + RAM |

## Requisitos de hardware

- VRAM medida (texto, contexto 32K/128K, RTX PRO 6000, llama.cpp b13448, todas las capas en GPU, caché F16):
  - 32 GB (RTX 5090): 26,8 GB usa 25,9/27,0 GiB; 30,7 GB usa 29,2/30,3 GiB (solo si la tarjeta no tiene otros usos).
  - 40 GB (A100 40GB): 36,3 GB usa 34,1/35,3 GiB.
  - 48 GB (RTX 6000 Ada, RTX PRO 6000, L40S, A6000): 41,4 GB usa 39,1/40,3 GiB.
  - 24 GB con 32 GB o más de RAM del sistema: 26,8 GB con expertos parcialmente en RAM (llama.cpp `--fit` automático; más lento, rendimiento no medido).
- Mac (Apple Silicon): 48 GB con 30,7 GB (aprox. 28,3/29,5 GiB de los 32–36 GiB asignados por defecto) o 26,8 GB; 64 GB o más con 41,4 GB. El fichero de 36,3 GB requiere subir `iogpu.wired_limit_mb`.
- Entrada de imagen: añade 2,5 GiB de memoria GPU; encaja con 26,8 GB en GPU de 32 GB y en Mac de 48 GB, y con 41,4 GB en GPU de 48 GB o Mac de 64 GB. No encaja con 30,7 GB en GPU de 32 GB (usar `--no-mmproj` o el fichero de 26,8 GB).
- Despliegue: llama.cpp (release b13445 o posterior; el README recomienda `llama-server -hf Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-GGUF:IQ2_XXS --jinja -c 32768`), servidor con interfaz web en el puerto 9931. No se mencionan vLLM ni Ollama.
- Cómputo: ~22 tokens/s generando con la versión previa del fichero de 30,7 GB en un M5 Pro de 48 GB. Throughput en NVIDIA no reportado.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion min. comparable | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B (este repo, GGUF) | 95,2B / 6,7B | hasta 128K | 26,8 GB (IQ2_XXS, KL 0,127) | mistral-5-ecosystem-open-weight-license | Hugging Face, llama.cpp |
| NemoChonk-Nano-95B-A7B-Preview (Unsloth UD-IQ2_XXS) | 95,2B / 6,7B | no disponible | 26,8 GB (KL 0,168) | idem modelo base | Hugging Face (mencionado en README) |
| Qwen4-35B-A3B GGUF (Me-Daniel, mismo autor) | 35B / 3B (segun nombre) | no disponible | 20 GB (cabe en 24 GB GPU / 32 GB Mac) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Cuantizaciones agresivas: los ficheros de 26,8 y 30,7 GB están en 2,25 y 2,55 bits por peso, con divergencia KL de 0,127 y 0,0924 frente al original; el fichero de 30,7 GB solo debe usarse en una GPU de 32 GB dedicada exclusivamente al modelo.
- El fichero de 30,7 GB no permite entrada de imagen en GPU de 32 GB: excede la VRAM (31,7/32,8 GiB); es necesario `--no-mmproj` o usar el de 26,8 GB.
- Mac: el límite de memoria de GPU por defecto (32 o 36 GiB en equipos de 48 GB) puede requerir `sudo sysctl iogpu.wired_limit_mb` para ficheros como el de 36,3 GB.
- Ejecución parcial en GPU (24 GB + RAM) es sensiblemente más lenta; rendimiento no medido en el README.
- Riesgo de alucinación y sesgos: no se aporta información; al ser un modelo de escala 95B cuantizado a pocos bits, pueden aparecer degradaciones adicionales frente al original no caracterizadas en el README.
- Idiomas soportados no especificados; cobertura multilingüe no garantizada.
- Licencia: `mistral-5-ecosystem-open-weight-license` (categoría `other`); es necesario revisar los términos del archivo LICENSE.md antes de uso comercial.
- Soporte de tool calling, agentes y benchmarks no documentados en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-30.7GB-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio relacionado del mismo autor (Qwen4-35B-A3B): https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-GGUF
- Licencia (LICENSE.md en el repo): https://huggingface.co/Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-30.7GB-GGUF/blob/main/LICENSE.md
