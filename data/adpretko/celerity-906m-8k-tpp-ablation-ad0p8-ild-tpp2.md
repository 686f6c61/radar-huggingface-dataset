# adpretko/celerity-906m-8k-tpp-ablation-ad0p8-ild-tpp2

## Resumen

Celerity 906M 8K es un checkpoint de la familia Celerity, un modelo de lenguaje de aproximadamente 906 millones de parámetros entrenado por Cerebras y convertido al formato de Hugging Face por el usuario adpretko. Se trata de una ablación concreta dentro de una campaña de experimentos sobre *tokens per parameter* (TPP): el identificador `ad0.8_ild_tpp2` indica un experimento con 2 tokens por parámetro nominal, un *endpoint* de atención con dropout 0,8 y un escalado lineal del dropout por capa. El modelo entrenó durante 6.915 pasos sobre 1.812.725.760 tokens, con una longitud máxima de secuencia de 8.192 tokens y embeddings posicionales ALiBi.

El checkpoint se distribuye como material de investigación y reproducción de ablaciones, no como un modelo listo para producción. El repositorio pesa 1,8 GB y contiene pesos en formato PyTorch con código personalizado (`trust_remote_code=True`), sin model card comercial, sin licencia declarada y sin idiomas especificados. Es relevante para quienes estudian el efecto del dropout de atención y la relación tokens/parámetro en modelos de tamaño medio entrenados en hardware Cerebras (CSX), pero no para aplicaciones finales.

La información pública disponible es muy limitada: no hay pipeline declarado, no hay descargas ni interacciones, y no se han publicado benchmarks. Esta ficha refleja únicamente los datos de procedencia del entrenamiento que el autor incluye en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Celerity), embeddings posicionales ALiBi |
| Parametros totales | ~906M (según nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 8192 tokens (maximum sequence length) |
| Tipos de cuantizacion | no disponible (pesos PyTorch originales; sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`pytorch`, `custom_code`); sin safetensors ni GGUF declarados |
| Tamano del repo | 1,8 GB |
| Tokens de entrenamiento | 1.812.725.760 |
| Pasos de entrenamiento | 6915 |
| Batch global | 32 |
| Learning rate pico | 0,15 |
| Weight decay | 0,001747113522804683 |
| tau_ema | 0,5518174516993821 |
| Dropout de atención (endpoint) | 0,8 (escalado lineal por capa) |
| Residual dropout / stochastic depth / LayerDrop | 0,0 / 0,0 / 0,0 |
| Hardware de entrenamiento | 4 sistemas Cerebras CSX |
| Runtime de origen | cbcore 2.6.0 |
| Commit del conversor | 0e3d5d375695293479df9d2a3717f05f71a345b4 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Celerity, un transformer decoder con embeddings posicionales ALiBi en lugar de posiciones aprendidas o rotatorias. La longitud máxima de secuencia es de 8.192 tokens. El entrenamiento se realizó en 4 sistemas Cerebras CSX con el runtime cbcore 2.6.0, lo que explica el uso de un batch global de 32 y un learning rate pico inusualmente alto (0,15) para un transformer convencional; los aceleradores Cerebras permiten configuraciones de este tipo por su gestión de memoria y paralelismo.

El experimento es una ablación de TPP: 2 tokens por parámetro nominal sobre un total de 1.812.725.760 tokens, con un presupuesto de cómputo relativamente bajo para el tamaño del modelo. La innovación concreta del checkpoint es el *attention dropout*: el valor 0,8 es el endpoint de una programación lineal de dropout dependiente de la capa, no una probabilidad uniforme. Las capas profundas reciben más dropout que las superficiales (o viceversa, según la dirección de la programación), lo que el autor usa para estudiar regularización en atención. El resto de regularizadores están desactivados (residual dropout 0,0, stochastic depth 0,0, LayerDrop 0,0). El dataset es CommonPile, aumentado con un pool TPP de 103B tokens con barajado global, con posible repetición limitada para Pressbooks. No se documenta RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto autoregresiva con contexto de hasta 8.192 tokens.
- Modelo base sin ajuste por instrucciones: no se ha documentado soporte de chat, *thinking mode* ni formateo conversacional.
- No se documenta soporte de *tool calling* ni *function calling*.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Sin capacidades de visión, audio ni multimodalidad.
- Uso previsto: reproducción de la ablación y evaluación comparativa del efecto del dropout de atención y del régimen TPP.

## Casos de uso

- Reproducción de ablaciones de regularización: cargar el checkpoint con `trust_remote_code=True` y comparar su perplejidad frente a otros checkpoints de la misma campaña con distintos endpoints de dropout de atención.
- Estudio de la relación tokens/parámetro: usar los 1.812 millones de tokens y 906M de parámetros como punto de datos en curvas de escalado de TPP para modelos de tamaño medio.
- Investigación sobre ALiBi: evaluar extrapolación posicional más allá de 8.192 tokens en tareas de lenguaje de contexto largo, comparando con variantes de posiciones rotatorias.
- Evaluación de modelos base en pipelines de *probing*: extraer representaciones internas para tareas de clasificación o análisis lingüístico sin necesidad de ajuste por instrucciones.
- Generación de texto condicionada en dominios del corpus CommonPile (contenido de dominio público), útil para estudiar sesgos y cobertura del dataset de entrenamiento.
- Referencia para conversión de checkpoints Cerebras a Hugging Face: el commit del conversor y el runtime cbcore 2.6.0 documentados sirven como plantilla para reproducir el proceso con otros checkpoints de la familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: ~3,6 GB de pesos (906M × 4 bytes), más activaciones y caché KV para 8.192 tokens de contexto.
- VRAM estimada en FP16/BF16: ~1,8 GB de pesos; el repo de 1,8 GB es coherente con pesos de 16 bits.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) para FP16 con contexto moderado; A100 o H100 para evaluación con contexto completo de 8.192 tokens y batch grande.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más, siempre que se use FP16/BF16 y se limite el batch.
- Opciones de despliegue: al requerir `custom_code` y pesos PyTorch, la carga estándar es `transformers` con `trust_remote_code=True`. No hay conversión GGUF publicada, por lo que llama.cpp u Ollama requerirían una conversión previa. vLLM y TGI no están documentados para esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 906M 8K (este) | ~906M | 8192 | no disponible | Hugging Face, custom_code | Ablación de investigación, sin benchmarks |
| Modelos base de ~1B tipo Llama u OLMo | ~1B | 2048–8192 | variables (a menudo permisivas) | Amplia, con GGUF y soporte en vLLM | Ecosistema maduro, benchmarks publicados |
| Modelos de ~1B ajustados por instrucciones | ~1B | 4096–8192 | variables | Amplia | Listos para chat y tool calling |

La comparación cuantitativa de rendimiento no es posible porque este checkpoint no publica resultados. Frente a alternativas de ~1B con ecosistema consolidado, la diferencia principal es la ausencia de licencia, de idiomas declarados y de soporte en herramientas de inferencia estándar.

## Limitaciones y advertencias

- Sin licencia declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor antes de cualquier despliegue productivo.
- Modelo base sin ajuste por instrucciones: no responde de forma fiable a prompts conversacionales ni a formatos de chat.
- Sin benchmarks publicados: no hay evidencia de calidad en tareas estándar (MMLU, HumanEval, GSM8K).
- Riesgo de alucinación y de reproducir sesgos del corpus CommonPile, sin filtrado documentado posterior.
- Idiomas no declarados: no se garantiza un comportamiento correcto en castellano ni en otros idiomas distintos del inglés.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; auditar antes de usar en entornos sensibles.
- El dropout de atención con endpoint 0,8 está desactivado en `model.eval()`; evaluaciones fuera de ese modo darían resultados no representativos.
- Posible repetición limitada de datos (Pressbooks) en el pool TPP, lo que puede inflar métricas en dominios concretos.
- Contexto efectivo limitado a 8.192 tokens; ALiBi puede degradar más allá de esa longitud.
- Repositorio con 0 descargas y 0 interacciones: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-tpp-ablation-ad0p8-ild-tpp2
- Dataset citado (CommonPile): no disponible enlace directo en la información proporcionada
- Runtime Cerebras cbcore 2.6.0: no disponible enlace directo en la información proporcionada
- Paper o blog de la familia Celerity: no disponible en la información proporcionada
