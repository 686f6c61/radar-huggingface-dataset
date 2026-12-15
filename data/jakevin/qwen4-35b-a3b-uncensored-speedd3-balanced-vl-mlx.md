# Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX

## Resumen

`Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX` es un modelo multimodal (texto e imagen) derivado de la familia Qwen4-35B-A3B, publicado por el usuario Jakevin en Hugging Face y empaquetado en formato MLX para ejecución en hardware Apple Silicon. Se trata de una cuantización mixta de precisión (receta "Speed-D3 Balanced") sobre el modelo base `Jakevin/Qwen4-35B-A3B-uncensored-MLX`, a la que se añade el codificador visual completo en BF16. La arquitectura es de tipo MoE (mixture of experts) con componentes Gated DeltaNet, QSA y Hyper-Connections, según la receta de cuantización descrita por el autor.

El modelo ha sido sometido a un proceso de "abliteration" (eliminación de capas de rechazo mediante una superposición BF16 con alpha=1.5 en la capa L20) que, según el autor, reduce las negativas a peticiones dañinas a 0/32 en una prueba de spot-check con 32 prompts y decodificación greedy. El repositorio ocupa 30,5 GB e incluye además utilidades para un "solver" adaptativo de preguntas tipo test (MMLU) y un bloqueo de chino simplificado (`--tw-lock`).

Su relevancia radica en ser una de las pocas variantes multimodal y "uncensored" de Qwen4 disponibles en MLX, con soporte tanto en `mlx-lm` estándar (solo texto) como en la rama experimental `mlx-lm#2141` (imagen + texto), sin requerir `trust_remote_code`. Está orientado a investigación y experimentación en Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con Gated DeltaNet, QSA y Hyper-Connections; codificador visual BF16 |
| Parametros totales | No disponible (el autor indica que el recuento de parámetros no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: 4-bit (expertos enrutados, expertos compartidos), 6-bit (Gated DeltaNet, QSA, lm_head), 8-bit (Hyper-Connections, DeltaNet in_proj_a/b, embed_tokens), 3-bit (tabla PLE n-gram de 20B), BF16/F32 (routers, norms, conv1d, indexador QSA); codificador visual en BF16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (8 shards, 30.503 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización mixta de precisión del modelo base `Jakevin/Qwen4-35B-A3B-uncensored-MLX`, que a su vez deriva de `Qwen/Qwen4-35B-A3B`. La arquitectura combina bloques MoE con mecanismos Gated DeltaNet y QSA, además de Hyper-Connections. La receta de cuantización "Speed-D3 Balanced" aplica distintos niveles de precisión según el tipo de tensor: 4-bit para expertos enrutados y compartidos, 6-bit para Gated DeltaNet (`in_proj_qkv`, `in_proj_z`, `out_proj`), QSA (`q/k/v/o_proj`) y `lm_head`, 8-bit para Hyper-Connections (`hc_*`), `in_proj_a/b` de DeltaNet y `embed_tokens`, y 3-bit para la tabla PLE n-gram de 20B (8,96 GB frente a 11,52 GB en 4-bit). Los routers, normas, conv1d y el indexador QSA se mantienen en BF16/F32.

El codificador visual (`model.vision_tower.*`, 333 tensores) se incluye sin cuantizar en BF16, lo que añade +0,89 GB respecto a la variante solo texto. El proceso de abliteration se aplicó mediante una superposición BF16 con alpha=1.5 en la capa L20, sin modificar los pesos del codificador visual. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El autor menciona que no se incluyen pesos MTP (multi-token prediction).

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`): descripción de imágenes, verificación de formas y lectura de texto en imágenes (el autor reporta reconocimiento correcto de "QWEN4 VL OK").
- Modo de razonamiento con etiquetas think (mencionado en el solver adaptativo de 3 marchas para preguntas tipo test).
- Soporte de cuantización mixta optimizada para ancho de banda en Apple Silicon.
- Compatibilidad con `mlx-lm` estándar (solo texto, omite `model.vision_tower.*`) y con la rama `mlx-lm#2141` (imagen + texto), sin necesidad de `trust_remote_code`.
- Incluye utilidades auxiliares: solver adaptativo de preguntas tipo test (MMLU) con permutación cíclica de opciones y CoT, y bloqueo de chino simplificado (`--tw-lock`) que enmascara 27.835 tokens estrictamente simplificados.
- Reducción de rechazos ("uncensored") mediante abliteration: 0/32 en spot-check de 32 prompts dañinos con thinking desactivado y decodificación greedy.
- No se menciona soporte explícito de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteration en la tasa de rechazo (0/32 reportado) y comparar con la variante no abliterada, útil para analizar sesgos y comportamientos de rechazo en modelos MoE.
- Evaluación de cuantización mixta en Apple Silicon: sirve para medir el impacto de la receta Speed-D3 (3/4/6/8-bit) en perplejidad (PPL 7,5229 frente a referencia 7,2751) y en velocidad de decodificación (43,75 tok/s en M4 Pro) sobre hardware MLX.
- Descripción y verificación de imágenes en local: con `mlx-lm#2141` se pueden procesar imágenes y texto en un Mac con Apple Silicon, útil para prototipos de visión por computador sin depender de la nube.
- Experimentación con preguntas tipo test (MMLU): el solver adaptativo de 3 marchas incluido permite evaluar el modelo en tareas de opción múltiple con permutación cíclica y CoT condicional, reportando mejoras de +8,4 a +13,9 pp en MMLU-570.
- Procesamiento de texto en chino tradicional con control de fuga: el bloqueo `--tw-lock` enmascara 27.835 tokens simplificados, adecuado para tareas que requieran salida estricta en chino tradicional (0% de fuga reportada).
- Prototipado de asistentes conversacionales multilingües (en/zh) en entornos de investigación con restricciones de memoria (el autor reporta un pico de 31,431 GB en MLX para la variante VL y 29,852 GB en la variante solo texto).
- Benchmarking de inferencia en MLX: el repositorio incluye métricas reproducibles (prefill 656,11 tok/s, decode 43,75 tok/s, KL medio 0,101258, same top-1 86,39%) útiles para comparar configuraciones de cuantización.

## Benchmarks y rendimiento

El autor publica métricas de rendimiento en Apple M4 Pro y resultados del solver adaptativo en MMLU-570. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en el formato habitual en la información disponible; los datos siguientes son los reportados por el autor.

| Metrica | Valor |
|---|---|
| Safetensors payload | 30,503 GB (30.502.821.110 bytes, 8 shards) |
| Bytes activos por token (decode texto) | 2.555,7 MB |
| PPL (WikiText-2, chunks 0-19, c=512) | 7,5229 (referencia 7,2751) |
| KL medio frente a referencia | 0,101258 |
| Same top-1 | 86,39% |
| Prefill (512 tokens de texto) | 656,11 tok/s |
| Decode (128 tokens de texto) | 43,75 tok/s |
| Verificación VL (mlx-lm#2141) | Carga 8,74 s; decode 53,78 tok/s; pico memoria MLX 31,431 GB |
| Compatibilidad texto en mlx-lm estándar | Carga 8,57 s; 47,27 tok/s; pico memoria MLX 29,852 GB |
| MMLU-570 (GGUF v2 <16 GB, permutación cíclica) | 75,09% → 81,23% (+6,14 pp) |
| MMLU-570 (solver 3 marchas, 6,3% ítems contestados con CoT/think) | 88,95% (+13,86 pp; McNemar p < 1e-6) |
| Hard-8 STEM (GGUF v2) | 57,5% → 93,8% |
| MMLU-570 (MLX v2, solver 3 marchas) | 78,60% → 87,02% (+8,42 pp) |
| Hard-8 STEM (MLX v2) | 62,5% → 92,5% |
| Refusal spot-check (32 prompts, thinking off, greedy) | 0/32 (0,0%) |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el autor reporta un pico de memoria MLX de 31,431 GB para la variante VL (imagen + texto) y 29,852 GB para la variante solo texto en Apple M4 Pro. El payload de safetensors es de 30,503 GB.
- GPU recomendadas: hardware Apple Silicon (el autor midió en Apple M4 Pro). No se reportan datos para GPU NVIDIA (A100, H100, RTX 4090) porque el formato MLX está orientado a Apple Silicon.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente (el pico medido ronda 31,4 GB, por lo que se requiere un Mac con al menos 32 GB de memoria unificada; no se especifica el mínimo exacto).
- Opciones de despliegue: `mlx-lm` estándar (solo texto) y `mlx-lm#2141` (imagen + texto, instalable vía `pip install -U git+https://github.com/ml-explore/mlx-lm.git@refs/pull/2141/head`). El autor menciona variantes GGUF para `llama.cpp` en repositorios hermanos, pero este repositorio concreto es MLX.
- Latencia y throughput: prefill 656,11 tok/s (512 tokens), decode 43,75 tok/s (128 tokens) en texto; decode 53,78 tok/s en VL; 47,27 tok/s en `mlx-lm` estándar. Tiempos de carga: 8,74 s (VL) y 8,57 s (texto).

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Vision | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX (este) | MLX safetensors | 30,50 GB | Sí (BF16) | Apache-2.0 | PPL 7,5229; decode 43,75 tok/s (texto), 53,78 tok/s (VL) |
| Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-MLX | MLX safetensors | No disponible (sin codificador visual) | No | Apache-2.0 | Mismo peso de lenguaje; variante solo texto |
| Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF | GGUF (llama.cpp) | 19,52 GB (+0,90 GB mmproj) | Sí | Apache-2.0 | 55,6 tok/s, PPL 7,79, con MTP y `--auto-gear` |
| Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF | GGUF (llama.cpp) | 19,52 GB (+0,90 GB mmproj) | Sí | Apache-2.0 | 55,8 tok/s, PPL 7,81, con MTP y `--auto-gear` |
| Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF | GGUF (llama.cpp) | 15,74 GB (+0,90 GB mmproj) | Sí | Apache-2.0 | MTP adaptativo 62,1 tok/s, refusal 0/32 (según texto truncado) |

No se dispone de datos comparativos con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado por el autor; no se debe inferir el tamaño de pesos ni la VRAM a partir del nombre "35B-A3B".
- El modelo ha sido sometido a abliteration (alpha=1.5 en capa L20), lo que elimina mecanismos de rechazo; el autor lo etiqueta como "research use only". No es adecuado para producción sin filtros de seguridad adicionales.
- Riesgo de alucinación no cuantificado; no se publican evaluaciones de fidelidad factual ni de seguridad más allá del spot-check de rechazo.
- Idiomas soportados limitados a inglés y chino; no hay datos sobre otros idiomas.
- La longitud de contexto no está disponible en la información proporcionada.
- El formato MLX limita el despliegue a hardware Apple Silicon; no hay pesos GGUF en este repositorio concreto (aunque existen variantes GGUF en repositorios hermanos).
- La variante VL requiere la rama experimental `mlx-lm#2141` para procesar imágenes; en `mlx-lm` estándar se omiten los tensores del codificador visual y solo funciona con texto.
- El bloqueo `--tw-lock` enmascara 27.835 tokens simplificados; su uso puede alterar la generación en contextos que mezclen variantes del chino.
- El rendimiento medido corresponde a un Apple M4 Pro; no se garantizan las mismas cifras en otros equipos.
- La licencia Apache-2.0 permite uso comercial, pero la naturaleza "uncensored" del modelo y la etiqueta "research use only" del autor aconsejan revisión legal y de seguridad antes de cualquier despliegue productivo.
- No se incluyen pesos MTP (multi-token prediction) en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX
- Repositorio hermano solo texto: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-MLX
- Modelo base: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-MLX
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF <16 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF
- Colección de la familia: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- Pull request de mlx-lm para soporte VL: https://github.com/ml-explore/mlx-lm/pull/2141
