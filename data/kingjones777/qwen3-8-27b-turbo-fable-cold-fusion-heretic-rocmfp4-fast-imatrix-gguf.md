# kingjones777/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-Heretic-ROCmFP4-FAST-imatrix-GGUF

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-Heretic-ROCmFP4-FAST-imatrix-GGUF es una cuantización GGUF en formato ROCmFP4 desarrollada por el usuario kingjones777 a partir del modelo DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU, que a su vez deriva de Qwen/Qwen3.8-27B. El modelo base es un transformer denso de 27.000 millones de parámetros con arquitectura `qwen3_5` (capas de atención clásica combinadas con capas de atención lineal) y capacidades multimodales de visión mediante un encoder de 27 capas (tower Qwen3.5-VL).

La aportación principal de esta ficha es que se trata de una cuantización calibrada con matriz de importancia (imatrix) en formato ROCmFP4, diseñada específicamente para acelerar la inferencia en hardware AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) dentro del ecosistema ROCm. Incluye además los pesos del tower de visión en BF16 y dos cabezas de borrador MTP (Multi-Token Prediction) para decodificación especulativa, lo que eleva el rendimiento de generación de ~13 tok/s en decodificación plana a 27-33 tok/s en código, razonamiento y JSON.

Es relevante porque demuestra una vía práctica para ejecutar un modelo denso de 27B con contexto de 131.072 tokens y visión en GPUs integradas AMD con memoria unificada, un segmento tradicionalmente desatendido frente a NVIDIA. La variante "Heretic" elimina los comportamientos de rechazo del modelo original, por lo que se posiciona como artefacto de investigación sin censura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso `qwen3_5` (atención + atención lineal) con tower de visión Qwen3.5-VL de 27 capas y cabeza MTP |
| Parámetros totales | 27B (según nombre del modelo; recuento no verificado) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (cargados y verificados en la medición del autor) |
| Tipos de cuantización | ROCmFP4 (Q4_0-ROCmFP4-FAST-imatrix); tower de visión en BF16; cabezas MTP en Q4_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere runtime ROCmFPX con soporte de tipos ROCmFP4) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27B con arquitectura `qwen3_5`, que combina capas de atención estándar con capas de atención lineal para reducir el coste de cómputo en contextos largos. El pipeline es `image-text-to-text` e incorpora un tower de visión Qwen3.5-VL de 27 capas con encoder "deepstack", empaquetado como `mmproj-…-BF16.gguf`. Adicionalmente, el modelo incluye un bloque MTP (Multi-Token Prediction) que actúa como cabeza de borrador para decodificación especulativa: propone hasta 4 tokens que el modelo principal verifica en una sola pasada.

Esta ficha concreta es una cuantización ROCmFP4 calibrada con matriz de importancia (imatrix) del merge de DavidAU, que combina los modelos Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU con el Qwen3.8-27B base. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La cuantización ROCmFP4 requiere un fork específico de llama.cpp (ROCmFPX) compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`; el llama.cpp estándar no puede cargar estos tipos de tensor. La innovación técnica destacable es el uso combinado de cuantización FP4 específica para ROCm, imatrix y decodificación especulativa MTP, que multiplica por ~2-2,5 la velocidad de generación frente a decodificación plana.

## Capacidades

- Generación de texto en modo denso con contexto de hasta 131.072 tokens.
- Razonamiento multi-paso y modo "thinking" activable por petición mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Generación de código, con rendimiento medido de 39,5-43,0 tok/s en prompts de código.
- Generación de JSON estructurado, con hasta 33,13 tok/s con cabeza MTP base.
- Capacidades multimodales de visión: entrada de imagen + texto (pipeline `image-text-to-text`), verificada con una imagen de prueba que devolvió "Red" con ~1.024 tokens de imagen.
- Tool calling / function calling: medido en 7/8 llamadas correctas en modo requerido y 7/8 en modo automático.
- Soporte de agentes y razonamiento multi-paso, con MTP que acelera especialmente tareas de razonamiento (hasta 28,24 tok/s con la cabeza DAU).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Decodificación especulativa MTP con dos cabezas de borrador alternativas (1,68 GB cada una en Q4).
- Variante "uncensored" sin comportamiento de rechazo (artefacto de investigación).

## Casos de uso

- Asistente de código local en estación de trabajo AMD: el modelo puede ejecutarse con contexto de 131.072 tokens y generar código a 39-43 tok/s con MTP activo, suficiente para autocompletado y refactorización interactiva en un Ryzen AI Max+ 395 con 128 GB de memoria unificada.
- Atención al cliente automatizada multi-turno: la ventana de 131.072 tokens permite mantener historiales largos de conversación y documentos de referencia; el prompt cache (6.961 de 6.985 tokens en el segundo turno medido) reduce el coste de reenvío de contexto.
- Agentes con tool calling: el modelo alcanza 7/8 llamadas correctas en modo requerido y automático, lo que lo hace viable para pipelines de agentes que invocan APIs y funciones con validación de esquema JSON.
- Análisis de documentos con imágenes: el tower de visión Qwen3.5-VL permite extraer texto y describir capturas, diagramas o facturas escaneadas en flujos de automatización documental.
- Generación de JSON estructurado para integración de sistemas: con hasta 33 tok/s en tareas JSON, es adecuado para extracción de entidades y transformación de datos en pipelines de ETL.
- Razonamiento técnico y resolución de problemas: con la cabeza MTP DAU se alcanzan 28,24 tok/s en tareas de razonamiento, útil para asistencia en depuración y análisis de causa raíz.
- Investigación sobre modelos sin censura: como artefacto de investigación permite estudiar comportamientos de modelos sin rechazo en entornos controlados, con la advertencia de que el autor recomienda uso deliberado y responsabilidad sobre la salida.
- Despliegue en hardware AMD integrado: sirve como referencia para validar el stack ROCmFPX + Super Roc en GPUs gfx1151, con métricas reproducibles de prompt processing (588-657 tok/s) y generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de rendimiento de inferencia medidas por el autor en Ryzen AI Max+ 395 (128 GB, gfx1151, ROCm 7.2.4, offload completo):

| Métrica | Valor |
|---|---|
| Prompt processing (p1k) | 588,5 tok/s |
| Prompt processing (p8k) | 596,9 tok/s |
| Prompt processing (1.566 tokens, release 0.22.8) | 657,2 tok/s |
| Prompt processing (13.384 tokens) | 639,4 tok/s |
| Prompt processing (26.821 tokens) | 588,1 tok/s |
| Generación (p1k) | 28,99 tok/s |
| Generación (p8k) | 48,31 tok/s |
| Generación de código | 39,5-43,0 tok/s |
| Tool calls (requerido / auto) | 7/8 / 7/8 |
| Prompt cache turno 2 | 6.961 / 6.985 tokens |
| Contexto cargado | 131.072 tokens |
| Visión | pass |
| Tiempo de carga | 3 s |

Comparativa de decodificación especulativa por carga de trabajo (greedy, 256 tokens, mediana de 3):

| Cabeza de borrador | Código | Prosa | Razonamiento | JSON |
|---|---|---|---|---|
| Ninguna (decodificación plana) | 12,99 | 12,83 | 12,83 | 12,84 |
| Cabeza DAU propia (Q4_0) | 27,06 | 16,53 | 28,24 | 32,50 |
| Cabeza Qwen3.8-27B base (Q4_0) | 28,31 | 18,65 | 26,96 | 33,13 |
| Referencia: base Qwen3.8-27B + su cabeza | 30,54 | 18,45 | 32,25 | 34,98 |

Tasa de aceptación del borrador: 0,667 con cabeza DAU frente a 0,593 con cabeza base. En la medición de la release 0.22.8 se aceptaron 898 de 1.183 tokens borrador.

## Requisitos de hardware

- VRAM/memoria estimada: el modelo denso de 27B en ROCmFP4 ocupa aproximadamente 15 GB de pesos (según el propio autor), más el tower de visión BF16 y las cabezas MTP (1,68 GB cada una en Q4). El repositorio completo pesa 19,2 GB.
- GPU recomendadas: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada, que es el hardware de referencia medido. No se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en GPUs con al menos ~16-20 GB de memoria, aunque el formato ROCmFP4 solo es cargable en GPUs AMD con soporte ROCm y el fork ROCmFPX compilado para el target correspondiente. En NVIDIA no es utilizable con este formato sin reconversión.
- Opciones de despliegue: Super Roc (motor de inferencia local para Strix Halo, con `superroc serve`), llama.cpp fork ROCmFPX (compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`), y Lemonade configurando `llamacpp.rocm_bin=/opt/superroc/lemonade`. El llama.cpp estándar no carga estos ficheros.
- Latencia y throughput estimados: prompt processing de 588-657 tok/s y generación de 23-48 tok/s según carga de trabajo y cabeza MTP, con una única petición simultánea en Ryzen AI Max+ 395. La decodificación plana sin MTP cae a ~13 tok/s por el ancho de banda de memoria de Strix Halo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-TURBO-Fable-Cold-Fusion-Heretic-ROCmFP4 (esta ficha) | 27B denso | 131.072 | ~13 tok/s plano, 27-33 tok/s con MTP en Strix Halo | Apache 2.0 | GGUF ROCmFP4, requiere ROCmFPX |
| Qwen/Qwen3.8-27B (base) | 27B denso | No disponible | 13,0-13,2 tok/s plano, 30,54-34,98 tok/s con su cabeza MTP | Apache 2.0 | Pesos originales, ampliamente disponible |
| DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU | 27B denso | No disponible | No disponible | Apache 2.0 | GGUF/merge sin cuantizar ROCmFP4 |
| Qwen3.8-27B + cabeza MTP base (referencia en la misma medición) | 27B denso | No disponible | 30,54 código / 32,25 razonamiento / 34,98 JSON tok/s | Apache 2.0 | Pesos originales |

El modelo cuantizado rinde ligeramente por debajo del base con su propia cabeza MTP (27-33 frente a 30-35 tok/s), lo que es coherente con la pérdida de precisión de la cuantización FP4, pero mantiene la ventaja de ocupar ~15 GB frente a los pesos en BF16/FP16.

## Limitaciones y advertencias

- Es un artefacto de investigación "uncensored": el merge de DavidAU elimina los comportamientos de rechazo, por lo que puede generar contenido inapropiado o peligroso. El autor recomienda uso deliberado y asumir la responsabilidad sobre la salida.
- Requiere un runtime no estándar: el llama.cpp oficial no carga los tipos ROCmFP4; es obligatorio compilar el fork ROCmFPX para el target gfx1151 (o el correspondiente), lo que limita la portabilidad a otras GPUs.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks de calidad; al tratarse de un merge sin censura y cuantizado en FP4, la fiabilidad factual no está verificada.
- Sesgos conocidos: no disponibles en la información proporcionada; los modelos derivados de Qwen suelen heredar sesgos de los datos de entrenamiento originales.
- Limitaciones de idioma: no se especifican los idiomas soportados; no se garantiza un rendimiento multilingüe equilibrado.
- La cuantización FP4 puede degradar tareas sensibles a precisión numérica (matemáticas complejas, código con dependencias finas) frente al modelo base en BF16.
- Las mediciones de rendimiento son de una única petición concurrente en Ryzen AI Max+ 395; no hay datos de throughput con batching ni de latencia bajo carga.
- El contexto de 131.072 tokens consume memoria proporcional; en configuraciones con menos de 128 GB de memoria unificada habrá que reducir la ventana.
- La licencia Apache 2.0 permite uso comercial, pero el carácter "uncensored" puede implicar riesgos de cumplimiento en aplicaciones orientadas al público.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-Heretic-ROCmFP4-FAST-imatrix-GGUF
- Modelo base (merge de DavidAU): https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Fork ROCmFPX de kingjones30: https://github.com/kingjones30/ROCmFPX
- ROCmFPX original de charlie12345: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentación de Super Roc para este modelo: https://github.com/kingjones30/superroc/blob/main/docs/models/qwen3.8-27b-fable-heretic/README.md
- Guía de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
