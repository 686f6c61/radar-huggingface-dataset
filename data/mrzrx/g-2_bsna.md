# MrZrX/G-2_BSnA

## Resumen

WikiGPT-124M (publicado en Hugging Face como `MrZrX/G-2_BSnA`) es un transformer decoder-only de tipo GPT-2 Small entrenado desde cero (sin pesos preentrenados) sobre aproximadamente 2.500 millones de tokens de la Wikipedia en ingles. Lo desarrolla el usuario MrZrX y se presenta como un proyecto educativo y experimental orientado a la generacion de texto en ingles.

El modelo sigue la arquitectura clasica de GPT-2 Small: 12 capas, 12 cabezas de atencion, dimension oculta de 768 y 124 millones de parametros, con una ventana de contexto de 512 tokens y tokenizador BPE de tipo `tiktoken` (vocabulario de 50.304 entradas). Tras el preentrenamiento, el autor aplico un ajuste supervisado (SFT) sobre 1.200 pares de preguntas y respuestas del dataset SQuAD, junto con una capa de personalidad y un sistema de rechazo en tres niveles basado en la confianza del modelo.

Su relevancia es principalmente didactica: documenta el ciclo completo de entrenamiento de un LLM desde cero en una unica GPU en la nube (NVIDIA L4), con licencia MIT y pesos exportados en FP16 (unos 248 MB). No compite en capacidad factual ni de razonamiento con modelos de miles de millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 Small (decoder-only transformer) |
| Parametros totales | 124 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos exportados en FP16, ~248 MB) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`) + `config.json` |
| Capas / cabezas / dimension oculta | 12 / 12 / 768 |
| Tokenizador | `tiktoken` (BPE tipo GPT-2, vocabulario 50.304) |
| Datos de preentrenamiento | ~2.500 millones de tokens de `wikimedia/wikipedia` (`20231101.en`) |
| Pasos de preentrenamiento | 9.500 pasos (~262.000 tokens por paso) |
| Postentrenamiento | SFT balanceado sobre 1.200 pares de Q&A de `rajpurkar/squad` + personalidad personalizada y rechazo en 3 niveles |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la configuracion de GPT-2 Small: 12 capas, 12 cabezas de atencion, dimension de embedding de 768 y 124 millones de parametros. Utiliza atencion causal estandar y un tokenizador BPE de `tiktoken` con vocabulario de 50.304 entradas (con padding), equivalente al de GPT-2. La ventana de contexto es de 512 tokens.

El preentrenamiento se realizo desde cero (cero pesos iniciales) sobre aproximadamente 2.500 millones de tokens extraidos de la Wikipedia en ingles (`wikimedia/wikipedia`, version `20231101.en`), durante 9.500 pasos con un tamano de lote de unos 262.000 tokens por paso, en una unica GPU NVIDIA L4. No se menciona el uso de RLHF ni DPO. El postentrenamiento consistio en un ajuste supervisado (SFT) balanceado sobre 1.200 pares de preguntas y respuestas de SQuAD, complementado con una personalidad personalizada y un mecanismo de rechazo en tres niveles condicionado por la confianza del modelo. La innovacion tecnica destacable es precisamente esa "puerta de confianza anti-alucinacion": monitoriza en tiempo real la probabilidad de generacion de tokens y, cuando la confianza es baja, redirige la respuesta a uno de tres niveles de rechazo (admitir honestamente que no lo sabe, rechazo pasivo-agresivo ante preguntas imposibles o privadas, o rechazo sarcastico ante prompts absurdos).

## Capacidades

- Generacion de texto autoregresiva en ingles con fluidez sobre temas enciclopedicos amplios.
- Capacidad basica de responder preguntas factuales gracias al SFT sobre SQuAD.
- Mecanismo de rechazo en tres niveles condicionado por la confianza: admision honesta, rechazo ante preguntas imposibles o privadas y rechazo sarcastico ante prompts sin sentido.
- Personalidad personalizada integrada mediante SFT.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- No dispone de capacidades de vision, audio ni modo de razonamiento explicito.
- Multilingue limitado al ingles (`en`), segun la model card.

## Casos de uso

- Experimentacion educativa en entrenamiento de LLM: sirve como referencia completa y reproducible de un ciclo de preentrenamiento desde cero (tokenizacion, dataset, pasos, SFT) en una sola GPU L4, util para cursos y laboratorios.
- Generacion de texto enciclopedico en ingles: el modelo produce texto fluido sobre temas generales de Wikipedia, adecuado para prototipos de generacion de articulos o resumenes breves dentro de su ventana de 512 tokens.
- Demostracion de rechazo controlado de alucinaciones: el sistema de tres niveles permite ilustrar tecnicas de calibracion de confianza y refusal en un modelo pequeno, replicable en entornos docentes.
- Chat local en CPU: el repositorio incluye `chat_local.py` con dependencias ligeras (`torch` y `tiktoken`), lo que permite ejecutar una demo interactiva en portatiles sin GPU.
- Base para fine-tuning especifico de dominio: al ser un modelo de 124M con licencia MIT, es un punto de partida barato para ajustar con SFT sobre datasets pequenos (Q&A, soporte, documentacion) en una unica GPU de consumo.
- Evaluacion de tecnicas de postentrenamiento: su combinacion de SFT sobre SQuAD y personalidad permite comparar experimentalmente el efecto de distintos esquemas de ajuste en un modelo pequeno.
- Prototipado de pipelines de generacion de texto: integrable en scripts PyTorch para pruebas de concepto de generacion condicionada con prompts cortos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 250-300 MB para los pesos (248 MB en FP16) mas la memoria de activaciones y KV cache para 512 tokens de contexto, que en la practica se mantiene por debajo de 1 GB.
- GPU recomendadas: no requiere GPU; el autor documenta ejecucion en CPU con `chat_local.py`. Para entrenamiento se uso una NVIDIA L4.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en CPU.
- Opciones de despliegue: inferencia directa con PyTorch y el script `chat_local.py` incluido en el repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WikiGPT-124M (`MrZrX/G-2_BSnA`) | 124M | 512 tokens | Desde cero sobre ~2,5B tokens de Wikipedia EN + SFT SQuAD | MIT | Hugging Face (pesos PyTorch) |
| GPT-2 Small (OpenAI) | 124M | 1.024 tokens | Preentrenado en WebText (~40 GB) | MIT (pesos publicados) | Hugging Face / OpenAI |
| GPT-2 Medium (OpenAI) | 355M | 1.024 tokens | Preentrenado en WebText | MIT | Hugging Face |
| DistilGPT-2 | 82M | 1.024 tokens | Destilacion de GPT-2 | MIT | Hugging Face |

La comparativa se basa en datos publicos de los modelos citados; no se dispone de resultados de benchmarks del modelo evaluado que permitan comparar rendimiento numerico.

## Limitaciones y advertencias

- Escala pequena (124M parametros): el propio autor lo describe como modelo educativo y experimental, sin la capacidad de recuperacion factual ni de razonamiento de modelos de miles de millones de parametros.
- Riesgo de alucinacion: aunque incorpora una puerta de confianza y rechazo en tres niveles, el mecanismo se basa en probabilidades de tokens y no garantiza correccion factual.
- Solo ingles: entrenado exclusivamente con texto de Wikipedia en ingles; no hay soporte multilingue documentado.
- Contexto limitado a 512 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Sin soporte documentado de tool calling, agentes, vision ni audio.
- Licencia MIT: permite uso comercial, pero el modelo no esta disenado ni validado para produccion.
- El sistema de rechazo sarcastico o pasivo-agresivo del tercer nivel puede resultar inadecuado en entornos profesionales o de atencion al cliente.
- La model card incluye afirmaciones humoristicas (por ejemplo, "99,9% co-creado con Google Gemini") que no deben interpretarse como datos tecnicos verificables.

## Enlaces

- Hugging Face: https://huggingface.co/MrZrX/G-2_BSnA
- Dataset de preentrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset de SFT: https://huggingface.co/datasets/rajpurkar/squad
