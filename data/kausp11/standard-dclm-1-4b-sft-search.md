# Kausp11/standard-dclm-1.4b-sft-search

## Resumen

Standard 1.4B (DCLM-Edu) search fine-tuned es un modelo de lenguaje de tipo decoder-only desarrollado por el usuario Kausp11, derivado del checkpoint base `Kausp11/standard-dclm-1.4b`. Se trata del modelo de comparación (baseline) del proyecto QueryLM: un transformer denso de 24 capas entrenado sobre el corpus DCLM-Edu como texto plano, al que después se le aplica un ajuste fino supervisado de una época sobre conversaciones con bloques de búsqueda web. Su propósito es servir de control experimental frente a `Kausp11/querylm-dclm-1.4b-sft-search`, que comparte arquitectura, cómputo y datos de ajuste pero sí vio bloques de búsqueda durante el preentrenamiento.

La relevancia del modelo es metodológica más que de producto: permite aislar el efecto de introducir un mecanismo de búsqueda durante el preentrenamiento frente a introducirlo solo en la fase de SFT. Sigue una arquitectura estilo nanochat con 24 capas, anchura 2.048, 16 cabezas de atención, feed-forward de 8.192 y dimensión de cabeza 128, con una ventana de contexto de 4.095 tokens. El autor reporta 1.409,6M parámetros y almacena 2.619,1M en safetensors (la diferencia corresponde a los value embeddings).

El modelo se publica bajo licencia Apache 2.0, está pensado únicamente para inglés y requiere `trust_remote_code=True` porque el repositorio incluye su propio `modeling_nanochat.py`. No dispone de plantilla de chat: el formato es texto plano con prefijos `System:`, `User:` y `Assistant:`. No se han publicado resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo nanochat (24 capas, anchura 2.048, 16 cabezas, FFN 8.192, head dim 128) |
| Parametros totales | 1.409,6M reportados; 2.619.083.082 almacenados en safetensors (incluye value embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.095 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards) con código de modelado propio (`modeling_nanochat.py`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de estilo nanochat. El preentrenamiento se realizó sobre DCLM-Edu como texto plano, con más texto de documentos que el modelo QueryLM emparejado, de forma que ambos consumieran el mismo cómputo. No se introdujeron bloques de búsqueda ni anotaciones en esta fase: el modelo ve por primera vez la sintaxis de búsqueda durante el ajuste fino. El optimizador combina Muon para los pesos matriciales (LR pico 0,02828) y AdamW para embeddings y cabeza de salida, con lotes de 256 secuencias de 4.095 tokens (1.048.320 tokens por actualización), 40 pasos de warmup, fase constante y decaimiento lineal hasta el 5% del pico. El presupuesto total fue de 41.936 actualizaciones, 44.0B tokens y 4,51e20 FLOPs en bf16, idéntico al del modelo QueryLM emparejado.

El ajuste fino supervisado reanuda desde el checkpoint de preentrenamiento conservando el estado del optimizador: 33 actualizaciones de 256 secuencias (una época) sobre aproximadamente 53.000 conversaciones usuario-asistente, de las cuales el 21% incluyen bloques de búsqueda al inicio de una frase en los turnos del asistente. Los learning rates son 0,8 veces los picos del preentrenamiento, constantes durante la primera mitad y con decaimiento lineal a cero después. El tokenizador es el de SmolLM2 más cuatro tokens especiales (`<WEB_QUERY>`, `</WEB_QUERY>`, `<WEB_RESPONSE>`, `</WEB_RESPONSE>`), con un vocabulario de 49.156 entradas. El mecanismo de búsqueda es externo: el modelo escribe la consulta entre `<WEB_QUERY>`, el llamante ejecuta su propio recuperador e inserta el pasaje entre `<WEB_RESPONSE>`, y el modelo continúa la respuesta.

## Capacidades

- Generación de texto en inglés con formato de chat en texto plano (prefijos `System:`, `User:` y `Assistant:`, turnos separados por línea en blanco).
- Emisión de consultas de búsqueda web delimitadas por los tokens `<WEB_QUERY>` y `</WEB_QUERY>`, aprendidas durante el ajuste fino.
- Condicionamiento sobre pasajes recuperados externamente insertados entre `<WEB_RESPONSE>` y `</WEB_RESPONSE>` para producir la respuesta final.
- Razonamiento de un solo paso con recuperación externa (el modelo no ejecuta la búsqueda: solo formula la consulta y consume el pasaje).
- No dispone de tool calling genérico, ni de modo de razonamiento extendido, ni de capacidades de visión o audio.
- Capacidad multilingüe limitada al inglés declarado en la model card.
- Sin plantilla de chat: `apply_chat_template` no es aplicable.

## Casos de uso

- Investigación sobre integración de búsqueda en preentrenamiento: sirve como control frente a QueryLM para medir cuánto aporta exponer el modelo a bloques de búsqueda desde la fase de preentrenamiento en lugar de solo en el SFT.
- Respuesta a preguntas con recuperación (RAG) en inglés: el flujo de tres pasos (generar consulta, recuperar con un motor propio como BM25 o una API de búsqueda, insertar el pasaje y responder) encaja directamente con la interfaz de tokens especiales del modelo.
- Prototipado de asistentes conversacionales multi-turno de contexto corto: con 4.095 tokens de ventana y formato de texto plano, es adecuado para diálogos breves donde la recuperación externa suple la falta de conocimiento paramétrico.
- Banco de pruebas de pipelines de recuperación: al ser un modelo pequeño (1,4B reportados) y con licencia Apache 2.0, permite iterar sobre estrategias de consulta y selección de pasajes con coste de cómputo bajo.
- Evaluación comparativa de metodologías de entrenamiento: útil para replicar el experimento del autor y comprobar si el ajuste fino por sí solo basta para que un modelo de texto plano aprenda a emitir consultas útiles.
- Despliegue educativo o de demostración en CPU: el propio autor ejecuta el ejemplo en CPU con bfloat16, lo que facilita demos sin GPU dedicada para flujos de búsqueda de una sola consulta.
- Fine-tuning posterior sobre dominios concretos: al estar bajo Apache 2.0 y cargarse con `transformers`, se puede adaptar a tareas de recuperación específicas manteniendo la sintaxis de bloques de búsqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de evaluación se añadirán más adelante.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 5,2 GB solo para pesos (2.619,1M parámetros almacenados × 2 bytes), más overhead de activaciones y caché KV; en la práctica, en torno a 6-8 GB para contextos cortos.
- En cuantización de 8 bits, los pesos ocuparían del orden de 2,6 GB; en 4 bits, alrededor de 1,3 GB. El autor no publica pesos cuantizados, por lo que habría que generarlos con herramientas externas.
- Cabe en GPU de consumo: una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090 de 24 GB son suficientes en bf16; también es viable en CPU, como demuestra el ejemplo del autor.
- GPU de centro de datos (A100, H100) no son necesarias para inferencia, aunque acelerarían el throughput en lotes grandes.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, ya que el modelo requiere código de modelado propio (`modeling_nanochat.py`) y no se han publicado conversiones a GGUF.
- Latencia y throughput: no disponibles. El autor solo documenta una ejecución en CPU con bfloat16, torch 2.8.0 y transformers 4.56.0, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Standard 1.4B (DCLM-Edu) SFT search | 1.409,6M reportados (2.619,1M almacenados) | 4.095 | Apache 2.0 | Baseline sin bloques de búsqueda en preentrenamiento; SFT con búsqueda |
| Kausp11/querylm-dclm-1.4b-sft-search | Misma arquitectura y cómputo | 4.095 | No disponible en la información | Modelo emparejado; preentrenado con bloques de búsqueda |
| Kausp11/standard-dclm-1.4b | Misma arquitectura | 4.095 | No disponible en la información | Checkpoint base de texto plano, sin SFT de búsqueda |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estos modelos entre sí ni con alternativas de otros autores.

## Limitaciones y advertencias

- No hay resultados de evaluación publicados: no se puede afirmar nada sobre su precisión en tareas de respuesta o recuperación.
- El modelo solo ha visto bloques de búsqueda durante el ajuste fino (33 actualizaciones, una época), por lo que la competencia en la emisión de consultas puede ser frágil frente al modelo QueryLM emparejado.
- Ventana de contexto de solo 4.095 tokens, insuficiente para documentos largos o conversaciones extensas.
- Entrenado únicamente en inglés; el rendimiento en otros idiomas no está caracterizado y previsiblemente será deficiente.
- Riesgo de alucinación inherente a un modelo de 1,4B parámetros: el pasaje recuperado condiciona la respuesta, pero el modelo puede ignorarlo o combinarlo incorrectamente con conocimiento paramétrico.
- El mecanismo de búsqueda requiere que el llamante implemente el recuperador; el modelo no verifica la calidad ni la veracidad del pasaje insertado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; el autor recomienda fijar `revision=` a un commit revisado.
- No hay plantilla de chat, lo que complica la integración con frameworks que esperan una.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre DCLM-Edu, hereda los sesgos del corpus web filtrado.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación hace recomendable validar el modelo en el dominio objetivo antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kausp11/standard-dclm-1.4b-sft-search
- Modelo base: https://huggingface.co/Kausp11/standard-dclm-1.4b
- Modelo emparejado QueryLM: https://huggingface.co/Kausp11/querylm-dclm-1.4b-sft-search
- Dataset de ajuste fino: https://huggingface.co/datasets/Kausp11/querylm-search-sft-data
- Dataset de preentrenamiento DCLM-Edu: https://huggingface.co/datasets/HuggingFaceTB/dclm-edu
- Publicación alternativa con pesos idénticos: https://huggingface.co/Kausp11/searchlm-dclm_nc-sftnc_v4cannsent_baseline_d24_cm44
- Referencia arXiv citada en los tags: arXiv:2611.26809 (no verificada en la información disponible)
