# Beer-Gut-Boomer/Qwen3.8-27B-Pascal-GP102-GGUF

## Resumen
Qwen3.8-27B-Pascal-GP102-GGUF es una reedición cuantizada en formato GGUF del modelo denso Qwen/Qwen3.8-27B, publicada por el usuario Beer-Gut-Boomer dentro del proyecto "Pascal sm_61 18-Model LLM Training & Audited K-Quant Factory". El objetivo no es mejorar el modelo base, sino hacerlo viable en GPUs NVIDIA Pascal (sm_61, como GTX 1080 Ti, Tesla P40 o Quadro P6000) y en hosts antiguos sin AVX2, donde las cuantizaciones comunitarias habituales rinden mal o directamente no son compatibles.

La propuesta técnica es una cuantización estricta en K-quants lineales de ancho de bits par (Q4_K, Q6_K y Q8_0), con normas y routers en F32, calibrada con un corpus de imatrix orientado a código y tool calling de aproximadamente 630 000 tokens. No se aplicó ningún ajuste fino con gradiente (do_lora = False), por lo que los pesos subyacentes son los del modelo original de 27 320 697 856 parámetros.

Su relevancia actual es de nicho pero muy concreta: permite ejecutar un modelo de 27B en hardware Pascal de 24 GB o en configuraciones multi-GPU antiguas, con una auditoría automatizada que garantiza la ausencia de tensores problemáticos en sm_61 (BF16, F16, IQ*, Q3_K, Q5_K, MXFP4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.8-27B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 27 320 697 856 (~27,3B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada; la model card menciona KV de 131K en recetas de despliegue |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (K-quants lineales de ancho par); normas y routers en F32 |
| Idiomas soportados | No disponibles (el campo de idiomas del Hub viene vacio) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento
El modelo base es Qwen/Qwen3.8-27B, un transformer denso de 27,3 mil millones de parámetros. Esta publicación no entrena ni ajusta los pesos: la model card indica explícitamente que se aplicó "zero gradient training" (do_lora = False), sin LoRA ni actualizaciones por RL, para evitar olvido catastrófico y deriva de comportamiento. La conversión se realizó desde los checkpoints nativos del modelo original, incluidos tensores MXFP4 cuando estaban presentes.

La innovación técnica está en el proceso de cuantización. Se calibró un imatrix con llama-imatrix sobre un corpus de aproximadamente 630 000 tokens verificado contra fugas de datos, compuesto por un 40 % de Python/C++17/CUDA para sm_61, un 25 % de tool calls y JSON, un 20 % de matemáticas y razonamiento y un 15 % de prosa. El objetivo es que el redondeo de Q4_K y Q6_K preserve los pesos de alta energía asociados a sintaxis, esquemas de herramientas y salidas estructuradas. Además, se restringe el perfil a K-quants lineales de ancho par, lo que en Pascal sm_61 (sin Tensor Cores y con tasa FP16 nativa de 1:64) permite descomprimir nibbles de 4 bits en dos operaciones ALU antes de usar la instrucción INT8 __dp4a, con bloques block_q4_K de 144 bytes alineados a líneas de caché de 128 bytes. Todo el repositorio pasa una auditoría con pascal_gguf_audit.py que verifica cero tensores BF16, F16, IQ*, Q3_K, Q5_K y MXFP4, acompañada de SHA256SUMS.

## Capacidades
- Generación de texto conversacional en inglés y otros idiomas, aunque el conjunto exacto de idiomas no está documentado en esta ficha.
- Razonamiento y matemáticas, reforzados en la calibración del imatrix con un 20 % de tokens de matemáticas y razonamiento.
- Generación de código en Python, C++17 y CUDA, con especial atención a la preservación de pesos sensibles a sintaxis durante la cuantización.
- Tool calling y function calling con salidas JSON estructuradas, calibradas específicamente con un 25 % de tokens de tool calls.
- Modo de razonamiento con etiquetas think, mencionado en la model card en el contexto de los pipelines de RL del proyecto.
- Compatible con endpoints (etiqueta endpoints_compatible) y con el pipeline text-generation.
- No se documentan capacidades de visión, audio ni multimodalidad en la información proporcionada.

## Casos de uso
- Atención al cliente automatizada en infraestructura antigua: el modelo puede gestionar conversaciones multi-turno con contexto largo (la model card menciona KV de 131K en las recetas de despliegue), lo que permite desplegar un asistente conversacional en servidores con Tesla P40 o Quadro P6000 sin renovar hardware.
- Generación de código en producción sobre GPUs Pascal: la calibración del imatrix con un 40 % de Python/C++17/CUDA y un 25 % de tool calls hace que esta cuantización sea adecuada para pipelines de autocompletado y generación de código en estaciones de trabajo con GTX 1080 Ti o Quadro P6000 de 24 GB.
- Agentes con tool calling en entornos con restricciones de memoria: el formato Q4_K de 14,94 GiB cabe en una sola GPU de 24 GB, permitiendo ejecutar agentes multi-paso con llamadas a herramientas y salidas JSON sin offload a RAM.
- Inferencia en clústeres multi-GPU heredados: con dos Tesla P40 o dos Quadro P6000 (hasta 44,5 GiB de VRAM utilizable en total) se puede ejecutar el modelo con tensor parallelism TP=2 y espacio completo para KV, según las recetas de sFNX Race e ik_llama.cpp.
- Servicio de razonamiento matemático y análisis estructurado en hosts sin AVX2: el perfil de cuantización está diseñado para CPUs Ivy Bridge (AVX1+F16C, sin AVX2/FMA/BMI2), lo que permite servir el modelo en workstations Z420 con una RTX 1050 Ti de 4 GB mediante PolyStrata y su PeerExpertCache.
- Evaluación comparativa de cuantizaciones: investigadores que quieran medir el impacto de K-quants lineales con imatrix orientado a código frente a cuantizaciones estándar pueden usar este repositorio como referencia auditable con SHA256SUMS.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache-2.0 del modelo base permite uso comercial sin restricciones adicionales conocidas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo qwen38_27b-pascal_q4k.gguf ocupa 14,94 GiB, por lo que se necesita al menos 16 GB de VRAM para carga completa en GPU; con KV de 131K el requisito crece y la model card sitúa el umbral de 44,5 GiB para configuraciones duales.
- GPU recomendadas: Quadro P6000 24 GB (Q4_K/Q6_K), Tesla P40, Dual GTX 1080 Ti en configuración dual-GPU; también se mencionan GT 1030, GTX 1050 Ti, Quadro P2000/P2200, GTX 1070/1080, Quadro P5000 y Quadro P6000 como hardware objetivo del pipeline.
- Cabe en consumer GPU: sí, en GTX 1080 Ti (11 GB) solo con offload parcial mediante PolyStrata; en Quadro P6000 24 GB cabe en VRAM con Q4_K.
- Opciones de despliegue: ik_llama.cpp personalizado para sm_61, llama.cpp personalizado, Pascal-GP102-sFNX-Port, PolyStrata (strata-poly) para casos con offload a RAM, y Qwen3.8-27B sFNX para configuraciones dual-GPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Pascal-GP102-GGUF (este) | 27,3B denso | No disponible (KV 131K en recetas) | Apache-2.0 | GGUF en Hugging Face | Cuantizacion auditada para Pascal sm_61 con imatrix de codigo |
| Qwen/Qwen3.8-27B (base) | 27,3B denso | No disponible | Apache-2.0 | Pesos nativos en Hugging Face | Modelo original sin cuantizar; requiere hardware moderno |
| Cuantizaciones GGUF comunitarias de Qwen3.8-27B | 27,3B denso | Variable | Apache-2.0 (heredada) | GGUF en Hugging Face | Orientadas a Ampere/Hopper y AVX2; pueden incluir IQ*, Q3_K o Q5_K no auditados para sm_61 |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al ser una cuantización sin ajuste fino, hereda los sesgos del modelo base Qwen/Qwen3.8-27B.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación para esta cuantización; la cuantización Q4_K puede degradar ligeramente la fidelidad en tareas de razonamiento largo respecto a los pesos nativos.
- Limitaciones de contexto o idioma: el campo de idiomas del Hub está vacío y la longitud de contexto no se especifica en la ficha; la model card menciona KV de 131K solo en el contexto de recetas de despliegue, no como especificación oficial del modelo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.8-27B, ya que esta ficha no la documenta de forma independiente.
- Caveats para producción: el perfil Q4_K está optimizado para Pascal sm_61 y puede no ser la cuantización óptima en GPUs Ampere o Hopper con Tensor Cores; el despliegue con contexto largo en GPUs de 24 GB requiere configuraciones dual-GPU o PolyStrata con offload a RAM; la auditoría del repositorio es responsabilidad del autor y no está verificada de forma independiente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3.8-27B-Pascal-GP102-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Proyecto Pascal sm_61 LLM Training Factory: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory
- Script de auditoría pascal_gguf_audit.py: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/scripts/pascal_gguf_audit.py
- Matriz de motores y modelos (ENGINE_MODEL_MATRIX.md): https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/ENGINE_MODEL_MATRIX.md
- Pascal-GP102-sFNX-Port: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- PolyStrata (strata-poly): https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
- Q4R sFNX Race: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- Qwen3.8-27B sFNX DFlash2 Inference Engine: https://github.com/Hypo30285/Qwen-3.8-27B-Dense-sFNX-DFlash2-Inference-Engine
