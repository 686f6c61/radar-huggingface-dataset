# kadirTK0/Bilge-9B-base-1.58bit-BitDistill-Tequila

## Resumen
Bilge-9B-base-1.58bit-BitDistill-Tequila es un derivado ternario de BILGEM-AI/Bilge-9B-base, un modelo de lenguaje de tipo Qwen3ForCausalLM con 36 capas y ~9,03 mil millones de parametros, publicado por el usuario kadirTK0. El modelo aplica cuantizacion ternaria pura {-1, 0, +1} (1,58 bits por peso) sobre las 252 proyecciones lineales del transformer, empaquetando los pesos en formato de 2 bits (`uint8`, cuatro pesos por byte) y reduciendo el tamano del checkpoint a 4,57 GB frente a los 18,08 GB en BF16.

El entrenamiento combina BitDistill (con SubLN y destilacion de conocimiento de doble senal), la tecnica Tequila de ICLR 2026 (reactivacion de zona muerta y fusion offline de sesgos) y escalado ternario L2-optimal por grupos de 128. El modelo esta orientado a turco e ingles y su relevancia actual reside en la carrera por modelos de pesos ultrarrreducidos (1,58 bits) que buscan demuestra la viabilidad de inferencia de bajo coste con mancados de calidad aceptables.

La model card publica una progresion detallada de perplexidad y evaluaciones rapidas sobre 100 preguntas (Belebele-TR y Global-MMLU-TR), lo que permite evaluar la degradacion frente al modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only), 36 capas |
| Parametros totales | 3.206.444.032 (metadatos Hub); ~9,03B segun model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria pura {-1, 0, +1} (1,58 bits), pesos empaquetados en 2 bits uint8; activaciones W1.58A8 y W1.58A16; embed_tokens, lm_head y normas en BF16 |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-license-1.0 |
| Formato de pesos | safetensors (4,57 GB; repo 40,6 GB con checkpoint QAT en rama `qat-checkpoint`) |

## Arquitectura y entrenamiento
El modelo parte de BILGEM-AI/Bilge-9B-base, un transformer Qwen3ForCausalLM de 36 capas y ~9,03B parametros. La cuantizacion ternaria se aplica a las 252 proyecciones lineales del transformer (7,852B pesos), empaquetadas a 2 bits por peso en `uint8` con una distribucion de valores de -1 en 34,5%, 0 en 31,1% y +1 en 34,5%. Los embeddings, la cabeza lm_head y las capas de normalizacion permanecen en BF16. El escalado ternario emplea una estrategia L2-optimal por grupos de 128.

El entrenamiento utiliza BitDistill (SubLN + destilacion de conocimiento de doble senal) junto con la tecnica Tequila (deadzone reactivation y offline bias fusion), publicada en ICLR 2026. La model card documenta 700 pasos de QAT (~7,78M tokens procesados) con decremento sostenido de la perplexidad. Se almacena un checkpoint BF16 reanudable en la rama `qat-checkpoint` junto al script `resume_qat.py`. No se especifican detalles del dataset de destilacion ni uso de RLHF/DPO.

## Capacidades
- Generacion de texto en turco e ingles.
- Razonamiento basico y comprension lectora (evaluado via Belebele-TR y Global-MMLU-TR, con resultados modestos).
- Capacidad de conversacion multi-turno como modelo base (no ajustado con plantilla instruct).
- Soporte de inferencia con activaciones W1.58A8 (recomendado por la model card) y W1.58A16.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo think.
- Funciona con etiquetas think heredadas de la arquitectura Qwen3, aunque no se documenta su comportamiento.

## Casos de uso
- Investigacion en cuantizacion ternaria: el modelo sirve como referencia reproducible para comparar variantes de QAT y Post-Training Quantization sobre un modelo de ~9B.
- Inferencia en memoria reducida: permite desplegar un modelo de ~9B parametros en un checkpoint de 4,57 GB, viable en GPUs de consumo con cuantizacion adicional del resto de componentes.
- Estudio de destilacion de conocimiento: la rama `qat-checkpoint` y `resume_qat.py` permiten reproducir y continuar el proceso BitDistill sobre el modelo base.
- Generacion de texto en turco para tareas de baja exigencia: su PPL en turco (51,5) es peor que la base (25,9), por lo que solo es adecuado para tareas no criticas o de investigacion.
- Evaluacion de impacto de tecnicas Tequila: permite medir el efecto de la reactivacion de zona muerta y fusion de sesgos frente a cuantizacion ternaria directa.
- Generacion asistida en entornos con limites estrictos de VRAM: modelos empaquetados a 2 bits pueden ejecutarse en GPUs con 8-12 GB una vez aplicada cuantizacion adicional.
- Prototipado de pipelines de evaluacion: las metricas de la model card (perplexidad y subconjuntos de 100 preguntas) son utiles para benchmarking comparativo de cuantizacion ternaria.

## Benchmarks y rendimiento
La model card incluye evolucion sobre conjunto de evaluacion retenido:

| Modelo | TR PPL | EN PPL | Belebele-TR (100q) | Global-MMLU-TR (100q) |
|---|---:|---:|---:|---:|
| BF16 base (BILGEM-AI/Bilge-9B-base) | 25,856 | 13,031 | 71,0% | 27,0% |
| PTQ ternario AbsMean (sin QAT) | 1514046,5 | 516162,9 | 25,0% | 24,0% |
| PTQ ternario L2-optimal (sin QAT) | 695420,2 | 279696,5 | 26,0% | 24,0% |
| Step 700 (checkpoint QAT) | 51,525 | 25,087 | 25,0% | 22,0% |
| Exportado 2-bit W1.58A8 | 51,559 | 25,194 | 25,0% | 21,0% |
| Exportado 2-bit W1.58A16 | 67,954 | 30,765 | 25,0% | 22,0% |

Notas: los subconjuntos de 100 preguntas tienen ruido estadistico de +/-5-10%; el MMLU 0-shot de la base presenta sesgo de letra. La perplexidad es la senal principal de seguimiento.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 5-6 GB en BF16 para pesos empaquetados en 2 bits (mas embeddings en BF16); la model card no publica mediciones concretas.
- GPUs recomendadas: A100, H100, L40S o RTX 4090 para inferencia comoda. En GPUs de consumo, cabe en RTX 3090/4090 (24 GB) sin problemas y probablemente en GPUs de 8-12 GB aplicando cuantizacion adicional de embeddings y activaciones.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` segun la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, aunque las kernels ternarias suelen requerir implementaciones especificas de `bilge_ternary`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento PPL (TR/EN) |
|---|---|---|---|---|
| Bilge-9B-base-1.58bit-BitDistill-Tequila | ~9,03B (3,2B segun Hub) | no disponible | bilge-community-license-1.0 | 51,5 / 25,2 (W1.58A8) |
| BILGEM-AI/Bilge-9B-base (BF16) | ~9,03B | no disponible | bilge-community-license-1.0 | 25,9 / 13,0 |
| BitNet b1.58 (estilo) | variable | no disponible | MIT (referencia) | no disponible en esta ficha |
| Otros derivados BitDistill ternarios | no disponible | no disponible | variable | no disponible |

La comparacion directa frente a la base BF16 muestra una degradacion significativa de perplexidad (+99% en TR, +93% en EN), mientras que Belebele-TR cae de 71,0% a 25,0% en el subconjunto de 100 preguntas (con ruido alto). El modelo solo es competitivo si se prioriza el tamano del checkpoint por encima de la calidad.

## Limitaciones y advertencias
- Calidad sustancialmente inferior al modelo base: PPL en TR practicamente duplicada y caida drastica en Belebele-TR.
- Sesgos potenciales heredados del dataset de entrenamiento de Bilge-9B-base; la model card no detalla analisis de sesgo.
- Riesgo alto de alucinacion y salidas incoherentes en tareas complejas por la agresividad de la cuantizacion ternaria.
- El pipeline no esta especificado en el Hub; debe cargarse como modelo de generacion generica.
- Contexto maximo no documentado; no usar en tareas que requieran ventanas largas.
- Idiomas limitados a turco e ingles; no se garantiza calidad en castellano.
- Licencia `bilge-community-license-1.0`: revisar terminos antes de uso comercial, especialmente obligaciones de atribucion a TUBITAK BILGEM AI.
- Requiere `trust_remote_code=True` y codigo personalizado (`bilge_ternary`); riesgo de compatibilidad futura con versiones de `transformers`.
- El checkpoint publicado corresponde a un entrenamiento QAT en curso (700 pasos, ~7,78M tokens), no a un modelo finalizado.
- Las metricas Belebele-TR y Global-MMLU-TR son subconjuntos de 100 preguntas con ruido +/-5-10%; no deben tomarse como benchmark definitivo.
- Los parametros totales divergen entre metadatos Hub (3,2B) y model card (~9,03B); la discrepancia no esta explicada por el autor.

## Enlaces
- Hugging Face: https://huggingface.co/kadirTK0/Bilge-9B-base-1.58bit-BitDistill-Tequila
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Rama QAT checkpoint: revision `qat-checkpoint` en el mismo repo
- No se han encontrado papers, blogs, repos ni demos adicionales en la informacion proporcionada.
