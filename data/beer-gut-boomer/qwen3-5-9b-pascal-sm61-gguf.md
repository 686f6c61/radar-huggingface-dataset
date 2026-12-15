# Beer-Gut-Boomer/Qwen3.5-9B-Pascal-sm61-GGUF

## Resumen

Qwen3.5-9B-Pascal-sm61-GGUF es una publicacion de cuantizaciones GGUF del modelo base Qwen/Qwen3.5-9B, elaborada por el usuario Beer-Gut-Boomer dentro de un pipeline propio orientado a hardware NVIDIA Pascal (arquitectura sm_61, GP108 a GP102) y a hosts antiguos con AVX1. El objetivo no es crear un modelo nuevo, sino adaptar el formato de pesos y el proceso de cuantizacion para que un modelo de 9.000 millones de parametros pueda ejecutarse con precision y rendimiento razonables en tarjetas sin Tensor Cores, como GTX 1050 Ti, GTX 1070/1080, Quadro P2000/P2200, P5000, P40 o P6000.

El pipeline aplica tres pasos: un ajuste LoRA especifico de codigo y tool calling sobre 3.783 ejemplos verificados por ejecucion, una calibracion imatrix con aproximadamente 630.000 tokens orientada a codigo Python/C++17/CUDA y llamadas a herramientas, y una cuantizacion K-quant estricta que descarta formatos problemáticos en Pascal (BF16, F16, IQ*, Q3_K, Q5_K, MXFP4) y se limita a Q4_K, Q6_K y Q8_0 con normas y routers en F32. La relevancia actual es de nicho pero clara: permite reutilizar hardware de 8 a 16 GB de VRAM que de otro modo quedaria fuera del despliegue de LLMs modernos.

La licencia declarada es Apache-2.0, heredada del modelo base, y el repositorio ocupa 22,7 GB, coherente con un paquete de varias cuantizaciones del mismo modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3.5-9B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 9B (segun el nombre del modelo base); recuento no verificado |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada; la model card menciona configuraciones de KV de 131K en el pipeline de inferencia |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (solo K-quant lineal; normas y routers en F32) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp y variantes) |

## Arquitectura y entrenamiento

El modelo es una adaptacion del base Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9.000 millones de parametros. Sobre ese base se aplico un LoRA de ajuste supervisado orientado a codigo y tool calling: 120 pasos, rango r=16, lora_alpha=32, tasa de aprendizaje 2e-5 con schedule coseno, entrenado sobre 3.783 ejemplos verificados por ejecucion y sin solapamiento con el conjunto de evaluacion coding_eval_v1. Las proyecciones ajustadas fueron q_proj, k_proj, v_proj y o_proj, y el adaptador se fusiono en BF16 antes de cuantizar.

La cuantizacion se realizo con llama-imatrix sobre un corpus de calibracion de aproximadamente 630.000 tokens con la siguiente composicion: 40% Python/C++17/CUDA para sm_61, 25% tool_call/JSON, 20% matematicas y razonamiento, y 15% prosa. El perfil de cuantizacion es deliberadamente restrictivo: solo Q4_K, Q6_K y Q8_0 en pesos, con normas y routers en F32, y cero tensores BF16, F16, IQ*, Q3_K, Q5_K o MXFP4. La justificacion tecnica es que Pascal sm_61 carece de Tensor Cores, tiene una tasa nativa FP16 de 1:64 y depende de INT8 dp4a; los bloques Q4_K (144 bytes, qs[128]) se alinean a lineas de cache de 128 bytes y se desempaquetan en dos operaciones ALU antes de dp4a, evitando las tablas de busqueda de IQ4_XS y el trafico extra de mascaras de Q5_K. El repositorio incluye una auditoria pascal_gguf_audit.py con resultado PASS y fichero SHA256SUMS.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas del modelo base (idiomas exactos no disponibles).
- Razonamiento y matematicas, reforzados parcialmente por el 20% de datos de calibracion dedicados.
- Generacion de codigo en Python, C++17 y CUDA, con enfasis especial en sm_61.
- Tool calling y function calling con formato JSON estructurado, reforzado mediante LoRA y calibracion imatrix.
- Razonamiento multi-paso y uso en agentes, con etiquetas think heredadas del modelo base.
- Capacidad de ejecucion en GPUs Pascal sin Tensor Cores mediante cuantizacion K-quant lineal compatible con dp4a.
- No se mencionan capacidades de vision, audio ni multimodalidad en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en estaciones de trabajo antiguas: el modelo puede generar y revisar codigo Python, C++17 y CUDA en equipos con GTX 1070/1080 o Quadro P5000, aprovechando el LoRA de codigo y la calibracion imatrix especifica para sm_61.
- Automatizacion de tool calling en pipelines internos: el ajuste sobre 3.783 ejemplos de tool_call y la calibracion con 25% de datos JSON permiten emitir llamadas a funciones estructuradas en flujos de orquestacion ligeros.
- Laboratorios docentes con hardware legado: universidades o centros con Quadro P2000/P2200 o Tesla P40 pueden desplegar un LLM de 9B en local sin adquirir GPUs Ampere o Hopper.
- Prototipado offline en portatiles con GPU discreta antigua: la cuantizacion Q4_K (5,19 GiB) cabe en GPUs de 8 GB como GTX 1070/1080 o P4, habilitando asistentes locales sin conexion.
- Generacion de scripts tecnicos y documentacion: el modelo base Qwen3.5-9B combinado con el ajuste de codigo sirve para redactar documentacion tecnica y scripts de automatizacion en entornos con recursos limitados.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye auditoria y SHA256SUMS, lo que lo hace util como referencia reproducible para estudiar el impacto de K-quant en Pascal frente a formatos modernos como IQ o MXFP4.
- Inferencia multi-GPU en clústeres legados: con PolyStrata o ik_llama.cpp se puede repartir el modelo entre dos P6000 o P40 para contextos largos (hasta 131K de KV segun la model card), cubriendo cargas de analisis de documentos extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la cuantizacion Q4_K ocupa 5,19 GiB; Q6_K y Q8_0 no tienen tamano explicito en la informacion proporcionada, aunque el repositorio completo suma 22,7 GB.
- GPU objetivo segun la model card: Tier 3 (8-16 GB GP104), es decir GTX 1070/1080, P4 y P5000; tambien se mencionan GT 1030, GTX 1050 Ti, Quadro P2000/P2200, GTX 1080 Ti, Tesla P40 y Quadro P6000.
- Encaje por cuantizacion segun la tabla del autor: Q4_K en GTX 1070/1080/P4 de 8 GB; Q6_K en GTX 1080 Ti de 11 GB; Q8_0 en P5000 de 16 GB.
- Opciones de despliegue: llama.cpp y ik_llama.cpp con soporte sm_61, PolyStrata (strata-poly) para pesos que exceden la VRAM de una sola tarjeta, y motores propios del autor como Pascal-GP102-sFNX-Port, Q4R sFNX Race y Qwen3.8-27B sFNX.
- Configuraciones multi-GPU: TP=2 con BAR1 P2P Ring y reparto por capas en dual P6000/P40 (hasta 44,5 GiB utiles); PolyStrata con PeerExpertCache cuando el modelo mas 131K de KV supera ese limite.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Qwen3.5-9B-Pascal-sm61-GGUF | 9B (no verificado) | No disponible | Apache-2.0 | GGUF (Q4_K/Q6_K/Q8_0) | Optimizado para Pascal sm_61 y AVX1 |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Apache-2.0 | safetensors/BF16 | Modelo base sin ajuste ni cuantizacion Pascal |
| Cuantizaciones GGUF comunitarias de Qwen3.5-9B | 9B | No disponible | Apache-2.0 | GGUF (incluye IQ*, Q5_K, etc.) | Orientadas a Ampere/Hopper y AVX2/AVX-512 |

La diferencia principal frente al base y a otras cuantizaciones comunitarias es la restriccion estricta a K-quant lineal compatible con dp4a, el LoRA de codigo y tool calling, y la calibracion imatrix orientada a sm_61. No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; el tamano de 9B procede del nombre del modelo base y no debe usarse para inferir VRAM sin comprobar los ficheros reales.
- No hay datos publicados de benchmarks, por lo que el impacto real de la cuantizacion y del LoRA sobre la calidad no esta cuantificado.
- El ajuste LoRA se realizo sobre 3.783 ejemplos, un volumen modesto que puede sesgar el modelo hacia estilos concretos de codigo y tool calling.
- La cuantizacion Q4_K introduce perdida de precision frente a BF16; el autor mitiga el efecto con imatrix, pero no se documenta la degradacion medida.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B puede tener terminos adicionales que conviene revisar antes de produccion.
- El pipeline esta disenado para Pascal sm_61 y AVX1; en GPUs modernas con Tensor Cores puede no aprovechar formatos mas eficientes como MXFP4 o IQ*.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Los idiomas soportados no estan declarados; conviene verificar el comportamiento multilingue antes de desplegar en produccion.
- Las etiquetas think del modelo base pueden requerir manejo especifico en el parser del cliente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3.5-9B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Pipeline de entrenamiento y cuantizacion: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory
- Script de auditoria GGUF: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/scripts/pascal_gguf_audit.py
- Matriz de motores de inferencia: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/ENGINE_MODEL_MATRIX.md
- PolyStrata: https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
- Pascal-GP102-sFNX-Port: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- Q4R sFNX Race: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- Qwen3.8-27B sFNX: https://github.com/Hypo30285/Qwen-3.8-27B-Dense-sFNX-DFlash2-Inference-Engine
