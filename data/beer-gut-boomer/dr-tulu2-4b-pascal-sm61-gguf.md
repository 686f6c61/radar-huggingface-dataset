# Beer-Gut-Boomer/DR-Tulu2-4B-Pascal-sm61-GGUF

## Resumen

DR-Tulu2-4B-Pascal-sm61-GGUF es una redistribución cuantizada en formato GGUF del modelo base allenai/DR-Tulu2-4B, publicada por el usuario Beer-Gut-Boomer. El objetivo declarado de esta release es ofrecer pesos optimizados específicamente para GPUs NVIDIA Pascal (arquitectura sm_61, familia GP102/GP108) y para equipos con CPU antiguas de tipo Ivy Bridge (AVX1 sin AVX2/FMA/BMI2), donde los GGUF comunitarios habituales, calibrados para Tensor Cores de Ampere/Hopper, rinden peor.

La release aplica un ajuste LoRA de 140 pasos orientado a código y tool calling sobre las proyecciones de atención (r=16, lora_alpha=32, lr=2e-5, schedule coseno) con 3.783 ejemplos verificados de ejecución, fusionado después en BF16. Sobre ese modelo fusionado se ejecuta una calibración con llama-imatrix usando un corpus de aproximadamente 630.000 tokens (40 % Python/C++17/CUDA sm_61, 25 % tool_call/JSON, 20 % matemáticas y razonamiento, 15 % prosa) y se cuantiza estrictamente a Q4_K/Q6_K/Q8_0 lineales con normas y routers en F32.

La relevancia actual de esta ficha es acotada: se trata de un artefacto de nicho para hardware legacy (GTX 1050 Ti, Quadro P2000/P2200, GTX 1060, GTX 1070/1080, Tesla P40, Quadro P6000) con 19 descargas y 0 likes en el momento de la consulta. El tamaño del repositorio es de 10,5 GB, con el archivo principal Q4_K de 2,37 GiB, y la licencia es Apache 2.0 heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de allenai/DR-Tulu2-4B; detalles internos no disponibles) |
| Parámetros totales | 4B (según el nombre del modelo; recuento no verificado en la información proporcionada) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K, Q6_K, Q8_0 lineales; normas y routers en F32; sin BF16, F16, IQ*, Q3_K, Q5_K ni MXFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es allenai/DR-Tulu2-4B, un transformer de aproximadamente 4.000 millones de parámetros. Esta release no modifica la arquitectura del base: aplica un LoRA de ajuste supervisado (SFT) de 140 pasos sobre q_proj, k_proj, v_proj y o_proj con rango 16 y alpha 32, entrenado con 3.783 ejemplos de código y tool calling verificados por ejecución (train_sft.jsonl), con solapamiento cero declarado frente a los holdouts de coding_eval_v1. El LoRA se fusiona limpiamente en BF16 antes de cuantizar.

La cuantización emplea llama-imatrix con un corpus de calibración de unos 630.000 tokens, con la composición ya citada, para proteger los pesos sensibles a sintaxis, esquemas de herramientas y salidas estructuradas frente a la pérdida de precisión de 4 bits. La elección de Q4_K, Q6_K y Q8_0 lineales responde a la arquitectura Pascal: sm_61 carece de Tensor Cores y tiene una tasa nativa de FP16 de 1:64, pero dispone de INT8 __dp4a rápido; block_q4_K (144 B, qs[128]) se alinea con líneas de caché GPU de 128 B y desempaqueta los nibbles de 4 bits en dos operaciones ALU antes del __dp4a, evitando tablas de búsqueda de 9 operaciones tipo IQ4_XS y el tráfico extra de máscaras de Q5_K. La release se somete a pascal_gguf_audit.py con resultado PASS (0 tensores prohibidos) y se acompaña de SHA256SUMS.

## Capacidades

- Generación de texto conversacional en formato chat (tag conversational en la model card).
- Generación de código con refuerzo específico tras el LoRA de código: Python, C++17 y CUDA sm_61 en el corpus de calibración.
- Tool calling / function calling con formato JSON etiquetado como tool_call, reforzado explícitamente en el SFT.
- Razonamiento matemático y de varios pasos (20 % del corpus de calibración).
- Capacidades multilingües: no disponibles declaradas; la información proporcionada no especifica idiomas.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Inferencia en GPU Pascal de gama baja: despliegue del archivo Q4_K (2,37 GiB) en una GTX 1050 Ti de 4 GB o en una Quadro P2000/P2200 de 5 GB, donde los GGUF estándar calibrados para Ampere pueden no caber o degradar su rendimiento por ausencia de Tensor Cores.
- Estaciones de trabajo legacy con CPU Ivy Bridge: el perfil estricto sin BF16/F16 y con K-quants lineales evita rutas de ejecución que dependen de AVX2/FMA/BMI2, permitiendo usar llama.cpp en equipos de 2012-2013 con 16-32 GB de RAM.
- Asistente de código en local para entornos sin GPU moderna: los 3.783 ejemplos de SFT cubren generación y reparación de código Python/C++17, útil como autocompletado o generador de funciones en pipelines de desarrollo con requisitos de privacidad.
- Agentes con tool calling en infraestructura antigua: el refuerzo de formato tool_call/JSON permite integrar el modelo en flujos de llamadas a herramientas (APIs internas, consultas a bases de datos) sin depender de servicios en la nube.
- Prototipado de pipelines de evaluación de cuantización: el repositorio incluye SHA256SUMS y un script de auditoría reproducible (pascal_gguf_audit.py), lo que lo convierte en un caso de estudio para validar la reproducibilidad de releases GGUF.
- Servidores de inferencia con offload a host RAM: para configuraciones que excedan la VRAM de una sola tarjeta, la model card recomienda PolyStrata (strata-poly) con PeerExpertCache y Harmonic PLL, aplicable a despliegues en Z420 con RTX 1050 Ti de 4 GB.
- Despliegue multigpu en hardware Pascal de gama alta: en configuraciones dual P6000 o P40 (hasta 44,5 GiB de VRAM utilizable), la matriz de motores recomienda ik_llama.cpp o motores sFNX con tensor parallelism TP=2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta el resultado de la auditoría de cuantización (PASS con 0 tensores BF16, F16, IQ*, Q3_K, Q5_K y MXFP4) y el tamaño de los archivos, sin métricas de MMLU, HumanEval, GSM8K ni comparativas numéricas frente a otros modelos.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K ocupa 2,37 GiB en disco; con overhead de contexto y KV cache, el rango objetivo declarado es de 4 a 6 GB de VRAM (Tier 1/Tier 2).
- GPU recomendadas por la model card: GTX 1050 Ti 4 GB (Q4_K/Q6_K), Quadro P2000/P2200 5 GB (Q8_0), GTX 1060; también se listan GT 1030, GTX 1070/1080, Quadro P5000, GTX 1080 Ti, Tesla P40 y Quadro P6000 en el conjunto de hardware Pascal soportado.
- Cabe en GPU de consumo: sí, en GTX 1050 Ti (4 GB) y GTX 1060 (6 GB) con Q4_K; Q8_0 requiere unos 5 GB, apto para P2000/P2200.
- Opciones de despliegue: llama.cpp (build personalizado sm_61), ik_llama.cpp, Pascal-GP102-sFNX-Port, PolyStrata (strata-poly) para configuraciones con offload a RAM, y motores sFNX para multigpu. No se menciona compatibilidad con vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. La model card no publica tokens por segundo ni latencias medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DR-Tulu2-4B-Pascal-sm61-GGUF (este) | 4B (no verificado) | no disponible | Q4_K/Q6_K/Q8_0 lineales para sm_61 | Apache 2.0 | Hugging Face, 19 descargas |
| allenai/DR-Tulu2-4B (base) | 4B | no disponible | pesos originales del autor | Apache 2.0 | Hugging Face |
| GGUF comunitarios estándar de DR-Tulu2-4B | 4B | no disponible | perfiles habituales para Ampere/Hopper | Apache 2.0 | no disponible en la información proporcionada |

La comparativa se limita al modelo base y a GGUF comunitarios genéricos, ya que la información proporcionada no incluye datos de otros modelos de 4B comparables ni sus métricas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al derivar de un modelo base de terceros, hereda los sesgos de allenai/DR-Tulu2-4B.
- Riesgo de alucinación: no evaluado; no hay benchmarks publicados que cuantifiquen la fiabilidad factual tras el LoRA y la cuantización.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base allenai/DR-Tulu2-4B y de los datos de entrenamiento del LoRA.
- Caveat de cuantización: el perfil está optimizado para sm_61; en GPUs Ampere/Hopper puede no aprovechar Tensor Cores y ofrecer un rendimiento inferior a cuantizaciones estándar de la comunidad.
- Caveat de adopción: 19 descargas y 0 likes indican un artefacto de nicho sin validación externa amplia; el recuento de parámetros no está verificado y la información de la model card es mayoritariamente autorreportada.
- Dependencia de motores personalizados: algunas rutas de despliegue (PolyStrata, sFNX, ik_llama.cpp con parches sm_61) requieren builds específicos del repositorio Pascal-sm61-LLM-Training-Factory, lo que añade fricción operativa.
- El repositorio ocupa 10,5 GB en total, aunque el archivo Q4_K principal es de 2,37 GiB; conviene descargar solo el archivo necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/DR-Tulu2-4B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/allenai/DR-Tulu2-4B
- Repositorio de la factoría de entrenamiento y cuantización: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory
- Script de auditoría GGUF: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/scripts/pascal_gguf_audit.py
- Matriz de motores y modelos: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/ENGINE_MODEL_MATRIX.md
- Motor Pascal-GP102-sFNX-Port: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- PolyStrata (offload a RAM): https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
- Q4R sFNX Race (multigpu): https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- Qwen3.8-27B sFNX (motor denso): https://github.com/Hypo30285/Qwen-3.8-27B-Dense-sFNX-DFlash2-Inference-Engine
