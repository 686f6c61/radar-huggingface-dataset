# Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-MLX

## Resumen

Qwen4-35B-A3B-SpeedD3-v2-16GB-MLX es una redistribución cuantizada y optimizada del modelo base Qwen/Qwen4-35B-A3B (variante Instruct original), publicada por el usuario Jakevin. Su objetivo es ejecutar un modelo MoE de 35B parámetros totales y 3B activos en Apple Silicon con un presupuesto de memoria unificada inferior a 16 GB, mediante una combinación de cuantización mixta 4/3/2 bits con rotación Walsh-Hadamard por bloques, decodificación especulativa nativa con una cabeza MTP de 1 capa cuantizada a 3 bits y streaming desde SSD de la tabla PLE (N-Gram) en BF16.

La relevancia de esta ficha radica en que documenta una pila de técnicas ortogonales (P0/P1/P2) con métricas medidas en un Apple M4 Pro de 64 GB: 15,85 GB de payload en disco, 15,445 GB de RAM activa en MLX (15,830 GB con MTP), perplejidad WikiText-2 de 7,4894 y MMLU-STEM (200) del 76,5 %. Además, el repositorio incluye scripts propios (`run_speed_d3_v2.py`, `smart_solver_mlx.py`, `mtp_model.py`) con un solver adaptativo de tres marchas (`--auto-gear`) y un bloqueo de chino tradicional (`--tw-lock`).

No se dispone de información sobre licencia, idiomas soportados ni pipeline en los metadatos de Hugging Face; el modelo base es Qwen/Qwen4-35B-A3B y la librería declarada es `mlx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4-35B-A3B) con rotación Walsh-Hadamard por bloques (Block-128) en expertos enrutados; cabeza MTP de 1 capa para decodificación especulativa; tabla PLE N-Gram en BF16 con streaming desde SSD |
| Parametros totales | 35B (según denominación del modelo base Qwen4-35B-A3B; recuento no verificado en el repo) |
| Parametros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta 4/3/2 bits en expertos MoE enrutados (L0-3 y L36-39: 4 bits; L4-9 y L30-35: 3 bits; L10-29: 2 bits con Block-128 Walsh-Hadamard); MTP a 3 bits; PLE en BF16 sin cuantizar (streaming desde SSD); LoRA denso congelado de rango 10 (26,64 MB) |
| Idiomas soportados | no disponibles (el repositorio incluye un bloqueo opcional de chino tradicional con `--tw-lock`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX); payload en disco de 15,85 GB; requiere 11 shards BF16 PLE adicionales (~41 GB en SSD) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B y aplica tres capas de optimización denominadas P0, P1 y P2. P0 sustituye el almacenamiento en memoria de la tabla PLE (N-Gram) por streaming directo desde SSD mediante `os.pread(..., F_NOCACHE)`, evitando mantener 8,96 GB de pesos PLE cuantizados a 3 bits en memoria unificada y restaurando la precisión BF16 exacta de la tabla. P1 incorpora una cabeza nativa de Multi-Token Prediction de 1 capa cuantizada a 3 bits (`mtp_3bit.safetensors`, 384,44 MB) para decodificación especulativa con verificación greedy sin pérdida (10/10 prompts verificados). P2 comprime los expertos MoE enrutados con cuantización mixta 4/3/2 bits y rotación Walsh-Hadamard por bloques de 128, y recupera calidad mediante destilación KL proximal Top-64 sobre envoltorios densos congelados de 26,64 MB (`rank=10`, `DenseLoRAWrapper`).

Los datos de entrenamiento del modelo base no se detallan en la información disponible. La destilación propia del autor se realiza contra un profesor P0 (20,65 GB) y reduce la divergencia KL de 0,41430 (PTQ compacto) a 0,31217. El repositorio también incluye un solver adaptativo de tres marchas (`--auto-gear`) que enruta preguntas A/B/C/D por permutación cíclica de opciones, CoT corto con doble compuerta y razonamiento profundo con etiquetas think en elementos disputados, así como un bloqueo de chino tradicional mediante máscara booleana en GPU sobre 27.835 tokens estrictamente simplificados.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen4-35B-A3B (Instruct).
- Resolución de preguntas de opción múltiple con el solver adaptativo de tres marchas (`--auto-gear`): permutación cíclica de opciones, CoT corto y razonamiento profundo con etiquetas think.
- Decodificación especulativa nativa con cabeza MTP de 3 bits y horizonte adaptativo (`--mtp-n 7 --mtp-margin 2.0`, por defecto), con rollback exacto GDN sin pasos de recuperación completos.
- Bloqueo de chino tradicional (`--tw-lock`) con máscara booleana sobre 27.835 tokens simplificados, sin caracteres simplificados y sin RAM adicional.
- Ejecución en Apple Silicon con presupuesto inferior a 16 GB de RAM unificada mediante streaming de PLE desde SSD.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión o audio.

## Casos de uso

- Evaluación de modelos MoE en hardware Apple Silicon: el repositorio permite ejecutar un MoE de 35B/3B en un M4 Pro de 64 GB con 15,445 GB de RAM activa, útil para pruebas de calidad y latencia en portátiles y equipos de sobremesa con memoria unificada limitada.
- Investigación en cuantización extrema: la combinación de cuantización mixta 4/3/2 bits con rotación Walsh-Hadamard por bloques y destilación KL Top-64 sobre LoRA denso congelado sirve como banco de pruebas reproducible para estudiar la degradación de calidad y su recuperación.
- Decodificación especulativa con MTP: la cabeza MTP de 3 bits y el horizonte adaptativo permiten medir tasas de aceptación (82,85 % con `n_max=1`, 72,04 % con `n_max=2`) y aceleración (1,199x y 1,264x) en suites de prompts diversas, con verificación greedy sin pérdida.
- Razonamiento sobre preguntas de opción múltiple: el solver `--auto-gear` enruta elementos inciertos o cuantitativos a CoT corto y razonamiento profundo, elevando MMLU-570 de 78,60 % a 87,02 % en la variante MLX v2, adecuado para pipelines de evaluación tipo MMLU, ARC-Challenge y STEM.
- Generación en chino tradicional sin contaminación simplificada: el bloqueo `--tw-lock` garantiza 0,00 % de filtración simplificada, útil para productos dirigidos a mercados de Taiwán, Hong Kong o comunidades de habla tradicional.
- Prototipado de asistentes locales con presupuesto de memoria estricto: al mantener el payload en 15,85 GB y la RAM activa por debajo de 16 GB, el modelo puede integrarse en flujos de trabajo locales sin GPU dedicada, siempre que se disponga de SSD con ~41 GB libres para los shards PLE.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en Apple M4 Pro, 64 GB:

| Metrica | PTQ compacto (pre-destilacion) | Profesor P0 (20,65 GB) | Speed-D3 v2 completo (este repo) |
|---|---:|---:|---:|
| Payload en disco | 15,85 GB | 20,65 GB | 15,85 GB |
| RAM activa MLX | 15,417 GB | 20,652 GB | 15,445 GB (15,830 GB con MTP) |
| RSS del proceso | 15,642 GB | no disponible | 16,071 GB |
| WikiText-2 (20c) PPL | 8,7787 | 7,4587 | 7,4894 |
| KL frente al profesor P0 | 0,41430 | 0,00000 | 0,31217 |
| MMLU-STEM (200) | 70,5 % | 70,0 % | 76,5 % (153/200) |
| ARC-Challenge (200) | 87,0 % | 95,0 % | 93,5 % (187/200) |
| MC-400 combinado | 78,75 % | 82,50 % | 85,00 % |

Velocidad de decodificación especulativa (suite de 10 prompts diversos, `max_tokens=256`):

| Configuracion | Tokens/s | Aceleracion | Aceptacion | Tokens/paso | Verificacion greedy |
|---|---:|---:|---:|---:|---|
| `n_max = 0` (sin MTP) | 37,97 | 1,000x | no disponible | no disponible | no disponible |
| `n_max = 1` (MTP 3 bits) | 45,51 | 1,199x | 82,85 % | 1,824 | sin perdida (10/10) |
| `n_max = 2` (MTP 3 bits) | 47,99 | 1,264x | 72,04 % | 2,431 | sin perdida (10/10) |

Con MTP adaptativo de horizonte `K in [1..7]` y rollback exacto GDN, el autor reporta 63,0 tok/s (hasta 65,8 tok/s) en M4 Pro. El solver `--auto-gear` eleva MMLU-570 de 78,60 % a 87,02 % en la variante MLX v2 (STEM de 76,1 % a 91,1 %, Hard-8 STEM de 62,5 % a 92,5 %); en GGUF v2 inferior a 16 GB, MMLU-570 pasa de 75,09 % a 81,23 % con permutación cíclica de opciones y a 88,95 % escalando elementos disputados (6,3 %) a CoT y etiquetas think.

## Requisitos de hardware

- RAM activa MLX: 15,445 GB (15,830 GB con MTP); RSS del proceso 16,071 GB.
- Payload en disco: 15,85 GB del repositorio más ~41 GB en SSD para los 11 shards BF16 PLE (0 GB en RAM durante la inferencia).
- Hardware objetivo: Apple Silicon con memoria unificada; el autor mide en Apple M4 Pro de 64 GB.
- No cabe en GPUs consumer con menos de 16 GB de VRAM; no se documenta soporte para CUDA, vLLM ni TGI.
- Despliegue: no usar `mlx_lm.load()` estándar; se requiere el script incluido `run_speed_d3_v2.py` (junto con `smart_solver_mlx.py` y `mtp_model.py`).
- Throughput medido: 37,97 tok/s sin MTP, 47,99 tok/s con `n_max=2`, 63,0 tok/s (hasta 65,8 tok/s) con MTP adaptativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SpeedD3-v2-16GB-MLX (este repo) | 35B totales / 3B activos | no disponible | MMLU-STEM (200) 76,5 %; ARC-Challenge (200) 93,5 %; MC-400 85,00 % | no disponible | Hugging Face, formato MLX, requiere script propio |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face, safetensors |
| Qwen4-35B-A3B-uncensored-SpeedD3-GGUF (misma familia) | 35B totales / 3B activos | no disponible | MMLU-570 75,09 % → 81,23 % (permutación) → 88,95 % (escalado CoT) | no disponible | Hugging Face, formato GGUF para llama.cpp |

## Limitaciones y advertencias

- El repositorio no declara licencia ni idiomas soportados en los metadatos de Hugging Face; no se puede confirmar el uso comercial sin consultar la licencia del modelo base Qwen/Qwen4-35B-A3B.
- No es compatible con `mlx_lm.load()` estándar: requiere el script incluido `run_speed_d3_v2.py` por el streaming SSD de PLE, las transformadas Hadamard Block-128, `DenseLoRAWrapper` y la MTP nativa de 3 bits.
- Requiere ~41 GB adicionales en SSD para los 11 shards BF16 PLE, además de los 15,85 GB del repositorio; el streaming PLE depende de `os.pread(..., F_NOCACHE)` y de un SSD con latencia adecuada.
- La cuantización mixta 4/3/2 bits en expertos MoE enrutados introduce degradación de calidad (PPL WikiText-2 de 7,4894 frente a 7,4587 del profesor P0; KL de 0,31217), parcialmente compensada por la destilación.
- La decodificación especulativa con MTP adaptativo solo garantiza verificación greedy sin pérdida; no se documenta su comportamiento con muestreo estocástico.
- El bloqueo `--tw-lock` solo restringe chino tradicional; no se documentan mecanismos equivalentes para otros idiomas.
- El recuento de parámetros (35B/3B) proviene de la denominación del modelo base y está marcado como no verificado en el repositorio.
- No se documentan capacidades de tool calling, agentes, visión ni audio; el modelo se orienta a generación de texto y resolución de preguntas de opción múltiple.
- Riesgo de alucinación y sesgos del modelo base no evaluados en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Colección de la familia Speed-D3 y Uncensored: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- Variante GGUF Uncensored de la familia: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
