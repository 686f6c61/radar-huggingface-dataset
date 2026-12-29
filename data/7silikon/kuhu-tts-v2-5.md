# 7silikon/kuhu-tts-v2.5

## Resumen

Kuhu TTS v2.5 es un modelo de síntesis de voz (text-to-speech) en streaming desarrollado por 7 Silikon, orientado a llamadas de voz con IA en el mercado indio (prefijo +91) y con cobertura de 14 idiomas de la región. Se distribuye como biblioteca MLX para Apple Silicon y está optimizado para latencia muy baja en hardware local: según la model card, alcanza un primer fotograma de GPU de 6,96 ms en P50 y un primer byte PCM por HTTP de 11,72 ms en P50 sobre un MacBook Pro con M1 Pro.

La relevancia del modelo reside en su enfoque de despliegue en el borde: no requiere GPU de centro de datos y compite en latencia con APIs en la nube que suman el RTT de red desde Delhi. La versión 2.5 no cambia los pesos neuronales de la v2, sino el runtime, el planificador de lotes y la higiene de voces, con mejoras declaradas del 28 % en el primer fotograma de GPU y del 42 % en la latencia P90 con lote de 30 peticiones mixtas.

Conviene señalar que el repositorio es una tarjeta de evaluación de un modelo propietario de código cerrado: los pesos y los estados de clonación de voz (.pt) son privados y el acceso se ofrece mediante API. No se publican parámetros, arquitectura interna ni contexto, por lo que esos campos figuran como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo neuronal de TTS en streaming, runtime MLX para Apple Silicon; arquitectura interna no publicada) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 14: hindi (hi), inglés (en), maratí (mr), guyaratí (gu), bengalí (bn), tamil (ta), telugu (te), canarés (kn), malabar (ml), panyabí (pa), odia (or), asamés (as), urdu (ur); la etiqueta de idiomas de la ficha lista 13 códigos, mientras que la model card declara 14 idiomas, incluido hinglish |
| Licencia | Propietaria, todos los derechos reservados (proprietary-all-rights-reserved); sin cesión de derechos para reutilización, redistribución o entrenamiento |
| Formato de pesos | No disponible (pesos privados; el repositorio publica datos de benchmark y audio de muestra) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura neuronal interna: no se indica si se trata de un transformer autorregresivo, un modelo no autorregresivo, un códec neuronal o una combinación. Lo que sí se documenta es la capa de ejecución: el modelo se sirve mediante MLX sobre Metal en Apple Silicon, con un planificador de lotes que aplica una ventana de gracia de 2,5 ms en reposo para agrupar peticiones y un pre-roll de 10 ms sin clics más un fundido de entrada de 2 ms.

Tampoco se detallan el volumen de tokens de entrenamiento, la composición del corpus ni si hubo ajuste por RLHF o DPO. La evolución de versiones publicada indica que los pesos de la v2 no cambiaron en la v2.5 y que las mejoras proceden de optimizaciones de runtime, planificador, limpieza de voces y concurrencia; la v3.0 se reserva para un nuevo checkpoint entrenado. Se mencionan seis voces de estudio limpias y estados de clonación de voz en formato .pt, ambos privados.

## Capacidades

- Generación de voz en streaming con latencia de primer fotograma muy reducida (6,96 ms en GPU P50; 11,72 ms de primer byte PCM por HTTP P50).
- Síntesis en 14 idiomas indios, con soporte explícito de hindi, inglés e hinglish.
- Modo de clonación de voz mediante estados .pt privados (no incluidos en el repositorio público).
- Concurrencia verificada de hasta 48 llamadas HTTP en paralelo sin caché, con un acantilado de rendimiento documentado entre C=48 y C=49.
- Salida limpia sin clics gracias al pre-roll de 10 ms y al fundido de entrada de 2 ms.
- Rendimiento en tiempo real de 13,4× (RTF de 0,0749 en P50).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento.

## Casos de uso

- Atención al cliente telefónica automatizada en India: el modelo cubre 14 idiomas regionales y mantiene latencias de primera sílaba de 21,72 ms en P50 por HTTP local, lo que permite respuestas conversacionales naturales en agentes de voz sobre líneas +91.
- Agentes de voz para cobros y confirmación de pedidos: la concurrencia verificada de 48 llamadas paralelas sin caché permite atender picos de campañas salientes desde un único equipo Apple Silicon.
- Systems de IVR multilingües: la cobertura de hindi, tamil, telugu, bengalí, maratí, guyaratí, canarés, malabar, panyabí, odia, asamés y urdu permite enrutar menús y avisos en el idioma del llamante sin motores adicionales.
- Despliegue en el borde sin GPU de centro de datos: al ejecutarse en MLX sobre un M1 Pro con 32 GB de memoria unificada, encaja en instalaciones locales con requisitos de soberanía de datos o conectividad limitada.
- Prototipado y evaluación de productos de voz: el conjunto público de verificación (174 WAV en frío, 4 CSV y JSON) permite reproducir las métricas de latencia y comparar con motores en la nube.
- Locución de contenidos en hinglish: el soporte declarado de hinglish resulta adecuado para anuncios, avisos y formación dirigidos a audiencias urbanas indias que mezclan hindi e inglés.
- Integración en pipelines de telefonía en tiempo real: el primer byte PCM por HTTP en 11,72 ms deja margen para el reconocimiento de voz y el razonamiento del agente dentro del presupuesto de latencia de una conversación.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en un Apple M1 Pro (MacBookPro18,1, GPU Metal de 16 núcleos, 32 GB de memoria unificada, alimentación de red, sin GPU H100 y sin caché de salida, 0/144):

| Metrica | P50 | P90 | P95 | Min | Max |
|---|---:|---:|---:|---:|---:|
| Primer fotograma GPU | 6,96 ms | 7,52 ms | 7,89 ms | 6,52 ms | 9,80 ms |
| Primer byte PCM TTFB (HTTP) | 11,72 ms | 12,40 ms | 13,11 ms | 11,29 ms | 17,37 ms |
| Silencio inicial | 10,0 ms | 10,0 ms | 10,0 ms | 10,0 ms | 20,0 ms |
| Primer audio audible (−40 dBFS) | 21,72 ms | 22,52 ms | 23,57 ms | 21,29 ms | 31,95 ms |
| Velocidad en tiempo real (RTF) | 0,0749 (13,4×) | 0,0778 | — | — | 0,0894 |

Valores atípicos con audio audible superior a 80 ms: 0 de 144. Evolución entre versiones:

| Metrica | v1 (24 dic) | v2.0 (27 dic) | v2.5 (29 dic) | Delta v2.0 a v2.5 |
|---|---:|---:|---:|---:|
| Primer fotograma GPU P50 (B=1) | 11,7 ms | 9,67 ms | 6,96 ms | −28 % |
| Primer fotograma Amit FP32 P50 | No disponible | 16,3 ms | 6,96 ms | −57 % |
| Throughput en tiempo real | ~10× | 11,4× | 13,4× | +17,5 % |
| B=30 mixto GPU P90 sin caché | No disponible | 123,8 ms | 71,7 ms | −42 % |
| B=30 mixto audible P90 sin caché | 207,2 ms | 202,7 ms | 120,94 ms | −40 % |
| Concurrencia HTTP máxima sin caché | B=30 (2,51 GB) | B=30 mixto | C=48 | Nuevo techo verificado |

Comparativa declarada frente a 11 motores indios y globales (mediciones públicas de noviembre de 2026 desde Delhi, con RTT de red incluido en los motores en la nube):

| Motor | Primer byte o fotograma P50 | Primer sonido P50 | Primer sonido P90 |
|---|---:|---:|---:|
| Kuhu v2.5 (GPU, local) | 6,96 ms | 16,96 ms (sin gracia) | 17,52 ms |
| Kuhu v2.5 (HTTP, local) | 11,72 ms | 21,72 ms | 22,52 ms |
| Murf Falcon 2.1 | 94 ms | 129 ms | No disponible |
| ElevenLabs Flash v2.5 | 182 ms | 204 ms | No disponible |
| Cartesia Sonic 3.6 | 76 ms | 209 ms | No disponible |
| Twenty2 (Shiprocket) | 43 ms | 216 ms | No disponible |
| Smallest.ai Lightning v3.1 | 155 ms | 221 ms | No disponible |
| ElevenLabs v4 Turbo | 220 ms | 260 ms | No disponible |
| Gnani Timbre v3.0 | 213 ms | 278 ms | No disponible |
| Sarvam Bulbul v4 Flash | 190 ms | 310 ms | No disponible |
| Sarvam Bulbul v3 | 188 ms | 330 ms | No disponible |
| Fish Audio Drama 3 | 357 ms | 396 ms | No disponible |
| OpenAI gpt-4o-mini-tts | 757 ms | 1.053 ms | No disponible |

No se han publicado resultados de benchmarks de calidad de voz (MOS, WER del reverso, similitud de altavoz) ni de tareas estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de TTS.

## Requisitos de hardware

- Inferencia verificada en un MacBook Pro con Apple M1 Pro, GPU Metal de 16 núcleos y 32 GB de memoria unificada.
- No se publica la VRAM ni la memoria unificada mínima necesaria; el dato de 32 GB corresponde al equipo de pruebas, no a un requisito documentado.
- No hay soporte documentado para GPU NVIDIA (A100, H100, RTX 4090) ni para CUDA; el runtime es MLX sobre Metal.
- Consumo de memoria bajo carga: 2,51 GB con lotes de 30 peticiones en la versión v2; no se publica el consumo de la v2.5.
- Despliegue mediante MLX y servicio HTTP propio del autor; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 13,4× en tiempo real (RTF 0,0749 en P50); P90 de primer audio audible de 120,94 ms con lote mixto de 30 peticiones sin caché.
- Techo de concurrencia HTTP: 48 llamadas paralelas seguras sin caché; el rendimiento se degrada a partir de 49.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Latencia primer sonido P50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuhu TTS v2.5 (local, GPU) | No disponible | No disponible | 16,96 ms (sin gracia) | Propietaria, todos los derechos reservados | Pesos privados; API en 7silikon.com |
| Murf Falcon 2.1 | No disponible | No disponible | 129 ms (con RTT de Delhi) | Propietaria | API en la nube |
| Sarvam Bulbul v4 Flash | No disponible | No disponible | 310 ms (con RTT de Delhi) | Propietaria | API en la nube |
| ElevenLabs Flash v2.5 | No disponible | No disponible | 204 ms (con RTT de Delhi) | Propietaria | API en la nube |

Advertencia de comparación: las cifras de Kuhu v2.5 corresponden a ejecución local sin RTT de internet, mientras que las de los motores en la nube incluyen el RTT desde Delhi, tal como reconoce la propia model card. La comparación es por tanto favorable al modelo local en latencia absoluta, pero no es homogénea en condiciones de red.

## Limitaciones y advertencias

- Los pesos no son públicos: el repositorio es una tarjeta de evaluación y solo se ofrece acceso mediante API; no es posible descargar ni ejecutar el modelo por cuenta propia.
- La licencia es propietaria con todos los derechos reservados y prohíbe expresamente la reutilización, la redistribución y el entrenamiento; cualquier uso comercial requiere acuerdo con 7 Silikon según sus términos.
- Ejecución restringida a Apple Silicon mediante MLX; no hay soporte documentado para CUDA ni para GPU de centro de datos, lo que limita el escalado horizontal.
- No se publican métricas de calidad de voz (MOS, inteligibilidad, similitud de altavoz), sesgos por idioma o dialecto, ni evaluación de alucinaciones o artefactos en textos largos.
- El conjunto de pruebas se limita a 144 peticiones en un único equipo; las cifras de concurrencia y latencia no están validadas en otros modelos de chip ni en producción con carga real.
- La cobertura de idiomas se declara como 14 en la model card pero la etiqueta de la ficha lista 13 códigos; la discrepancia no se resuelve en la documentación.
- El rendimiento con lote de 30 peticiones sin caché se degrada notablemente (P90 de audio audible de 120,94 ms en v2.5), por lo que los despliegues de alta concurrencia deben presupuestar ese margen.
- No se documenta el tratamiento de texto fuera del dominio indio, la normalización de números y abreviaturas ni el comportamiento con entradas mal formadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/7silikon/kuhu-tts-v2.5
- Blog detallado de benchmark (v1 vs v2.0 vs v2.5 vs 11 motores): https://7silikon.com/blogs/kuhu-tts-v2-5-latency-concurrency-benchmark-report
- Conjunto de datos público de verificación (174 WAV en frío, 4 CSV y JSON): https://huggingface.co/datasets/7silikon/kuhu-tts-v2.5-benchmark
- JSON de benchmark legible por máquina: https://7silikon.com/api/public-media/benchmarks/kuhu-tts-v2.5-benchmark.json
- Acceso a la API del modelo: https://7silikon.com/models/tts
- Agentes de voz con IA en producción: https://7silikon.com/ai-voice-agents
- Términos de licencia: https://7silikon.com/terms
