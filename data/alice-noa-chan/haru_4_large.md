# alice-noa-chan/haru_4_large

## Resumen

Haru v4 Large es un modelo de lenguaje causal de tipo decoder-only, desarrollado por el usuario alice-noa-chan, especializado en la continuacion de historias cortas en coreano. Con 98.761.216 parametros, arquitectura densa de 14 capas y una anchura oculta de 768, se presenta como el checkpoint de mayor capacidad de la familia Haru v4, entrenado sobre un subconjunto filtrado del dataset psymon/Tiny-Ko-Stories.

El modelo destaca por su enfoque acotado: no dispone de ajuste por instrucciones ni de tunelado de chat, y su funcion es continuar aperturas narrativas planas en coreano. Incorpora innovaciones tecnicas concretas como normalizacion de query y key, puertas de cabeza de atencion, SwiGLU, embeddings compartidos y una puerta de canal de rango seis anadida en la ultima capa de atencion durante el reentrenamiento.

Es relevante ahora por su publicacion reciente (diciembre de 2026) y por ser un ejemplo de modelo pequeno (menos de 100 millones de parametros) con licencia MIT, apto para experimentacion en consumer GPU, aunque con un alcance muy limitado: solo coreano, contexto configurado de 2.048 tokens y una ventana maxima de entrenamiento de 256 objetivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, causal LM |
| Parametros totales | 98.761.216 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens configurados; ventana maxima de entrenamiento de 256 objetivos |
| Tipos de cuantizacion | No disponible (pesos almacenados en float32 safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Coreano (ko) |
| Licencia | MIT (los pesos y el codigo incluido); el dataset fuente mantiene licencia CC BY 4.0 |
| Formato de pesos | Safetensors (float32) |

Otras especificaciones relevantes:

| Propiedad | Valor |
|---|---|
| Capas decoder | 14 |
| Anchura oculta | 768 |
| Cabezas query / key-value | 12 / 4 |
| Anchura feed-forward | 1.984 |
| Vocabulario | 16.384 |
| Actualizaciones seleccionadas / totales | 61.968 / 61.968 |
| Objetivos de prediccion hasta la actualizacion seleccionada | 404.460.612 |
| Tamanio de batch de entrenamiento | 64 ventanas |
| Padding ID | 0 |
| EOS ID | 1 |

## Arquitectura y entrenamiento

El modelo es un decoder denso de 14 capas con atencion causal, posiciones rotatorias parciales, normalizacion de query y key, puertas de cabeza de atencion, activacion SwiGLU y embeddings compartidos entre entrada y salida. La anchura oculta es de 768 con 12 cabezas de query y 4 cabezas key-value, y el feed-forward tiene 1.984 unidades. El vocabulario es de 16.384 tokens, con ID 0 para padding e ID 1 para EOS.

El entrenamiento partio de un modelo padre que completo una pasada sobre las mismas historias coreanas. Sobre ese punto de partida se anadio una puerta de canal de rango seis en la ultima capa de atencion, se reiniciaron los optimizadores y se entrenaron todos los pesos durante dos pasadas adicionales, con un total de 61.968 actualizaciones seleccionadas y 404.460.612 objetivos de prediccion en la segunda fase. El entrenamiento empleo BF16, Muon y AdamW, con 620 actualizaciones de warmup seguidas de decaimiento coseno. El checkpoint seleccionado acumula 606.690.916 objetivos de prediccion entre ambas fases, incluyendo historias repetidas, y la actualizacion final fue la seleccionada.

Los datos proceden de una division filtrada de historias coreanas derivada de psymon/Tiny-Ko-Stories (CC BY 4.0). El preprocesado elimino duplicados y registros marcados, separo historias de validacion y codifico cada documento en ventanas independientes. No se incluyen archivos del corpus en el repositorio. El checkpoint final minimizo la perdida sobre 1.024 historias de validacion; sobre otras 9.078 historias de validacion reservadas para evaluacion, la log-verosimilitud negativa media fue de 1,8116 nats por objetivo no padding y la perplejidad de 6,12.

## Capacidades

- Generacion de texto narrativo en coreano: continuacion de historias cortas a partir de una apertura plana.
- Modelo base sin ajuste por instrucciones ni tunelado de chat; no responde a comandos conversacionales.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso en el modelo base.
- Capacidad multilingue limitada exclusivamente al coreano segun la metadata del Hub.
- Modulo opcional de razonamiento experimental en el modelo hermano haru_4_reasoning, con cinco niveles de esfuerzo (none, low, medium, high, xhigh) que ejecutan 0, 1, 2, 4 y 8 pasadas adicionales.
- No dispone de capacidades de vision ni audio documentadas.

## Casos de uso

- Generacion de microrelatos en coreano: el modelo recibe una apertura narrativa y la continua con 64 tokens o mas, usando temperatura 0,8 y top_p 0,92, lo que permite producir variaciones de una misma premisa para ejercicios creativos o prototipado editorial.
- Prototipado de asistentes narrativos para aplicaciones educativas en coreano: al ser un modelo de menos de 100 millones de parametros y licencia MIT, puede desplegarse en entornos con recursos limitados para generar cuentos breves en clases de idioma.
- Investigacion sobre modelos pequenos de lenguaje: sirve como caso reproducible de entrenamiento con Muon y AdamW, puertas de atencion y embeddings compartidos, con el codigo y las recetas publicadas en GitHub.
- Evaluacion de tecnicas de continuacion de texto con ventanas cortas: su ventana maxima de entrenamiento de 256 objetivos lo hace adecuado para estudiar el comportamiento de modelos con contexto configurado de 2.048 tokens pero entrenados en secuencias cortas.
- Generacion de datos sinteticos narrativos en coreano: el modelo puede producir borradores de historias que luego se filtran y se usan para aumentar corpora de entrenamiento de modelos mayores.
- Demo interactiva en Hugging Face Spaces o entornos locales: su tamano de repositorio de 0,4 GB y sus pesos en safetensors float32 permiten cargarlo en portatiles con GPU consumer para demostraciones de generacion de historias.
- Estudio de degradacion de coherencia a largo plazo: la evaluacion interna de 48 preguntas pareadas, donde acerto 2 de 48 y eligio la misma respuesta en 46 pares, lo convierte en un banco de pruebas para medir consistencia factual en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de evaluacion son internos:

| Metrica | Valor |
|---|---|
| NLL media en 9.078 historias de validacion reservadas | 1,8116 nats por objetivo no padding |
| Perplejidad en el mismo conjunto | 6,12 |
| Preguntas pareadas respondidas correctamente | 2 de 48 |
| Pares con la misma respuesta elegida | 46 de 48 |

Los autores advierten que las puntuaciones por token dependen del vocabulario y no comparan directamente modelos con tokenizadores distintos, y que estas comprobaciones de desarrollo no establecen rendimiento general de razonamiento, creatividad ni benchmarks publicos.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,4 GB para los pesos (98,7 millones de parametros a 4 bytes), mas memoria para activaciones y cache KV, que con 2.048 tokens de contexto y 4 cabezas KV de 14 capas resulta muy reducida.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requieren A100 ni H100.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: el autor documenta transformers con trust_remote_code=True y un CLI propio (python -m haru.hub_inference) con Python 3.11 o superior. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| Haru v4 Large | 98,7 M | 2.048 configurados / 256 en entrenamiento | Coreano | MIT | NLL 1,8116; perplejidad 6,12; 2/48 en preguntas pareadas |
| Haru v4 | No disponible | No disponible | Coreano | MIT (segun coleccion) | No disponible |
| Haru v4 Student | No disponible | No disponible | Coreano | MIT (segun coleccion) | No disponible |
| Haru v4 Reasoning | No disponible | No disponible | Coreano | MIT (segun coleccion) | No disponible |

La familia Haru v4 incluye variantes base, Large, Student y Reasoning; no se han proporcionado datos de parametros, contexto ni benchmarks de las otras variantes en la informacion disponible, por lo que la comparativa cuantitativa con modelos externos no esta disponible.

## Limitaciones y advertencias

- Solo soporta coreano; no hay evidencia de capacidades en otros idiomas.
- No es un modelo de chat ni de instrucciones: no responde a comandos conversacionales ni a formatos de sistema.
- Riesgo elevado de repeticion de texto, invencion de detalles y contradiccion de hechos previos, segun la propia model card.
- Puede producir material inapropiado; los autores recomiendan revisar las salidas antes de compartirlas con menores.
- La evaluacion interna muestra un rendimiento muy bajo en consistencia factual: 2 aciertos de 48 en preguntas pareadas y la misma respuesta en 46 pares.
- El filtrado de datos no garantiza seguridad ni privacidad de los contenidos.
- Contextos superiores a los usados en entrenamiento (256 objetivos) no han sido probados; el contexto configurado de 2.048 tokens no implica calidad en ventanas largas.
- El codigo requiere trust_remote_code=True y revision manual de los archivos Python antes de habilitarlo.
- La licencia MIT cubre pesos y codigo, pero el dataset fuente retiene su licencia CC BY 4.0, lo que puede afectar a la redistribucion de derivados entrenados con el.
- Las puntuaciones por token no son comparables con modelos de tokenizadores distintos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alice-noa-chan/haru_4_large
- Variante Haru v4: https://huggingface.co/alice-noa-chan/haru_4
- Variante Student: https://huggingface.co/alice-noa-chan/haru_4_student
- Variante Reasoning: https://huggingface.co/alice-noa-chan/haru_4_reasoning
- Coleccion Haru v4: https://huggingface.co/collections/alice-noa-chan/haru-6abb683d0a8b9677162d7704
- Repositorio GitHub: https://github.com/alice-noa-chan/haru
- Comparativa de esfuerzo de razonamiento: https://github.com/alice-noa-chan/haru/blob/main/docs/prompt_comparison.md
- Dataset fuente: https://huggingface.co/datasets/psymon/Tiny-Ko-Stories
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
