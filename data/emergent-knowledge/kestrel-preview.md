# Emergent-Knowledge/kestrel-preview

## Resumen

Kestrel Preview es un modelo de lenguaje base en ingles de 98,6 millones de parametros desarrollado por Emergent-Knowledge, entrenado desde cero en una unica GPU RTX PRO 6000 Blackwell durante aproximadamente 8,1 horas. Se trata de un checkpoint experimental y transparente cuyo objetivo no es competir con modelos fuertemente entrenados, sino validar si las arquitecturas recurrentes hibridas modernas, la memoria n-gram tensorizada y el entrenamiento con superposicion de tokens pueden mejorar la eficiencia de muestras en modelos pequenos antes de escalar.

La arquitectura es un hibrido de 24 capas que combina Gated DeltaNet-2 (18 capas) con Grouped-Query Attention (6 capas) en una proporcion 3:1, complementado con embeddings n-gram tensorizados TN-gram insertados en dos puntos de la red. El modelo solo ha visto 7,85 mil millones de tokens brutos (3,15 mil millones de posiciones forward), lo que lo situa en una fase muy temprana de entrenamiento.

Su relevancia actual reside en que cruza un Intelligence Index de 20,04 con solo 7,85B de tokens brutos, cuando los Transformers estandar de 100M-150M suelen necesitar entre 15B y 50B de tokens para alcanzar ese umbral en el mismo leaderboard. Es, por tanto, una prueba de concepto sobre eficiencia de muestras mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas, Gated DeltaNet-2 (18 capas, 4 cabezas x 128) + Grouped-Query Attention (6 capas, 9 Q / 3 KV x 64, RoPE, QK-norm, value residual mixing); SwiGLU (hidden 1.088); Block Attention Residuals (8 bloques de 3 capas); TN-gram tensorizado (ordenes 2, 3, 4 y 5, rango CP 224) |
| Parametros totales | 98.631.096 (embeddings de entrada/salida atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; al ser PyTorch plano es compatible con cuantizacion estandar, pero no se documentan formatos) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers, custom_code, requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

El modelo es un transformer hibrido de 24 capas con tamano oculto 576. La columna vertebral alterna 18 capas de Gated DeltaNet-2 (un mecanismo recurrente con estado) y 6 capas de Grouped-Query Attention con RoPE y QK-norm, en proporcion 3:1. Las residuales usan Block Attention Residuals en 8 bloques de 3 capas. La feed-forward es SwiGLU con tamano oculto 1.088. Ademas, incorpora memoria TN-gram: embeddings n-gram tensorizados de ordenes 2 a 5 con rango CP 224, insertados antes de las capas 2 y 18, que actuan como memoria de n-gramas aprendida. El tokenizer reutiliza el de MinimaLabs/KLM-1.6 (4.100 tokens, 4.160 con padding, Apache-2.0).

El entrenamiento se ejecuto en 12.000 pasos (batch 128 x 2.048) en una sola RTX PRO 6000 Blackwell durante unas 8,1 horas. Se divide en dos fases: una primera de superposicion de tokens (pasos 0-2.999, con s=7, unos 5,50B tokens brutos de ClimbMix y TN-gram desactivado) y una segunda de next-token con decaimiento 1-sqrt(t) (pasos 3.000-11.999, unos 2,35B tokens de una mezcla equilibrada y estrictamente descontaminada: ClimbMix, FinePhrase, Cosmopedia v2, FineWeb-Edu, Dolmino Q&A y flashcards, WikiHow, Pretrain-Behaviors, FineMath-4+, OpenMathInstruct-2, Dolmino math, SciQ/QASC y aritmetica procedural), con TN-gram activado de forma progresiva a lo largo de 763 pasos. La optimizacion usa MuonEq-R (lr 0,01, weight decay desacoplado 0,05) para pesos lineales 2D y AdamW (lr 3e-3) para embeddings, normas, convoluciones y factores de memoria. El modelo esta escrito en PyTorch plano, sin kernels personalizados, y funciona en CUDA, Apple Silicon o CPU.

## Capacidades

- Generacion de texto autoregresiva en ingles como modelo base (no instruido ni ajustado con RLHF/DPO).
- Razonamiento basico y conocimiento factual limitado, propio de un modelo de 98,6M de parametros con 7,85B de tokens vistos.
- Aritmetica basica: la mezcla de entrenamiento incluye aritmetica procedural y datasets matematicos (FineMath-4+, OpenMathInstruct-2, Dolmino math).
- Comprension lectora y sentido comun incipientes (ARC-Easy 52,53%, PIQA 63,76%).
- Capacidad de continuacion de log-verosimilitud para scoring (usada en ArithMark-3).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking ni capacidades de vision o audio.
- Multilingue: no, solo ingles.
- Inferencia portable sin kernels personalizados (CUDA, Apple Silicon, CPU) mediante trust_remote_code=True.

## Casos de uso

- Investigacion en eficiencia de muestras: servir como baseline reproducible para estudiar si las arquitecturas recurrentes hibridas y la superposicion de tokens reducen los tokens necesarios para alcanzar un nivel dado de rendimiento. Es su proposito declarado y el escenario mas realista.
- Experimentacion con arquitecturas hibridas: permite a investigadores probar y modificar Gated DeltaNet-2, Attention Residuals o TN-gram en un modelo pequeno que cabe en una sola GPU y se entrena en horas.
- Prototipado rapido de pipelines de generacion de texto: con 98,6M de parametros y pesos safetensors, se puede desplegar en entornos con recursos minimos para validar integraciones de transformers antes de pasar a modelos mayores.
- Educacion y docencia: su tamano y su receta de entrenamiento documentada lo hacen util para explicar mecanismos recurrentes, atencion agrupada y memoria n-gram en cursos practicos.
- Evaluacion comparativa en leaderboards de modelos pequenos: util como punto de referencia en suites como Open SLM Leaderboard para comparar recetas de entrenamiento a igualdad de presupuesto.
- Generacion de texto de baja exigencia en ingles: continuacion de texto, completado de plantillas o generacion de variaciones sobre prompts cortos, siempre con revision humana y asumiendo baja calidad frente a modelos entrenados con mas tokens.
- Pruebas de inferencia en hardware modesto: validar despliegues en CPU o Apple Silicon donde no hay GPU disponible, gracias a su implementacion en PyTorch plano.

## Benchmarks y rendimiento

Evaluacion zero-shot en Open SLM Leaderboard (lm-eval 0.4.13, acc_norm en ARC/HellaSwag/PIQA; scoring oficial de log-verosimilitud de continuacion en ArithMark-3):

| Benchmark | Kestrel Preview (98,6M, 7,85B brutos) |
|---|---:|
| ARC-Easy | 52,53% |
| ARC-Challenge | 26,11% |
| HellaSwag | 34,50% |
| PIQA | 63,76% |
| ArithMark-3 | 41,00% |
| Intelligence Index | 20,04 |

El autor indica que cruzar un Intelligence Index de 20 suele requerir entre 15B y 50B de tokens en Transformers estandar de 100M-150M en el mismo leaderboard. No se proporcionan resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (98,6M de parametros, ~0,4 GB de pesos) mas el estado de activaciones y cache; en fp16/bf16 aproximadamente 0,2 GB de pesos. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; se ha validado entrenamiento en RTX PRO 6000 Blackwell, pero la inferencia funciona en RTX 4090, RTX 3060, GPUs integradas e incluso CPU.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1650 en adelante, e incluso inferiores).
- Opciones de despliegue: transformers con trust_remote_code=True (unica via documentada). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; al ser PyTorch plano sin kernels personalizados, la conversion a otros runtimes requeriria trabajo adicional.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El contexto de 2.048 tokens limita la carga por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kestrel Preview | 98,6M | 2.048 | Apache-2.0 | Hibrido Gated DeltaNet-2 + GQA + TN-gram; Intelligence Index 20,04 con 7,85B tokens brutos |
| MinimaLabs/KLM-1.6 | no disponible | no disponible | Apache-2.0 | Fuente del tokenizer y de la inspiracion arquitectonica; no se dispone de sus benchmarks en la informacion proporcionada |
| Transformers estandar 100M-150M | 100M-150M | no disponible | variable | Referencia del leaderboard: necesitan 15B-50B tokens para cruzar Intelligence Index 20, segun el autor |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa directa no esta disponible.

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones ni RLHF/DPO: no sigue instrucciones de forma fiable ni esta alineado para conversacion.
- Entrenamiento muy temprano (7,85B tokens brutos): la fluidez de sentido comun es baja (HellaSwag 34,50%, PIQA 63,76%) y el autor reconoce que queda mucho recorrido.
- Riesgo elevado de alucinacion y de generar texto incoherente en dominios no cubiertos por la mezcla de entrenamiento.
- Solo ingles: no soporta castellano ni otros idiomas de forma fiable.
- Contexto muy corto (2.048 tokens): inadecuado para documentos largos, conversaciones multi-turno extensas o RAG con muchos fragmentos.
- Requiere trust_remote_code=True y codigo personalizado (custom_code), lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de usarlo en produccion.
- No recomendado para uso en produccion ni para decisiones automatizadas sin supervision humana.
- Licencia Apache-2.0: permite uso comercial, pero al ser un checkpoint experimental la calidad no esta garantizada; no hay garantias implicitas.
- No se documentan sesgos especificos, pero al entrenarse sobre mezclas web (ClimbMix, FineWeb-Edu) es probable que herede sesgos de esos corpus.
- Sin soporte documentado de tool calling, agentes ni modo thinking.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Emergent-Knowledge/kestrel-preview
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Tokenizer y arquitectura de referencia (MinimaLabs/KLM-1.6): https://huggingface.co/MinimaLabs/KLM-1.6
- Gated DeltaNet-2 (paper): arXiv:2605.22791
- Attention Residuals (paper): arXiv:2603.15031
- TN-gram (paper): arXiv:2606.08347
- Token-Superposition Training (paper): arXiv:2605.06546
- MuonEq (paper): arXiv:2603.28254
