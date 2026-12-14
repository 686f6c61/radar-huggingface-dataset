# Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX

## Resumen

Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX es una release cuantizada para Apple Silicon (formato MLX) del modelo MoE Qwen4-35B-A3B, en su variante "uncensored" / abliterated, publicada por el usuario Jakevin. El objetivo declarado es ejecutar un modelo de 35.000 millones de parámetros totales con unos 3.000 millones activos en menos de 16 GB de RAM unificada, apilando tres técnicas: streaming de la tabla PLE en BF16 desde SSD sin ocupar RAM, decodificación especulativa nativa con una cabeza MTP cuantizada a 3 bits, y cuantización mixta 4/3/2 bits de los expertos MoE enrutados con rotación Walsh-Hadamard por bloques de 128 y destilación KL proximal sobre LoRA denso congelado.

El repositorio ocupa 15,8 GB e incluye scripts propios (`run_speed_d3_v2.py`, `smart_solver_mlx.py`, `mtp_model.py`) que implementan el runtime necesario, ya que la model card advierte explícitamente de que no debe cargarse con `mlx_lm.load()` estándar. Requiere descargar aparte los 11 shards oficiales de PLE en BF16 (unos 41 GB en SSD, 0 GB en RAM durante la inferencia).

Su relevancia es acotada pero concreta: es una pieza de ingeniería de inferencia para hardware Apple con memoria limitada, con métricas medidas en un M4 Pro de 64 GB, y no un modelo fundacional nuevo. La ficha refleja únicamente los datos publicados por el autor; no hay información sobre licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) tipo transformer, con cabeza MTP de 1 capa para decodificacion especulativa y mecanismo GDN (gated delta) con rollback exacto |
| Parametros totales | 35B (segun el nombre del modelo; recuento no verificado, el autor indica que no se infiera tamano de pesos ni VRAM a partir de el) |
| Parametros activos | 3B (segun el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta 4/3/2 bits en expertos MoE enrutados (L0-3 y 36-39 a 4 bits; L4-9 y 30-35 a 3 bits; L10-29 a 2 bits con rotacion Walsh-Hadamard Block-128); MTP a 3 bits; PLE en BF16 transmitido desde SSD; LoRA denso de 26,64 MB en punto flotante |
| Idiomas soportados | no disponible (la model card menciona un bloqueo opcional `--tw-lock` para chino tradicional sin fuga a simplificado) |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors (`mtp_3bit.safetensors`, `abliteration_gate_bf16.safetensors` y pesos principales); requiere los 11 shards BF16 de PLE del modelo oficial Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE con 35B parámetros totales y 3B activos por token, y le aplica un proceso de abliteration (eliminación de direcciones de rechazo) mediante una compuerta residual multi-stream de 8K condicionada en la capa 19 (`abliteration_gate_bf16.safetensors`, 336,5 KB), lo que da lugar a la variante "uncensored". Sobre esa base, el autor aplica una cuantización post-entrenamiento mixta por capas con rotación Walsh-Hadamard por bloques de 128 en las capas comprimidas a 2 bits, y recupera calidad mediante destilación KL proximal Top-64 sobre envoltorios densos congelados de rango 10 (26,64 MB en total). No se indica el número de tokens de entrenamiento ni la composición del dataset del modelo base.

Las innovaciones técnicas destacadas son de inferencia, no de entrenamiento: (1) PLE en BF16 transmitido desde SSD con `os.pread(..., F_NOCACHE)`, evitando mantener 8,96 GB de pesos PLE cuantizados en memoria unificada; (2) decodificación especulativa con cabeza MTP nativa de 1 capa cuantizada a 3 bits, con verificación greedy sin pérdida (10/10 prompts empatados); (3) rollback exacto de GDN que reproduce solo las porciones `gated_delta_update` (unos 1,4 ms) en lugar de pasadas completas de 40 capas, con horizonte de borrador adaptativo K en [1..7] controlado por confianza; y (4) un solucionador adaptativo de tres marchas (`--auto-gear`) para preguntas de opción múltiple, con permutación cíclica de 4 opciones, CoT corto con doble compuerta y modo de razonamiento extendido en ítems disputados (6,3% de los casos).

## Capacidades

- Generación de texto y razonamiento en modo conversacional, con modo de razonamiento extendido activable (etiquetas think) en la marcha 3 del solucionador.
- Resolución de preguntas de opción múltiple A/B/C/D con el solucionador adaptativo de tres marchas (`--auto-gear`).
- Decodificación especulativa con cabeza MTP propia, con verificación greedy sin pérdida y horizonte adaptativo.
- Bloqueo de chino tradicional (`--tw-lock`) mediante máscara booleana GPU sobre 27.835 tokens estrictamente simplificados, aplicada tanto a la cabeza MTP como a la objetivo.
- Comportamiento "uncensored": tasa de rechazo medida de 3/32 (9,38%) en 32 prompts dañinos reservados, frente a 0/32 del profesor P0.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Inferencia local en Mac con memoria limitada: el modelo está diseñado para ejecutarse en menos de 16 GB de RAM unificada en Apple Silicon mediante streaming de PLE desde SSD, lo que permite usar un MoE de 35B en equipos donde no cabría en memoria.
- Evaluación académica de opción múltiple: el modo `--auto-gear` enruta preguntas por dificultad y eleva MMLU-570 de 78,60% a 87,02% en la pila completa, útil para experimentos reproducibles de evaluación con permutación de opciones.
- Investigación sobre cuantización extrema: el repositorio publica ablaciones acumulativas de 6 etapas (figuras `mmlu_3gear_a_ablation.png`, `b_rescue.png`, `c_domains.png`) que sirven como referencia para estudiar el efecto de cuantización 4/3/2 bits con rotación Hadamard y destilación KL.
- Estudio de decodificación especulativa: la cabeza MTP de 3 bits y el rollback GDN exacto permiten medir aceptación de borradores (87,19% con n_max=1, 78,27% con n_max=2) en un caso real de MoE cuantizado.
- Experimentos de abliteration y seguridad: la compuerta residual de la capa 19 y la tasa de rechazo medida (9,38%) permiten analizar el compromiso entre supresión de rechazo y utilidad en modelos MoE.
- Procesamiento de texto en chino tradicional con restricción léxica: `--tw-lock` aplica una máscara sobre 27.835 tokens simplificados con 0% de fuga medida, útil en flujos que exigen variante tradicional estricta.
- Prototipado de pipelines de inferencia personalizados: los scripts incluidos (`run_speed_d3_v2.py`, `smart_solver_mlx.py`, `mtp_model.py`) sirven como base para integrar streaming SSD, Hadamard y MTP en otras variantes del mismo modelo base.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en Apple M4 Pro con 64 GB de RAM unificada:

| Metrica | PTQ compacto (pre-destilado) | Profesor P0 Speed-D3 v2 (20,65 GB) | Pila completa Speed-D3 v2 (este repo) |
|---|---:|---:|---:|
| Disco / payload del modelo | 15,85 GB | 20,65 GB | 15,85 GB |
| RAM activa MLX | 15,417 GB | 20,652 GB | 15,445 GB (15,830 GB con MTP) |
| RSS del proceso | 15,678 GB | no disponible | 16,112 GB |
| Perplejidad WikiText-2 (20c) | 8,7301 | 7,4769 | 7,5803 (p=6,29e-10 vs PTQ; p=0,427 vs P0) |
| KL frente al profesor P0 | 0,40609 | 0,00000 | 0,31788 (-0,08821) |
| MMLU-STEM (200) | 71,5% | 70,5% | 75,0% (150/200) |
| ARC-Challenge (200) | 88,0% | 95,5% | 95,0% (190/200) |
| MC-400 combinado | 79,75% | 83,00% | 85,00% (p=1,91e-03 vs PTQ; p=0,302 vs P0) |

Velocidad de decodificación especulativa (suite diversa de 10 prompts, `max_tokens=256`):

| Configuracion | Tokens/s | Factor | Aceptacion | Tokens/paso | Verificacion greedy |
|---|---:|---:|---:|---:|---|
| n_max = 0 (sin MTP) | 36,41 | 1,000x | no aplica | no aplica | no aplica |
| n_max = 1 (MTP 3 bits) | 45,90 | 1,261x | 87,19% | 1,867 | sin perdida (10/10) |
| n_max = 2 (MTP 3 bits) | 50,04 | 1,374x | 78,27% | 2,553 | sin perdida (10/10) |

Otras cifras reportadas: MTP adaptativo con rollback GDN exacto lleva la decodificación greedy sin pérdida de 48,0 a 63,0 tok/s (+31%, hasta 65,8 tok/s); el solucionador `--auto-gear` eleva MMLU-570 en MLX v2 de 78,60% a 87,02% (+8,42 pp, p < 1e-6; STEM 76,1% → 91,1%; Hard-8 STEM 62,5% → 92,5%); en GGUF v2, la permutación cíclica de 4 opciones sube MMLU-570 de 75,09% a 81,23% (+6,14 pp, 0,68 s/pregunta) y el escalado a CoT y modo think en el 6,3% de ítems disputados llega a 88,95% (+13,86 pp, McNemar exacto p < 1e-6; Hard-8 STEM 57,5% → 93,8%).

## Requisitos de hardware

- VRAM/RAM: 15,445 GB de RAM activa MLX (15,830 GB con MTP); RSS del proceso 16,112 GB. Diseñado para mantenerse por debajo de 16 GB.
- Almacenamiento: 15,8 GB del repositorio más unos 41 GB adicionales de los 11 shards BF16 de PLE en SSD (0 GB de RAM durante la inferencia).
- GPU recomendadas: Apple Silicon con memoria unificada; todas las mediciones publicadas son en Apple M4 Pro de 64 GB. No hay datos para A100, H100 ni RTX 4090, y el formato MLX no es compatible con CUDA sin conversión.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 16 GB de memoria unificada según el diseño declarado; no se documentan pruebas en GPUs NVIDIA de consumo.
- Opciones de despliegue: exclusivamente los scripts incluidos en el repositorio (`run_speed_d3_v2.py`, `smart_solver_mlx.py`, `mtp_model.py`); la model card advierte de que no se cargue con `mlx_lm.load()` estándar por el streaming SSD de PLE, las transformadas Hadamard Block-128, `DenseLoRAWrapper` y la MTP nativa de 3 bits. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 36,41 tok/s sin MTP; 45,90 tok/s con n_max=1; 50,04 tok/s con n_max=2; hasta 63,0-65,8 tok/s con MTP adaptativo y rollback GDN exacto, todo medido en M4 Pro de 64 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX (este) | 35B totales / 3B activos (no verificado) | no disponible | MMLU-570 MLX v2 87,02% con `--auto-gear`; MC-400 85,00%; WikiText-2 PPL 7,5803 | no disponible | Hugging Face, 112 descargas, 0 likes |
| Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-MLX (modelo base) | 35B totales / 3B activos (no verificado) | no disponible | no disponible en esta ficha | no disponible | Hugging Face (referenciado como base_model) |
| Qwen4-35B-A3B oficial (Qwen/Qwen4-35B-A3B) | 35B totales / 3B activos (no verificado) | no disponible | no disponible en esta ficha | no disponible | Hugging Face (fuente de los 11 shards BF16 de PLE) |
| Speed-D3 v2 P0 Teacher (20,65 GB) | 35B totales / 3B activos (no verificado) | no disponible | MC-400 83,00%; ARC-Challenge 95,5%; MMLU-STEM 70,5% | no disponible | Variante interna del mismo autor |

No se dispone de datos suficientes para comparar con alternativas de otros autores de la misma categoría (MoE de 35B con 3B activos o cuantizaciones MLX de menos de 16 GB); se indica "no disponible".

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse el uso comercial ni las obligaciones de atribución; hay que consultar la licencia del modelo base Qwen4-35B-A3B antes de cualquier despliegue.
- El recuento de parámetros del nombre (35B/3B) no está verificado por el autor, que advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir de él.
- No es un modelo autónomo: requiere descargar aparte unos 41 GB de shards BF16 de PLE desde el repositorio oficial de Qwen y ejecutar scripts propios; `mlx_lm.load()` estándar no funciona.
- Formato MLX: sin soporte documentado en CUDA, vLLM, llama.cpp, Ollama o TGI; el despliegue en producción fuera de Apple Silicon exigiría conversión no documentada.
- Variante abliterated/uncensored: la tasa de rechazo baja a 3/32 (9,38%) en prompts dañinos, lo que implica menor protección frente a contenido sensible y mayor riesgo en despliegues públicos sin filtros adicionales.
- La cuantización 2 bits en las capas 10-29 y el streaming de PLE desde SSD introducen dependencia de latencia de disco; no se publican mediciones con SSD lentos ni con memoria unificada inferior a 16 GB.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de calibración; los benchmarks disponibles son de opción múltiple (MMLU, ARC) y perplejidad, no de generación abierta.
- Idiomas no declarados: solo se documenta el bloqueo opcional de chino tradicional (`--tw-lock`), sin cobertura multilingüe verificada.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- El modo `--auto-gear` mejora MMLU pero implica hasta tres marchas de cómputo con CoT y razonamiento extendido en ítems disputados; el coste de latencia de esas marchas no se detalla más allá de 0,68 s/pregunta en la variante GGUF v2.
- Proyecto con 112 descargas y 0 likes: sin validación comunitaria ni mantenimiento demostrado más allá de la actualización del 14 de diciembre de 2026.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX
- Modelo base declarado: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-MLX
- Colección de la familia Speed-D3: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-spe (enlace truncado en la model card; no se dispone de la URL completa)
- Modelo oficial fuente de los shards PLE: Qwen/Qwen4-35B-A3B (referenciado en la model card; URL completa no disponible)
- Script de ejecución incluido en el repo: `./run_speed_d3_v2.py` (relativo al repositorio)
- Módulos incluidos: `smart_solver_mlx.py`, `mtp_model.py` (relativos al repositorio)
- Figuras de ablación incluidas: `assets/mmlu_3gear_a_ablation.png`, `assets/mmlu_3gear_b_rescue.png`, `assets/mmlu_3gear_c_domains.png` (relativas al repositorio)
- No se han encontrado papers, blogs ni demos externos en la información disponible.
