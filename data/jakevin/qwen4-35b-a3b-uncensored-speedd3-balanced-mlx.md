# Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-MLX

## Resumen

Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-MLX es una cuantizacion mixta en formato MLX del modelo Qwen4-35B-A3B, una arquitectura Mixture-of-Experts (MoE) de la familia Qwen4. La publica el usuario Jakevin bajo licencia Apache-2.0, partiendo de los pesos BF16 oficiales y aplicando una "abliteracion" (eliminacion de la direccion de rechazo en el espacio de activaciones) para reducir las negativas de seguridad del modelo. El resultado es una variante "uncensored" orientada a investigacion, empaquetada especificamente para ejecutarse con la libreria `mlx-lm` en hardware Apple Silicon.

El modelo conserva la estructura MoE del original, con 55.518.002.048 parametros totales segun los safetensors del repositorio, aunque la nomenclatura "35B-A3B" indica que solo una fraccion de ellos se activa por token. La receta de cuantizacion "Speed-D3" combina precisiones de 3, 4, 6 y 8 bits segun el tipo de tensor: expertos enrutados a 4 bits, proyecciones de atencion y `lm_head` a 6 bits, hiperconexiones y embeddings a 8 bits, y la tabla n-gram PLE de 20B a 3 bits. El repositorio ocupa 29,6 GB en disco.

Es relevante ahora porque demuestra una estrategia de cuantizacion selectiva que preserva la calidad (perplejidad de 7,52 frente a 7,28 de la referencia Q8_0) manteniendo un tamano manejable para equipos de escritorio Apple con memoria unificada de 32 GB o mas. La variante incorpora innovaciones arquitectonicas poco habituales, como Gated DeltaNet, QSA (atencion con indexador) e hiperconexiones, que conviene conocer al evaluar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, QSA (atencion con indexador) e hiperconexiones (`hc_*`) |
| Parametros totales | 55.518.002.048 |
| Parametros activos | No disponible de forma explicita; la nomenclatura "A3B" sugiere aproximadamente 3B activos por token |
| Longitud de contexto | No disponible (se verifico decodificacion con presupuesto QSA superior a 2048 tokens) |
| Tipos de cuantizacion | Mixta: 3 bits (tabla PLE), 4 bits (expertos enrutados y compartidos), 6 bits (atencion, DeltaNet, `lm_head`), 8 bits (hiperc., `in_proj_a/b`, `embed_tokens`), BF16/F32 (routers, norms, conv1d, indexador QSA) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (`group_size=64`, `mode=affine`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos que incorpora varios componentes diferenciados. Los expertos enrutados y compartidos gestionan el computo condicional; Gated DeltaNet aporta capas de estado recurrente con compuertas; QSA (atencion con indexador) implementa un mecanismo de atencion con presupuesto de contexto; y las hiperconexiones (`hc_*`) conectan capas de forma adicional. La tabla n-gram PLE de 20B parametros actua como memoria de n-gramas, probablemente para decodificacion especulativa o prediccion auxiliar.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO en la informacion proporcionada. La model card solo documenta el proceso de cuantizacion y la abliteracion: se aplico una tecnica de abliteracion L20 con alpha=1.5 sobre el mismo overlay BF16 que el modelo base sin cuantizar, reduciendo las negativas de seguridad. En una prueba de 32 prompts daninos con thinking desactivado y decodificacion greedy, el modelo rechazo 0 de 32 (0,0%). El autor etiqueta el resultado como "research use only".

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento de multiples pasos (la model card menciona un modo "thinking" que puede desactivarse).
- Capacidad de vision en la variante VL del mismo autor (no en este repositorio, que es solo texto).
- Soporte de decodificacion de contexto largo mediante el presupuesto QSA (verificado por encima de 2048 tokens).
- Respuestas sin negativas de seguridad por contenido (abliterado), orientado a investigacion.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como responde un LLM abliterado frente a uno alineado en el mismo sustrato arquitectonico, util para analisis de direcciones de rechazo y de robustez.
- Evaluacion de tecnicas de cuantizacion mixta: sirve como caso practico para medir el impacto de asignar precisiones distintas por tipo de tensor (3/4/6/8 bits) sobre la perplejidad y el KL respecto a la referencia Q8_0.
- Despliegue local en Apple Silicon: con 29,6 GB en disco y 30,6 GB de pico de memoria MLX, encaja en Mac Studio o MacBook Pro con memoria unificada de 32 GB o mas para prototipos de generacion de texto.
- Generacion de texto creativo sin filtros: para experimentos de escritura asistida o generacion de dialogos donde se requiere baja tasa de rechazo, siempre en entornos controlados de investigacion.
- Analisis de textos en ingles y chino: tareas de resumen, parafraseo o extraccion sobre corpus bilingues, aprovechando el soporte nativo de ambos idiomas.
- Benchmarking de inferencia MLX: comparar throughput (43,75 tok/s en decodificacion y 656,11 tok/s en prefill sobre M4 Pro) frente a variantes GGUF o Fast del mismo autor para decidir el formato de despliegue.

## Benchmarks y rendimiento

Resultados medidos por el autor en Apple M4 Pro con `mlx-lm` estandar, sobre WikiText-2 (chunks 0-19, `c=512`, 5.100 tokens evaluados) frente a la referencia GGUF Q8_0 abliterada (`ppl_ref=7.2751`):

| Metrica | Valor |
|---|---|
| Tamano en disco | 29,610 GB |
| Bytes activos por token | 2.555,7 MB |
| Memoria MLX pico | 30,61 GB |
| Tiempo de primera carga | 8,46 s |
| Perplejidad (PPL) | 7,5229 |
| KL medio vs referencia | 0,101258 |
| Mismo Top-1 | 86,39% |
| Prefill (512 tokens) | 656,11 tok/s |
| Decodificacion (128 tokens) | 43,75 tok/s |
| Smoke test de contexto largo | Superado (decodificacion verificada con presupuesto QSA superior a 2048) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: pico medido de 30,61 GB en MLX; se recomienda un equipo con al menos 32 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M-series). Las cifras medidas corresponden a un M4 Pro.
- GPU dedicadas: no aplica directamente, ya que el formato MLX esta pensado para Apple Silicon; para CUDA habria que usar las variantes GGUF del mismo autor (19,52 GB con llama.cpp).
- Cabe en GPU de consumo: la variante GGUF de 19,52 GB puede caber en GPUs con 24 GB (RTX 4090); la variante IQ2XXS de 11,03 GB esta pensada para equipos con 12 GB de VRAM.
- Opciones de despliegue: `mlx-lm` para este repositorio; `llama.cpp` para las variantes GGUF; Ollama o TGI no estan documentados para este formato.
- Latencia y throughput: 43,75 tok/s en decodificacion y 656,11 tok/s en prefill (M4 Pro, `mlx-lm` estandar).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (WikiText-2) | Throughput (M4 Pro) | Licencia | Formato |
|---|---|---|---|---|---|---|
| Este modelo (SpeedD3 Balanced MLX) | 55,5B totales (MoE) | No disponible | 7,5229 | 43,75 tok/s | Apache-2.0 | MLX |
| Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX | Mismo base | No disponible | 7,79 | 47,0 tok/s | Apache-2.0 | MLX |
| Qwen4-35B-A3B-uncensored-SpeedD3-GGUF | Mismo base | No disponible | 7,79 | 55,6 tok/s | Apache-2.0 | GGUF |
| Qwen4-35B-A3B-uncensored-GGUF (Q8_0) | Mismo base | No disponible | 7,28 | No disponible | Apache-2.0 | GGUF |

Las alternativas comparadas son variantes del mismo modelo base publicadas por el mismo autor, por lo que la comparacion aisla el efecto del formato y la receta de cuantizacion mas que diferencias arquitectonicas.

## Limitaciones y advertencias

- Modelo abliterado: las negativas de seguridad se han reducido deliberadamente (0/32 en la prueba del autor), lo que implica riesgo de generar contenido danino o inapropiado. El autor lo etiqueta como "research use only".
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; al ser una cuantizacion agresiva (expertos a 4 bits, tabla PLE a 3 bits) puede degradarse la fidelidad respecto al BF16 original.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- Licencia Apache-2.0 permite uso comercial, pero la naturaleza abliterada y la falta de garantias del autor desaconsejan su uso en produccion orientada al usuario final sin filtros adicionales.
- Longitud de contexto no documentada de forma explicita; solo se verifico un smoke test por encima de 2048 tokens.
- Dependencia de hardware Apple Silicon para el formato MLX; en CUDA habria que recurrir a las variantes GGUF.
- Sin soporte documentado de tool calling ni function calling, lo que limita su uso en pipelines de agentes.
- El repositorio tiene 0 likes y 540 descargas en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-MLX
- Modelo base: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-MLX
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante VL (vision): https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX
- Variante GGUF uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF 12 GB (IQ2XXS, 192E): https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Variante MLX Fast VL: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX
- Referencia GGUF Q8_0: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
- Coleccion de la familia: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
