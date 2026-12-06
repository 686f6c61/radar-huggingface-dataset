# EncryptidSystems/hodge-5.1

## Resumen

Hodge-5.1 es un modelo de lenguaje causal ternarizado publicado por EncryptidSystems. Se construye a partir de Hodge-5, un modelo base del mismo autor, al que se le ha aplicado una cuantización offline de las capas lineales mediante el esquema propietario "Hodge linear", con pesos almacenados en ternario empaquetado y escalas en bfloat16. Adicionalmente, el autor indica que se ha mezclado (mixed in) el modelo openai/gpt-oss-120b como fuente, aunque la topología final permanece sobre Hodge-5, con una profundidad de salida de 36 capas.

El modelo resuelve el problema de reducir el coste de memoria y cómputo de un transformer denso mediante pesos ternarios, manteniendo las proyecciones densas originales en las capas 0-29 y reservando las capas 30-35 como "cola" (tail) con atención activa pero feed-forward prácticamente desactivado (escala de compuerta en torno a 0,0003 frente a escalas corporales cercanas a 2). El checkpoint ocupa 5,68 GB y se distribuye en un único fichero safetensors ternario.

Es relevante para quienes experimentan con cuantización extrema (ternaria), arquitecturas MoE y formatos de pesos no convencionales, y para evaluar la viabilidad de ejecutar modelos en entornos con memoria limitada mediante el runtime propietario gptrun. El contexto es de 4096 tokens y el vocabulario es inusualmente grande (563.206 entradas), con embeddings atados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con capas lineales ternarizadas (Hodge linear); incluye un gráfico de expertos cuaternario almacenado junto a la compuerta densa |
| Parametros totales | no disponible (el autor no publica el recuento; el checkpoint ocupa 5,68 GB en ternario empaquetado) |
| Parametros activos | no disponible (expertos locales en el fichero: 128; expertos por token: 4) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | Ternario empaquetado (packed ternary) con escalas en bfloat16; cuantización offline |
| Idiomas soportados | Inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors ternario (`hodge-5.1.bnz.ternary.safetensors`) |

Otros parámetros técnicos declarados: hidden size 2560, 36 capas, intermediate size 6912, 20 cabezas de atención, 5 cabezas key-value, tamaño de cabeza 128, vocabulario 563.206, rope theta 500000, activación relu2, embeddings atados. Tokens especiales: bos 128000; eos 128001 y 128009. El checkpoint expone 3.338 tensores frente a los 1.244 de Hodge-5o.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con atención multi-cabeza (20 cabezas de consulta, 5 de clave-valor, tamaño de cabeza 128) y activación relu2 en el feed-forward. Las capas lineales se han cuantizado offline a ternario empaquetado con escalas bfloat16, siguiendo el esquema "Hodge linear". La topología se hereda de Hodge-5: las capas 0-29 conservan las proyecciones densas originales, mientras que las capas 30-35 forman una cola con atención operativa pero feed-forward desactivado por escala (compuerta en torno a 0,0003). La capa 35 incorpora un plano de salida con escala 0,40 sobre una escala primaria de 0,14.

El autor declara que el modelo mezcla como fuente openai/gpt-oss-120b sobre la base Hodge-5, y que el proceso de mezcla almacenó el remanente como planos de dígitos adicionales: unos 2.100 de esos planos están presentes en este fichero y no en Hodge-5o; en el cuerpo su escala es 0, por lo que no contribuyen al producto matricial pero sí ocupan memoria. El checkpoint también almacena un gráfico de expertos cuaternario junto a la compuerta densa `mlp.gate_proj` (ruta relu2); un runtime que añada ese gráfico sobre la compuerta mezclaría un segundo feed-forward en el residual. No se publican datos sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto causal en inglés, con formato conversacional basado en líneas de rol cerradas por el token de fin de turno y arranque de generación en "Assistant: ".
- Razonamiento y respuesta multi-turno dentro de la ventana de 4096 tokens.
- Soporte de arquitectura con expertos (128 expertos locales, 4 por token) almacenados en el fichero, aunque su activación depende del runtime.
- Capacidad multilingüe limitada al inglés según la model card.
- No se declaran capacidades de visión, audio, tool calling ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Experimentación con cuantización ternaria: el modelo sirve como banco de pruebas para medir la degradación de calidad al pasar capas lineales a ternario empaquetado con escalas bfloat16, comparando contra la base Hodge-5.
- Investigación en formatos de pesos no convencionales: permite estudiar cómo afectan los planos de dígitos con escala 0 al consumo de memoria (5,68 GB frente a 4,06 GB de Hodge-5o) y al rendimiento del runtime.
- Evaluación de runtimes propietarios: útil para validar gptrun y su lectura de 3.338 tensores, así como para comparar con implementaciones alternativas que no interpreten el gráfico de expertos cuaternario.
- Prototipado de asistentes conversacionales en inglés con contexto corto (4096 tokens), usando el formato de líneas de rol y los tokens eos declarados.
- Estudio de arquitecturas con cola de capas desactivada: las capas 30-35 con feed-forward apagado permiten analizar el efecto de eliminar cómputo en las últimas capas sobre la calidad de generación.
- Despliegue en entornos con memoria limitada: el tamaño del checkpoint (5,68 GB) hace viable su carga en GPUs de consumo con suficiente VRAM, siempre que el runtime soporte el formato ternario.
- Reproducción de experimentos de mezcla de modelos: dado que el autor declara la mezcla con gpt-oss-120b, sirve para estudiar técnicas de fusión de pesos y su efecto en la topología final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ternario ocupa 5,68 GB en disco; la VRAM necesaria depende del runtime y de si se materializan las escalas bfloat16 y los planos de dígitos, por lo que no se puede estimar con precisión a partir de los datos publicados.
- GPU recomendadas: no disponible. El tamaño del checkpoint sugiere que podría cargarse en GPUs de consumo con 8-12 GB de VRAM, pero el autor no confirma requisitos.
- Cabe en consumer GPU: probablemente en GPUs con al menos 8 GB de VRAM, condicionado al soporte del formato ternario por parte del runtime; no confirmado por el autor.
- Opciones de despliegue: el autor indica exclusivamente gptrun (`gptrun run --config hodge-5.1.bnz.yaml`), que carga el safetensors ternario junto a `config.json` y `tokenizer.json`. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hodge-5.1 | no disponible | 4096 | Ternario empaquetado | no disponible | Hugging Face (76 descargas) |
| Hodge-5o | no disponible | no disponible | Ternario (4,06 GB, 1.244 tensores) | no disponible | Hugging Face (mismo autor) |
| Hodge-5 | no disponible | no disponible | Denso (base) | no disponible | Hugging Face (mismo autor) |
| openai/gpt-oss-120b | 120.000 M (aproximado, MoE) | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face (OpenAI) |

La comparación con modelos de la misma categoría (ternarios o de cuantización extrema) no está disponible en la información proporcionada. Los datos de Hodge-5o y Hodge-5 se limitan a lo que menciona la model card de Hodge-5.1.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue en producción.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está verificado.
- Contexto limitado a 4096 tokens, insuficiente para muchas tareas de documentación larga o agentes con memoria extensa.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad factual del modelo.
- Sesgos: no se documentan sesgos conocidos ni proceso de alineación (RLHF/DPO) en la información disponible.
- Dependencia de un runtime propietario: el modelo requiere gptrun y un formato ternario específico; no hay evidencia de soporte en ecosistemas estándar como transformers, vLLM o llama.cpp.
- Ambigüedad en la arquitectura: la presencia de un gráfico de expertos cuaternario junto a la compuerta densa puede provocar comportamientos distintos según el runtime, incluyendo la mezcla de un segundo feed-forward en el residual si no se interpreta correctamente.
- Planos de dígitos con escala 0: unos 2.100 planos ocupan memoria sin contribuir al cómputo, lo que infla el checkpoint (5,68 GB frente a 4,06 GB de Hodge-5o) sin beneficio funcional aparente.
- Cola con feed-forward desactivado: las capas 30-35 tienen la compuerta a escala 0,0003, lo que reduce la capacidad efectiva del modelo en las últimas capas; el impacto en calidad no está documentado.
- Trazabilidad limitada: el autor no publica recuento de parámetros, datos de entrenamiento ni evaluación, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EncryptidSystems/hodge-5.1
- Modelo base Hodge-5: https://huggingface.co/EncryptidSystems/Hodge-5
- Modelo fuente de la mezcla: https://huggingface.co/openai/gpt-oss-120b
