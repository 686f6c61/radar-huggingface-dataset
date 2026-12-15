# Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-MLX

## Resumen

Qwen4-35B-A3B-SpeedD3-Fast-MLX es una cuantización mixta en formato MLX del modelo Qwen4-35B-A3B, un transformer de arquitectura MoE (Mixture of Experts) publicado por Qwen. La versión ha sido preparada por el usuario Jakevin a partir de los pesos oficiales en BF16, aplicando una receta de precisión mixta denominada Speed-D3 que reduce el tamaño en disco a 26,7 GB manteniendo los expertos enrutados en 4 bits y el `lm_head` en 6 bits.

El modelo está orientado a inferencia local en Apple Silicon mediante `mlx-lm`, con métricas medidas en un Apple M4 Pro: 46,9 tok/s en decodificación y 658,7 tok/s en prefill para 512 tokens, con una perplejidad de 7,6974 sobre WikiText-2. El repositorio incluye además utilidades para resolver preguntas de opción múltiple con un esquema adaptativo de tres marchas y un filtro de logits para bloquear chino simplificado.

La relevancia actual radica en que permite ejecutar un modelo MoE de gama alta en hardware de consumo Apple con una pérdida de calidad acotada (KL medio de 0,176 frente a la referencia Q8_0), y ofrece herramientas complementarias para mejorar el rendimiento en tareas de razonamiento sin reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, QSA (atención con indexador), Hyper-Connections y tabla PLE de n-gramas de 20B |
| Parametros totales | 35B (según nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | A3B (aproximadamente 3B activos, según nomenclatura) |
| Longitud de contexto | No disponible (verificado funcionamiento con presupuesto QSA en decodificación >2048 tokens) |
| Tipos de cuantizacion | Mixta: 4-bit (expertos enrutados, Gated DeltaNet, QSA, expertos compartidos), 6-bit (`lm_head`), 8-bit (`hc_*`, `in_proj_a/b`, `embed_tokens`), 2-bit (tabla PLE de 20B n-gramas), BF16/F32 (routers, norms, conv1d, indexador QSA); `group_size=64`, `mode=affine` |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (26,73 GB en disco) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35B parámetros totales y aproximadamente 3B activos por token. Incorpora mecanismos específicos como Gated DeltaNet (una variante de atención lineal/SSM), QSA (atención con indexador para contexto largo), Hyper-Connections y una tabla PLE (Probabilistic Lookup Embedding) de n-gramas de 20B parámetros. Esta cuantización Speed-D3 conserva únicamente los pesos de texto, sin torre de visión ni MTP (multi-token prediction).

La receta de cuantización se aplica directamente sobre los pesos oficiales BF16 con `group_size=64` y modo affine. Los expertos enrutados y compartidos, las proyecciones de Gated DeltaNet y QSA se cuantizan a 4 bits; `lm_head` a 6 bits; `hc_*`, `in_proj_a/b` y `embed_tokens` a 8 bits; y la tabla PLE de 20B n-gramas a 2 bits (6,40 GB frente a 11,52 GB en 4 bits). Routers, normas, conv1d e indexador QSA permanecen en BF16/F32. No se dispone de información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y resolución de preguntas de opción múltiple mediante el solver adaptativo de tres marchas incluido en el repositorio (`tw_filter/smart_mc_mlx_lm.py`), que enruta preguntas A/B/C/D por permutación cíclica de 4 vías, CoT corto y razonamiento profundo con etiquetas think en ítems disputados.
- Bloqueo de chino simplificado mediante `--tw-lock`, que enmascara 27.835 tokens estrictamente simplificados con un procesador de logits en GPU (0 % de fuga).
- Ejecución local en Apple Silicon con `mlx-lm` estándar.
- Compatibilidad con decodificación de contexto largo (verificado con presupuesto QSA en más de 2048 tokens).
- No dispone de visión en este repositorio (existe una variante VL separada).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo cabe en 27,73 GB de memoria MLX y alcanza 46,9 tok/s en decodificación en un M4 Pro, lo que permite uso interactivo en un portátil o equipo de sobremesa Apple sin GPU dedicada.
- Evaluación de preguntas de opción múltiple: el solver adaptativo de tres marchas eleva el MMLU-570 de 78,60 % a 87,02 % en MLX v2 y de 75,09 % a 81,23 % en GGUF v2 por debajo de 16 GB, lo que lo hace útil para prototipos de evaluación académica.
- Generación de texto en inglés y chino con restricción de variante: el filtro `--tw-lock` garantiza salida en chino tradicional sin fuga de simplificado, adecuado para productos dirigidos a Taiwán, Hong Kong o comunidades que exigen esa variante.
- Procesamiento de contexto largo: el presupuesto QSA verificado en más de 2048 tokens permite resumir documentos extensos o mantener conversaciones multi-turno con historial amplio.
- Prototipado de investigación en cuantización: el repositorio documenta receta, métricas de KL y comparativa frente a Q8_0, lo que sirve como referencia reproducible para estudiar el impacto de la precisión mixta en modelos MoE.
- Despliegue en entornos con memoria limitada: al ser un MoE con aproximadamente 3B parámetros activos, el coste por token es bajo en comparación con modelos densos de tamaño similar, lo que reduce la latencia en hardware de consumo.
- Razonamiento con CoT selectivo: el enrutado de ítems disputados (6,3 % de las preguntas) a CoT corto y razonamiento profundo permite obtener mejoras de hasta +13,86 puntos en MMLU sin aplicar CoT a todas las consultas.

## Benchmarks y rendimiento

Métricas medidas en Apple M4 Pro con `mlx-lm` estándar sobre WikiText-2 (fragmentos 0-19, `c=512`, 5.100 tokens evaluados) frente a la referencia Q8_0 GGUF (`ppl_ref=7,2608`):

| Metrica | Valor |
|---|---|
| Tamano en disco | 26,726 GB (26.726.497.768 bytes) |
| Bytes activos por token | 2232,6 MB |
| Memoria MLX pico | 27,73 GB |
| Tiempo de primera carga | 7,74 s |
| Perplejidad (PPL) | 7,6974 |
| KL medio frente a referencia | 0,176089 |
| Coincidencia Top-1 | 84,29 % |
| Prefill (512 tokens) | 658,69 tok/s |
| Decodificacion (128 tokens) | 46,90 tok/s |
| Prueba de contexto largo | Superada (decodificación con presupuesto QSA >2048) |

Resultados del solver adaptativo de tres marchas (MMLU-570):

| Configuracion | MMLU-570 | Hard-8 STEM |
|---|---|---|
| GGUF v2 <16 GB, permutación 4 vías | 81,23 % (+6,14 pp) | No disponible |
| GGUF v2 <16 GB, tres marchas | 88,95 % (+13,86 pp) | 93,8 % (desde 57,5 %) |
| MLX v2 <16 GB, tres marchas | 87,02 % (+8,42 pp) | 92,5 % (desde 62,5 %) |

## Requisitos de hardware

- VRAM/RAM estimada: 27,73 GB de memoria MLX en pico para esta cuantización de 26,73 GB en disco.
- GPU recomendadas: Apple Silicon con al menos 32 GB de memoria unificada (medido en Apple M4 Pro); no se documenta soporte en GPU NVIDIA para este formato MLX.
- Cabe en GPU de consumo Apple: sí, en equipos con 32 GB o más de memoria unificada. Existen variantes del mismo autor en formato GGUF y MLX de 15,8 GB para equipos de 24 GB.
- Opciones de despliegue: `mlx-lm` (librería nativa del formato); para GGUF, `llama.cpp` en las variantes hermanas del mismo autor.
- Latencia y throughput: 658,69 tok/s en prefill (512 tokens) y 46,90 tok/s en decodificación (128 tokens) en Apple M4 Pro; tiempo de primera carga de 7,74 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SpeedD3-Fast-MLX (este) | 35B totales / ~3B activos | No disponible | PPL 7,6974; 46,9 tok/s decode en M4 Pro | Apache-2.0 | Hugging Face, formato MLX |
| Qwen4-35B-A3B-SpeedD3-GGUF (original) | 35B / ~3B activos | No disponible | PPL 7,81; 55,8 tok/s | Apache-2.0 | Hugging Face, GGUF 19,52 GB |
| Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF | 35B / ~3B activos | No disponible | PPL 8,45; 62,0 tok/s; MMLU-570 88,95 % con `--auto-gear` | Apache-2.0 | Hugging Face, GGUF 15,74 GB |
| Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF | 35B / ~3B activos | No disponible | 53,2 tok/s | Apache-2.0 | Hugging Face, GGUF 11,03 GB |

## Limitaciones y advertencias

- Solo soporta inglés y chino; no se documenta cobertura de otros idiomas.
- La cuantización a 2 bits de la tabla PLE de 20B n-gramas y a 4 bits de los expertos introduce una pérdida medible: KL medio de 0,176 y coincidencia Top-1 del 84,29 % frente a la referencia Q8_0.
- No incluye torre de visión ni MTP en este repositorio; para visión existe una variante VL separada.
- El recuento de parámetros no está verificado por la plataforma y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El formato MLX limita el despliegue a entornos Apple Silicon; no es directamente ejecutable en GPU NVIDIA sin conversión.
- El solver adaptativo de tres marchas y el filtro `--tw-lock` son utilidades externas incluidas en el repositorio, no comportamiento nativo del modelo; su uso requiere invocar el script proporcionado.
- Riesgo de alucinación inherente a modelos de lenguaje; no se documentan evaluaciones específicas de sesgo o seguridad en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante con visión: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX
- Colección de la familia Speed-D3: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- Variante GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante GGUF <16 GB original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF
- Variante GGUF <16 GB uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF
- Variante GGUF 12 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Variante MLX <16 GB original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-MLX
- Variante MLX <16 GB uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX
