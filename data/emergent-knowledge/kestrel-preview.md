# Emergent-Knowledge/kestrel-preview

## Resumen

Kestrel Preview es un modelo de lenguaje base en inglés de 98,6 millones de parámetros desarrollado por Emergent-Knowledge. Se trata de un checkpoint experimental y temprano de la arquitectura Kestrel, entrenado desde cero en una única ejecución de unas 8 horas sobre una sola GPU. Su propósito no es competir con modelos de gran escala, sino validar si una combinación de backbone híbrido recurrente (Gated DeltaNet-2 y atención GQA), memoria n-grama tensorizada (TN-gram) y entrenamiento con superposición de tokens (Token-Superposition) permite extraer más capacidad con un presupuesto de tokens reducido.

El modelo procesa 7,85 mil millones de tokens brutos (3,15 mil millones de posiciones forward) y emplea una ventana de contexto de 2.048 tokens con un tokenizador de 4.100 tokens. Está liberado bajo licencia Apache-2.0 y se distribuye en formato safetensors con código personalizado (`trust_remote_code=True`), ejecutable en CUDA, Apple Silicon o CPU sin kernels específicos. Su relevancia radica en que documenta de forma transparente una arquitectura híbrida emergente y sirve como referencia reproducible para investigación en modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer recurrente: 24 capas, 3:1 Gated DeltaNet-2 (18 capas) a Grouped-Query Attention (6 capas), con Attention Residuals y TN-gram |
| Parametros totales | 98.631.096 (embeddings de entrada y salida atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones precalculadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB) |

## Arquitectura y entrenamiento

El backbone consta de 24 capas con hidden size 576. Dieciocho capas emplean Gated DeltaNet-2 (4 cabezas × 128) y seis usan Grouped-Query Attention (9 cabezas de consulta y 3 de clave-valor × 64, con RoPE, QK-norm y value residual mixing). El feed-forward es SwiGLU con hidden size 1.088. Los residuales se organizan como Block Attention Residuals en 8 bloques de 3 capas. La memoria TN-gram añade embeddings n-grama tensorizados de órdenes 2, 3, 4 y 5 (rango CP 224), insertados antes de las capas 2 y 18.

El entrenamiento abarcó 12.000 pasos (`128 × 2.048`) en aproximadamente 8,1 horas sobre una RTX PRO 6000 Blackwell. Los pasos 0–2.999 ejecutaron una fase de Token-Superposition (`s = 7`, unos 5,50B tokens brutos de ClimbMix) con TN-gram desactivado; los pasos 3.000–11.999 usaron predicción estándar del siguiente token con decaimiento de learning rate `1 − √t` sobre una mezcla equilibrada y descontaminada (ClimbMix, FinePhrase, Cosmopedia v2, FineWeb-Edu, Dolmino Q&A y flashcards, WikiHow, Pretrain-Behaviors, FineMath-4+, OpenMathInstruct-2, Dolmino math, SciQ/QASC y aritmética procedural), con TN-gram incorporado gradualmente en 763 pasos. La optimización usó MuonEq-R (lr 0,01, weight decay 0,05) para pesos 2-D y AdamW (lr 3e-3) para embeddings, normas, convoluciones y factores de memoria.

## Capacidades

- Generación de texto en inglés con modelado autoregresivo estándar de siguiente token.
- Razonamiento básico y tareas de sentido común a nivel de modelo pequeño (ARC, HellaSwag, PIQA).
- Aritmética elemental y tareas matemáticas procedimentales (ArithMark-3).
- Capacidad de continuación y puntuación por log-verosimilitud.
- Modelo base: no incluye ajuste por instrucciones ni RLHF, por lo que no dispone de modo conversacional nativo.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta soporte multimodal (visión, audio) ni modo de razonamiento explícito.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Investigación en arquitecturas híbridas: sirve como punto de partida reproducible para estudiar el efecto de Gated DeltaNet-2, Attention Residuals y TN-gram frente a transformers convencionales del mismo tamaño.
- Prototipado de inferencia portable: al ejecutarse en CUDA, Apple Silicon o CPU sin kernels personalizados, permite validar pipelines de generación en entornos sin GPU dedicada.
- Experimentos de eficiencia en entrenamiento: su fase de Token-Superposition documentada permite reproducir y comparar estrategias de aprovechamiento de presupuesto de tokens.
- Evaluación comparativa en leaderboards de modelos pequeños: puede integrarse en suites como Open SLM Leaderboard para medir el impacto de sesgos inductivos híbridos.
- Generación de texto corto en inglés: continuación de fragmentos y tareas de completado con contexto de hasta 2.048 tokens en aplicaciones de bajo coste.
- Base para ajuste fino (fine-tuning): al ser un modelo base Apache-2.0 de 98,6M, es adecuado como inicialización para tareas específicas en inglés con recursos limitados.
- Docencia y divulgación: su tamaño reducido y código legible en PyTorch lo hacen útil para explicar mecanismos de atención híbrida y memoria n-grama.

## Benchmarks y rendimiento

Evaluación zero-shot en Open SLM Leaderboard (`lm-eval` 0.4.13, `acc_norm` en ARC, HellaSwag y PIQA; log-verosimilitud de continuación oficial en ArithMark-3):

| Benchmark | Kestrel Preview (98,6M, 7,85B brutos) |
|---|---:|
| ARC-Easy | 52,53% |
| ARC-Challenge | 26,11% |
| HellaSwag | 34,50% |
| PIQA | 63,76% |
| ArithMark-3 | 41,00% |
| Intelligence Index | 20,04 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,4–0,5 GB en fp32/bf16 por el tamaño del repo (0,4 GB); menor aún si se cuantiza a 8 o 4 bits.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM; el entrenamiento se realizó en una RTX PRO 6000 Blackwell, pero la inferencia es viable en GPUs consumer modestas.
- Cabe en GPU consumer: sí, en prácticamente cualquier RTX o equivalente; también en Apple Silicon y CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (soporte nativo documentado); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el autor cita a MinimaLabs/KLM-1.6 (Apache-2.0) como inspiración arquitectónica y fuente del tokenizador, pero no se ofrecen métricas comparativas.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kestrel Preview | 98,6M | 2.048 | Apache-2.0 | Hugging Face |
| MinimaLabs/KLM-1.6 | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Otros modelos pequeños comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un checkpoint experimental y temprano ("sketch"), no un modelo final; el propio autor advierte que el rendimiento en sentido común (HellaSwag 34,50%, PIQA 63,76%) requiere un horizonte de entrenamiento mucho mayor.
- Riesgo de alucinación elevado por el tamaño reducido y el bajo presupuesto de tokens (7,85B brutos).
- Contexto limitado a 2.048 tokens, insuficiente para tareas de contexto largo.
- Solo inglés; no hay soporte multilingüe documentado.
- Modelo base sin ajuste por instrucciones: no responde de forma fiable a prompts conversacionales ni a instrucciones complejas.
- Requiere `trust_remote_code=True` y código personalizado, lo que implica revisar el código antes de ejecutarlo en producción.
- Licencia Apache-2.0 permisiva para uso comercial, pero sin garantías de calidad para aplicaciones en producción.
- No se documentan soportes de tool calling, agentes ni multimodalidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Emergent-Knowledge/kestrel-preview
- Modelo completo Kestrel: https://huggingface.co/Emergent-Knowledge/kestrel
- Tokenizador y referencia arquitectónica MinimaLabs/KLM-1.6: https://huggingface.co/MinimaLabs/KLM-1.6
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Gated DeltaNet-2: arXiv:2605.22791
- Attention Residuals: arXiv:2603.15031
- TN-gram: arXiv:2606.08347
- Token-Superposition Training: arXiv:2605.06546
- MuonEq: arXiv:2603.28254
