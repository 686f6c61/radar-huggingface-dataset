# adpretko/celerity-504m-8k-tpp-ablation-ad0p4-ild-tpp8

## Resumen

Celerity 504M 8K es un checkpoint de la familia Celerity, un modelo de lenguaje tipo transformer entrenado por Cerebras y publicado en Hugging Face por el usuario adpretko. Se trata de un experimento de ablación centrado en el uso de "tokens per parameter" (TPP) y en una programación de dropout de atención dependiente de la capa. El checkpoint corresponde a la ejecución `ad0.4_ild_tpp8` y se ha convertido desde el formato nativo de Cerebras (`.mdl`) al formato de Hugging Face.

El modelo tiene aproximadamente 504 millones de parámetros y una longitud máxima de secuencia de 8192 tokens, con embeddings posicionales de tipo ALiBi. Se entrenó sobre 4.024.172.544 tokens (un ratio nominal de 8 tokens por parámetro) durante 10.234 pasos, con un batch global de 48 y una tasa de aprendizaje pico de 0,15. El dataset base es CommonPile, aumentado con un pool TPP de 103B tokens globalmente mezclado.

Su relevancia es fundamentalmente de investigación: al ser un checkpoint de ablación, permite estudiar el efecto de la programación de dropout de atención y del régimen TPP sobre el comportamiento del modelo. No está pensado como un modelo de producción listo para usar, y la model card no documenta benchmarks, licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con embeddings posicionales ALiBi (familia Celerity, Cerebras) |
| Parametros totales | ~504 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch con `custom_code` (requiere `trust_remote_code=True`); repositorio de 1,0 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Celerity, con embeddings posicionales ALiBi en lugar de posiciones aprendidas o rotatorias, lo que facilita la extrapolación a secuencias largas dentro de su ventana de 8192 tokens. La innovación principal del checkpoint es la programación de dropout de atención: el valor 0,4 es el extremo final de una programación lineal dependiente de la capa, no una probabilidad uniforme. El dropout se desactiva con `model.eval()`.

El entrenamiento se realizó en 2 sistemas CSX de Cerebras con el runtime `cbcore 2.6.0`, durante 10.234 pasos y 4.024.172.544 tokens sobre CommonPile, aumentado con un pool TPP de 103B tokens globalmente mezclado (con posible repetición limitada para Pressbooks). La tasa de aprendizaje pico fue de 0,15, el weight decay de 0,00236, el batch global de 48 y `tau_ema` de 0,2759. No se aplicó residual dropout, stochastic depth ni LayerDrop. No se documenta el uso de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva en inglés (idioma del dataset CommonPile), aunque la model card no confirma idiomas oficiales.
- Razonamiento y respuesta a instrucciones de forma básica, sin ajuste por instrucciones documentado.
- Procesamiento de secuencias de hasta 8192 tokens gracias a ALiBi.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe, de visión, audio ni modo de razonamiento explícito.
- Capacidad de servir como checkpoint de ablación para estudiar el efecto del dropout de atención y del régimen TPP.

## Casos de uso

- Investigación sobre programación de dropout de atención: comparar este checkpoint (endpoint 0,4, escalado lineal) con otras variantes de la ablación para aislar el efecto del dropout por capa en la calidad del modelo.
- Estudio del régimen tokens por parámetro: analizar cómo un modelo de 504 M entrenado con 8 TPP nominales se comporta frente a configuraciones con más o menos tokens, usando el mismo dataset y receta.
- Reproducibilidad de experimentos Cerebras: servir como referencia para validar la conversión de checkpoints `.mdl` a formato Hugging Face con el commit de conversión documentado.
- Fine-tuning académico en tareas concretas: al ser un modelo pequeño (504 M) con contexto de 8K, es viable ajustarlo en una sola GPU para tareas de clasificación o generación de dominio específico.
- Evaluación de ALiBi en contextos largos: probar la degradación del modelo entre 2K y 8K tokens para estudiar la extrapolación posicional en modelos pequeños.
- Generación de texto de bajo coste en entornos de laboratorio: desplegar el modelo en local para experimentos de prompting sin depender de APIs externas, dado su tamaño reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,0-1,2 GB de pesos, más overhead de activaciones y caché KV para 8192 tokens.
- VRAM estimada en fp32: aproximadamente 2,0 GB de pesos.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090, así como en GPUs de datacenter (A100, H100) para despliegues por lotes.
- Opciones de despliegue: PyTorch con `trust_remote_code=True`; vLLM, llama.cpp, Ollama y TGI no están confirmados para esta arquitectura con `custom_code`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 504M 8K (este) | ~504 M | 8192 | no disponible | Hugging Face, requiere `trust_remote_code` |
| Pythia 410M | 410 M | 2048 | Apache 2.0 | Hugging Face, ampliamente soportado |
| GPT-2 medium | 355 M | 1024 | MIT | Hugging Face, soporte nativo |
| Cerebras GPT-2 590M | 590 M | 1024 | no disponible | Hugging Face |

La comparación con alternativas de tamaño similar es limitada porque la model card no aporta benchmarks ni licencia. Pythia y GPT-2 ofrecen contextos más cortos pero soporte nativo en herramientas estándar; este checkpoint ofrece 8K de contexto a costa de requerir código personalizado.

## Limitaciones y advertencias

- Es un checkpoint de ablación, no un modelo ajustado por instrucciones; su comportamiento en tareas de usuario final puede ser pobre.
- No se documenta la licencia, por lo que el uso comercial no está garantizado y debe consultarse con el autor.
- No se documentan idiomas oficiales; el dataset CommonPile es predominantemente inglés.
- Riesgo de alucinación inherente a un modelo de 504 M entrenado con solo 8 TPP nominales.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar el código antes de usarlo en producción.
- El dropout de atención con endpoint 0,4 debe desactivarse con `model.eval()` en inferencia; un uso incorrecto altera las salidas.
- No hay benchmarks publicados que permitan estimar su calidad frente a alternativas.
- Posible repetición limitada de datos de Pressbooks en el entrenamiento, según la propia model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-tpp-ablation-ad0p4-ild-tpp8
- Cerebras: https://www.cerebras.ai/
- Dataset CommonPile: no disponible en la informacion proporcionada
- Paper o blog de la familia Celerity: no disponible en la informacion proporcionada
