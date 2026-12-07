# eozer1/turkish-llm-125m

## Resumen

Turkish LLM 125M es un modelo de lenguaje causal de 124.475.904 parámetros entrenado desde cero sobre 2.500 millones de tokens en turco (variedad `tur_Latn`) extraídos de FineWeb-2. Lo publica el usuario eozer1 en Hugging Face y sigue la arquitectura GPT-2, por lo que se carga directamente con la implementación estándar de Transformers. Su tokenizador es un BPE a nivel de byte con preservación de mayúsculas y su ventana de contexto es de 1.024 tokens.

Se trata de un modelo base, no de un modelo instruido ni de un chatbot: no incorpora ajuste por instrucciones, RLHF ni DPO. Su utilidad real está en servir como punto de partida para experimentos de modelado de lenguaje en turco, fine-tuning posterior y evaluación de pipelines de entrenamiento de bajo coste, más que en aplicaciones de producción directas.

Es relevante ahora por dos motivos: demuestra que es posible entrenar un modelo de lenguaje funcional en un idioma de recursos medios como el turco con un presupuesto reducido, y publica una comparativa honesta contra modelos GPT-2 turcos existentes. Los resultados, sin embargo, son cercanos al azar en tareas de elección múltiple, lo que sitúa al modelo en una fase claramente experimental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo GPT-2 (decoder-only) |
| Parámetros totales | 124.475.904 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | no disponible (pesos en safetensors; también hay ONNX) |
| Idiomas soportados | turco (tr) |
| Licencia | no disponible |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la arquitectura GPT-2 estándar, lo que permite cargarlo con `GPT2LMHeadModel` de Transformers sin modificaciones. El tokenizador es un BPE a nivel de byte que preserva mayúsculas y minúsculas, una decisión relevante en turco porque la distinción entre mayúsculas y minúsculas afecta a la morfología y a la identificación de nombres propios. El contexto máximo es de 1.024 tokens, coherente con el tamaño del modelo y con el diseño original de GPT-2.

El entrenamiento se realizó desde cero sobre 2.500 millones de tokens en turco de la variedad `tur_Latn` del dataset FineWeb-2, un corpus web filtrado y deduplicado. La pérdida de validación final reportada es de 4,4713. No se documenta en la información disponible si hubo fases de ajuste fino supervisado, RLHF, DPO ni ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.). El código de entrenamiento está publicado en el repositorio de GitHub del autor.

## Capacidades

- Generación de texto en turco por continuación de un prefijo: el modelo completa frases o pasajes a partir de un inicio dado.
- Modelado de lenguaje y cálculo de verosimilitud de secuencias, útil para evaluación intrínseca (bits por byte).
- Tokenización BPE a nivel de byte con preservación de mayúsculas, adecuada para texto turco con morfología aglutinante.
- Capacidad de servir como base para fine-tuning en tareas posteriores (clasificación, generación condicionada, etc.).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- Capacidades multilingües limitadas al turco; el entrenamiento se restringe a `tur_Latn`.

## Casos de uso

- Investigación en modelado de lenguaje turco: sirve como referencia reproducible para estudiar el efecto del tamaño de datos y de la tokenización en un idioma de recursos medios, con código de entrenamiento publicado.
- Fine-tuning supervisado para clasificación de texto turco: partiendo del modelo base, se puede añadir una cabeza de clasificación y ajustar sobre datasets etiquetados (sentimiento, temas) con un coste computacional bajo.
- Generación de texto asistida en entornos controlados: completar borradores o plantillas en turco cuando se acepta que el texto puede desviarse del tema, repetir o inventar datos, siempre con revisión humana.
- Evaluación de pipelines de entrenamiento: al ser un modelo pequeño y con pérdida de validación documentada, es útil como banco de pruebas para comparar estrategias de tokenización, filtrado de datos o schedules de entrenamiento.
- Experimentos académicos de bajo presupuesto: cabe en una sola GPU de consumo, lo que permite a estudiantes e investigadores reproducir experimentos de preentrenamiento sin infraestructura dedicada.
- Generación de candidatos para data augmentation: producir variaciones de texto turco que luego se filtran y se usan para aumentar datasets de tareas supervisadas.
- Despliegue ligero en entornos con recursos limitados: con 124 millones de parámetros y pesos ONNX disponibles, puede ejecutarse en CPU para demos o pruebas de integración.

## Benchmarks y rendimiento

Evaluación zero-shot por verosimilitud de opciones, con 256 ejemplos por conjunto de test turco y semilla 42. BOUN mide bits por byte UTF-8 (menor es mejor).

| Modelo | XCOPA ↑ | XNLI ↑ | Belebele ↑ | BOUN bits/byte ↓ |
|---|---:|---:|---:|---:|
| Elección aleatoria uniforme | 50,0 % | 33,3 % | 25,0 % | — |
| **Turkish LLM 125M** | **48,8 %** | **33,2 %** | **22,7 %** | **1,336** |
| Cosmos Turkish GPT-2 | 50,8 % | 31,2 % | 23,8 % | 214,133† |
| GPT-2 Turkish Cased | 51,2 % | 34,4 % | 28,1 % | 1,539 |
| GPT-2 (inglés) | 48,0 % | 33,6 % | 21,1 % | 3,746 |

† La puntuación BOUN de Cosmos está inflada porque el modelo publicado tiende a repetir su token BOS al inicio de frase. El autor indica que no se auditó el solapamiento entre preentrenamiento y test. En conjunto, el modelo queda cerca del azar en las tres tareas de elección múltiple, aunque obtiene el mejor bits por byte de la comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB de pesos (124 M de parámetros × 4 bytes); en FP16, unos 0,25 GB.
- En la práctica, con overhead de activaciones y KV cache para 1.024 tokens, cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU de consumo reciente (RTX 3060, RTX 4060, RTX 4090) e incluso GPUs integradas o CPU para inferencia por lotes pequeños.
- Cabe en GPU de consumo sin problemas; también se puede ejecutar en CPU con los pesos ONNX incluidos en el repositorio.
- Opciones de despliegue: Transformers (carga directa como GPT-2), Text Generation Inference (el repo está etiquetado como compatible con endpoints), ONNX Runtime y llama.cpp si se convierte a GGUF (no se distribuye GGUF oficial).
- Latencia y throughput: no se han publicado mediciones en la información disponible. Por el tamaño, se espera un throughput alto en GPU y aceptable en CPU para secuencias cortas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | XNLI | BOUN bits/byte | Disponibilidad |
|---|---|---|---|---|---|---|
| Turkish LLM 125M | 124 M | 1.024 | no disponible | 33,2 % | 1,336 | Hugging Face (safetensors, ONNX) |
| Cosmos Turkish GPT-2 | no disponible | no disponible | no disponible | 31,2 % | 214,133† | Hugging Face |
| GPT-2 Turkish Cased | no disponible | 1.024 (GPT-2) | no disponible | 34,4 % | 1,539 | Hugging Face |
| GPT-2 (inglés) | 124 M | 1.024 | MIT | 33,6 % | 3,746 | Hugging Face |

La comparativa se limita a los modelos incluidos en la benchmark del autor. No hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K) para ninguno de ellos en la información disponible.

## Limitaciones y advertencias

- Es un modelo base, no instruido: no sigue instrucciones ni mantiene conversaciones; solo continúa texto.
- El texto generado puede desviarse del tema, repetirse o inventar hechos; requiere revisión humana en cualquier uso real.
- Rendimiento cercano al azar en XCOPA, XNLI y Belebele (48,8 %, 33,2 % y 22,7 %), lo que descarta su uso para tareas de razonamiento o inferencia lingüística sin fine-tuning.
- Contexto muy corto (1.024 tokens), insuficiente para documentos largos o conversaciones multi-turno.
- Entrenado únicamente en turco `tur_Latn`; no cubre otras variedades del turco ni otros idiomas.
- La licencia no está disponible, por lo que no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- No se auditó el solapamiento entre los datos de preentrenamiento y los conjuntos de evaluación, lo que puede inflar ligeramente las métricas.
- El corpus FineWeb-2 es de origen web y puede contener sesgos, toxicidad y errores factuales que el modelo reproduce.
- Sin datos publicados de latencia, throughput ni comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eozer1/turkish-llm-125m
- Código de entrenamiento: https://github.com/emre9690/turkish-llm-125m
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Cosmos Turkish GPT-2: https://huggingface.co/ytu-ce-cosmos/turkish-gpt2
- GPT-2 Turkish Cased: https://huggingface.co/hakanbogan/gpt2-turkish-cased
- GPT-2 (inglés): https://huggingface.co/openai-community/gpt2
