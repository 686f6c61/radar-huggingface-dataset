# Beer-Gut-Boomer/Qwen3.5-0.8B-Pascal-sm61-GGUF

## Resumen

Qwen3.5-0.8B-Pascal-sm61-GGUF es una conversión cuantizada en formato GGUF del modelo base Qwen/Qwen3.5-0.8B, publicada por el usuario Beer-Gut-Boomer dentro de un pipeline denominado Pascal sm_61 18-Model LLM Training & Audited K-Quant Factory. El objetivo del artefacto no es mejorar el modelo original, sino ofrecer una distribución lista para inferencia en GPUs NVIDIA Pascal (arquitectura sm_61, como GT 1030, GTX 1050 Ti, GTX 1080 o Tesla P40) y en hosts antiguos con CPU AVX1 sin AVX2 ni FMA.

El modelo base tiene 772.845.888 parámetros (aproximadamente 0,8 mil millones) y se distribuye bajo licencia Apache 2.0. La conversión aplica calibración con `llama-imatrix` sobre un corpus de unos 630.000 tokens orientado a código, tool calling, matemáticas y prosa, y restringe la cuantización a formatos K-quant lineales de ancho de bits par (Q4_K, Q6_K, Q8_0) con normas y routers en F32, evitando formatos como BF16, F16, IQ*, Q3_K, Q5_K o MXFP4.

Es relevante ahora porque buena parte de las publicaciones GGUF comunitarias se optimizan para Tensor Cores de Ampere u Hopper y CPUs AVX2/AVX-512, lo que deja sin alternativas bien calibradas a equipos Pascal todavía en uso en laboratorios, aulas y estaciones de trabajo heredadas. Este repositorio cubre explícitamente ese nicho, aunque con muy poca tracción pública (8 descargas y 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base Qwen/Qwen3.5-0.8B, familia Qwen3.5) |
| Parametros totales | 772.845.888 (según metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (K-quant lineales de ancho par); el repositorio contiene únicamente Q8_0 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base Qwen3.5-0.8B (tipo de transformer, número de capas, cabezas de atención, mecanismos de atención lineal o decodificación especulativa). Lo que sí se documenta es el proceso de conversión aplicado por el autor del repositorio:

1. **Entrenamiento con gradiente cero (`do_lora = False`)**: no se aplicó LoRA ni RL sobre los pesos de Qwen/Qwen3.5-0.8B. El objetivo declarado es evitar olvido catastrófico y deriva de comportamiento, convirtiendo los checkpoints nativos (incluido MXFP4 cuando estaba presente) de forma limpia para Pascal.
2. **Calibración con `llama-imatrix`**: se calcularon pesos de importancia de activaciones sobre un corpus de aproximadamente 630.000 tokens (`imatrix_pascal_coding.txt`) con la siguiente composición: 40 % Python/C++17/CUDA sm_61, 25 % tool calling y JSON, 20 % matemáticas y razonamiento, 15 % prosa. El objetivo es preservar los pesos sensibles a sintaxis, esquemas de herramientas y salidas estructuradas durante el redondeo de Q4_K y Q6_K.
3. **Cuantización K-quant lineal estricta y auditoría**: solo se emplean Q4_K, Q6_K y Q8_0 con normas y routers en F32. La auditoría (`pascal_gguf_audit.py`) verifica 0 tensores BF16, 0 F16, 0 IQ*, 0 Q3_K, 0 Q5_K y 0 MXFP4, junto con un archivo SHA256SUMS.

La justificación técnica del pipeline es que Pascal sm_61 carece de Tensor Cores y tiene una tasa nativa FP16 de 1:64, pero soporta INT8 `__dp4a` con buen rendimiento. El bloque `block_q4_K` (144 bytes, `qs[128]`) se alinea con líneas de caché GPU de 128 bytes y desempaqueta nibbles lineales de 4 bits en dos operaciones ALU antes de `__dp4a`, evitando tablas de búsqueda de 9 operaciones propias de IQ4_XS y el tráfico extra de máscaras de Q5_K.

## Capacidades

- Generación de texto conversacional (el repositorio está etiquetado como `conversational` y `text-generation`).
- Escritura y asistencia de código, con énfasis declarado en Python, C++17 y CUDA sm_61, derivado de la calibración imatrix.
- Tool calling y function calling mediante etiquetas `tool_call` y salida JSON, reforzado por el 25 % de datos de herramientas en el corpus de calibración.
- Razonamiento matemático básico y tareas de razonamiento de varios pasos, según el 20 % de datos de matemáticas del corpus de calibración.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido: la model card menciona etiquetas think en el contexto de RL para flagships MoE del pipeline, pero no se confirma que este checkpoint concreto las exponga.
- Visión y audio: no disponibles.

## Casos de uso

- **Inferencia en GPUs Pascal de gama baja**: el checkpoint Q8_0 de 0,78 GiB cabe completo en VRAM en tarjetas como GT 1030 (2 GB), P400 o P620, permitiendo ejecutar un modelo conversacional sin offload a RAM del sistema.
- **Estaciones de trabajo heredadas con CPU AVX1**: el perfil de cuantización está pensado para hosts Ivy Bridge sin AVX2, FMA ni BMI2, de modo que se puede desplegar un asistente local en equipos que no admiten GGUF optimizados para AVX2/AVX-512.
- **Asistente de código y autocompletado en entornos educativos**: la calibración imatrix está sesgada hacia Python, C++17 y CUDA, lo que lo hace adecuado para tutoría de programación o generación de fragmentos en aulas con hardware antiguo.
- **Enrutamiento y tool calling en agentes ligeros**: al estar calibrado con un 25 % de datos de `tool_call` y JSON, puede usarse como componente de extracción estructurada o llamada a funciones dentro de un pipeline mayor donde el modelo grande reside en otro servidor.
- **Prototipado rápido de aplicaciones conversacionales**: con 0,8 mil millones de parámetros y formato GGUF, permite iterar en local con llama.cpp antes de escalar a un modelo mayor, sin consumir presupuesto de GPU en la nube.
- **Generación de texto en entornos sin GPU**: al ser GGUF, puede ejecutarse íntegramente en CPU con llama.cpp, sirviendo para tareas de resumen, reescritura o clasificación en máquinas modestas.
- **Reproducción de experimentos de cuantización**: la auditoría con `pascal_gguf_audit.py` y SHA256SUMS lo convierte en un caso de referencia para estudiar cómo la calibración imatrix afecta a la precisión de Q4_K y Q8_0 en sm_61.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el repositorio contiene únicamente `qwen35_0_8b-pascal_q8_0.gguf` con 0,78 GiB. Con 0,8 mil millones de parámetros, las variantes Q4_K y Q6_K mencionadas en el pipeline deberían ocupar menos espacio, aunque no se publican en este repositorio y no se indica su tamaño exacto.
- **GPU recomendadas en el objetivo del autor**: GT 1030 2 GB, P400/P620 2 GB (tier 0, GP108), GTX 1050 Ti, Quadro P2000/P2200, GTX 1070/1080, Quadro P5000, GTX 1080 Ti, Tesla P40 y Quadro P6000.
- **Cabe en GPU de consumo**: sí, en cualquier GPU con al menos 2 GB de VRAM, incluidos modelos Pascal de entrada como GT 1030.
- **Opciones de despliegue**: llama.cpp (incluida una versión personalizada para sm_61), ik_llama.cpp con soporte sm_61, Pascal-GP102-sFNX-Port y PolyStrata (`strata-poly`) para escenarios con offload a RAM del host. No se mencionan vLLM, TGI ni Ollama en la información proporcionada.
- **Latencia y throughput**: no disponibles. El autor argumenta que Q8_0 y Q4_K lineales aprovechan mejor `__dp4a` en sm_61, pero no aporta cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Pascal-sm61-GGUF (este) | 772.845.888 | No disponible | Apache 2.0 | GGUF, Q8_0 en el repo | Cuantización auditada para sm_61 con imatrix de código y tool calling |
| Qwen/Qwen3.5-0.8B (base) | 772.845.888 | No disponible | Apache 2.0 | Checkpoints nativos en Hugging Face | Sin cuantización específica para Pascal; requiere conversión propia |
| Otros GGUF comunitarios de Qwen3.5-0.8B | 772.845.888 | No disponible | Apache 2.0 | GGUF en Hugging Face | Según el autor, típicamente optimizados para Ampere/Hopper y AVX2/AVX-512 |

No se dispone de datos de benchmarks ni de modelos comparables de otros tamaños en la información proporcionada.

## Limitaciones y advertencias

- **Sin evaluación de calidad publicada**: no hay benchmarks que cuantifiquen la pérdida de precisión frente a Qwen/Qwen3.5-0.8B en tareas de código, matemáticas o tool calling.
- **Contexto desconocido**: no se especifica la longitud de contexto, lo que impide planificar usos con ventanas largas. El pipeline menciona un KV de 131K para flagships MoE, pero no para este 0.8B.
- **Idiomas no declarados**: no se indica qué idiomas soporta el modelo base ni si la calibración imatrix (mayoritariamente en inglés y código) degrada el rendimiento en castellano.
- **Riesgo de alucinación**: un modelo de 0,8 mil millones de parámetros tiene capacidad limitada de razonamiento y verificación factual; no es adecuado para tareas críticas sin supervisión humana.
- **Advertencia sobre tool calling**: aunque la calibración refuerza el formato `tool_call` y JSON, no hay pruebas publicadas de fiabilidad en producción; conviene validar el esquema de salida con un parser estricto.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el modelo base ni sobre la cuantización; conviene revisar la licencia de Qwen/Qwen3.5-0.8B por si hubiera términos adicionales.
- **Trazabilidad limitada**: solo hay 8 descargas y 0 likes; el repositorio no cuenta con validación independiente de la comunidad.
- **Dependencia de un pipeline externo**: las recetas de despliegue remiten a repositorios de GitHub del autor (Pascal-sm61-LLM-Training-Factory, PolyStrata, sFNX-Port) cuyo mantenimiento no está garantizado.
- **Alcance del repositorio**: solo se publica Q8_0; si se necesita Q4_K o Q6_K para ahorrar VRAM, habrá que generarlos a partir del modelo base o del pipeline del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3.5-0.8B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Pipeline de entrenamiento y cuantización: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory
- Script de auditoría GGUF: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/scripts/pascal_gguf_audit.py
- Matriz de motores de inferencia: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/ENGINE_MODEL_MATRIX.md
- PolyStrata: https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
- Pascal-GP102-sFNX-Port: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- Q4R sFNX Race: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- Qwen3.8-27B sFNX: https://github.com/Hypo30285/Qwen-3.8-27B-Dense-sFNX-DFlash2-Inference-Engine
