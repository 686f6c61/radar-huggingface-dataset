# adpretko/celerity-906m-8k-tpp-ablation-ad0p4-ild-tpp32

## Resumen

Celerity 906M 8K — TPP ablation — ad0.4_ild_tpp32 es un checkpoint de la familia Celerity, entrenado por Cerebras y convertido al formato de Hugging Face por el usuario adpretko. Se trata de una ablación concreta dentro de un barrido de hiperparámetros sobre el régimen de entrenamiento (tokens por parámetro, TPP), en este caso con un objetivo nominal de 32 tokens por parámetro y un schedule de attention dropout dependiente de la capa con extremo 0.4 y escalado lineal.

El modelo tiene aproximadamente 906 millones de parámetros, una longitud máxima de secuencia de 8192 tokens y emplea embeddings posicionales de tipo ALiBi. Se entrenó sobre CommonPile, un corpus de datos abiertos, ampliado con un pool TPP de 103 mil millones de tokens globalmente barajado. El entrenamiento se realizó en 4 sistemas CSX de Cerebras durante 38 486 pasos, consumiendo unos 29 mil millones de tokens.

Su relevancia es fundamentalmente de investigación: al ser un checkpoint de ablación, sirve para estudiar el efecto del attention dropout dependiente de la capa y de la razón tokens/parámetro sobre el rendimiento final. No es un modelo orientado a producción ni presenta una model card con benchmarks, licencia o idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Celerity, entrenado en Cerebras); embeddings posicionales ALiBi |
| Parametros totales | ~906 millones (según el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (maximum sequence length) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (repo de 1.8 GB); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia Celerity con embeddings posicionales ALiBi y una longitud máxima de secuencia de 8192 tokens. La innovación técnica destacable de este checkpoint es el uso de un schedule de attention dropout dependiente de la capa: el valor 0.4 es el extremo de un schedule lineal a lo largo de las capas, no una probabilidad uniforme de dropout. El dropout de residual, el stochastic depth y el LayerDrop están todos a 0.0. Durante la evaluación ordinaria con `model.eval()` el dropout queda desactivado.

El entrenamiento se realizó sobre CommonPile, ampliado con un pool TPP de 103 mil millones de tokens globalmente barajado (con posible repetición limitada para Pressbooks). Se completaron 38 486 pasos con un batch global de 92, una learning rate pico de 0.15, weight decay de 0.0012556555641214345 y tau_ema de 0.13795436292484556, sumando 29 005 512 704 tokens (objetivo nominal de 32 tokens por parámetro). El entrenamiento se ejecutó en 4 sistemas CSX con el runtime cbcore 2.6.0. No se documenta en la información disponible si hubo RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Generación de texto autoregresiva propia de un modelo de lenguaje causal de ~906M de parámetros.
- Razonamiento y generación de código: capacidad esperable por arquitectura y datos, pero no verificada con benchmarks en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (thinking mode, visión, audio): no disponible.
- Contexto largo: hasta 8192 tokens gracias a ALiBi.

## Casos de uso

- Investigación sobre schedules de dropout: el checkpoint permite reproducir y comparar el efecto del attention dropout dependiente de la capa (extremo 0.4, escalado lineal) frente a otras ablaciones del mismo barrido.
- Estudios de leyes de escalado en tokens por parámetro: al fijar un objetivo nominal de 32 TPP, sirve para analizar la relación entre tokens vistos y calidad resultante en modelos de ~1B.
- Experimentos con ALiBi y contexto largo: útil para evaluar extrapolación posicional y comportamiento en secuencias de hasta 8192 tokens.
- Baseline de investigación en generación de texto: modelo de referencia pequeño para comparar técnicas de entrenamiento en entornos académicos.
- Reproducción de entrenamiento en Cerebras: la provenance detallada (pasos, batch, learning rate, weight decay) facilita replicar o auditar el experimento.
- Fine-tuning experimental: base de ~906M parámetros manejable para probar adaptaciones (LoRA, instruction tuning) en laboratorio, siempre que se aclare la licencia antes de cualquier uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, ~3.6 GB solo de pesos; en bf16/fp16, ~1.8 GB; en cuantización de 8 bits, ~0.9 GB (estimaciones a partir del tamaño de parámetros, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; A100/H100 no son necesarias para un modelo de este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 y superiores en fp16; en cuantización, en GPUs con 6-8 GB.
- Opciones de despliegue: al requerir código personalizado (`trust_remote_code=True`), la carga estándar es vía `transformers`; la compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 906M 8K (este) | ~906M | 8192 | no disponible | Hugging Face, requiere código custom |
| Modelos ~1B de referencia (p. ej. TinyLlama, Qwen2.5-1.5B) | 1.1B–1.5B | 2048–32K según modelo | licencias abiertas habituales | amplia, ecosistema estándar |

No se dispone de datos de rendimiento comparables para este checkpoint, por lo que la comparativa se limita a parámetros, contexto y disponibilidad.

## Limitaciones y advertencias

- Es un checkpoint de ablación de investigación, no un modelo instruido ni alineado; no se espera que siga instrucciones de forma fiable.
- No se declara licencia: el uso comercial es incierto y debe aclararse con el autor antes de cualquier despliegue.
- No se declaran idiomas soportados; el rendimiento multilingüe es desconocido.
- Riesgo de alucinación y sesgos propio de un modelo base entrenado sobre CommonPile, sin filtrado de alineamiento documentado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar antes de cargar.
- El schedule de attention dropout no debe interpretarse como dropout uniforme de 0.4; es un extremo de un schedule lineal por capa.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- El repo tiene 0 descargas y 0 likes, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-tpp-ablation-ad0p4-ild-tpp32
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
