# adpretko/celerity-504m-8k-tpp-ablation-ad0p4-ild-tpp2

## Resumen

Celerity 504M 8K es un checkpoint de investigación de la familia Celerity, entrenado en hardware Cerebras (CSX) y convertido al formato de Hugging Face. Lo publica el usuario adpretko como parte de una ablación de hiperparámetros centrada en el entrenamiento a nivel de token (TPP, tokens per parameter) y en la programación de dropout de atención. El identificador `ad0.4_ild_tpp2` resume la configuración: endpoint de attention dropout 0.4 con escalado lineal por capa y 2 tokens por parámetro nominales.

El modelo tiene 504 millones de parámetros, una longitud máxima de secuencia de 8192 tokens y usa embeddings posicionales ALiBi. Se entrenó sobre 1.006 millones de tokens durante 4386 pasos con un batch global de 28, sobre un pool de CommonPile aumentado con un corpus TPP de 103B tokens con mezcla global. Es, por tanto, un artefacto de experimentación y no un modelo orientado a producción.

Su relevancia es metodológica: permite estudiar el efecto de schedules de dropout dependientes de la capa y de regímenes de repetición de datos en un transformer pequeño con contexto largo. El repo ocupa 1 GB y requiere `trust_remote_code=True` para cargarse, ya que incluye código personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con embeddings posicionales ALiBi (Celerity) |
| Parametros totales | 504 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch; conversión a GGUF no documentada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`pytorch`, `custom_code`) |
| Tamano del repo | 1.0 GB |
| Tokens de entrenamiento | 1 006 043 136 |
| Pasos de entrenamiento | 4386 |
| Batch global | 28 |
| Learning rate pico | 0.15 |
| Weight decay | 0.0027545120862276294 |
| tau_ema | 0.5518174516993821 |
| Attention dropout (endpoint) | 0.4, escalado lineal por capa |
| Residual dropout / stochastic depth / LayerDrop | 0.0 / 0.0 / 0.0 |
| Dataset | CommonPile + pool TPP de 103B tokens con mezcla global |
| Runtime de origen | cbcore 2.6.0 (Cerebras CSX, 2 sistemas) |
| Checkpoint fuente | `checkpoint_4386.mdl` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Celerity, con 504 M de parámetros y embeddings posicionales ALiBi en lugar de posiciones aprendidas o RoPE. ALiBi permite extrapolación relativa de posiciones y es coherente con la ventana de 8192 tokens configurada como longitud máxima de secuencia. El modelo no emplea técnicas de eficiencia tipo MoE, atención lineal o SSM: es un transformer denso convencional con atención completa.

El entrenamiento se realizó en dos sistemas Cerebras CSX con el runtime cbcore 2.6.0, en 4386 pasos y con un batch global de 28, acumulando 1.006 millones de tokens (2 tokens por parámetro nominales). El dataset combina CommonPile con un pool TPP de 103B tokens mezclado globalmente, con posible repetición limitada en la porción de Pressbooks. La innovación destacable es la ablación de dropout de atención: en lugar de una probabilidad uniforme, se aplica un schedule lineal por capa cuyo endpoint es 0.4, de modo que las capas profundas reciben más dropout que las superficiales. El resto de regularizadores (residual dropout, stochastic depth, LayerDrop) están desactivados. No se documenta RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Modelo base de lenguaje: genera texto por continuación, sin ajuste instructivo documentado.
- Razonamiento y conocimiento factual limitados por el régimen de entrenamiento (2 tokens por parámetro, 1.006 M tokens en total).
- Contexto largo de hasta 8192 tokens gracias a ALiBi.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (el dataset es mayoritariamente inglés por la composición de CommonPile).
- No se documenta modo thinking, visión ni audio.
- Carga mediante `trust_remote_code=True` con código personalizado incluido en el repo.

## Casos de uso

- Investigación sobre schedules de dropout: el checkpoint permite reproducir el experimento `ad0.4_ild_tpp2` y comparar el efecto del escalado lineal de dropout por capa frente a dropout uniforme en modelos pequeños.
- Estudios de leyes de escala y TPP: sirve como punto de datos en la curva de 2 tokens por parámetro para analizar el rendimiento en regímenes de repetición de datos.
- Evaluación de ALiBi en contexto largo: con 8192 tokens y ALiBi, es útil para medir degradación de perplejidad a distintas distancias dentro de la ventana.
- Reproducibilidad de entrenamiento en Cerebras: el repo documenta checkpoint fuente, commit del conversor y runtime, lo que facilita replicar el pipeline de conversión de formato Cerebras a PyTorch.
- Baseline en ablaciones de regularización: al tener residual dropout, stochastic depth y LayerDrop a cero, aísla el efecto del attention dropout.
- Fine-tuning experimental: como modelo base de 504 M, cabe en una GPU de consumo para ajuste con LoRA y permite probar hipótesis sobre datos de CommonPile.
- Análisis de contaminación y repetición: la mención a posible repetición en Pressbooks lo hace útil para estudiar el impacto de duplicados en el corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2 GB para los pesos (504 M × 4 bytes), más activaciones y caché KV para 8192 tokens.
- VRAM estimada en fp16/bf16: aproximadamente 1 GB para los pesos; el repo de 1.0 GB es consistente con este formato.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 en contexto corto; para 8192 tokens completos se recomienda 8 GB o más por el caché KV.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y superiores.
- Despliegue: al requerir `trust_remote_code=True`, la integración con vLLM, llama.cpp, Ollama o TGI no está garantizada; la vía documentada es PyTorch con `transformers` y el código personalizado del repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 504M 8K (este) | 504 M | 8192 | no disponible | Hugging Face, requiere trust_remote_code | Checkpoint de ablación, sin benchmarks |
| Pythia 410M | 410 M | 2048 | Apache 2.0 | Hugging Face, transformers nativo | Base de investigación con suite de checkpoints |
| GPT-Neo 125M / 1.3B | 125 M / 1.3 B | 2048 | MIT | Hugging Face, transformers nativo | Referencia histórica de modelos pequeños |
| OLMo 1B | 1.2 B | 2048 | Apache 2.0 | Hugging Face, transformers nativo | Base abierta con datos y recetas publicadas |

La comparación es aproximada: no hay benchmarks publicados para este checkpoint, y la licencia no está declarada, lo que limita su uso comercial frente a las alternativas citadas.

## Limitaciones y advertencias

- Modelo base sin ajuste instructivo: no sigue instrucciones de forma fiable.
- Entrenado con solo 1.006 M tokens (2 tokens por parámetro), muy por debajo de lo habitual; el conocimiento factual y la fluidez serán limitados.
- Riesgo elevado de alucinación por el régimen de entrenamiento reducido.
- Sesgos: no documentados, pero heredados de CommonPile y del pool TPP; no hay evaluación de sesgos publicada.
- Idiomas: no declarados; el dataset es mayoritariamente inglés, por lo que el rendimiento en castellano será previsiblemente bajo.
- Licencia no disponible: no se puede asumir uso comercial; conviene contactar con el autor antes de cualquier despliegue en producción.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repo; auditar antes de cargar en entornos sensibles.
- El dropout de atención se desactiva con `model.eval()`; en caso contrario, la inferencia sería estocástica y degradada.
- No hay garantía de compatibilidad con runtimes de inferencia estándar (vLLM, llama.cpp, TGI).
- Artefacto de investigación: no apto para producción sin evaluación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-tpp-ablation-ad0p4-ild-tpp2
- Repo de código Cerebras (runtime cbcore): no disponible en la información proporcionada
- Paper de Celerity: no disponible en la información proporcionada
- Paper de ALiBi (referencia arquitectónica): no disponible en la información proporcionada
- Dataset CommonPile: no disponible en la información proporcionada
- Demo o blog del autor: no disponible en la información proporcionada
