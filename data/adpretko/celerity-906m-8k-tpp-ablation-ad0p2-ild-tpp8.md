# adpretko/celerity-906m-8k-tpp-ablation-ad0p2-ild-tpp8

## Resumen

Celerity 906M 8K es un checkpoint de la familia Celerity, un modelo de lenguaje de aproximadamente 906 millones de parametros entrenado por Cerebras y publicado en Hugging Face por el usuario adpretko. Esta variante concreta, identificada como `ad0.2_ild_tpp8`, forma parte de un experimento de ablation centrado en la relacion entre tokens y parametros (TPP, tokens per parameter) y en la programacion de dropout de atencion dependiente de la capa.

El modelo se ha entrenado sobre CommonPile, un corpus aumentado con un pool globalmente mezclado de 103.000 millones de tokens, y ha consumido aproximadamente 7.250 millones de tokens a lo largo de 17.022 pasos de entrenamiento. La longitud maxima de secuencia es de 8192 tokens y utiliza embeddings posicionales de tipo ALiBi, lo que le permite manejar contexto largo sin posiciones aprendidas explicitas.

Su relevancia es fundamentalmente de investigacion: al tratarse de un checkpoint de ablation con cero descargas y sin model card orientada a uso general, su interes reside en estudiar el efecto del dropout de atencion escalado linealmente por capa y la eficiencia en tokens por parametro, no en su adopcion como modelo de produccion. El repo ocupa 1,8 GB y requiere `trust_remote_code=True` para cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Celerity, entrenado en Cerebras) |
| Parametros totales | 906M (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (repo de 1,8 GB), requiere `custom_code` y `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con embeddings posicionales ALiBi, lo que sustituye las posiciones aprendidas por un sesgo lineal en la atencion y favorece la extrapolacion a secuencias largas. La innovacion principal del experimento es una programacion de dropout de atencion dependiente de la capa: el valor 0,2 indicado en el nombre es el extremo final de una rampa lineal a lo largo de las capas, no una probabilidad uniforme. El dropout se desactiva en evaluacion con `model.eval()`.

El entrenamiento se realizo en 4 sistemas CSX de Cerebras con un batch global de 52, learning rate pico de 0,15, weight decay de 0,0014194912478198078 y tau_ema de 0,275908725849691. Se completaron 17.022 pasos sobre aproximadamente 7.250 millones de tokens (8 tokens por parametro nominales). El dataset es CommonPile aumentado con un pool TPP de 103.000 millones de tokens mezclado globalmente, con posible repeticion limitada en Pressbooks. No se aplicaron residual dropout, stochastic depth ni LayerDrop. El runtime de origen es cbcore 2.6.0 y la conversion se hizo con el commit `0e3d5d375695293479df9d2a3717f05f71a345b4`.

## Capacidades

- Generacion de texto autoregresiva en ingles (idioma inferido del dataset CommonPile; no confirmado en la model card).
- Manejo de contexto de hasta 8192 tokens gracias a ALiBi.
- Razonamiento basico y continuacion de texto, limitado por su tamano de 906M parametros.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo thinking, vision ni audio.
- Capacidades multilingues no confirmadas; el corpus de entrenamiento es predominantemente angloparlante.

## Casos de uso

- Investigacion sobre eficiencia en tokens por parametro: el checkpoint sirve para comparar curvas de perdida frente a otros puntos de la ablation TPP, midiendo el impacto real de entrenar con 8 tokens por parametro.
- Estudio del dropout de atencion por capa: permite analizar como la rampa lineal de dropout (extremo 0,2) afecta a la estabilidad del entrenamiento y a la calidad final frente a configuraciones uniformes.
- Experimentos de contexto largo en hardware modesto: con 906M parametros y 8192 tokens de ventana, es viable reproducir tareas de sumarizacion o QA sobre documentos largos en una sola GPU consumer.
- Base para fine-tuning academico: su tamano reducido permite ajustarlo en una RTX 4090 o A100 para tareas especificas de NLP sin necesidad de infraestructura distribuida.
- Evaluacion de extrapolacion posicional: al usar ALiBi, es util para probar el comportamiento del modelo mas alla de la longitud vista durante el entrenamiento.
- Reproducibilidad de pipelines Cerebras: el checkpoint y los metadatos de entrenamiento permiten validar la conversion desde cbcore 2.6.0 a formato Hugging Face y comparar resultados con el runtime original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 1,8 GB solo para pesos, mas activaciones y cache KV; en la practica unos 4-6 GB para secuencias de 8192 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1 GB para pesos; en 4 bits, unos 0,5 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 con contexto completo; A100 o H100 para lotes grandes o entrenamiento.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: carga nativa con `transformers` y `trust_remote_code=True`; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI al requerir codigo personalizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 906M 8K (este) | 906M | 8192 | no disponible | Hugging Face, requiere trust_remote_code |
| TinyLlama 1.1B | 1,1B | 2048 | Apache 2.0 | Hugging Face, ampliamente soportado |
| Qwen2.5 0.5B | 0,5B | 32768 | Apache 2.0 | Hugging Face, vLLM, llama.cpp |
| SmolLM2 1.7B | 1,7B | 8192 | Apache 2.0 | Hugging Face, ecosistema amplio |

La comparativa de rendimiento no esta disponible porque no se han publicado benchmarks de este checkpoint. Frente a las alternativas, la principal diferencia es la ausencia de licencia declarada y la dependencia de codigo personalizado, lo que limita su adopcion frente a modelos con soporte nativo en los principales runtimes de inferencia.

## Limitaciones y advertencias

- Checkpoint de ablation: no es un modelo final pulido ni alineado; no se documenta RLHF ni DPO.
- Sin licencia declarada: no se puede asumir uso comercial permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Riesgo elevado de alucinacion y de generar contenido incorrecto, propio de un modelo de 906M entrenado con solo 7.250 millones de tokens.
- Idiomas no confirmados; el corpus (CommonPile) es mayoritariamente en ingles, por lo que el rendimiento en castellano sera previsiblemente bajo.
- Requiere `trust_remote_code=True`: implica ejecutar codigo del autor, con el riesgo de seguridad asociado.
- Posible repeticion de datos en Pressbooks durante el entrenamiento, lo que puede sesgar el comportamiento en dominios concretos.
- Sin soporte documentado en vLLM, llama.cpp u Ollama, lo que complica el despliegue en produccion.
- Cero descargas y cero likes: no hay validacion de la comunidad ni informes de uso.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-tpp-ablation-ad0p2-ild-tpp8
- Cerebras (entrenamiento de origen): https://www.cerebras.ai
- CommonPile (dataset): https://huggingface.co/datasets/common-pile
