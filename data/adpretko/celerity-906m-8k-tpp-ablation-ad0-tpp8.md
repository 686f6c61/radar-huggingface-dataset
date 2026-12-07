# adpretko/celerity-906m-8k-tpp-ablation-ad0-tpp8

## Resumen

Celerity 906M 8K es un checkpoint de la familia Celerity, entrenado por Cerebras y publicado en Hugging Face por el usuario adpretko como parte de un experimento de ablacion sobre la tecnica TPP (tokens per parameter). Se trata de un modelo de lenguaje de aproximadamente 906 millones de parametros con una longitud maxima de secuencia de 8192 tokens, entrenado sobre 7.251 millones de tokens (7251099648) con un ratio nominal de 8 tokens por parametro.

El modelo forma parte de una serie de experimentos de ablacion identificados por el codigo `ad0_ild_tpp8`, donde se varia la tasa de dropout de atencion (en este caso, endpoint 0 con escalado lineal por capa) manteniendo el resto de hiperparametros controlados. El checkpoint original (17.022 pasos de entrenamiento) se convirtio desde el formato nativo de Cerebras (`checkpoint_17022.mdl`) al formato de Hugging Face mediante un conversor con commit especifico.

La relevancia de esta publicacion es fundamentalmente de investigacion: se trata de un artefacto de ablacion con cero descargas y cero likes en el momento de la consulta, sin model card orientada a uso en produccion, sin licencia declarada y sin datos de benchmarks publicados. Su interes radica en documentar la reproducibilidad de experimentos de escalado y en permitir a investigadores analizar el efecto de las decisiones de dropout de atencion sobre un modelo de ~900M de parametros entrenado con ALiBi y contexto de 8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Celerity, entrenado en Cerebras CSX) |
| Parametros totales | 906M (segun nomenclatura del checkpoint) |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | 8192 tokens (maxima secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en formato nativo convertido; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible (dataset CommonPile, predominantemente ingles) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (custom_code, requiere `trust_remote_code=True`); repo de 1.8 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Celerity, entrenado en 4 sistemas Cerebras CSX con el runtime `cbcore 2.6.0`. Emplea embeddings posicionales de tipo ALiBi en lugar de posiciones absolutas o rotatorias, lo que permite extrapolacion de contexto y un sesgo inductivo distinto al de los transformers con RoPE. La longitud maxima de secuencia durante el entrenamiento fue de 8192 tokens.

El entrenamiento se realizo durante 17.022 pasos con un batch global de 52, una tasa de aprendizaje pico de 0.15, weight decay de 0.0014194912478198078 y un `tau_ema` de 0.275908725849691. El dataset fue CommonPile, aumentado con un pool TPP de 103.000 millones de tokens globalmente mezclado, con posible repeticion limitada para Pressbooks. El ratio nominal de tokens por parametro fue de 8, aunque los 7.251 millones de tokens efectivos sobre 906M de parametros arrojan un ratio real cercano a 8. El experimento de ablacion `ad0_ild_tpp8` fija el endpoint de dropout de atencion en 0 con un escalado lineal por capa; el autor aclara que las tasas de dropout de atencion no nulas en otros checkpoints de la serie son endpoints de una programacion lineal dependiente de la capa, no probabilidades uniformes. El dropout se desactiva con `model.eval()`. No se documenta RLHF, DPO ni fases de alineacion posteriores.

## Capacidades

- Generacion de texto autoregresiva en ingles (idioma dominante del dataset CommonPile).
- Modelado de lenguaje con contexto de hasta 8192 tokens gracias a ALiBi.
- Razonamiento y codigo: capacidades esperables por arquitectura y datos, pero no verificadas con benchmarks publicados.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; el entrenamiento con CommonPile sugiere sesgo hacia ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion sobre escalado y tokens por parametro: el checkpoint permite reproducir y analizar el efecto del ratio TPP=8 sobre un modelo de ~900M, comparandolo con otros checkpoints de la misma serie de ablacion.
- Estudio del dropout de atencion: al ser un artefacto de ablacion con endpoint 0 y escalado lineal, sirve para aislar el impacto de esta decision de regularizacion en tareas de modelado de lenguaje.
- Experimentos de contexto largo: con 8192 tokens y ALiBi, es util para probar extrapolacion posicional y degradacion con la distancia en tareas de recuperacion dentro del contexto.
- Fine-tuning academico en dominios especificos: su tamano (~900M) permite ajuste completo o LoRA en una sola GPU de gama alta, sirviendo como base para experimentos de dominio (legal, biomedico, cientifico) con presupuesto limitado.
- Evaluacion de pipelines de inferencia con `trust_remote_code`: util para validar integraciones con codigo personalizado en entornos de investigacion controlados.
- Analisis de sesgos y composicion de CommonPile: el modelo puede emplearse para estudiar que sesgos emergen de un corpus de 103.000 millones de tokens mezclado globalmente.
- Baseline en estudios comparativos de eficiencia: su entrenamiento en CSX permite comparar curvas de perdida y throughput frente a entrenamientos en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,8 GB de pesos mas overhead de activaciones y cache KV; en la practica, entre 3 y 5 GB para secuencias cortas y mas para contextos de 8192 tokens.
- VRAM estimada en cuantizacion 8 bits: alrededor de 1 GB de pesos; en 4 bits, alrededor de 0,5 GB (aunque no se documentan formatos GGUF ni cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 con contexto moderado; RTX 3060/4060, RTX 4090, A100 o H100 para despliegues con contexto completo de 8192 tokens y batch elevado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para FP16 y contexto corto; en 4-6 GB si se aplica cuantizacion (no documentada oficialmente).
- Opciones de despliegue: carga via `transformers` con `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la dependencia de `custom_code` complica su integracion en servidores de inferencia estandar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 906M 8K (este) | 906M | 8192 | no disponible | Hugging Face, 0 descargas | Checkpoint de ablacion, requiere `trust_remote_code` |
| Modelos comparables de ~1B (p. ej. familia Llama, Qwen, Gemma) | ~1B | 2K-128K segun modelo | licencias abiertas habituales | amplia | No disponible comparacion directa de rendimiento con este checkpoint |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria. La comparativa se limita a parametros y contexto.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia de rendimiento en MMLU, HumanEval, GSM8K ni tareas similares.
- Licencia no declarada: no se puede asumir uso comercial permitido; consultar al autor antes de cualquier despliegue productivo.
- Cero descargas y cero likes: sin validacion comunitaria ni reportes de calidad.
- Requiere `trust_remote_code=True`: ejecuta codigo personalizado del repositorio, lo que implica riesgo de seguridad en entornos no auditados.
- Dataset CommonPile: corpus predominantemente en ingles con posible repeticion limitada para Pressbooks, lo que puede introducir sesgos de dominio y de idioma.
- Riesgo de alucinacion: inherente a un modelo de ~900M sin alineacion documentada (no se menciona RLHF ni DPO).
- Contexto limitado a 8192 tokens: insuficiente para tareas de contexto muy largo; ALiBi puede degradar el rendimiento mas alla de la longitud de entrenamiento.
- Sin cuantizaciones oficiales: la integracion en stacks de inferencia eficientes (llama.cpp, vLLM) no esta soportada de forma documentada.
- Artefacto de investigacion: no es un modelo orientado a produccion; su proposito es documentar una ablacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-tpp-ablation-ad0-tpp8
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este checkpoint.
