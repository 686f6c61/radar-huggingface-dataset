# adpretko/celerity-504m-8k-tpp-ablation-ad0p2-ild-tpp32

## Resumen

Celerity 504M 8K es un checkpoint de la familia Celerity, entrenado por Cerebras y convertido al formato de Hugging Face por el usuario adpretko. Se trata de un modelo de lenguaje de aproximadamente 504 millones de parametros con una longitud de contexto maxima de 8192 tokens, orientado a experimentacion e investigacion mas que a despliegue en produccion. La variante concreta que nos ocupa, `ad0.2_ild_tpp32`, forma parte de una ablacion centrada en el uso de tokens por parametro (TPP) y en la programacion de dropout de atencion.

El modelo emplea embeddings posicionales de tipo ALiBi, lo que le permite generalizar a secuencias de hasta 8K tokens sin necesidad de codificaciones posicionales aprendidas. El entrenamiento se realizo sobre 16.097.607.680 tokens (aproximadamente 16.100 millones) del dataset CommonPile, complementado con un pool TPP de 103.000 millones de tokens con barajado global. El checkpoint se corresponde con el paso 24.563 de entrenamiento.

Su relevancia es fundamentalmente metodologica: al tratarse de una ablacion concreta dentro de un barrido mas amplio, permite estudiar el efecto de la tasa de dropout de atencion (0,2 como extremo de una programacion lineal por capas) y de la relacion tokens-por-parametro (32) sobre el rendimiento final. No es un modelo pensado para uso comercial ni para tareas de produccion, sino para reproducir y analizar decisiones de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con embeddings posicionales ALiBi (custom_code) |
| Parametros totales | 504 millones (nominal, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 1,0 GB, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con embeddings posicionales ALiBi en lugar de posiciones aprendidas o rotatorias. La longitud maxima de secuencia es de 8192 tokens. El checkpoint incorpora codigo personalizado (`custom_code`), por lo que es necesario cargarlo con `trust_remote_code=True`. No se especifica el numero de capas, dimensiones ocultas ni cabezas de atencion en la informacion disponible.

El entrenamiento se realizo en dos sistemas CSX de Cerebras (runtime `cbcore 2.6.0`), con un tamano de batch global de 80, una tasa de aprendizaje pico de 0,15, weight decay de 0,001967396492316799 y un valor de `tau_ema` de 0,13795436292484553. Se completaron 24.563 pasos sobre 16.097.607.680 tokens. El dataset combina CommonPile con un pool TPP de 103.000 millones de tokens barajado globalmente, con posible repeticion limitada en Pressbooks.

La innovacion principal de esta variante es la ablacion de dropout de atencion: el valor 0,2 es el extremo de una programacion de dropout dependiente de la capa con escalado lineal, no una probabilidad uniforme. El dropout se desactiva durante la evaluacion ordinaria con `model.eval()`. Los demas regularizadores (residual dropout, stochastic depth, LayerDrop) estan a 0,0. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion posteriores al preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva basica, condicionada por el preentrenamiento sobre CommonPile.
- Modelado de lenguaje de contexto largo: ventana de 8192 tokens gracias a ALiBi.
- Capacidad de continuacion de texto y completado de secuencias.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades especiales (vision, audio, modo thinking): no disponible.
- Alineacion instruccional: no disponible (no se documenta fine-tuning de instrucciones).

## Casos de uso

- Investigacion sobre programaciones de dropout de atencion: el checkpoint permite reproducir el efecto de un endpoint de dropout de 0,2 con escalado lineal por capas frente a otras configuraciones del barrido de ablacion.
- Estudios de escalado tokens-por-parametro: al estar etiquetado con TPP 32, sirve para comparar curvas de rendimiento frente a checkpoints con otras relaciones TPP dentro de la misma familia.
- Experimentos de modelado de lenguaje con contexto largo: la ventana de 8192 tokens y ALiBi lo hacen util para tareas de evaluacion sobre documentos largos en entornos de investigacion.
- Analisis de generalizacion posicional: ALiBi permite estudiar el comportamiento del modelo en longitudes cercanas al limite de entrenamiento sin reentrenar.
- Reproducibilidad de entrenamientos en Cerebras: los hiperparametros documentados (batch 80, LR 0,15, 24.563 pasos) permiten replicar el experimento en hardware CSX.
- Base para fine-tuning academico: con 504M de parametros, es viable ajustarlo en una unica GPU consumer para tareas de clasificacion o generacion especificas, siempre que la licencia lo permita (no confirmada).
- Evaluacion comparativa de checkpoints intermedios: util para estudiar la evolucion del modelo a lo largo del entrenamiento y detectar puntos de saturacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,0 GB, lo que sugiere pesos en precision reducida (probablemente bf16 o fp16). En fp16, 504M de parametros requieren aproximadamente 1 GB de VRAM solo para pesos; en fp32, unos 2 GB.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en fp16 con contexto moderado; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o mas, dependiendo de la longitud de contexto.
- Opciones de despliegue: al requerir `trust_remote_code=True` y codigo personalizado, la integracion con vLLM, llama.cpp u Ollama no esta garantizada; la via mas segura es `transformers` con el codigo del autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 504M 8K (esta variante) | 504M | 8192 | no disponible | Hugging Face, requiere `trust_remote_code` |
| GPT-2 medium | 355M | 1024 | MIT | Amplia, multiples formatos |
| Pythia 410M | 410M | 2048 | Apache 2.0 | Amplia, integracion estandar |
| Cerebras-GPT 590M | 590M | 2048 | Apache 2.0 | Amplia |

La comparativa se limita a modelos de tamano similar con contexto y licencia documentados. Esta variante de Celerity destaca por su contexto de 8192 tokens, superior al de las alternativas citadas, pero carece de licencia e idiomas declarados, lo que dificulta su adopcion fuera de investigacion.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; tratar como restringido a investigacion hasta verificacion.
- Idiomas no especificados: no hay garantia de calidad fuera del ingles u otros idiomas presentes en CommonPile.
- Sin alineacion instruccional documentada: no es adecuado como asistente conversacional sin fine-tuning previo.
- Riesgo de alucinacion inherente a un modelo de 504M preentrenado sin RLHF.
- Requiere `trust_remote_code=True`: implica ejecutar codigo del autor, con el riesgo de seguridad asociado.
- Sesgos potenciales derivados de CommonPile y del pool TPP, no auditados en la informacion disponible.
- Checkpoint de ablacion: no representa necesariamente la mejor configuracion de la familia Celerity.
- Sin benchmarks publicados: no se puede evaluar su calidad relativa de forma objetiva.
- Fecha de creacion futura (2026-12-04) en los metadatos: conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-tpp-ablation-ad0p2-ild-tpp32
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
