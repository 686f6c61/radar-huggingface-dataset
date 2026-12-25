# Heronetic/heronetic-1-nano-preview

## Resumen

Heronetic 1 Nano (Preview) es un modelo de lenguaje pequeno (SLM) de tipo causal-LM desarrollado por Heronetic, con 218,1 millones de parametros totales, de los cuales solo 37,0 millones se multiplican por token. El resto de los parametros reside en tablas de busqueda DeepEmbed y n-gram, lo que reduce el coste computacional durante la inferencia. La arquitectura es un transformer de 16 capas con dimension oculta de 384, 6 cabezas de atencion y una ventana de contexto de 2.048 tokens.

El modelo esta disenado para inferencia eficiente y de baja latencia en tareas de clasificacion y generacion en ingles. Se trata de una version preview del modelo base, sin post-entrenamiento aplicado todavia. Su relevancia actual radica en su enfoque hibrido de parametros densos y tablas de busqueda, que permite un rendimiento por encima de modelos SLM mas pequenos (como los de 9,9M de parametros de la misma familia) con un coste de inferencia bajo.

La licencia es Apache 2.0, el repositorio ocupa 0,4 GB y los pesos estan en formato safetensors con codigo personalizado que requiere `trust_remote_code=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con DeepEmbed y n-gram lookup (16 capas, atencion local/global) |
| Parametros totales | 218,1M (218.550.636 segun metadatos del Hub) |
| Parametros activos | 37,0M multiplicados por token |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (anunciada como "coming soon") |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (con codigo personalizado, `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo emplea un transformer causal de 16 capas con dimension oculta de 384, 6 cabezas de atencion y MLP SwiGLU con dimension intermedia de 1.280. La atencion se divide en 11 capas de atencion local (ventana de 256 tokens) y 5 capas de atencion global. Los embeddings no estan atados (untied) y el tokenizador es TokenMonster con un vocabulario de 16K. La innovacion principal es la inclusion de tablas DeepEmbed (6 tablas con escalado MLP por token) y tablas de busqueda n-gram (325K bigramas y 82,5K trigramas), que almacenan parametros fuera del camino de multiplicacion por token.

El preentrenamiento se realizo sobre 20B posiciones (aproximadamente 50B tokens) con los optimizadores MuonEq-R y AdamW. El proceso comenzo con TST, continuo con prediccion estandar de siguiente token y termino con una fase de cooldown. La mezcla de datos incluye Nemotron/ClimbMix, DCLM-X, IFM 360v2, Cosmopedia y Pretrain-behaviors. No se aplico post-entrenamiento (sin RLHF ni DPO) en esta version preview.

## Capacidades

- Generacion de texto en ingles con decodificacion autoregresiva y KV cache.
- Clasificacion de texto mediante puntuacion de etiquetas como continuaciones (API `classify` en la libreria `heronetic_nano.py`).
- Razonamiento aritmetico basico (evaluado con ArithMark-3).
- Comprension de sentido comun y razonamiento fisico elemental (HellaSwag, PIQA, ARC-Easy/Challenge).
- Streaming de texto token a token.
- Inferencia sin dependencia de Transformers mediante un unico archivo `heronetic_nano.py` que solo requiere `torch` y `safetensors`.
- No dispone de soporte de tool calling, function calling, agentes, vision ni audio segun la informacion disponible.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Clasificacion de sentimiento en resenas: el modelo puede puntuar etiquetas como continuaciones del texto (por ejemplo, " positive" / " negative") con la API `classify`, adecuado por su bajo coste y latencia en inferencia.
- Generacion de texto en dispositivos con recursos limitados: al multiplicar solo 37,0M de parametros por token, es viable en CPU o GPU consumer para tareas de autocompletado y generacion corta.
- Prototipado de pipelines de NLP en ingles: su integracion sencilla con Transformers o con el archivo unico `heronetic_nano.py` permite pruebas rapidas de generacion y clasificacion sin infraestructura compleja.
- Investigacion sobre arquitecturas hibridas con tablas n-gram y DeepEmbed: el modelo sirve como caso de estudio reproducible con licencia Apache 2.0 para experimentar con memorizacion de n-gramas y parametros fuera del camino denso.
- Generacion de texto de baja latencia en entornos de streaming: el soporte de `stream()` y KV cache permite emitir texto incrementalmente en aplicaciones interactivas ligeras.
- Tareas de benchmarking de SLMs: sus resultados publicados en HellaSwag, ARC, PIQA y ArithMark-3 permiten usarlo como referencia base en estudios comparativos de modelos pequenos.
- Clasificacion de documentos cortos por etiquetas predefinidas: con un contexto de 2.048 tokens, es adecuado para textos breves donde la puntuacion por continuacion resulta suficiente.

## Benchmarks y rendimiento

Evaluaciones zero-shot publicadas en la model card:

| Benchmark | Puntuacion (%) | Baseline aleatorio (%) |
|---|---:|---:|
| HellaSwag | 35,48 | 25,00 |
| ARC-Easy | 45,45 | ~25,00 |
| ARC-Challenge | 26,71 | ~25,00 |
| PIQA | 63,66 | 50,00 |
| ArithMark-3 | 38,00 | N/A |

El Intelligence Index v1 estimado es 18,45 (para la version v2 se estima 15,7, ya que ArithMark-4 no es publico).

Comparativa dentro de la familia Heronetic:

| Modelo | Parametros totales | Intelligence Index v1 | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | ArithMark-3 |
|---|---|---|---|---|---|---|---|
| heronetic-1-nano-preview | 218,1M | 18,45 | 35,48 | 45,45 | 26,71 | 63,66 | 38,00 |
| heron1i-flash-lite-v2 | 9,9M | 11,11 | 28,86 | 38,89 | 23,38 | 58,54 | 36,70 |
| heron1i-flash-lite | 9,9M | 10,31 | 28,36 | 36,20 | 24,15 | 58,54 | 35,60 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 218,1M de parametros en float32, los pesos ocupan aproximadamente 0,87 GB; en fp16/bf16, unos 0,44 GB; en cuantizacion de 8 bits, unos 0,22 GB (aunque la cuantizacion oficial esta marcada como "coming soon").
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM efectiva para fp16; el modelo es ejecutable tambien en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (GTX 1060 6GB, RTX 3060, RTX 4090, etc.), e incluso en GPU integradas con suficiente memoria compartida.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y el archivo `heronetic_nano.py` (solo requiere `torch` y `safetensors`), con soporte de generacion, streaming y clasificacion. No se menciona soporte para vLLM, Ollama, llama.cpp ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card menciona el comando `--speed` en `heronetic_nano.py` para medir velocidad, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento relevante |
|---|---|---|---|---|
| heronetic-1-nano-preview | 218,1M (37,0M activos por token) | 2.048 | Apache 2.0 | Intelligence Index v1: 18,45; PIQA 63,66; HellaSwag 35,48 |
| heron1i-flash-lite-v2 | 9,9M | no disponible | no disponible en la informacion | Intelligence Index v1: 11,11; PIQA 58,54; HellaSwag 28,86 |
| heron1i-flash-lite | 9,9M | no disponible | no disponible en la informacion | Intelligence Index v1: 10,31; PIQA 58,54; HellaSwag 28,36 |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es una version preview sin post-entrenamiento (sin RLHF ni DPO), por lo que la calidad en tareas de instruccion y alineacion es limitada.
- El modelo solo soporta ingles; no hay capacidades multilingues declaradas.
- El contexto maximo es de 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinacion y de generar contenido danino o ofensivo, segun advierte el propio autor.
- Puede reflejar sesgos presentes en los datos de entrenamiento (Nemotron/ClimbMix, DCLM-X, IFM 360v2, Cosmopedia, Pretrain-behaviors).
- No esta destinado a aplicaciones de alto riesgo donde salidas inexactas puedan causar dano.
- Requiere `trust_remote_code=True` por el uso de codigo personalizado, lo que implica ejecutar codigo del repositorio con los riesgos de seguridad asociados.
- La cuantizacion oficial aun no esta disponible ("coming soon"), lo que limita opciones de despliegue optimizado.
- Los resultados en benchmarks razonamiento (ARC-Challenge 26,71%, apenas por encima del azar) indican poca capacidad en tareas complejas.

## Enlaces

- Hugging Face: https://huggingface.co/Heronetic/heronetic-1-nano-preview
- Web del autor: https://heronetic.com
- Repositorio del autor en Hugging Face: https://huggingface.co/Heronetic
