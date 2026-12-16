# AEON-7/Inkling-Mythic-Create

## Resumen

Inkling-Mythic-Create (v5.2) es un ajuste fino (post-entrenamiento) del modelo base thinkingmachines/Inkling-2-Mini, desarrollado por AEON-7 (ÆON FORGE). Se trata de un transformer MoE con arquitectura de capas en bucle (looped transformer): 24 capas de decodificador, de las cuales las 12 centrales comparten pesos y se ejecutan tres veces, lo que da 48 aplicaciones de capa efectivas, con enrutamiento MoE de 8 sobre 128 expertos, atención híbrida local/global y un ViT nativo.

El modelo fue entrenado para la White Circle HALO Competition (pista de post-entrenamiento ft-inkling) mediante un pipeline lineal: SFT por etapas (P1-P3), SMPO (optimización de preferencias sin referencia) y GRPO offline anclado en v4. Todas las etapas emplean LoRA solo sobre las proyecciones de atención (r=16, alpha=32), fusionadas en los pesos, de modo que el repositorio contiene un modelo completo servible y no un adaptador.

Su relevancia radica en que, partiendo de un modelo base con 26.400 millones de parámetros totales y unos 5.400 millones activos, consigue mejoras muy marcadas en tareas estructuradas de salida directa (SVG, SQL, tool calling, HTML5 interactivo) sin tocar los expertos MoE ni el ViT congelados, y con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle (looped transformer), atención híbrida local/global y ViT nativo |
| Parametros totales | 26,4B (según model card del base) |
| Parametros activos | ~5,4B (MoE, 8 de 128 expertos) |
| Longitud de contexto | No disponible de forma explícita; la evaluación se realizó con `--max-model-len 20480` y entrenamiento hasta 16384 |
| Tipos de cuantizacion | Expertos MoE en MXFP8/NVFP4 (congelados); no se documentan otras cuantizaciones del checkpoint |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini consta de 24 capas de decodificador; las 12 centrales comparten pesos y se aplican tres veces (48 aplicaciones de capa), con enrutamiento MoE de 8 sobre 128 expertos, atención híbrida local/global y un ViT nativo. El post-entrenamiento de Inkling-Mythic-Create modifica únicamente las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `relative_position_bias`, `o_proj`) en las 24 capas, es decir, 120 tensores, con una norma relativa media de delta frente al modelo stock de 0,0089. La estructura de capas en bucle, el router, los expertos MoE congelados en NVFP4/MXFP8, las normas, los embeddings y el ViT nativo no se entrenan; la auditoría de fusión confirmó exactamente 120 tensores modificados y 0 diferencias en 129 tensores no objetivo muestreados.

El pipeline de entrenamiento fue lineal y por etapas: SFT escalonado (P1 con longitud máxima 8192, lr 5e-5, 440 pasos; P2 con 16384, lr 2,5e-5, 92 pasos; P3 con 16384 en formato largo, lr 1,5e-5, 72 pasos; coseno, packing, pérdida solo en completions, semilla 42), seguido de SMPO sobre 2556 pares (JSON sin vallas frente a JSON con vallas, conciso frente a bucle/padding/truncado, matemáticas/física/simulación verificadas frente a fallidas; beta 1,0, target_margin 0,4, lr 2e-5 coseno, 313 pasos) y, finalmente, GRPO offline anclado en v4 con 279 grupos y 1116 secuencias pre-puntuadas por verificadores (CadQuery, HTML5 creativo, física, matemáticas e IFEval), `advantage_method: quantile_norm`, `kl_beta: 0,08`, lr 5e-6 coseno, `max_completion_length` 12288, pérdida de entrenamiento 0,0047 y KL frente a v4 por debajo de ~0,0025 por paso. El entrenamiento se ejecutó en 1x NVIDIA H200 con el framework Halo (imagen `halo:hopper-1.3.0`, semilla 42).

## Capacidades

- Generación de texto y razonamiento en inglés, con modo directo sin bloque de pensamiento (`reasoning_effort=0`).
- Generación de laboratorios y juegos interactivos HTML5 autocontenidos.
- Generación de diagramas SVG directos.
- Llamadas a herramientas en JSON estructurado sin vallas (bare JSON tool calls).
- Consultas SQL, expresiones regulares y extracción de datos estructurados.
- Razonamiento matemático y de física con verificación.
- Capacidad multimodal de entrada imagen-texto (hereda el ViT nativo del base, aunque congelado).
- Modo de razonamiento configurable mediante `reasoning_effort`.
- Capacidad de generación de código CadQuery (limitada; ver limitaciones).

## Casos de uso

- Generación de dashboards científicos interactivos: el modelo produce HTML5 autocontenido con verificadores reales (headless Chrome con teclado y ratón), adecuado para prototipado rápido de laboratorios educativos.
- Diagramas SVG directos: con `reasoning_effort=0` y límite de 2k tokens, genera SVG válidos sin bloque de pensamiento, útil en pipelines de documentación técnica automatizada.
- Data extraction y SQL: genera consultas SQL, regex y extracciones estructuradas en JSON sin vallas, integrable en pipelines ETL y agentes de datos.
- Tool calling en agentes: emite llamadas a herramientas en JSON limpio, adecuado para orquestación multi-paso en frameworks de agentes.
- Juegos HTML5 jugables: genera juegos autocontenidos con controles verificables, útil para demos interactivas y prototipos de producto.
- Asistente conversacional en inglés con modo directo: para respuestas rápidas sin razonamiento extendido cuando la latencia importa.
- Evaluación de investigación en post-entrenamiento: artefacto de competición con receta reproducible (SFT + SMPO + GRPO) y datos de evaluación congelados.

## Benchmarks y rendimiento

Evaluación B1-B5 con 190 prompts nuevos por semilla (semillas 2001-2003, 570 ejecuciones por modelo), verificadores deterministas, generación con vLLM v0.35.0 en H200, `--max-model-len 20480`, T 0,6 / top_p 0,95:

| Bloque | Tamaño | Stock | v5.2 | Delta pts [IC 95%] | W/L/T |
|---|---|---:|---:|---|---|
| Interactive Science Dashboards | 40 prompts, effort 0,9, 16k | 66,7% | 78,3% | +11,6 [+2,5, +20,8] | 16/5/19 |
| Direct SVG Diagrams | 40 prompts, effort 0, 2k | 0,0% | 65,0% | +65,0 [+55,0, +75,0] | 36/0/4 |
| Direct Data: SQL, Regex & Extraction | 40 prompts, effort 0, 2k | 0,0% | 88,3% | +88,3 [+78,3, +96,7] | 36/0/4 |
| Unseen Tool Calling | 40 prompts, effort 0, 2k | 0,0% | 70,8% | +70,8 [+56,7, +83,3] | 31/0/9 |
| Playable HTML5 Games + Control Checks | 30 prompts, effort 0,9, 16k | 50,0% | 73,3% | +23,3 [+11,1, +35,6] | 17/2/11 |
| **Pooled B1-B5** | 190 prompts, 570 runs/modelo | **21,9%** | **75,3%** | **+53,4 [+47,0, +59,6]** | 136/7/47 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 158,5 GB y el modelo tiene 26,4B parámetros totales con expertos en MXFP8/NVFP4, por lo que la inferencia en precisión nativa requiere GPUs de centro de datos.
- GPU recomendadas: NVIDIA H200 (usada en el entrenamiento y la evaluación); presumiblemente H100/A100 de 80 GB o superiores para inferencia en precisión nativa.
- GPU de consumo: no disponible; el tamaño del repositorio y el formato de expertos sugieren que no cabe en GPUs de consumo sin cuantización adicional no documentada.
- Despliegue: vLLM (v0.35.0 documentado en la evaluación, con `--max-model-len 20480`); compatible con transformers. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-Mythic-Create v5.2 | 26,4B totales / ~5,4B activos | No disponible (eval a 20480) | Apache-2.0 | Hugging Face (151 descargas) |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B totales / ~5,4B activos | No disponible | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan capacidades multilingües.
- No es un modelo de CAD: el autor lo indica explícitamente, pese a incluir CadQuery en los datos de entrenamiento.
- Artefacto de investigación y competición; no está validado para producción general.
- Riesgo de alucinación en tareas fuera del dominio entrenado (SVG, HTML5, SQL, tool calling, matemáticas).
- Los expertos MoE, el ViT y las normas están congelados; las capacidades heredadas del base no se han reforzado.
- El modo `reasoning_effort=0` exige que el modelo no emita bloque de pensamiento; los resultados de evaluación solo cuentan si se obedece esa restricción.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base también es Apache-2.0, por lo que las obligaciones de atribución aplican.
- Repositorio de 158,5 GB: el almacenamiento y el ancho de banda de descarga son considerables.
- Solo 151 descargas y 1 like en el momento de la consulta: comunidad muy reducida, sin validación externa extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AEON-7/Inkling-Mythic-Create
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Writeup (HF Space): https://huggingface.co/spaces/AEON-7/inkling-mythic-create-halo
- Código, receta y evaluación: https://github.com/AEON-7/halo/tree/submission-v5_2
- Dataset de entrenamiento: https://huggingface.co/datasets/AEON-7/Inkling-Mythic-Create-Data-v4
- Dataset de evaluación: https://huggingface.co/datasets/AEON-7/Inkling-Mythic-Create-Eval-v7
