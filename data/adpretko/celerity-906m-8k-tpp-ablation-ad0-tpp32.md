# adpretko/celerity-906m-8k-tpp-ablation-ad0-tpp32

## Resumen

Celerity 906M 8K es un checkpoint de investigación de la familia Celerity, entrenado por Cerebras y publicado en Hugging Face por el usuario adpretko como parte de un experimento de ablación sobre el regimen de dropout de atención (denominado TPP en el identificador del repositorio). Se trata de un modelo de lenguaje de aproximadamente 906 millones de parámetros con una longitud máxima de secuencia de 8192 tokens, entrenado sobre unos 29.000 millones de tokens del corpus CommonPile en su variante aumentada con un pool TPP de 103.000 millones de tokens globalmente barajado.

El interés de esta publicación es fundamentalmente metodológico: no es un modelo pensado para producción, sino un punto concreto de una rejilla de ablaciones que explora cómo afecta la tasa de dropout de atención al entrenamiento. Los metadatos de la model card documentan con precisión hiperparámetros como la tasa de aprendizaje pico (0,15), el batch global (92), el weight decay (0,00125), el valor de tau_ema (0,1379) o el número de pasos (38486), lo que lo convierte en material útil para reproducibilidad y análisis comparativo de recetas de entrenamiento.

Arquitectura transformer con embeddings posicionales ALiBi y ventana de 8192 tokens, distribuida en 4 sistemas CSX de Cerebras durante el entrenamiento. El repositorio ocupa 1,8 GB y requiere cargarse con `trust_remote_code=True` por el uso de código personalizado de la familia Celerity.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con embeddings posicionales ALiBi |
| Parámetros totales | 906M (según identificador del modelo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantización | No disponible (pesos en formato PyTorch nativo; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (entrenado sobre CommonPile, predominantemente inglés) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`pytorch`), con `custom_code` y carga vía `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 906M de parámetros con embeddings posicionales ALiBi en lugar de posiciones aprendidas o RoPE, lo que permite extrapolación posicional razonable dentro de la ventana de 8192 tokens. La model card documenta explícitamente que el dropout residual, el stochastic depth y el LayerDrop están todos a 0,0, de modo que la única regularización estocástica relevante es el dropout de atención, cuyo valor en este checkpoint concreto (endpoint `ad0`) es cero. El sufijo `tpp32` del experimento indica 32 tokens por parámetro nominales, coherente con los ~29.000 millones de tokens de entrenamiento sobre 906M de parámetros.

El entrenamiento se realizó sobre CommonPile, un corpus abierto, aumentado con un pool TPP de 103.000 millones de tokens barajado globalmente, con posible repetición limitada en la porción de Pressbooks. Se ejecutaron 38486 pasos con batch global de 92 y una tasa de aprendizaje pico inusualmente alta de 0,15, junto con weight decay de 0,00125 y tau_ema de 0,1379. La model card aclara que las tasas de dropout de atención distintas de cero en otros checkpoints de la familia son extremos de una programación de dropout dependiente de capa con escalado lineal, no probabilidades uniformes; en este checkpoint el endpoint es 0, por lo que el dropout de atención está desactivado. El runtime de origen fue cbcore 2.6.0 sobre 4 sistemas CSX de Cerebras, y la conversión a formato Hugging Face se hizo con el commit `0e3d5d375695293479df9d2a3717f05f71a345b4`.

## Capacidades

- Generación de texto autoregresiva en inglés (corpus de entrenamiento CommonPile), con contexto de hasta 8192 tokens.
- Modelado de lenguaje base: no se documenta ajuste por instrucciones, RLHF ni DPO, por lo que no cabe esperar comportamiento de chat alineado.
- Razonamiento y código: capacidades emergentes propias de un modelo base de 906M, sin evaluación publicada que las cuantifique.
- Tool calling / function calling: no documentado; improbable en un checkpoint base sin ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; el corpus base es mayoritariamente anglófono.
- Capacidades especiales (modo thinking, visión, audio): ninguna documentada.

## Casos de uso

- Investigación sobre recetas de entrenamiento: este checkpoint sirve como punto de control en una ablación de dropout de atención, útil para comparar curvas de pérdida y estabilidad frente a otros endpoints de la misma familia.
- Reproducibilidad de experimentos: los hiperparámetros completos (LR, batch, weight decay, tau_ema, pasos, tokens) permiten replicar o auditar el entrenamiento en infraestructura Cerebras.
- Estudio de embeddings posicionales ALiBi: permite analizar el comportamiento posicional de un modelo de 906M con ventana de 8K en tareas de recuperación dentro de contexto.
- Modelado de lenguaje sobre dominios de CommonPile: útil para evaluar perplejidad y calidad de generación en subcorpus concretos (p. ej. Pressbooks) y detectar efectos de repetición de datos.
- Base para fine-tuning supervisado: al ser un checkpoint base de tamaño moderado, puede servir de inicialización para tareas downstream específicas antes de recurrir a modelos mayores.
- Experimentos de destilación o inicialización: su tamaño (906M) y su contexto de 8K lo hacen manejable como profesor o inicialización en pipelines de investigación con recursos limitados.
- Análisis de sesgos y de contaminación de corpus: al estar entrenado sobre un dataset abierto y documentado, es un sujeto adecuado para estudios de procedencia de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,8-2,0 GB solo para pesos, más overhead de activaciones y caché KV; con contexto de 8192 tokens la caché KV añade varios cientos de MB según configuración.
- VRAM estimada en cuantización de 8 bits: en torno a 1,0-1,2 GB para pesos; en 4 bits, aproximadamente 0,5-0,7 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 con contexto completo; RTX 3060/4060, RTX 4090, A100 y H100 son suficientes y sobredimensionadas para este tamaño.
- Cabe holgadamente en GPU de consumo: sí, en RTX 3060 12 GB o superior, e incluso en GPUs de 8 GB con cuantización.
- Opciones de despliegue: requiere `trust_remote_code=True` en Transformers por el código personalizado de Celerity; no se documenta soporte en vLLM, llama.cpp, Ollama o TGI, y la ausencia de pesos GGUF publicados limita el uso directo en llama.cpp/Ollama sin conversión previa.
- Latencia y throughput: no disponibles; para un modelo de 906M en una RTX 4090 se espera un throughput alto (cientos de tokens por segundo en batch 1), pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 906M 8K (este) | 906M | 8192 | No disponible | Hugging Face, requiere `trust_remote_code` | Checkpoint de ablación, sin benchmarks publicados |
| Pythia 1B | 1B | 2048 | Apache 2.0 | Hugging Face, ampliamente soportado | Suite de investigación con checkpoints intermedios y benchmarks publicados |
| OLMo 1B | 1B | 2048 (ampliable) | Apache 2.0 | Hugging Face, ecosistema maduro | Datos y receta completamente abiertos, evaluaciones publicadas |
| TinyLlama 1.1B | 1,1B | 2048 | Apache 2.0 | Hugging Face, soporte en llama.cpp/Ollama | Entrenado sobre ~3T tokens, orientado a uso práctico |

La comparación es aproximada: los tres alternativos tienen licencias claras, soporte de herramientas estándar y evaluaciones publicadas, mientras que este checkpoint carece de todo ello y su valor es exclusivamente de investigación.

## Limitaciones y advertencias

- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en MMLU, HumanEval, GSM8K ni tareas similares.
- Licencia no especificada: no se puede asumir uso comercial permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Modelo base sin alineación: no ha pasado por RLHF ni DPO, por lo que puede generar contenido sesgado, tóxico o factualmente incorrecto sin filtros.
- Riesgo de alucinación elevado, como en cualquier modelo base de este tamaño entrenado sobre ~29B tokens (muy por debajo de los volúmenes habituales en modelos actuales).
- Idiomas: el corpus CommonPile es predominantemente inglés; el rendimiento en castellano u otras lenguas no está documentado y probablemente sea deficiente.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; posibles problemas de carga no detectados.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; auditar antes de usar en entornos sensibles.
- Posible repetición de datos en la porción Pressbooks del corpus, según advierte la propia model card, lo que puede sesgar la distribución efectiva del entrenamiento.
- Contexto de 8192 tokens: suficiente para muchas tareas, pero inferior a los 32K-128K habituales en modelos actuales.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-tpp-ablation-ad0-tpp32
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
