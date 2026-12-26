# MintBlueJelly/Qwen4-35B-A3B-NVFP4-LangFix-MTP-NVFP4

## Resumen
Qwen4-35B-A3B-NVFP4-LangFix-MTP-NVFP4 es un checkpoint cuantizado en NVFP4 del modelo Qwen4-35B-A3B de Qwen, publicado por el usuario MintBlueJelly. Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, mas una tabla n-gram de 20.000 millones de parametros y una capa MTP (multi-token prediction) de 2.000 millones, orientado a decodificacion especulativa.

El checkpoint combina en un unico paquete lo mejor de dos builds NVFP4 anteriores: los expertos cuantizados de NVIDIA (con un error relativo medio del 8,1 % frente a los pesos originales, inferior al 8,8-9,4 % de otras alternativas) y una capa MTP reducida a 4 bits (0,45 GB en lugar de 1,61 GB), lo que libera memoria para aumentar la cache KV. Ademas incorpora una LoRA de correccion multilingue ya fusionada que reduce la aparicion de caracteres extraneos en aleman (de 34 a 4 respuestas afectadas de 96), a costa de un empeoramiento en chino.

Es relevante porque permite servir el modelo con una ventana de contexto efectiva de 693.248 tokens en una unica GPU NVIDIA Blackwell de 32 GB, incluyendo decodificacion especulativa, con pesos que ocupan 22,5 GiB y soporte nativo de texto, imagen y video, tool calling y modo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida (atencion lineal y dispersa) con capa MTP y tabla n-gram (engram) |
| Parametros totales | 35.000 millones (mas 20.000 millones en tabla n-gram y 2.000 millones en MTP) |
| Parametros activos | 3.000 millones por token |
| Longitud de contexto | 1.048.576 tokens nativos; 693.248 tokens configurados en el ejemplo de despliegue |
| Tipos de cuantizacion | NVFP4 (4 bits) para expertos y capa MTP; atencion y estado SSM/Mamba en BF16; cache KV en NVFP4 con indexer en FP8 |
| Idiomas soportados | arabe, aleman, ingles, hindi, japones, coreano, ruso, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (44,5 GB de tamano del repositorio) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es una mezcla de expertos que combina mecanismos de atencion lineal y atencion dispersa (sparse attention) junto con capas Mamba/SSM, lo que se deduce del flag `mamba-ssm-cache-dtype` presente en la configuracion de vLLM. Cuenta con 35.000 millones de parametros totales y 3.000 millones activos por token, a los que se suman una tabla n-gram (engram) de 20.000 millones de parametros que puede descargarse a disco (`engram-config.disk_offload`) y una capa MTP de 2.000 millones para decodificacion especulativa.

El checkpoint deriva de los pesos oficiales de Qwen y aplica cuantizacion NVFP4 mediante NVIDIA ModelOpt: los expertos conservan los pesos cuantizados de NVIDIA (los mas fieles al modelo original segun las mediciones del autor), la atencion permanece en BF16, la capa MTP se cuantiza a 4 bits y se fusiona una LoRA de correccion de confusion de idiomas. El autor declara que todos los ficheros de origen y salida estan fijados por sha256 y que el checkpoint es reconstruible byte a byte a partir de componentes publicos. No se proporcionan datos sobre el numero de tokens de entrenamiento del modelo base ni sobre si se empleo RLHF o DPO.

## Capacidades
- Generacion de texto, razonamiento y matematicas (respaldado por resultados en MMLU-Pro, GPQA Diamond y GSM8K).
- Capacidad multimodal de entrada: texto, imagen y video (pipeline `image-text-to-text`), con procesador de imagen configurable hasta 8.388.608 px de borde mayor.
- Soporte de tool calling y function calling multi-turno, con `--enable-auto-tool-choice` y parser `qwen4` en vLLM.
- Modo de razonamiento activable o desactivable mediante `enable_thinking` en el chat template (etiquetas think).
- Decodificacion especulativa nativa mediante capa MTP con `num_speculative_tokens: 3` y comparticion de indice entre iteraciones.
- Contexto largo de hasta 693.248 tokens en una sola GPU de 32 GB, con `--enable-prefix-caching`.
- Capacidades multilingues en aleman, japones, chino, ingles y otros idiomas listados, con fusion de LoRA de correccion de confusion de idiomas.
- Soporte de agentes y razonamiento multi-paso mediante tool calling y modo thinking.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a una ventana efectiva de 693.248 tokens y soporte de tool calling para consultar sistemas internos.
- Analisis de documentos largos: procesar manuales, contratos o expedientes completos en una sola pasada sin truncar gracias al contexto nativo de 1.048.576 tokens.
- Generacion y revision de codigo en pipelines de CI/CD: integrado via API compatible OpenAI de vLLM, con function calling y modo thinking para tareas de refactorizacion o revision con contexto de repositorio amplio.
- Agentes autonomos con herramientas: la combinacion de tool calling multi-turno, modo de razonamiento y decodificacion especulativa permite bucles de planificacion-ejecucion con latencia reducida (aproximadamente 192 tokens/s en ingles en el equipo probado).
- Comprension de imagen y video: el soporte nativo `image-text-to-text` y el procesador de imagen configurado hasta 8 MP permiten tareas de descripcion, extraccion de informacion o preguntas sobre contenido visual.
- Asistencia en aleman o japones: la LoRA fusionada reduce notablemente la confusion de idiomas en aleman (de 34 a 4 de 96 respuestas con caracteres extraneos) y mantiene el 99 % de respuestas integramente en japones, adecuado para productos orientados a esos mercados.
- Servicio en una sola GPU de 32 GB: con pesos de 22,5 GiB y cache KV de 5.589.000.000 bytes, puede desplegarse en una RTX PRO 4500 Blackwell para cargas de hasta 16 secuencias concurrentes.

## Benchmarks y rendimiento

| Benchmark | Este checkpoint | sambit9238/Qwen4-35B-A3B-NVFP4 | Diferencia | nvidia/Qwen4-35B-A3B-NVFP4 | Diferencia |
|---|---|---|---|---|---|
| MMLU-Pro | 83,43 | 82,71 | +0,71 [-0,71; +2,21] | 83,14 | +0,29 [-1,21; +1,79] |
| GPQA Diamond | 68,69 | 69,70 | -1,01 [-6,57; +4,55] | 73,23 | -4,55 [-10,61; +1,52] |
| GSM8K | 92,04 | 92,27 | -0,23 [-1,82; +1,36] | 91,89 | +0,15 [-1,52; +1,82] |
| IFEval | 76,34 | 76,16 | +0,18 [-3,14; +3,51] | 76,71 | -0,37 [-3,70; +2,96] |
| MGSM aleman | 75,20 | 70,40 | +4,80 [+0,40; +9,20] | 76,40 | -1,20 [-5,60; +3,20] |
| Tool calls multi-turno | 61,50 | 59,00 | +2,50 [-4,50; +9,50] | 54,50 | +7,00 [+0,00; +14,00] |
| Respuestas en aleman integramente en aleman | 98,00 | 96,00 | +2,00 [+0,00; +5,00] | 98,00 | +0,00 [-3,00; +3,00] |
| Respuestas en japones integramente en japones | 99,00 | 97,00 | +2,00 [-2,00; +6,00] | 96,00 | +3,00 [-1,00; +8,00] |

Decodificacion especulativa (nivel MTP 3, una peticion a la vez) frente a la misma build con expertos MTP en BF16:

| Metrica | Este checkpoint | Expertos BF16 | Diferencia |
|---|---|---|---|
| Tokens por paso, ingles | 2,64 | 2,61 | +0,03 [-0,01; +0,08] |
| Tokens/s generados, ingles | 191,9 | 186,3 | +3,03 % [+1,40; +4,79] |
| Tokens por paso, aleman | 2,28 | 2,24 | +0,03 [+0,00; +0,07] |
| Tokens/s generados, aleman | 168,4 | 162,8 | +3,41 % [+1,85; +5,03] |

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos ocupan 22,5 GiB con la capa MTP cargada (frente a 23,6 y 24,8 GiB de las builds de origen); la configuracion de ejemplo reserva 5.589.000.000 bytes para cache KV y requiere una GPU de 32 GB en total.
- GPU recomendadas: NVIDIA RTX PRO 4500 Blackwell de 32 GB (equipo en el que se validaron los resultados); cualquier GPU NVIDIA Blackwell con al menos 32 GB de VRAM. Las GPU Ampere o anteriores no soportan NVFP4 de forma nativa.
- No cabe en GPU consumer de gama actual: 22,5 GiB de pesos mas cache KV y estados SSM exceden los 24 GB de una RTX 4090, salvo configuraciones reducidas no documentadas.
- Opciones de despliegue: vLLM 0.1.dev26393+gf247de72b en la imagen `docker.io/vllm/vllm-openai:qwen4@sha256:63a160da...`. No se documentan soportes para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 191,9 tokens/s en ingles y 168,4 tokens/s en aleman con decodificacion especulativa MTP nivel 3, una peticion a la vez; media de 2,64 y 2,28 tokens por paso respectivamente. Configuracion de servicio: `--max-num-seqs=16`, `--max-num-batched-tokens=4096`, `--scheduling-policy=priority`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint | 35B MoE (3B activos) + 20B n-gram + 2B MTP, NVFP4 | 1.048.576 nativos; 693.248 configurados | MMLU-Pro 83,43; GSM8K 92,04; 22,5 GiB de pesos | Apache 2.0 | Hugging Face, 45 descargas |
| sambit9238/Qwen4-35B-A3B-NVFP4 | 35B MoE NVFP4 | No disponible | MMLU-Pro 82,71; MGSM aleman 70,40; 23,6 GiB de pesos | No disponible en la informacion | Hugging Face |
| nvidia/Qwen4-35B-A3B-NVFP4 | 35B MoE NVFP4 | No disponible | MMLU-Pro 83,14; GPQA Diamond 73,23; 24,8 GiB de pesos | No disponible en la informacion | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B MoE (3B activos) | 1.048.576 | Sin cuantizar, recomendado para fine-tuning | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- Confusion de idiomas en chino: en el Language Confusion Benchmark, entre el 10 y el 15 % de las respuestas en chino contienen palabras en ingles, frente al 2-10 % de las builds de origen. El autor recomienda usar otra build si el chino es el idioma principal.
- La LoRA de correccion multilingue reduce pero no elimina los caracteres extraneos en aleman (4 de 96 respuestas afectadas).
- La cuantizacion NVFP4 introduce un error relativo medio del 8,1 % frente a los pesos originales de Qwen, con ligeras perdidas frente a otras builds en GPQA Diamond (-1,01 y -4,55 puntos).
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo conserva el comportamiento del base.
- Requiere hardware NVIDIA Blackwell: NVFP4 no es ejecutable en GPU Ampere, Ada o anteriores sin soporte emulado.
- El checkpoint no es una release oficial de Qwen ni de NVIDIA; es una reconstruccion de terceros, aunque con ficheros fijados por sha256.
- Para fine-tuning debe partirse de los pesos BF16 oficiales de Qwen, no de este checkpoint cuantizado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no garantiza la procedencia oficial de los componentes.
- Opciones de despliegue limitadas a vLLM segun la documentacion disponible; no hay soporte documentado para llama.cpp, Ollama o TGI.
- Los resultados de benchmarks incluyen intervalos de confianza amplios, lo que hace que algunas diferencias no sean estadisticamente significativas.

## Enlaces
- Hugging Face: https://huggingface.co/MintBlueJelly/Qwen4-35B-A3B-NVFP4-LangFix-MTP-NVFP4
- Modelo base BF16: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build NVFP4 de sambit9238: https://huggingface.co/sambit9238/Qwen4-35B-A3B-NVFP4 (referenciado en la model card)
- Build NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4 (referenciado en la model card)
- Imagen de vLLM: `docker.io/vllm/vllm-openai:qwen4@sha256:63a160daa7b2c7eac713d2097c6d84d52d4ccf9a935788acdd610a563d39d286`
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
