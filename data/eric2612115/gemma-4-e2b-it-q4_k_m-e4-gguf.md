# Eric2612115/gemma-4-E2B-it-Q4_K_M-e4-GGUF

## Resumen

`Eric2612115/gemma-4-E2B-it-Q4_K_M-e4-GGUF` es una cuantizacion GGUF del modelo `google/gemma-4-E2B-it` de Google DeepMind, preparada por el usuario Eric2612115 para la aplicacion independiente MeKnow (meknowai.com), que ejecuta chat en local en un iPhone. El archivo contiene unicamente la parte de lenguaje: la vision y el audio de Gemma 4 viajan en un archivo `mmproj` separado que no se incluye, por lo que esta copia es solo de texto.

La cuantizacion emplea Q4_K_M con las dos tablas de embeddings (`token_embd` y `per_layer_token_embd`) tambien en Q4_K, lo que reduce el archivo a 2,72 GB frente a los aproximadamente 3,43 GB de un Q4_K_M estandar. El autor mide una perdida de 1,8 puntos en una prueba interna de logica (68,7 % frente a 70,5 %), no un benchmark general.

Es relevante para desarrolladores que necesitan ejecutar un modelo de chat de Google en dispositivos con poca memoria, mediante llama.cpp, con licencia Apache 2.0. Se publico el 30 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4, familia de Google DeepMind; no se detalla en la informacion proporcionada) |
| Parametros totales | 4.647.450.147 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M; tablas `token_embd` y `per_layer_token_embd` en Q4_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (texto en `LICENSE`; enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (archivo unico `gemma4-e2b-Q4_K_M-e4.gguf`) |

Datos adicionales del archivo: 2.717.296.160 bytes (2,72 GB), SHA-256 `ca2bda0756a55e0bb4e338daf67bbaf401a5a4222e8ae4c0704de0def2988825`, tamano del repositorio 2,7 GB. No se ha entrenado ni fusionado nada: solo conversion a GGUF y cuantizacion con llama.cpp.

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna del modelo base. Los metadatos del Hub indican 4.647.450.147 parametros de pesos completos y un modelo base `google/gemma-4-E2B-it` de Google DeepMind; la model card remite a la ficha de Google para limites y usos previstos. El nombre del repositorio y la mencion a `per_layer_token_embd` sugieren tablas de embeddings por capa, pero no se ofrece detalle tecnico al respecto.

No hubo entrenamiento adicional: el autor declara explicitamente que "Nothing was trained or merged into this file", y que el proceso consistio en conversion a GGUF y cuantizacion con llama.cpp. Tampoco se proporcionan datos sobre volumen de tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO) del modelo original. La unica innovacion tecnica descrita es la cuantizacion de las tablas de embeddings a Q4_K, que ahorra unos 0,7 GB respecto al Q4_K_M convencional.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y respuesta a preguntas de logica: el autor reporta una prueba interna de logica con 68,7 % de acierto tras la cuantizacion.
- Ejecucion en dispositivo (tag `on-device`), pensada para un telefono iPhone a traves de la app MeKnow.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub) y con servidores llama.cpp (`llama-server`).
- Capacidades de vision y audio: no disponibles en este archivo, ya que el componente multimodal es un `mmproj` separado que no se incluye; sin el, el modelo solo lee texto.
- Soporte de tool calling, agentes, modo de razonamiento o multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Chat local en movil: la app MeKnow descarga exactamente este archivo en un iPhone para ejecutar conversaciones sin conexion, gracias a que el modelo cabe en 2,72 GB de almacenamiento.
- Asistentes de texto sin servidor: despliegue con `llama-server -m gemma4-e2b-Q4_K_M-e4.gguf` para ofrecer generacion de texto en un equipo de escritorio o un servidor pequeno con una unica GPU de gama media.
- Prototipado rapido de interfaces conversacionales: al ser un GGUF compatible con llama.cpp, se puede integrar en entornos de desarrollo sin infraestructura de inferencia dedicada.
- Evaluacion comparativa de cuantizaciones: util como punto de referencia para medir el coste de bajar las tablas de embeddings a Q4_K frente a un Q4_K_M estandar (3,43 GB), usando la prueba de logica del autor como referencia inicial.
- Aplicaciones con requisitos de memoria estrictos: entornos donde no es posible cargar los 3,43 GB de la variante estandar, como contenedores pequenos o dispositivos en el borde de la red.
- Aplicaciones de chat de texto en entornos regulados: la licencia Apache 2.0 y la ejecucion local facilitan el cumplimiento de requisitos de residencia de datos, siempre que no se necesite procesar imagenes o audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato es una prueba interna de logica del autor: 68,7 % de acierto frente al 70,5 % del modelo sin cuantizar, que el propio autor advierte que no es un benchmark general.

| Prueba | Este archivo (Q4_K_M con embeddings Q4_K) | Modelo sin cuantizar | Nota |
|---|---|---|---|
| Logica (prueba interna del autor) | 68,7 % | 70,5 % | Un solo test interno, no general |

## Requisitos de hardware

- VRAM/RAM estimada: 2,72 GB de peso del archivo; en la practica debe caber un margen adicional para el contexto. No se indica el pico de memoria en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: el autor afirma que el modelo corre en un iPhone dentro de la app MeKnow; el archivo esta disenado para dispositivos con memoria limitada, aunque no se enumeran GPU concretas.
- Opciones de despliegue: llama.cpp (cualquier compilacion reciente con soporte para Gemma 4), mediante `llama-server -m gemma4-e2b-Q4_K_M-e4.gguf`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (gemma-4-E2B-it Q4_K_M-e4) | 4.647.450.147 (metadatos) | No disponible | Logica interna 68,7 % | Apache 2.0 | GGUF en Hugging Face, 2,72 GB |
| google/gemma-4-E2B-it sin cuantizar | No disponible | No disponible | Logica interna 70,5 % | Apache 2.0 | Modelo base de Google |
| Q4_K_M estandar de Gemma 4 E2B it | No disponible | No disponible | No disponible | Apache 2.0 | GGUF, aproximadamente 3,43 GB |

El autor no cita comparaciones con otros modelos de laboratorios distintos; no disponible.

## Limitaciones y advertencias

- Solo texto: sin el archivo `mmproj`, no procesa imagenes ni audio.
- Perdida de calidad por cuantizacion: 1,8 puntos en la prueba interna de logica del autor; el efecto sobre otras tareas no se ha medido.
- Riesgo de alucinacion: el propio autor advierte de que las respuestas pueden ser erroneas y deben verificarse.
- No es un producto de Google: MeKnow es una app independiente no hecha ni avalada por Google.
- Idiomas soportados no documentados en esta ficha; la cobertura linguistica real depende del modelo base.
- Los limites y usos previstos de la ficha de Google para `gemma-4-E2B-it` siguen aplicando.
- No se indica como requisito concreto una version minima de llama.cpp, solo "cualquier compilacion reciente con soporte para Gemma 4".
- Sin descargas ni likes registrados ni validacion externa de la cuantizacion; el SHA-256 publicado permite verificar la integridad del archivo.

## Enlaces

- [Hugging Face: Eric2612115/gemma-4-E2B-it-Q4_K_M-e4-GGUF](https://huggingface.co/Eric2612115/gemma-4-E2B-it-Q4_K_M-e4-GGUF)
- [Modelo base: google/gemma-4-E2B-it](https://huggingface.co/google/gemma-4-E2B-it)
- [Licencia de Gemma 4](https://ai.google.dev/gemma/docs/gemma_4_license)
- [MeKnow](https://meknowai.com)
