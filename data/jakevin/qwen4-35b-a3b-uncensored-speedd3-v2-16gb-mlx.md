# Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX

## Resumen

Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX es una distribucion cuantizada del modelo Qwen4-35B-A3B en su variante "uncensored" o "abliterated", publicada por el usuario Jakevin en Hugging Face. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 35.037.607.040 parametros totales, empaquetado en formato MLX para su ejecucion en Apple Silicon. El objetivo declarado es ofrecer una version que quepa en menos de 16 GB de RAM unificada apilando tres tecnicas: streaming de la tabla PLE en BF16 desde SSD, decodificacion especulativa con cabecera MTP nativa en 3 bits y cuantizacion mixta 4/3/2 bits con rotacion Hadamard para los expertos enrutados.

El modelo parte de Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-MLX, que a su vez es un ajuste fino del Qwen4-35B-A3B oficial. La relevancia actual reside en la agresiva compresion: reduce el payload a 15,85 GB manteniendo una perplejidad en WikiText-2 de 7,5803 y un 85,0% en el conjunto MC-400, con un throughput medido de 50,04 tok/s en un Apple M4 Pro de 64 GB. No obstante, requiere un script de ejecucion propio y no es compatible con `mlx_lm.load()` estandar.

La ficha describe exclusivamente lo que el autor documenta en la model card; los datos no publicados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer, con cabecera MTP y tabla PLE; formato MLX |
| Parametros totales | 35.037.607.040 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta 4/3/2 bits (expertos MoE), 3 bits (cabecera MTP), BF16 (tabla PLE en streaming) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; se mencionan evaluaciones en EN y ZH para una variante GGUF de la familia) |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), mas `mtp_3bit.safetensors` y `abliteration_gate_bf16.safetensors` |
| Tamano del repo | 15,8 GB |
| Modelo base | Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-MLX |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada y ajustada de Qwen4-35B-A3B, una arquitectura MoE. La distribucion Speed-D3 v2 aplica tres capas de optimizacion ortogonales. La primera (P0) hace streaming desde SSD de la tabla N-Gram oficial en BF16 mediante `os.pread(..., F_NOCACHE)`, evitando mantener 8,96 GB de pesos PLE cuantizados a 3 bits en memoria unificada y restaurando la precision BF16 exacta de la tabla. La segunda (P1) incorpora la cabecera nativa Multi-Token Prediction de una capa, cuantizada a 3 bits (`mtp_3bit.safetensors`, 384,44 MB), que actua como borrador para decodificacion especulativa con verificacion greedy sin perdida (10/10 prompts verificados). La tercera (P2) comprime los expertos enrutados con cuantizacion mixta: capas L0-3 y L36-39 a 4 bits, L4-9 y L30-35 a 3 bits, y L10-29 a 2 bits con rotacion Walsh-Hadamard por bloques de 128; la calidad se recupera mediante destilacion proximal KL Top-64 sobre envoltorios densos LoRA congelados de 26,64 MB y rango 10.

El ajuste "uncensored" se implementa mediante una compuerta de abliteracion de 336,5 KB sobre residuales multi-stream de 8K con puerta en la capa L19. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO sobre el modelo original. La innovacion tecnica destacable es la combinacion de streaming PLE sin RAM, decodificacion especulativa MTP nativa en 3 bits y cuantizacion Hadamard mixta con destilacion LoRA, que permite mantener el modelo por debajo de 16 GB de RAM activa.

## Capacidades

- Generacion de texto y razonamiento general, con evaluaciones reportadas en MMLU-STEM y ARC-Challenge.
- Decodificacion especulativa mediante cabecera MTP nativa (modos `n_max = 1` y `n_max = 2`), con verificacion greedy sin perdida segun el autor.
- Modo "uncensored"/abliterated: tasa de rechazo medida de 3/32 (9,38%) sobre 32 prompts daninos reservados.
- Capacidades multilingues: no declaradas explicitamente en la model card; no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision: no (esta variante es texto + MTP; las variantes VL de la familia si incluyen vision).
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Inferencia local en Mac con RAM limitada: el modelo esta disenado para equipos Apple Silicon de 24 GB o mas, con 15,445 GB de RAM activa (15,830 GB con MTP), lo que permite ejecutar un MoE de 35B en un portatil sin GPU dedicada.
- Generacion de texto a velocidad interactiva: con 50,04 tok/s en M4 Pro de 64 GB y decodificacion especulativa activada, es adecuado para asistentes de escritura y chat en local.
- Experimentacion con tecnicas de cuantizacion: sirve como referencia practica de cuantizacion mixta Hadamard, destilacion LoRA y streaming PLE para investigadores que estudien compresion de MoE.
- Evaluacion de decodificacion especulativa: la cabecera MTP en 3 bits y el script incluido permiten medir tasas de aceptacion y ganancia de throughput en hardware Apple.
- Investigacion sobre alineacion y abliteracion: la compuerta de abliteracion documentada permite estudiar el efecto de la eliminacion de rechazos sobre la calidad (PPL, MC-400) y el comportamiento.
- Procesamiento por lotes en local con presupuesto de memoria estricto: al mantener el payload en 15,85 GB y el RSS en 16,112 GB, encaja en entornos donde no se puede reservar mas memoria unificada.
- Despliegue educativo o de prototipado: el script `run_speed_d3_v2.py` sin dependencias facilita reproducir las mediciones del autor en un entorno controlado.

## Benchmarks y rendimiento

Resultados medidos por el autor en Apple M4 Pro de 64 GB:

| Metrica | PTQ compacto (pre-destilado) | Teacher P0 (20,65 GB) | Speed-D3 v2 (este repo) |
|---|---:|---:|---:|
| Payload en disco | 15,85 GB | 20,65 GB | 15,85 GB |
| RAM activa MLX | 15,417 GB | 20,652 GB | 15,445 GB (15,830 GB con MTP) |
| RSS del proceso | 15,678 GB | no disponible | 16,112 GB |
| WikiText-2 (20c) PPL | 8,7301 | 7,4769 | 7,5803 |
| KL frente a Teacher P0 | 0,40609 | 0,00000 | 0,31788 |
| MMLU-STEM (200) | 71,5% | 70,5% | 75,0% (150/200) |
| ARC-Challenge (200) | 88,0% | 95,5% | 95,0% (190/200) |
| MC-400 combinado | 79,75% | 83,00% | 85,00% |

Velocidad de decodificacion especulativa (suite de 10 prompts, `max_tokens=256`):

| Configuracion | Throughput | Ganancia | Tasa de aceptacion | Tokens por paso | Verificacion |
|---|---:|---:|---:|---:|---|
| `n_max = 0` (sin MTP) | 36,41 tok/s | 1,000x | no aplica | no aplica | no aplica |
| `n_max = 1` (MTP 3 bits) | 45,90 tok/s | 1,261x | 87,19% | 1,867 | sin perdida 10/10 |
| `n_max = 2` (MTP 3 bits) | 50,04 tok/s | 1,374x | 78,27% | 2,553 | sin perdida 10/10 |

Tasa de rechazo: 3/32 (9,38%) en este repo frente a 0/32 (0,0%) del Teacher P0.

## Requisitos de hardware

- RAM unificada estimada: 15,445 GB activos en MLX (15,830 GB con MTP) y 16,112 GB de RSS; el autor lo posiciona como edicion para Mac de 24 GB.
- Almacenamiento: 15,85 GB para el repo mas aproximadamente 41 GB en SSD para los 11 shards BF16 PLE oficiales (0 GB de RAM durante la inferencia).
- GPU recomendadas: Apple Silicon; medido en Apple M4 Pro de 64 GB. No se documentan resultados en A100, H100 ni RTX 4090.
- Compatibilidad con GPU consumer NVIDIA: no disponible; esta variante es exclusivamente MLX. La familia incluye variantes GGUF para `llama.cpp`.
- Opciones de despliegue: exclusivamente el script incluido `run_speed_d3_v2.py`; no es compatible con `mlx_lm.load()` estandar. Para otras rutas de despliegue existen las variantes GGUF de la familia (llama.cpp).
- Latencia y throughput: 50,04 tok/s con `n_max = 2` y 36,41 tok/s sin MTP en M4 Pro de 64 GB.

## Comparativa con modelos similares

Comparativa dentro de la propia familia Speed-D3, segun los datos del autor:

| Modelo | Formato | Tamano | Vision | PPL | Throughput | Rechazo |
|---|---|---:|---|---:|---:|---|
| Este repo (MLX uncensored v2) | MLX | 15,83 GB RAM + SSD PLE | No | 7,58 | 50,0 tok/s | 3/32 |
| Qwen4-35B-A3B-SpeedD3-v2-16GB-MLX (original) | MLX | 15,83 GB RAM + SSD PLE | No | 7,49 | 48,0 tok/s | no disponible |
| Qwen4-35B-A3B-uncensored-SpeedD3-GGUF | GGUF | 19,52 GB (+0,90 GB mmproj) | Si | 7,79 | 55,6 tok/s | no disponible |
| Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF | GGUF | 11,03 GB | No | 9,89 (EN) / 12,76 (ZH) | 53,2 tok/s | no disponible |
| Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX | MLX | 27,64 GB | Si (BF16) | 7,79 | 47,0 tok/s (texto) | no disponible |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere el script `run_speed_d3_v2.py`; `mlx_lm.load()` estandar no funciona por el streaming PLE, las transformadas Hadamard, el `DenseLoRAWrapper` y la MTP nativa en 3 bits.
- Necesita descargar aparte los 11 shards BF16 PLE oficiales (aproximadamente 41 GB en SSD), lo que anade un paso de preparacion y dependencia de almacenamiento.
- La cuantizacion a 2 bits en las capas L10-29 y la destilacion LoRA introducen una divergencia medible frente al teacher (KL 0,31788); la calidad puede degradarse en tareas fuera de las evaluadas.
- Modelo "uncensored"/abliterated: la compuerta de abliteracion reduce los rechazos (3/32), lo que implica menor proteccion frente a contenido danino y mayor riesgo de generar respuestas inapropiadas; no es adecuado para despliegues sin filtros externos.
- Licencia no declarada: no se puede confirmar el uso comercial ni las obligaciones de atribucion; verificar antes de produccion.
- Idiomas soportados no declarados; las evaluaciones de la familia se limitan a EN y ZH en la variante GGUF de 12 GB.
- Sin datos de benchmarks estandar completos (MMLU completo, HumanEval, GSM8K) en la informacion disponible; las cifras reportadas son conjuntos reducidos (200 o 400 preguntas).
- Riesgo de alucinacion inherente a modelos de lenguaje; no se documentan mitigaciones especificas.
- Sin soporte de vision en esta variante; para multimodal hay que usar las variantes VL de la familia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de las mediciones del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX
- Modelo base: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-MLX
- Coleccion de la familia: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- Variante GGUF uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF 12 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Variante MLX v2 original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-MLX
- Variante MLX VL Balanced: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX
- Variante MLX VL Fast: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX
- Variante MLX VL original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX
