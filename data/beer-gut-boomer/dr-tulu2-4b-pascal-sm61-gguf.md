# Beer-Gut-Boomer/DR-Tulu2-4B-Pascal-sm61-GGUF

## Resumen

DR-Tulu2-4B-Pascal-sm61-GGUF es una redistribucion cuantizada en formato GGUF del modelo base allenai/DR-Tulu2-4B, publicada por el usuario Beer-Gut-Boomer. El objetivo declarado es ofrecer una version optimizada especificamente para GPUs NVIDIA Pascal (sm_61, como GTX 1050 Ti, GTX 1060, Quadro P2000/P2200) y CPUs antiguas con AVX1, evitando los tensores y formatos de cuantizacion que estos equipos no pueden ejecutar eficientemente (BF16, F16, IQ*, Q3_K, Q5_K, MXFP4).

El modelo parte de la base de 4.000 millones de parametros de allenai y aplica un LoRA de ajuste supervisado orientado a codigo y tool calling (140 pasos, r=16, lora_alpha=32, lr=2e-5, sobre 3.783 ejemplos verificados de codigo y etiquetas tool_call). Posteriormente se calibra con llama-imatrix sobre un corpus de aproximadamente 630.000 tokens (40 % Python/C++17/CUDA sm_61, 25 % tool_call/JSON, 20 % matematicas y razonamiento, 15 % prosa) y se cuantiza estrictamente a Q4_K, Q6_K y Q8_0 con normas y routers en F32, pasando una auditoria automatizada que verifica cero tensores prohibidos.

Su relevancia radica en que la mayoria de los GGUF comunitarios se optimizan para Tensor Cores Ampere/Hopper y CPUs AVX2/AVX-512, dejando sin alternativas eficientes al parque de hardware Pascal, que carece de Tensor Cores y tiene una tasa nativa FP16 de 1:64, pero soporta INT8 via `__dp4a`. Este release cubre esa brecha con un perfil de cuantizacion lineal alineado a lineas de cache de 128 B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base allenai/DR-Tulu2-4B; detalles internos no disponibles) |
| Parametros totales | 4B (segun nombre del modelo base; no verificado en la informacion disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (lineal, sin BF16/F16/IQ*/Q3_K/Q5_K/MXFP4); normas y routers en F32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es allenai/DR-Tulu2-4B, un transformer de aproximadamente 4.000 millones de parametros. Sobre el se aplico un ajuste LoRA supervisado de 140 pasos sobre las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) con rango 16, `lora_alpha=32`, tasa de aprendizaje 2e-5 y schedule coseno. El conjunto de entrenamiento consta de 3.783 ejemplos de codigo y tool calling verificados por ejecucion, con solapamiento cero respecto a los holdouts de `coding_eval_v1`. El adaptador se fusiono limpiamente en BF16 antes de la cuantizacion.

La cuantizacion se realizo con `llama-imatrix` sobre un corpus de calibracion de aproximadamente 630.000 tokens con la siguiente composicion: 40 % Python/C++17/CUDA para sm_61, 25 % tool_call/JSON, 20 % matematicas y razonamiento, y 15 % prosa. Esto protege los pesos sensibles a sintaxis, esquemas de herramientas y salidas estructuradas durante el redondeo de Q4_K/Q6_K. La auditoria `pascal_gguf_audit.py` confirma cero tensores BF16, F16, IQ*, Q3_K, Q5_K y MXFP4, y se proporcionan sumas SHA256. La eleccion de cuantizacion lineal se justifica porque en Pascal `block_q4_K` (144 B, `qs[128]`) se alinea a lineas de cache de 128 B y se desempaqueta en 2 operaciones ALU antes de `__dp4a`, frente a las 9 operaciones de las tablas de busqueda de IQ4_XS.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Generacion de codigo reforzada mediante el LoRA de ajuste sobre Python, C++17 y CUDA.
- Tool calling / function calling con formato JSON estricto (etiquetas tool_call), reforzado en el SFT y en la calibracion imatrix.
- Razonamiento matematico y de varios pasos (20 % del corpus de calibracion).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: la model card menciona etiquetas think en el contexto de RL para flagships del pipeline, pero no se confirma como capacidad de este modelo concreto.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente de programacion en estaciones de trabajo antiguas: el modelo puede generar codigo Python, C++17 y CUDA en equipos con GTX 1050 Ti (4 GB) o Quadro P2000/P2200 (5 GB) usando la variante Q4_K de 2,37 GiB, sin necesidad de Tensor Cores ni AVX2.
- Automatizacion de tool calling en pipelines de agentes: el ajuste LoRA y la calibracion imatrix refuerzan el formato JSON de etiquetas tool_call, lo que permite integrar el modelo como planificador de llamadas a herramientas en flujos multi-paso sobre hardware legado.
- Generacion de codigo en produccion con hardware restringido: al estar cuantizado a Q4_K/Q6_K/Q8_0 con normas en F32, puede desplegarse en servidores con Tesla P40 o GTX 1080 Ti mediante llama.cpp o ik_llama.cpp con `__dp4a` para acelerar las operaciones INT8.
- Educacion e investigacion en entornos con presupuesto limitado: universidades o laboratorios con equipos Pascal pueden ejecutar un modelo de 4B ajustado a codigo sin adquirir GPUs Ampere, usando PolyStrata si los pesos exceden la VRAM de una sola tarjeta.
- Prototipado de agentes de codigo con auto-reparacion: el modelo base DR-Tulu2-4B y el ajuste sobre ejemplos verificados por ejecucion lo hacen adecuado para generar codigo de un solo disparo y corregir errores en iteraciones sucesivas.
- Despliegue en workstations Ivy Bridge (AVX1+F16C): la ausencia de tensores no lineales y de formatos IQ permite ejecutar el modelo en CPUs sin AVX2/FMA/BMI2, habilitando inferencia local en equipos de mas de una decada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la variante Q4_K ocupa 2,37 GiB en disco; cabe en GPUs de 4 GB (GTX 1050 Ti) y 5 GB (Quadro P2000/P2200). Las variantes Q6_K y Q8_0 requieren mas VRAM (tamano exacto no disponible en la informacion proporcionada).
- GPU recomendadas: GTX 1050 Ti 4 GB (Q4_K/Q6_K), Quadro P2000/P2200 5 GB (Q8_0), GTX 1060, GTX 1070/1080, Quadro P5000, GTX 1080 Ti, Tesla P40, Quadro P6000.
- Cabe en GPU consumer: si, en GTX 1050 Ti, GTX 1060 y superiores de la generacion Pascal.
- Opciones de despliegue: llama.cpp, ik_llama.cpp (con build sm_61), Pascal-GP102-sFNX-Port, PolyStrata (`strata-poly`) cuando los pesos exceden la VRAM de una sola tarjeta.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| DR-Tulu2-4B-Pascal-sm61-GGUF | 4B (segun base) | No disponible | Q4_K, Q6_K, Q8_0 (lineal) | Apache 2.0 | Optimizado para Pascal sm_61 y AVX1 |
| allenai/DR-Tulu2-4B | 4B (segun nombre) | No disponible | Original (BF16/safetensors, presumiblemente) | Apache 2.0 (presumible) | Modelo base sin cuantizar |
| GGUF comunitarios genericos de modelos 4B | 4B | Variable | Q4_K_M, Q5_K_M, IQ4_XS, etc. | Variable | Optimizados para Ampere/Hopper y AVX2/AVX-512 |

La diferencia principal frente a GGUF comunitarios genericos es la restriccion estricta a cuantizaciones lineales y la ausencia de tensores prohibidos para sm_61, ademas del LoRA de codigo/tool calling y la calibracion imatrix orientada a codigo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo base allenai/DR-Tulu2-4B no documenta sesgos en esta ficha.
- Riesgo de alucinacion: no cuantificado; como todo modelo de 4B, puede generar codigo o llamadas a herramientas incorrectas, aunque el ajuste sobre ejemplos verificados por ejecucion reduce el riesgo en dominios cubiertos.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base allenai/DR-Tulu2-4B por si impone condiciones adicionales.
- Caveats para produccion: la cuantizacion Q4_K introduce perdida de precision frente a BF16; la model card indica que el ajuste LoRA se aplico solo a proyecciones de atencion, no a capas MLP ni a embeddings. El modelo esta pensado para hardware Pascal; en GPUs Ampere/Hopper puede no ser la opcion mas eficiente. La auditoria cubre la ausencia de tensores prohibidos, pero no garantiza el rendimiento numerico en todos los motores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/DR-Tulu2-4B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/allenai/DR-Tulu2-4B
- Repositorio del pipeline: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory
- Script de auditoria: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/scripts/pascal_gguf_audit.py
- Matriz de motores: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/ENGINE_MODEL_MATRIX.md
- Pascal-GP102-sFNX-Port: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- PolyStrata: https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
- Q4R sFNX Race: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- Qwen3.8-27B sFNX: https://github.com/Hypo30285/Qwen-3.8-27B-Dense-sFNX-DFlash2-Inference-Engine
