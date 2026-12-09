# AwakeningOS/meja

## Resumen

MeJA (Metameric Jacobian Co-Evolution) es un método de post-entrenamiento para modelos de lenguaje grandes que permite adaptar todas las proyecciones lineales internas de un modelo preentrenado durante 12.000–20.000 pasos utilizando únicamente pases forward en modo inferencia, sin retropropagación (`.backward()`), sin autodiferenciación en modo forward (JVP), sin adaptadores LoRA en tiempo de inferencia y, según el autor, sin degradación por "impuesto de alineación". Lo desarrolla Yusuke Maeda (AwakeningOS) y se aplica sobre el modelo base openbmb/MiniCPM5-1B-Base.

La innovación central es el uso de controladores recurrentes descentralizados llamados `CentipedeGanglion`, de solo 440 parámetros (~1,8 KB en FP32), uno por cada una de las 168 matrices de proyección en las 24 capas del modelo base. Estos controladores se co-evolucionan online en fragmentos de 8 pasos junto con retropropagaciones jacobianas híbridas locales-globales, inspiradas en la locomoción segmental descentralizada de robots multípedos.

El repositorio aloja los preprints en inglés y japonés, el motor MeJA, listas blancas de streams de entrenamiento (`OMNI_ELITE_12K` / `20K`) y 81 JSON de evaluación de la suite Unified V15. Es relevante para investigadores interesados en optimización sin retropropagación, aprendizaje continuo y métodos de post-entrenamiento que preserven las capacidades del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (base: MiniCPM5-1B-Base) con controladores recurrentes descentralizados `CentipedeGanglion` (440 parámetros compartidos) sobre 168 matrices de proyección en 24 capas |
| Parametros totales | ~1B (modelo base) + 440 parámetros del controlador compartido |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | pytorch (repo de 0.0 GB; pesos no publicados en el repositorio de Hugging Face) |

## Arquitectura y entrenamiento

MeJA opera sobre la arquitectura del modelo base MiniCPM5-1B-Base, un transformer causal con atención GQA causal y RoPE, y MLPs SwiGLU. El método no modifica la arquitectura, sino que adapta las 168 matrices de proyección internas (`q/k/v_proj`, `gate/up_proj`, etc.) mediante un esquema de cuatro olas de actualización: tres sondas de exploración de rango 1 ortonormalizadas por QR (que actualizan 48 sustitutos jacobianos de anclaje residual `B_a ∈ R^{d×128}` mediante regresión de Cholesky regularizada en FP64) y una ola de descenso físico de rango 16 que combina la ruta identidad residual exacta (`I_d + B_ℓ`) con retropropagaciones jacobianas transpuestas intra-bloque en forma cerrada.

El entrenamiento se realiza en fragmentos de 8 pasos con repetición on-policy mediante `FusedFactorBank`, que cachea factores de paso sin escalar y reduce la repetición de pesos terminales de 8 pasos a un único `addmm` fusionado por matriz para todos los candidatos de OpenAI-ES (2P = 16–24), con una discrepancia frente a re-rollouts no lineales completos de |ΔNLL| < 10⁻⁵. Se emplean dos mecanismos de estabilidad: ortogonalización de la media de entrada en todas las olas (proyección de `μ̂_{x,m}` fuera de los factores derechos, verificada a ≤ 3,1×10⁻⁸) para eliminar la deriva de sesgo de anisotropía, y homeostasis KL de dos niveles que bloquea 96 tokens de continuación multi-dominio al paso 0 (`outer_kl_max = 0.040`) mientras avanza hasta 96 tokens de frontera de decisión mediante una ventana proximal rodante (`dec_anchor_ema = 0.035`). Los datos de entrenamiento son streams de 29 fuentes curados por rúbrica `gemini-decision-1` y decontaminados por 13-gramas, con una media de 0,96 épocas (`OMNI_ELITE_12K`) y 1,01 épocas (`OMNI_ELITE_20K`).

## Capacidades

- Generación de texto y razonamiento general heredados del modelo base MiniCPM5-1B-Base.
- Razonamiento aritmético con cadena de pensamiento (evaluado en GSM8K).
- Generación de código en Python (evaluado en tareas de código dentro de la suite Unified V15).
- Conocimiento general y respuesta a preguntas (MMLU, BoolQ, LAMBADA).
- Capacidades multilingües limitadas a inglés y japonés.
- Adaptación continua online sin retropropagación sobre las proyecciones internas del modelo.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Investigación en optimización sin retropropagación: MeJA sirve como banco de pruebas reproducible para estudiar si un LLM preentrenado puede adaptarse durante miles de pasos usando solo pases forward, con código y 81 checkpoints auditados disponibles en el repositorio.
- Aprendizaje continuo con preservación de capacidades: la homeostasis KL de dos niveles y el bloqueo de tokens de continuación permiten adaptar el modelo a nuevos dominios sin erosionar la distribución base, útil en escenarios de despliegue que requieren actualización incremental.
- Post-entrenamiento en hardware de consumo: el método cabe en una única GPU de 24 GB con un pico de VRAM reservada de 12,50–12,55 GB, lo que permite a investigadores sin clústeres reproducir experimentos de post-entrenamiento a escala de 1B.
- Estudio del "impuesto de alineación": la comparación con el `Instruct` oficial (que degrada perplejidad WikiText-103 de 14,02 a 24,08 y colapsa LAMBADA) ofrece un caso concreto para analizar el coste de alinear modelos pequeños.
- Evaluación de controladores neuronales compactos: los `CentipedeGanglion` de 440 parámetros compartidos entre 168 matrices son un caso de estudio para políticas recurrentes de bajo recuento de parámetros en optimización de LLMs.
- Reproducibilidad de resultados negativos: el repositorio incluye todas las series experimentales, incluidas ablaciones fallidas, útil para investigadores que quieran evitar repetir enfoques que no funcionaron.

## Benchmarks y rendimiento

La información proporcionada menciona la suite Unified V15 (38.692 ítems en 10 tareas más 252.303 tokens de WikiText-103) y algunos resultados parciales del `Instruct` oficial, pero no presenta una tabla completa de resultados de MeJA frente a alternativas. Los datos citados son:

| Modelo / configuración | MMLU | GSM8K | WikiText-103 (perplejidad) | LAMBADA |
|---|---|---|---|---|
| `Instruct` oficial (backprop) | 53,17% | 43,00% | 14,02 → 24,08 (degradación) | colapso (valor truncado en la información) |
| MeJA (V15) | no disponible en la información | no disponible en la información | no disponible en la información | no disponible en la información |

No se han publicado en la información disponible resultados numéricos completos de MeJA en MMLU, GSM8K, HumanEval ni otras tareas estándar. El autor afirma una reversión del impuesto de alineación sin degradación, pero los valores concretos no están incluidos en el extracto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el post-entrenamiento MeJA reporta un pico de VRAM reservada de 12,50–12,55 GB en una GPU de consumo de 24 GB.
- GPU recomendadas: una GPU de 24 GB (por ejemplo, RTX 4090) es suficiente para el pipeline de post-entrenamiento descrito; no se especifican requisitos para inferencia del modelo resultante.
- Cabe en GPU de consumo: sí, según el autor, en una GPU de 24 GB para el proceso de entrenamiento.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la librería declarada es PyTorch y el repositorio tiene 0.0 GB, por lo que los pesos no están publicados en Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MeJA (sobre MiniCPM5-1B-Base) | ~1B + 440p controlador | no disponible | Post-entrenamiento forward-only con controladores descentralizados | apache-2.0 | Repositorio de código y preprints; pesos no publicados |
| MiniCPM5-1B-Base | ~1B | no disponible | Transformer causal preentrenado | no disponible en la información | Hugging Face (openbmb) |
| `Instruct` oficial de MiniCPM5-1B | ~1B | no disponible | Post-entrenamiento con retropropagación | no disponible en la información | no disponible en la información |

No se dispone de datos de benchmarks comparativos completos entre MeJA y estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio de Hugging Face tiene un tamaño de 0.0 GB y la model card declara `inference: false`; los pesos del modelo adaptado no parecen estar publicados, solo el código y los artefactos de reproducibilidad.
- El pipeline de Hugging Face es "no disponible", lo que impide el uso directo con la librería `transformers` sin trabajo adicional.
- Solo se declaran los idiomas inglés y japonés; no hay evidencia de capacidades en castellano.
- Los resultados de benchmarks completos no están incluidos en la información disponible; las afirmaciones de reversión del impuesto de alineación no pueden verificarse con los datos del extracto.
- El método depende de streams de entrenamiento curados por rúbrica (`gemini-decision-1`) y decontaminados por 13-gramas, lo que introduce dependencia de un proceso de curación propietario y difícil de replicar exactamente.
- Riesgo de alucinación y sesgos: no documentados específicamente en la información disponible; heredados en parte del modelo base MiniCPM5-1B-Base.
- Aunque la licencia es apache-2.0, conviene verificar las condiciones del modelo base openbmb/MiniCPM5-1B-Base antes de uso comercial.
- El método está en fase de preprint (alphaXiv/Zenodo) y no se ha validado de forma independiente según la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/AwakeningOS/meja
- Paper (alphaXiv): https://www.alphaxiv.org/abs/2612.metameric-jacobian-co-evolution-meja
- DOI permanente (Zenodo): https://doi.org/10.5281/zenodo.24991661
- Código y reproducibilidad (GitHub): https://github.com/AwakeningOS/meja
- Preprint en inglés (PDF): `paper/main.pdf` (dentro del repositorio)
- Preprint en inglés (Markdown): `paper/paper_en.md`
- Preprint en inglés (LaTeX): `paper/main.tex`
- Preprint en japonés (PDF): `paper/draft_ja.pdf`
- Preprint en japonés (Markdown): `paper/draft_ja.md`
- Ledger de 81 checkpoints V15: `docs/MASTER_BENCHMARK_LEDGER.md`
- Auditoría SHA-256 y 13-gramas: `docs/REPRODUCIBILITY_AND_CODE_AUDIT.md`
- Linaje: controlador DWC v2.1: https://huggingface.co/AwakeningOS/dwc-v2.1-controller (DOI: https://doi.org/10.5281/zenodo.24789757)
- Linaje: post-entrenamiento jacobiano online FJPT: https://huggingface.co/AwakeningOS/fjpt (DOI: https://doi.org/10.5281/zenodo.24811498)
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B-Base
