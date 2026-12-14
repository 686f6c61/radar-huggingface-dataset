# fmerlo/head-level-jlens

## Resumen

`fmerlo/head-level-jlens` no es un modelo de lenguaje generativo, sino un artefacto de interpretabilidad: un conjunto de lentes jacobianas (Jacobian lenses) ajustadas a nivel de cabeza de atención para tres checkpoints concretos (Llama-3.1-8B-Instruct, Qwen3.5-4B y Gemma-3-4b-it). Lo desarrolla Filippo Merlo y se publica bajo licencia Apache 2.0. Su función es transportar la escritura aditiva de una cabeza de atención individual al espacio de la capa final, de modo que pueda leerse qué representa esa cabeza en términos verbalizables.

La innovación clave frente a las lentes jacobianas publicadas previamente (como `neuronpedia/jacobian-lens`) es el anclaje: en lugar de fijarse en la salida del bloque `x_{l+1}`, esta lente se ajusta en la entrada de `o_proj` (`z_l`). Esto permite aislar una sola cabeza mediante el slice `[head_dim*h : head_dim*(h+1)]` y cubre también la capa superior, algo imposible con un anclaje a nivel de bloque.

El repositorio pesa 2,7 GB y contiene tres ficheros `.pt` (uno por checkpoint) con tensores en fp16 en disco que se convierten a fp32 al cargarse. Se publica para ahorrar las horas de GPU del ajuste (unas 15 para Llama, 22 para Qwen y 6 para Gemma) a quien quiera reproducir o extender el análisis del paper asociado, *Reading Attention Heads Through the Jacobian Lens*.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes jacobianas a nivel de cabeza sobre transformers (Llama-3.1-8B, Qwen3.5-4B híbrido softmax/Gated DeltaNet, Gemma-3-4B) |
| Parametros totales | No aplica (artefacto de interpretabilidad; el mayor tensor es de 1.073.752.149 bytes) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (depende del checkpoint base; el ajuste usa prompts truncados a 128 tokens) |
| Tipos de cuantizacion | fp16 en disco, upcast a fp32 al cargar; no se documentan otras |
| Idiomas soportados | No disponible (el corpus de ajuste es wikitext-103, en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch), con estructura `{"J": {layer: tensor}, "n_prompts", "source_layers", "d_model"}` |

## Arquitectura y entrenamiento

Cada fichero contiene un diccionario de tensores jacobianos, uno por capa con anclaje de cabeza. Para Llama-3.1-8B-Instruct son 32 tensores de `[4096, 4096]` (capas 0 a 31, 32 cabezas con `head_dim` 128). Para Qwen3.5-4B son 8 tensores de `[2560, 4096]` correspondientes solo a los bloques de atención softmax (capas 3, 7, 11, 15, 19, 23, 27 y 31), ya que el resto son Gated DeltaNet sin `o_proj`; 16 cabezas con `head_dim` 256. Para Gemma-3-4b-it son 34 tensores de `[2560, 2048]` (capas 0 a 33, 8 cabezas con `head_dim` 256). El número de columnas es `n_heads × head_dim`, que coincide con `d_model` en Llama pero no en Qwen (4096 ≠ 2560) ni en Gemma (2048 ≠ 2560).

El ajuste emplea el estimador del trabajo *Verbalizable Representations Form a Global Workspace in Language Models* (Gurnee, Sofroniew, Pearce et al., 2026) sobre wikitext-103-raw-v1 de Salesforce. Se usan los mismos 1000 prompts para los tres checkpoints (semilla 0, truncados a 2000 caracteres y 128 tokens, saltando las primeras 16 posiciones por ser sumideros de atención). Cada ejecución se divide en cuatro fragmentos disjuntos de 250 prompts que se fusionan con `JacobianLens.merge` mediante una media ponderada por `n_prompts`, de modo que la estimación combinada es exacta. El forward pass se hace en bf16. Para Llama existe además un segundo fichero con 2000 prompts, donde los prompts 0–1399 se ajustaron el 2026-08-13 y los 1400–1999 el 2026-11-09; la diferencia entre ambas lentes de 1000 prompts solo es apreciable en las primeras capas (coseno de fila mediano de 0,993 en la capa 0, 0,998 en la capa 4 y por encima de 0,999 desde la capa 8).

## Capacidades

- Lectura de representaciones por cabeza: permite extraer el slice de una cabeza concreta y transportarlo al espacio de la capa final para analizar qué codifica.
- Cobertura de la capa superior: al anclarse en la entrada de `o_proj`, la lente cubre también la última capa, a diferencia de las lentes ancladas a la salida del bloque.
- Verificación de integridad: cada fichero incluye `sha256` publicado y el código de consumo comprueba el digest al cargar desde ruta local.
- Compatibilidad con `jlens`: carga mediante `JacobianLens.from_pretrained`, aunque en ese caso se omite la comprobación de digest.
- Validación de checkpoint: los ficheros almacenan `source_layers` y el código consumidor los contrasta con el checkpoint base.
- No ofrece generación de texto, tool calling, agentes ni capacidades multimodales; es exclusivamente una herramienta de análisis.

## Casos de uso

- Análisis de mecanismos de atención en Llama-3.1-8B: cargar `llama3.1-8b-it_Jzfit_n1000.pt` y examinar el slice de una cabeza concreta (por ejemplo, la cabeza 3 de la capa 15) para estudiar qué dirección del espacio residual escribe, útil en investigación de interpretabilidad mecanicista.
- Estudio de arquitecturas híbridas en Qwen3.5-4B: la lente cubre solo los bloques softmax, lo que permite comparar el comportamiento de esas 8 capas de atención con el resto de bloques Gated DeltaNet y entender qué aporta cada mecanismo.
- Reproducción del paper *Reading Attention Heads Through the Jacobian Lens*: el paper usa la lente de Llama, y publicar los artefactos permite replicar sus resultados sin repetir las ~15 horas de GPU del ajuste.
- Auditoría de representaciones verbalizables: comparar la lente a nivel de cabeza con la lente a nivel de bloque de `neuronpedia/jacobian-lens` para estudiar qué información se pierde o se gana al aislar una sola cabeza.
- Extensión a nuevos checkpoints: usar el repositorio `head-level-jlens` como referencia para ajustar lentes sobre otros modelos del mismo ancho y validar la metodología de fragmentos y fusión.
- Docencia y formación en interpretabilidad: el código de ejemplo con `LENSES`, `jz_path` y `load_jz` sirve como punto de partida práctico para cursos sobre análisis de transformers.
- Control de calidad de artefactos: verificar el `sha256` y la lista `source_layers` antes de usar una lente en un experimento, evitando el escenario de cargar un fichero contra un modelo del mismo ancho pero distinto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de rendimiento de los modelos base ni evaluaciones cuantitativas de la calidad de las lentes más allá de la concordancia entre mitades de prompts (coseno de fila mediano de 0,993 en capa 0 y por encima de 0,999 desde la capa 8 para Llama).

## Requisitos de hardware

- VRAM para cargar la lente de Llama: el fichero en disco ocupa 1.073.752.149 bytes en fp16; al convertirse a fp32 en memoria, 32 tensores de `[4096, 4096]` suponen aproximadamente 2,1 GB.
- VRAM para la lente de Qwen3.5-4B: 167.775.903 bytes en disco; 8 tensores de `[2560, 4096]` en fp32, unos 0,34 GB.
- VRAM para la lente de Gemma-3-4B: 356.526.669 bytes en disco; 34 tensores de `[2560, 2048]` en fp32, unos 0,71 GB.
- Además hay que sumar la VRAM del checkpoint base sobre el que se aplica la lente: Llama-3.1-8B en bf16 ronda los 16 GB, Qwen3.5-4B unos 8 GB y Gemma-3-4B unos 8 GB.
- GPU recomendadas: para Llama-3.1-8B, A100 40 GB, H100 80 GB o RTX 4090 24 GB (esta última con cuantización o bf16 ajustado); para Qwen3.5-4B y Gemma-3-4B, RTX 4090, RTX 3090 o A10G.
- Cabe en GPU de consumo: sí, para Qwen3.5-4B y Gemma-3-4B en bf16 en una RTX 4090 o 3090; Llama-3.1-8B requiere al menos 24 GB en bf16 o cuantización.
- Opciones de despliegue: el paquete `jlens` (carga standalone) y el repositorio `head-level-jlens` con su módulo `src.model.load_jz`; no es compatible con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no disponibles; el coste relevante es el del forward pass del modelo base para aplicar la lente, no el de la lente en sí.

## Comparativa con modelos similares

| Artefacto | Anclaje | Cobertura | Lectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fmerlo/head-level-jlens` | Entrada de `o_proj` (`z_l`) | Todas las capas con anclaje de cabeza, incluida la superior | Una cabeza | Apache 2.0 | Hugging Face |
| `neuronpedia/jacobian-lens` | Salida de bloque (`x_{l+1}`) | Todas las capas menos la superior | Una capa completa | No disponible | Hugging Face |
| Lentes del paper de Gurnee et al. (2026) | No disponible en detalle | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Una lente solo es válida para el checkpoint sobre el que se ajustó. `JacobianLens` no transporta identidad de modelo, así que un fichero puede cargarse contra otro modelo del mismo ancho y producir resultados plausibles pero incorrectos. Hay que emparejar cada fichero con su `base_model`.
- `from_pretrained` omite la comprobación de digest; si la identidad del fichero importa para el resultado, hay que verificar manualmente el `sha256` publicado.
- El slice por cabeza solo tiene sentido con anclaje a la entrada de `o_proj`; aplicarlo a una lente anclada al bloque no es válido porque la salida del bloque ya ha pasado por el MLP de la capa.
- En Qwen3.5-4B la lente cubre únicamente las 8 capas softmax; las capas Gated DeltaNet no tienen `o_proj` y quedan fuera del análisis.
- El corpus de ajuste es wikitext-103 en inglés, por lo que las representaciones pueden estar sesgadas hacia ese dominio e idioma.
- El presupuesto de 1000 prompts es fijo y el estimador no tiene regla de parada; las primeras capas muestran mayor variabilidad entre ejecuciones (coseno de fila mediano de 0,993 en la capa 0).
- No es un modelo para producción generativa: no genera texto, no soporta tool calling ni agentes, y no debe evaluarse con métricas de benchmarks de LLM.
- Aunque la licencia es Apache 2.0, el uso comercial de los hallazgos derivados debe considerar las licencias de los checkpoints base (Llama-3.1 tiene su propia licencia comunitaria, distinta de Apache 2.0).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fmerlo/head-level-jlens
- Repositorio del proyecto: https://github.com/filippo-merlo/head_level_jlens
- Paper *Reading Attention Heads Through the Jacobian Lens*: https://github.com/filippo-merlo/head_level_jlens/blob/main/head_jlens_paper.pdf
- Paquete `jlens`: https://github.com/anthropics/jacobian-lens
- Lente a nivel de bloque de referencia: https://huggingface.co/neuronpedia/jacobian-lens
- Corpus de ajuste: https://huggingface.co/datasets/Salesforce/wikitext
- Checkpoint base Llama: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Checkpoint base Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Checkpoint base Gemma: https://huggingface.co/google/gemma-3-4b-it
