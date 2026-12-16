# Emergent-Knowledge/kestrel

## Resumen

Kestrel es un modelo de lenguaje base en ingles de 98,6 millones de parametros desarrollado por Emergent-Knowledge y entrenado desde cero sobre 110.000 millones de tokens brutos (43.890 millones de posiciones forward) en una unica GPU RTX PRO 6000 Blackwell. Es el primer checkpoint a escala completa tras Kestrel Preview (7.850 millones de tokens) y combina un backbone hibrido recurrente, memoria n-gram tensorizada y entrenamiento con token-superposition decayente.

El modelo emplea una arquitectura de 24 capas que alterna en proporcion 3:1 entre Gated DeltaNet-2 (18 capas recurrentes) y Grouped-Query Attention (6 capas), con atencion residual por bloques y embeddings TN-gram de ordenes 2 a 5 insertados antes de las capas 2 y 18. Su ventana de contexto es de 2.048 tokens y el tokenizador BPE cubre 4.100 tokens.

Su relevancia radica en explorar hasta donde puede llevarse un modelo por debajo de 100 millones de parametros con tecnicas de entrenamiento y arquitectura cuidadosamente disenadas, sirviendo como base para experimentos de fine-tuning y estudio de arquitecturas sample-efficient. Se distribuye bajo licencia Apache-2.0 y se exporta en PyTorch plano, ejecutable sin extensiones CUDA personalizadas en GPU, Apple Silicon o CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas, alternancia 3:1 entre Gated DeltaNet-2 (18 capas) y Grouped-Query Attention (6 capas), con Block Attention Residuals y TN-gram |
| Parametros totales | 98.631.096 (embeddings de entrada y salida atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch, requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

Kestrel (`KestrelForCausalLM`) tiene 24 capas con hidden size 576. El backbone alterna 3:1 entre Gated DeltaNet-2 (18 capas, 4 cabezas de 128) y Grouped-Query Attention (6 capas, 9 cabezas query y 3 key-value de 64, con RoPE, QK-norm y value residual mixing). El feed-forward usa SwiGLU con tamano intermedio 1.088. Los residuales emplean Block Attention Residuals agrupados en 8 bloques de 3 capas. La memoria TN-gram tensorizada cubre ordenes 2, 3, 4 y 5 con rango CP 224 y se inserta antes de las capas 2 y 18. El tokenizador BPE tiene 4.100 tokens (4.160 con padding).

El entrenamiento se ejecuto en 142.011 pasos sobre una unica RTX PRO 6000 Blackwell en dos fases. La primera, de 91.148 pasos, aplico Decaying Token-Superposition Training (90.000 millones de tokens brutos / 23.890 millones de posiciones forward) sobre `OptimalScale/ClimbMix` globalmente mezclado, reduciendo el tamano de bolsa de 7 a 2 en etapas de 15.000 millones de tokens, con warmup lineal de 1.000 pasos y TN-gram desactivado (`tn_scale = 0.0`). La segunda fase, de 50.863 pasos (20.000 millones de tokens), uso next-token prediction estandar y cooldown 1 - sqrt(t) con batch `192 x 2.048` sobre una mezcla de 18 fuentes descontaminada a 16-gram (web, libros de texto, Q&A, matematicas, ciencia y aritmetica procedural), activando TN-gram de 0.0 a 1.0 en los primeros 1.000 pasos. La optimizacion uso MuonEq-R (lr pico 0.01, weight decay 0.05) en pesos 2-D y AdamW (lr pico 3e-3) en embeddings, normas, convoluciones y factores de memoria.

## Capacidades

- Generacion de texto autoregresiva en ingles con ventana de contexto de 2.048 tokens.
- Razonamiento estructurado y recuperacion de informacion, areas donde el autor reporta que los hibridos recurrentes destacan.
- Aritmetica y razonamiento matematico basico (evaluado en ArithMark-3 y ArithMark-4).
- Modelo base preentrenado: no incluye chat template ni alineamiento RLHF/DPO, por lo que no esta optimizado para instrucciones sin fine-tuning previo.
- No dispone de soporte documentado de tool calling, function calling, agentes, vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- **Investigacion de arquitecturas hibridas**: Kestrel sirve como banco de pruebas reproducible para comparar Gated DeltaNet-2 frente a GQA en regimenes de bajo parametraje, dado que el codigo y la receta de entrenamiento son publicos.
- **Fine-tuning experimental en dominios concretos**: con 98,6 millones de parametros y licencia Apache-2.0, es viable reentrenar el modelo completo en una sola GPU consumer para tareas de clasificacion, generacion de texto especializado o completado de dominio.
- **Prototipado de asistentes de texto en ingles**: su tamano permite desplegarlo en entornos con recursos limitados (CPU o Apple Silicon) para validar flujos de generacion antes de migrar a modelos mayores.
- **Evaluacion de tecnicas de memoria n-gram**: los embeddings TN-gram insertados en capas concretas permiten estudiar el impacto de memoria n-gram tensorizada en tareas de recuperacion y preguntas factuales.
- **Educacion y docencia**: el modelo cabe en memoria en cualquier portatil y se ejecuta sin extensiones CUDA, lo que facilita demostraciones de entrenamiento e inferencia en cursos de machine learning.
- **Generacion de datos sinteticos en ingles**: puede emplearse como generador de completados para aumentar datasets de dominio en pipelines de destilacion o preentrenamiento.

## Benchmarks y rendimiento

Evaluacion zero-shot (`limit=None`) en el suite de Open SLM Leaderboard (`lm-eval`, `acc_norm` en ARC, HellaSwag y PIQA; scoring oficial de log-likelihood de continuacion en ArithMark-3):

| Benchmark | Kestrel (98,6M, 110,0B raw) |
|---|---:|
| ARC-Easy | 56,57% |
| ARC-Challenge | 28,75% |
| HellaSwag | 42,00% |
| PIQA | 66,54% |
| ArithMark-3 | 41,80% |
| Intelligence Index (3-bench) | 26,43 |
| Intelligence Index (legacy AM-3 weighted) | 25,71 |

La perdida NLL de validacion held-out se situa en 1,987. Frente a Kestrel Preview (7.850 millones de tokens), el escalado al schedule completo de 110.000 millones de tokens mejora HellaSwag en +7,5 puntos y ARC-Easy en +4,0 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp32 (98,6M parametros) y menos de 0,2 GB en fp16/bf16; el repo completo ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo fue entrenado en una RTX PRO 6000 Blackwell, pero la inferencia cabe en GPUs consumer de gama baja (GTX 1050, RTX 3060, etc.).
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, y tambien en Apple Silicon y CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (soporte oficial); el autor no documenta integracion con vLLM, llama.cpp, Ollama ni TGI, y el codigo personalizado puede requerir adaptaciones para esos runners.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kestrel | 98,6M | 2.048 | Apache-2.0 | Hibrido Gated DeltaNet-2 + GQA, TN-gram, solo ingles, base |
| Kestrel Preview | no disponible (mismo backbone) | no disponible | Apache-2.0 | Checkpoint intermedio con 7,85B tokens; HellaSwag 34,5% aprox. (7,5 puntos menos) |
| Alternativas de ~100M (p. ej. modelos SLM de la Open SLM Leaderboard) | ~100M | variable | variable | No se dispone de datos comparativos detallados en la informacion proporcionada |

No se han publicado en la informacion disponible comparativas directas con modelos de terceros de tamano equivalente.

## Limitaciones y advertencias

- Modelo base sin alineamiento: no sigue instrucciones de forma fiable sin fine-tuning; no existe chat template.
- Conocimiento del mundo limitado: el propio autor reconoce que el conocimiento de sentido comun requiere "paciencia y tokens" a esta escala, con ARC-Challenge en 28,75%.
- Solo ingles: no hay soporte multilingue documentado.
- Ventana de contexto corta (2.048 tokens), insuficiente para tareas de contexto largo.
- Riesgo de alucinacion inherente a un modelo base de 98,6M parametros entrenado sobre datos web.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar el codigo antes de desplegarlo en produccion.
- No esta documentado el soporte en runners de inferencia estandar (vLLM, llama.cpp, Ollama) para el codigo personalizado.
- Sesgos: no se documentan analisis de sesgo en la model card; al entrenarse sobre corpus web en ingles, es esperable que herede sesgos de esas fuentes.
- Uso comercial: la licencia Apache-2.0 lo permite, pero el modelo base no es apto para produccion sin fine-tuning y evaluacion previos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Emergent-Knowledge/kestrel
- Kestrel Preview: https://huggingface.co/Emergent-Knowledge/kestrel-preview
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Gated DeltaNet-2: arXiv:2605.22791
- Attention Residuals: arXiv:2603.15031
- TN-gram: arXiv:2606.08347
- Token-Superposition Training: arXiv:2605.06546
- MuonEq: arXiv:2603.28254
