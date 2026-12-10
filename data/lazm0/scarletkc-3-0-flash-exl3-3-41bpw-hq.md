# Lazm0/ScarletKc-3.0-Flash-EXL3-3.41bpw-hq

## Resumen

ScarletKc-3.0-Flash-EXL3-3.41bpw-hq es una cuantizacion EXL3 del modelo ScarletKc-3.0-Flash, un modelo de lenguaje y vision de tipo Mixture-of-Experts (MoE) derivado de OpenUncensored/Qwen4-35B-A3B-Uncensored. La publica Lazm0 en Hugging Face como cuantizador, mientras que el modelo base lo desarrolla el usuario ScarletKc. El objetivo del checkpoint es empaquetar un modelo de aproximadamente 56.000 millones de parametros totales en una sola GPU de 24 GB, manteniendo contexto de 131.072 tokens, vision, decodificacion especulativa MTP y la tabla Engram de 8 bits en disco.

La relevancia practica reside en la receta de cuantizacion: protege al maximo los pesos ajustados del modelo base (un 0,0290% de los parametros, equivalente a 16,22 millones) a 5,0 bits por peso, mientras comprime los 256 expertos enrutados del MoE a 3,0-3,5 bpw con calibracion Hessiana ponderada por afinidad de enrutamiento. El resultado son 15,96 GiB de pesos en GPU mas una tabla PLE/Engram de 19,37 GiB transmitida por streaming desde NVMe sin consumir VRAM.

El modelo esta orientado a compania emocional y conversacion (tag `emotional-companion`), con soporte multimodal image-text-to-text y capacidades multilingues en ingles, chino y japones. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors en formato EXL3, por lo que requiere ExLlamaV3 v1.7.0 o superior, o TabbyAPI como backend.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 30 capas Gated DeltaNet (linear attention) + 10 capas Qwen Sparse Attention (QSA), con MTP draft head y torre de vision |
| Parametros totales | 55.980 millones (8.558.622.336 en safetensors del checkpoint cuantizado) |
| Parametros activos | No disponible en la informacion proporcionada (arquitectura A3B, 256 expertos enrutados + `shared_expert`) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | EXL3 (`mul1` codebook), 3,41 bpw global; expertos enrutados 3,0-3,5 bpw; atencion y `shared_expert` 5,0 bpw; torre de vision y MTP 6,0 bpw; `embed_tokens` y tabla Engram 8,0 bpw |
| Idiomas soportados | Ingles (en), chino (zh), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, requiere ExLlamaV3 v1.7.0+) |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido construido sobre Qwen4-35B-A3B: 40 capas de decodificador, de las cuales 30 son Gated DeltaNet (atencion lineal con estado recurrente) y 10 son Qwen Sparse Attention con solo 2 cabezas KV. Esta combinacion reduce drasticamente el coste de cache KV, permitiendo 131.072 tokens de contexto con cuantizacion Q4-Q6 de la cache. Incorpora 256 expertos enrutados mas un `shared_expert` por capa, una tabla PLE/Engram de 20.500 millones de parametros (n-gram embedding) y una cabeza MTP para decodificacion especulativa.

El ajuste fino de ScarletKc v2 modifica solo un 0,0290% de los parametros (16,22 millones sobre 55.980 millones) en 220 matrices siempre activas de atencion y `shared_expert`, dejando intactos los 256 expertos, la tabla Engram, la torre de vision y la cabeza MTP. Segun la model card, v2 sustituye el DPO por una proyeccion ortogonal de rango 2 (Step 1, `L27@1.00`) mas un SFT con LoRA BF16 de 132 filas, `label_smoothing = 0.0` y 3 epocas, para restaurar la longitud de respuesta larga y eliminar el sobreajuste de identidad.

La cuantizacion EXL3 usa calibracion Hessiana por experto ponderada por afinidad (`--moe_affinity_eps 0.01`), con 262.144 de 501.280 tokens por capa enrutados a cada experto segun la traza de autocalibracion de Qwen4. La conversion se ejecuto en una A100-SXM4-40GB en 320,2 minutos con ExLlamaV3 v1.7.1, con SQNR por capa entre 37,80 dB y 65,92 dB (mediana 44,44 dB).

## Capacidades

- Generacion de texto conversacional y de formato largo, orientada a rol y compania emocional.
- Razonamiento multimodal image-text-to-text mediante torre de vision de 27 bloques mas merger, cuantizada a 6,0 bpw.
- Decodificacion especulativa integrada mediante cabeza MTP a 4,0 bpw, que comparte `embed_tokens` y `lm_head` con el tronco.
- Recuperacion lexica asistida por tabla Engram/PLE de 20.500 millones de parametros, transmitida desde disco.
- Soporte multilingue en ingles, chino y japones.
- Capacidad de contexto largo (131.072 tokens) con coste de cache KV reducido por el diseno hibrido de atencion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Companero conversacional de larga duracion: el modelo esta afinado especificamente para compania emocional y puede mantener conversaciones multi-turno de hasta 131.072 tokens, lo que permite conservar historial extenso sin truncar el contexto.
- Asistente multimodal de escritorio: al caber en una GPU de 24 GB con la torre de vision a 6,0 bpw y offloading a RAM fijada (`vision_offload`), permite procesar imagenes enviadas por el usuario en un equipo de gama alta consumer.
- Despliegue en servidor de un solo nodo: mediante TabbyAPI o ExLlamaV3 se puede servir como API compatible con OpenAI en una unica GPU de 24 GB, con la tabla Engram en NVMe para no consumir VRAM.
- Prototipado de agentes conversacionales en ingles, chino o japones: la cobertura de los tres idiomas permite construir bots de atencion al cliente o asistencia para esos mercados sin un modelo separado por idioma.
- Investigacion sobre cuantizacion extrema de MoE: la receta documentada (afinidad por experto, proteccion de pesos finos a 5,0 bpw, streaming de PLE) sirve como referencia reproducible para comprimir modelos MoE de gran tamano.
- Generacion creativa y narrativa: el ajuste v2 busca restaurar la longitud de respuesta larga, lo que encaja con escritura de ficcion, roleplay y continuacion de historias con contexto amplio.
- Evaluacion de decodificacion especulativa: la cabeza MTP embebida permite medir ganancias de throughput frente a decodificacion autoregresiva estandar en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta metricas de calidad de cuantizacion: SQNR por capa entre 37,80 dB y 65,92 dB (mediana 44,44 dB) y 32,46 dB para `lm_head`.

## Requisitos de hardware

- VRAM estimada: 15,96 GiB de pesos en GPU; aproximadamente 15,45 GiB con `--embed_disk`. La tabla Engram de 19,37 GiB reside en NVMe y consume 0 GiB de VRAM.
- GPU objetivo: una sola GPU de 24 GB, con margen para el compositor de escritorio. La conversion se valido en NVIDIA A100-SXM4-40GB.
- Cabe en GPU consumer de 24 GB (por ejemplo, RTX 4090 o RTX 3090) segun la model card; no se confirma compatibilidad con GPUs de 16 GB o menos.
- Opciones de despliegue: ExLlamaV3 v1.7.0+ (CUDA o ROCm/HIP) o TabbyAPI respaldado por ExLlamaV3 v1.7.0+.
- Cache KV: cuantizable a Q4-Q6; el diseno con 30 capas Gated DeltaNet y solo 10 capas QSA con 2 cabezas KV reduce el consumo frente a un transformer denso equivalente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScarletKc-3.0-Flash-EXL3-3.41bpw-hq | 55.980 M totales | 131.072 | EXL3 3,41 bpw | Apache 2.0 | Hugging Face |
| ScarletKc/ScarletKc-3.0-Flash (base BF16) | 55.980 M totales | No disponible | BF16 | Apache 2.0 (segun derivado) | Hugging Face |
| turboderp/Qwen4-35B-A3B-exl3 (`3.17bpw_h4_ng8`) | No disponible | No disponible | EXL3 3,17 bpw | No disponible | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo afinado para compania emocional y roleplay, no para tareas de precision como codigo, matematicas o recuperacion factual; el riesgo de alucinacion en esos dominios es alto.
- El ajuste fino modifica solo el 0,0290% de los parametros, por lo que hereda sesgos y comportamiento del checkpoint base Qwen4-35B-A3B-Uncensored, incluida la ausencia declarada de censura en el nombre del modelo.
- Cobertura idiomatica limitada a ingles, chino y japones; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Requiere ExLlamaV3 v1.7.0+ o TabbyAPI; no es compatible con llama.cpp, Ollama, vLLM ni TGI en el formato EXL3 publicado.
- El despliegue depende de streaming desde NVMe para la tabla Engram: un SSD lento o saturado puede degradar la latencia.
- La cuantizacion a 3,0-3,5 bpw en los expertos enrutados introduce perdida de calidad respecto al BF16; el SQNR mediano de 44,44 dB es aceptable pero no equivale al modelo original.
- El checkpoint cuantizado tiene 12 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y del checkpoint original antes de un uso comercial.

## Enlaces

- Hugging Face del checkpoint cuantizado: https://huggingface.co/Lazm0/ScarletKc-3.0-Flash-EXL3-3.41bpw-hq
- Tag de la version inicial: https://huggingface.co/Lazm0/ScarletKc-3.0-Flash-EXL3-3.41bpw-hq/tree/v1-2026-12-05
- Modelo base: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
- Commit BF16 del modelo base: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash/commit/285da6f2bc91
- Snapshot del modelo base: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash/commit/53302238166e
- Modelo Qwen4 base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Tabla Engram reutilizada: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI/
