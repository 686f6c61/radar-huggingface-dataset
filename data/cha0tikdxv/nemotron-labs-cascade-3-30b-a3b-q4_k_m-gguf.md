# Cha0tikdxv/Nemotron-Labs-Cascade-3-30B-A3B-Q4_K_M-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por NVIDIA, con 30B parametros totales y aproximadamente 3B activos por token (de ahi el sufijo A3B). Esta ficha corresponde a una cuantizacion GGUF en formato Q4_K_M realizada por el usuario Cha0tikdxv a partir de los pesos BF16 originales de NVIDIA, orientada a ejecucion en llama.cpp sobre hardware de consumo (concretamente dos GTX 1080 Ti de 2017).

El modelo base pertenece a la familia Nemotron-H de NVIDIA, con formas de tensor caracteristicas de esa arquitectura (longitudes de fila como 2688 y 1856, no multiplos de 256, lo que provoca que 134 de 401 tensores caigan a q5_0/q8_0 en la cuantizacion). El archivo resultante ocupa 22,8 GiB en lugar de los ~18 GiB teoricos de un Q4_K_M puro.

Es relevante porque demuestra la viabilidad de ejecutar un MoE de 30B en GPUs antiguas sin tensor cores ni soporte nativo de BF16, y porque la model card incluye una evaluacion honesta y reproducible de su rendimiento real frente a alternativas como Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (familia Nemotron-H) |
| Parametros totales | 30B |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); 134 de 401 tensores en q5_0/q8_0 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | GGUF (llama.cpp); base original en BF16 safetensors |
| Tamano del archivo | 22,8 GiB (24.515.137.440 bytes) |
| SHA256 | f09ea280ea0b8e9dfa3183ee36c4d192d531bff218c2e46f2c06b663e41b7b96 |
| Herramienta de conversion | llama.cpp master 79513e8fbb9d1d668b5d5f085789576aa077b061 |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de NVIDIA dentro de la linea Nemotron-H, con 30B parametros totales y ~3B activos por token. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion reside en la model card original de NVIDIA, no incluida aqui.

La cuantizacion se realizo con `convert_hf_to_gguf.py` (outtype bf16) seguida de `llama-quantize` con Q4_K_M y 8 hilos. Es una cuantizacion "plana": sin importance matrix y sin mezcla dinamica por capa. El autor advierte que cuantizaciones con imatrix o dinamicas de Unsloth o bartowski probablemente ofrezcan mejor calidad por GB al mismo tamano. Las formas de tensor de Nemotron-H (longitudes de fila 2688 y 1856, no multiplos de 256) impiden que 134 de los 401 tensores usen Q4_K_M puro y caigan a q5_0/q8_0, lo que explica el sobrepeso de ~4,8 GiB respecto al tamano teorico.

La plantilla de chat aplica correctamente y las respuestas se abren con etiquetas think, lo que indica un modo de razonamiento explicito.

## Capacidades

- Generacion de texto en modo chat con etiquetas think para razonamiento explicito.
- Razonamiento multi-paso y modo thinking, aunque el autor reporta que en documentos de 100K tokens con thinking activado el modelo seguia razonando sin responder dentro de los limites configurados.
- Capacidad de agente y replay de tareas offline tipo agente (evaluado por el autor con puntuacion 6,42/11).
- Codigo y matematicas: el autor reporta puntuaciones inferiores a Qwen4-35B-A3B en sus conjuntos de codigo y matematicas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Inferencia local en GPUs de gama alta antiguas: el modelo se ejecuta en dos GTX 1080 Ti con `-ngl 99 -ncmoe 12 -ts 64/36`, logrando 56 tok/s de decodificacion. Es un caso real de uso para entornos sin tensor cores ni BF16 nativo.
- Experimentacion con arquitecturas MoE en llama.cpp: permite estudiar el comportamiento de un MoE de 30B/A3B con cuantizacion GGUF y comparar el efecto de cuantizaciones planas frente a imatrix.
- Evaluacion comparativa de calidad: util como baseline en estudios de cuantizacion (perplejidad en wikitext-2: BF16 9,870 vs Q4_K_M 9,965, +1% dentro de las barras de error).
- Prototipado de agentes offline: el autor lo evaluo en replay de tareas de agente; aunque perdio frente a Qwen4-35B-A3B (6,42 vs 10,14), sirve para validar pipelines de agente en local antes de escalar a modelos mayores.
- Reproduccion de conversiones GGUF: el repositorio incluye el recibo de conversion con hashes verificados de los 13 shards originales, util como referencia para reproducir cuantizaciones de modelos Nemotron.
- Docencia e investigacion en cuantizacion: el caso de los 134 tensores que caen a q5_0/q8_0 por formas no multiplos de 256 es un ejemplo didactico de las limitaciones de Q4_K_M en arquitecturas no estandar.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perplejidad wikitext-2 (BF16, 20 chunks x 512, CPU) | 9,870 ± 0,397 |
| Perplejidad wikitext-2 (Q4_K_M, 20 chunks x 512, CPU) | 9,965 ± 0,391 (+1%) |
| Replay de agente offline (escala /11) | 6,42 (vs 10,14 de Qwen4-35B-A3B) |
| Decodificacion en 2x GTX 1080 Ti | 56 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son medidas del autor de la cuantizacion y no constituyen benchmarks oficiales de NVIDIA.

## Requisitos de hardware

- VRAM estimada: ~22,8 GiB para el archivo Q4_K_M completo; con reparto de capas MoE (`-ncmoe 12`) parte de los expertos pueden residir en CPU.
- GPU recomendadas: el autor lo ejecuta en 2x GTX 1080 Ti (11 GiB cada una) con `-ngl 99 -ncmoe 12 -ts 64/36`. En GPUs modernas cabria en una sola tarjeta de 24 GiB (RTX 3090/4090) o superior (A100 40/80 GB, H100).
- Cabe en consumer GPU: si, en configuracion multi-GPU de 2x 1080 Ti o en una unica GPU de 24 GiB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); el autor menciona Strata como runtime alternativo para comparaciones. vLLM, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: 56 tok/s de decodificacion en 2x GTX 1080 Ti con llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (Q4_K_M) | 30B | ~3B | no disponible | OpenMDW 1.1 | 22,8 GiB GGUF; 56 tok/s en 2x 1080 Ti |
| Qwen4-35B-A3B (Unsloth UD-IQ4_NL) | 35B | ~3B | no disponible | no disponible | Usado como referencia por el autor; 10,14/11 en replay de agente |
| Nemotron-Labs-Cascade-3-30B-A3B (BF16 original) | 30B | ~3B | no disponible | OpenMDW 1.1 | Pesos de referencia de NVIDIA; perplejidad 9,870 |

El autor reporta que el modelo pierde claramente frente a Qwen4-35B-A3B en sus tareas reales (agente, codigo y matematicas), aunque advierte que sus tareas no son los benchmarks agenticos de NVIDIA y que los resultados pueden variar.

## Limitaciones y advertencias

- Cuantizacion plana sin imatrix: el autor recomienda cuantizaciones con imatrix o dinamicas (Unsloth, bartowski) para mejor calidad por GB.
- Sobrepeso del archivo: 22,8 GiB frente a ~18 GiB teoricos por los 134 tensores en q5_0/q8_0 derivados de formas Nemotron-H no multiplos de 256.
- Modo thinking problematico en contextos largos: en documentos de 100K tokens con thinking activado, el modelo seguia razonando sin responder dentro de los limites.
- Rendimiento inferior a Qwen4-35B-A3B en las evaluaciones del autor (agente, codigo, matematicas).
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Licencia OpenMDW 1.1: es una licencia "other" con terminos propios; deben revisarse las condiciones de uso comercial en el enlace oficial antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/Cha0tikdxv/Nemotron-Labs-Cascade-3-30B-A3B-Q4_K_M-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Recibo de conversion GGUF: https://github.com/randomchaos7800-hub/inference-research/tree/master/gtx1080ti-nvdriver/cascade3-gguf-20261218
- Ejecucion de calidad: https://github.com/randomchaos7800-hub/inference-research/tree/master/gtx1080ti-nvdriver/cascade3-quality-20261218
