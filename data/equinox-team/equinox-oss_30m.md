# Equinox-Team/Equinox-OSS_30M

## Resumen

Equinox-OSS_30M (también denominado Equinox 30M o EquinoxAI-OSS) es un modelo de lenguaje decoder-only de aproximadamente 30,23 millones de parámetros entrenado desde cero por el equipo Equinox Team (empresa EquinoxAI), con Bilal Bera como propietario y fundador. El modelo está orientado específicamente al turco y se presenta como la continuación del proyecto previo de 10M de parámetros (antes llamado BilalAI, ahora renombrado a Equinox).

Arquitectónicamente es un transformer GPT con pre-LayerNorm, embeddings posicionales aprendidos, embeddings de entrada y salida compartidos (tie_embeddings), MLP con activación GELU y atención causal estándar. Con 10 capas, dimensión de modelo 384, 8 cabezas de atención y un vocabulario de 32.004 tokens basado en BERTurk WordPiece, el modelo tiene una longitud de contexto de 512 tokens.

Su relevancia radica en ser un ejemplo de entrenamiento desde cero de un modelo de lenguaje muy pequeño y especializado en un idioma de recursos medios como el turco, con un pipeline completo de preparación de datos, SFT, evaluación y servidor API compatible con OpenAI. No obstante, la información pública disponible es muy limitada y no incluye benchmarks ni licencia explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT) con pre-LayerNorm, embeddings posicionales aprendidos, tie_embeddings, MLP GELU, atención causal |
| Parametros totales | ~30,23 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Turco (entrenado específicamente en turco; no se declaran otros idiomas) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio usa checkpoints `.pt` de PyTorch según la model card) |

Otros parámetros de configuración (`config30m.json`):

| Campo | Valor |
|---|---|
| vocab_size | 32.004 (BERTurk WordPiece + tokens especiales) |
| d_model | 384 |
| n_layers | 10 |
| n_heads | 8 |
| ffn_mult | 4 |
| dropout | 0,1 |
| tie_embeddings | true |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura GPT estándar: transformer decoder-only con pre-LayerNorm, embeddings posicionales aprendidos, embeddings de entrada y salida compartidos, MLP con activación GELU y atención causal. La implementación se encuentra en `model.py` según la model card.

El entrenamiento se realizó en varias fases sobre datos en turco. El corpus base combina `tr_mix10m.txt` (Tatoeba CC BY 2.0 FR + Wikipedia limpia, 671.624 líneas, heredado del proyecto de 10M) y `tr_wiki30m.txt` (de `wikimedia/wikipedia` 20231101.tr, CC BY-SA 4.0, 36.709 artículos, ~79M caracteres). El caché de tokens se genera con `prepare_30m_data.py`, deduplicando líneas, codificando en bloques de 2.000 líneas y añadiendo `<eos>` al final de cada bloque, sin conversión a minúsculas.

Sobre el modelo base se aplicaron múltiples rondas de SFT (supervised fine-tuning) con datos de fuentes como `cisimcik/turkish-chat-max-25k`, `TFLai/Turkish-Alpaca`, `serhatkagans/turkish-chat-sft-v4` y `Quardo/wikipedia-turkish-qa-chattemplate`, combinados con paquetes verificados de matemáticas, gramática, ciencias, identidad, código y sociales. También se realizaron rondas de reparación dirigida, rondas de renombrado de identidad (BilalAI → Equinox) y fusión de checkpoints mediante model soup (`soup30m.py`). No se menciona uso de RLHF, DPO ni otras técnicas de alineación por preferencias.

## Capacidades

- Generación de texto en turco con un modelo decoder-only de 30M de parámetros.
- Conversación multi-turno mediante SFT (la model card describe un pipeline de chat con `chat.py` y servidor API).
- Resolución de problemas matemáticos básicos (el pipeline incluye paquetes de matemáticas, porcentajes, ecuaciones y velocidad).
- Conocimiento de gramática, ciencias, código y temas sociales según los paquetes de SFT.
- Identidad y conocimiento sobre su propio nombre (Equinox) y fundador (Bilal Bera), tras las rondas de renombrado.
- Servidor API compatible con OpenAI (`/v1/chat/completions`) con autenticación por clave API.
- No dispone de base de conocimiento, respuestas preparadas ni retrieval: las respuestas provienen íntegramente del modelo.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking.

## Casos de uso

- Experimentación educativa en entrenamiento de modelos de lenguaje: el repositorio incluye scripts completos de preparación de datos, entrenamiento, SFT, evaluación y fusión de checkpoints, lo que permite reproducir el pipeline desde cero en un entorno de bajo coste.
- Investigación sobre modelos de lenguaje para turco de muy bajo tamaño: sirve como línea base para estudiar el comportamiento de transformers de ~30M de parámetros en un idioma de recursos medios.
- Prototipado de asistentes conversacionales en turco: la model card documenta un servidor API compatible con OpenAI, lo que permite integrar el modelo en aplicaciones locales de chat sin depender de servicios en la nube.
- Demostración de pipelines de SFT iterativo: las múltiples rondas de reparación y renombrado de identidad documentadas en la model card sirven como ejemplo práctico de cómo corregir comportamientos específicos mediante datos de SFT dirigidos.
- Evaluación de técnicas de model soup: el script `soup30m.py` permite fusionar checkpoints, útil para investigar cómo afecta la interpolación de pesos a un modelo pequeño.
- Despliegue local en entornos con recursos muy limitados: con ~30M de parámetros y contexto de 512 tokens, el modelo puede ejecutarse en CPU o en GPU de gama baja para pruebas de concepto.
- Generación de respuestas cortas en turco para tareas acotadas (preguntas de conocimiento general, matemáticas básicas, gramática) dentro de un entorno controlado y sin requisitos de alta calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona scripts de evaluación (`eval_chat30m.py`, `eval_user2_30m.py`, `eval_general30m.py`, `eval_math30m.py`, `eval_skills30m.py`, `eval_stress30m.py`) y la carpeta `txt/` donde se recogen los informes, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con ~30,23M de parámetros en FP32, el peso del modelo ocupa aproximadamente 120 MB; en FP16, unos 60 MB. La memoria total dependerá del framework y del tamaño de lote.
- GPU recomendadas: no disponible. Por el tamaño del modelo, cualquier GPU consumer moderna es sobradamente suficiente; incluso CPU es viable.
- Cabe en GPU consumer: sí, con gran margen, dado el tamaño reducido del modelo.
- Opciones de despliegue: la model card documenta un servidor API propio (`api_server.py`) compatible con OpenAI y un script de chat (`chat.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el propio proyecto menciona su versión anterior de 10M de parámetros (BilalAI), pero no se ofrecen métricas comparativas. Otros modelos de tamaño similar orientados a idiomas específicos no se mencionan en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Equinox-OSS_30M | ~30,23 M | 512 | no disponible | Hugging Face |
| Equinox 10M (versión previa, BilalAI) | ~10 M | no disponible | no disponible | mencionado en la model card |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tamaño muy reducido (~30M de parámetros): la calidad de generación será limitada en comparación con modelos de mayor escala; es esperable un alto riesgo de alucinación y de respuestas incoherentes en temas complejos.
- Contexto muy corto (512 tokens): no apto para tareas que requieran ventanas largas, documentos extensos o conversaciones multi-turno prolongadas.
- Entrenado exclusivamente en turco: no se declara soporte para otros idiomas, por lo que su uso en castellano u otros idiomas no está garantizado.
- Licencia no disponible: no se especifican los términos de uso, lo que impide confirmar si el uso comercial está permitido. Es un caveat importante para producción.
- Sin base de conocimiento ni retrieval: las respuestas provienen únicamente del modelo, lo que aumenta el riesgo de información incorrecta.
- No se documentan técnicas de alineación por preferencias (RLHF, DPO) ni filtros de seguridad; no hay garantías sobre el contenido generado.
- La model card está redactada en turco y la información pública es escasa; no hay benchmarks publicados que permitan evaluar su rendimiento de forma objetiva.
- El repositorio incluye checkpoints en formato `.pt` (PyTorch) y scripts propios; no se ofrecen pesos en formatos estándar como safetensors o GGUF.
- El proyecto ha cambiado de nombre (BilalAI → Equinox) y la identidad del modelo se ha corregido mediante rondas de SFT; esto puede afectar a la consistencia de las respuestas sobre su propia identidad.

## Enlaces

- Hugging Face: https://huggingface.co/Equinox-Team/Equinox-OSS_30M
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo en la búsqueda proporcionada (los resultados corresponden a otros temas: una revista de Barcelona, una plataforma de Sciences Po Aix, la entrada de Wikipedia sobre el equinoccio y una definición de diccionario).
