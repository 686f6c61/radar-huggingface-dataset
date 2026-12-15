# Beer-Gut-Boomer/Gemma-4-12B-it-Pascal-sm61-GGUF

## Resumen
Gemma-4-12B-it-Pascal-sm61-GGUF es una reedición cuantizada en GGUF del modelo google/gemma-4-12B-it, publicada por el usuario Beer-Gut-Boomer dentro de su proyecto "Pascal sm_61 18-Model LLM Training & Audited K-Quant Factory". El objetivo no es crear un modelo nuevo, sino adaptar los pesos de Gemma 4 de 12B a hardware NVIDIA Pascal (compute capability sm_61, familias GP108/GP104/GP102) y a CPUs antiguas sin AVX2, mediante cuantización lineal K-quant estricta y calibración con imatrix.

El modelo conserva intactos los pesos del modelo base: no se aplicó LoRA ni entrenamiento por gradiente. La única intervención es la cuantización a formatos Q4_K, Q6_K y Q8_0 con normas y routers en F32, auditada para eliminar tensores BF16, F16, IQ*, Q3_K, Q5_K y MXFP4, que son problemáticos o lentos en Pascal. El repositorio ocupa 29,4 GB e incluye varias cuantizaciones del mismo modelo base de 11.907.350.576 parámetros.

Su relevancia es práctica: permite ejecutar un modelo conversacional de 12B en GPUs como GTX 1070/1080 de 8 GB, GTX 1080 Ti de 11 GB o Quadro P5000 de 16 GB usando motores compatibles con sm_61 (llama.cpp, ik_llama.cpp, sFNX) y, cuando los pesos exceden la VRAM, el sistema PolyStrata con caché de expertos en RAM del host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del modelo base google/gemma-4-12B-it; detalles internos no disponibles) |
| Parametros totales | 11.907.350.576 (según metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la información proporcionada (la model card menciona KV de 131K en el contexto de planificación de VRAM) |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (K-quant lineal de ancho de bits par, con normas/routers en F32) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento
El modelo base google/gemma-4-12B-it es un transformer de 12B parámetros ajustado para instrucciones (sufijo -it). Esta reedición no modifica la arquitectura ni entrena pesos: se limita a convertir el checkpoint original a GGUF con cuantización K-quant estricta. La model card indica explícitamente "Zero Gradient Training (do_lora = False)", es decir, sin LoRA ni RL, para evitar olvido catastrófico y deriva de comportamiento.

La innovación técnica está en el proceso de cuantización. Se usó llama-imatrix con un corpus de calibración de aproximadamente 630K tokens (40 % Python/C++17/CUDA sm_61, 25 % tool calling/JSON, 20 % matemáticas y razonamiento, 15 % prosa) para calcular pesos de importancia por activación y guiar el redondeo de Q4_K/Q6_K en las capas sensibles a sintaxis, esquemas de herramientas y salidas estructuradas. Además, se aplicó una auditoría (pascal_gguf_audit.py) que verifica la ausencia de tensores BF16, F16, IQ*, Q3_K, Q5_K y MXFP4, y se publican sumas SHA256. La motivación es que Pascal sm_61 carece de Tensor Cores, tiene una tasa FP16 nativa de 1:64 y sí dispone de INT8 __dp4a rápido; los bloques q4_K (144 B, qs[128]) se alinean con líneas de caché de 128 B y se desempaquetan en dos operaciones ALU antes del __dp4a.

## Capacidades
- Generación de texto conversacional en modo instrucción (pipeline text-generation, etiqueta conversational).
- Razonamiento y matemáticas, reforzados en la calibración imatrix (20 % del corpus).
- Generación de código (Python, C++17, CUDA sm_61) y salidas estructuradas JSON.
- Soporte de tool calling / function calling mediante etiquetas tool_call, con calibración específica del 25 % del corpus.
- Capacidades multilingües: no disponibles (los idiomas del modelo base no se detallan en la información proporcionada).
- Modo de razonamiento con etiquetas think: la model card menciona RL con etiquetas think en modelos flagships del pipeline, pero no confirma su activación en esta variante concreta.
- Ejecución en hardware Pascal sm_61 y CPUs AVX1 sin AVX2, con motores llama.cpp, ik_llama.cpp, sFNX y PolyStrata.

## Casos de uso
- Asistente de código en estaciones de trabajo antiguas: un desarrollador con una GTX 1080 Ti (11 GB) puede ejecutar la cuantización Q6_K en VRAM y usar el modelo para autocompletado y generación de funciones Python/C++17, aprovechando la calibración imatrix orientada a código.
- Automatización de tool calling en pipelines locales: el modelo puede generar llamadas a funciones en JSON (etiquetas tool_call) para integrarse en scripts de automatización de escritorio o CI/CD en máquinas sin GPU moderna, gracias a la calibración específica del 25 % del corpus en tool calling.
- Chat conversacional multi-turno en equipos con Quadro P5000 o Tesla P40: con la cuantización Q8_0 (16 GB) o Q6_K, se puede desplegar un asistente interno en servidores con hardware Pascal ya amortizado.
- Inferencia con desbordamiento a RAM del host: en GPUs de 4-8 GB (GTX 1050 Ti, GTX 1070), el sistema PolyStrata con PeerExpertCache permite cargar pesos que exceden la VRAM manteniendo latencia aceptable para tareas no interactivas.
- Procesamiento de documentos y resúmenes en lotes: el modelo de 12B con contexto largo (la model card menciona planificación de KV de 131K) es adecuado para resumir informes o extraer datos estructurados en entornos con presupuesto de hardware limitado.
- Evaluación y benchmarking de cuantizaciones en Pascal: investigadores que estudian el impacto de K-quant en modelos de 12B pueden usar este repositorio como referencia auditada con SHA256SUMS y comparar Q4_K frente a Q6_K y Q8_0 en el mismo hardware.
- Educación y prototipado sin cloud: estudiantes o equipos con GPUs GTX 10-series pueden experimentar con un modelo de 12B de forma local, sin depender de servicios externos ni de Tensor Cores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: Q4_K ocupa 6,50 GiB (según la tabla de archivos de la model card); Q6_K y Q8_0 no se detallan en la información proporcionada, pero el repo completo ocupa 29,4 GB.
- GPU recomendadas (Pascal sm_61): GTX 1070/1080 8 GB para Q4_K, GTX 1080 Ti 11 GB para Q6_K, Quadro P5000 16 GB para Q8_0. También se mencionan GT 1030, GTX 1050 Ti, Quadro P2000/P2200, Tesla P40 y Quadro P6000.
- Cabe en GPU consumer: sí, en GTX 1070/1080 (8 GB) con Q4_K y en GTX 1080 Ti (11 GB) con Q6_K.
- Opciones de despliegue: llama.cpp (custom sm_61), ik_llama.cpp, Pascal-GP102-sFNX-Port, PolyStrata (strata-poly) para desbordamiento a RAM, y sFNX Race para multi-GPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-12B-it-Pascal-sm61-GGUF (este) | 11,9B | No disponible | Apache 2.0 | GGUF Q4_K/Q6_K/Q8_0 | Optimizado para Pascal sm_61 con imatrix de código y tool calling |
| google/gemma-4-12B-it | 11,9B | No disponible | Apache 2.0 | Checkpoint original (safetensors, presumiblemente) | Modelo base sin cuantizar; requiere hardware moderno o conversión |
| GGUFs comunitarios estándar de Gemma-4-12B-it | 11,9B | No disponible | Apache 2.0 | GGUF con IQ*, Q3_K, Q5_K, BF16 | Tuned para Ampere/Hopper y AVX2; pueden ser lentos o incompatibles en Pascal |

## Limitaciones y advertencias
- Al no haber entrenamiento adicional, hereda todos los sesgos y riesgos de alucinación del modelo base google/gemma-4-12B-it, que no se documentan en la información proporcionada.
- La cuantización Q4_K introduce pérdida de precisión frente al modelo original; aunque la calibración imatrix mitiga el impacto en código y tool calling, no lo elimina.
- Los idiomas soportados no están documentados; no se puede garantizar un rendimiento multilingüe concreto.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base google/gemma-4-12B-it (la model card declara Apache 2.0 para esta reedición).
- El repositorio está orientado exclusivamente a hardware Pascal sm_61 y CPUs AVX1; en GPUs Ampere/Hopper o CPUs AVX2/AVX-512 puede no ofrecer ventajas y los formatos IQ* ausentes limitan la compresión máxima.
- El pipeline menciona RL con etiquetas think y GRPO en modelos flagships, pero no confirma que esta variante de 12B incluya esas mejoras; no asumir modo de razonamiento extendido.
- El contexto de 131K solo aparece como referencia de planificación de VRAM; no está confirmado como longitud de contexto efectiva del modelo.
- El número de descargas (608) y likes (0) indica una adopción limitada; no hay validación comunitaria extensa.

## Enlaces
- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Gemma-4-12B-it-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio del pipeline: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory
- Script de auditoría: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/scripts/pascal_gguf_audit.py
- Matriz de motores: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/ENGINE_MODEL_MATRIX.md
- Motor Pascal-GP102-sFNX-Port: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- PolyStrata: https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
