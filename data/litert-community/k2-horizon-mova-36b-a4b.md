# litert-community/K2-Horizon-MoVA-36B-A4B

## Resumen

K2-Horizon-MoVA-36B-A4B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el Institute of Foundation Models (IFM) y redistribuido por la comunidad litert-community en formato LiteRT-LM, el runtime de Google para ejecutar modelos de lenguaje en dispositivos locales. El modelo original cuenta con 36.000 millones de parametros totales, de los cuales 4.000 millones estan activos por token, y esta disenado para generacion de texto en ingles con un modo de razonamiento interno previo a la respuesta.

La version publicada en este repositorio es una cuantizacion mixta a int4 empaquetada en un unico archivo de 22,0 GB con contexto de 4096 tokens, destinada a ejecutarse en GPU de Apple Silicon (validada en un Apple M5 Max de 64 GB) y en CPU x86-64 con Linux. Su relevancia actual radica en que permite ejecutar un MoE de 36B en hardware de consumo con un runtime optimizado para inferencia local, algo poco habitual en modelos de esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles internos de capas y atencion no disponibles |
| Parametros totales | 36.000 millones |
| Parametros activos | 4.000 millones |
| Longitud de contexto | 4096 tokens (contexto de conversacion compartido entre pregunta, razonamiento y respuesta) |
| Tipos de cuantizacion | Mixta int4 (archivo `mixed_int4_ekv4096.litertlm`) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |
| Tamano del archivo | 22,0 GB |
| Libreria | litert-lm (runtime minimo 0.21.0) |
| Backends soportados | CPU y GPU (GPU por defecto) |
| Capacidades declaradas | Thinking: si; vision: no; audio: no |
| Modelo base | IFM/K2-Horizon-MoVA-36B-A4B |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts con 36.000 millones de parametros totales y 4.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. La model card del repositorio de cuantizacion no detalla el numero de capas, la dimension de atencion, el numero de expertos ni el mecanismo de enrutamiento, por lo que esos datos no estan disponibles.

Tampoco se han publicado en la informacion disponible los datos de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas concretas del modelo original. La model card unicamente describe la conversion a LiteRT-LM y el procedimiento de ejecucion, e indica que el modelo "piensa antes de responder" con distintos niveles de esfuerzo de razonamiento (`high`, `medium`, `low`), siendo `high` el recomendado por el autor.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento interno previo a la respuesta (thinking declarado como capacidad).
- Control del nivel de esfuerzo de razonamiento mediante el parametro `reasoning_effort` (`high`, `medium`, `low`).
- Razonamiento aritmetico basico y de sentido comun, demostrado en el ejemplo de la model card (calculo de patas de tres gatos y un loro).
- Generacion de texto autoregresiva con sampler configurado en el propio archivo: top_k 50, top_p 0,95, temperatura 1,0.
- Soporte de streaming de tokens mediante la API de conversaciones de LiteRT-LM, con separacion entre canal de pensamiento y respuesta.
- No soporta vision ni audio.
- No se menciona soporte de tool calling ni de function calling en la informacion disponible.
- No se menciona soporte multilingue distinto del ingles.

## Casos de uso

- Razonamiento local en portatiles Apple Silicon: ejecucion de consultas de razonamiento de varios pasos en un M5 Max con 64 GB de memoria, aprovechando el MoE con 4B activos para obtener velocidades de 63 tokens/s sin depender de la nube.
- Prototipado de asistentes offline: integracion en aplicaciones de escritorio que requieren privacidad total, ya que todo el calculo ocurre en local con un unico archivo de 22 GB descargado via `hf download`.
- Evaluacion de modelos MoE en dispositivos: investigacion sobre el rendimiento de arquitecturas MoE cuantizadas a int4 en GPUs de consumo, comparando esfuerzo de razonamiento `high` frente a `medium` y `low`.
- Generacion de respuestas cortas con razonamiento explicito: tareas donde se quiere auditar el proceso de pensamiento del modelo, accesible en un canal separado antes de la respuesta final.
- Pipeline de CI/CD para pruebas de runtime: validacion de versiones de LiteRT-LM (0.21.0 o superior) y de backends CPU/GPU mediante el script de ejemplo `run.py`.
- Educacion y demostraciones tecnicas: explicacion paso a paso de problemas aritmeticos sencillos, mostrando pensamiento y respuesta por separado.
- Inferencia en servidores Linux sin GPU: ejecucion en CPU x86-64 con un consumo de hasta 47,4 GB de memoria, util para entornos sin acelerador grafico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son de inferencia local: en un Apple M5 Max (64 GB) con LiteRT-LM 0.21.0 y backends GPU, con prompt de 1024 tokens, respuesta de 256 tokens y contexto de 2048, y decodificacion greedy (top_k = 1), el modelo genero 63,0 tokens por segundo consumiendo 23,6 GB de memoria. En CPU Linux x86-64 el consumo alcanzo hasta 47,4 GB, sin medicion de velocidad publicada.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 23,6 GB en Apple M5 Max con backend GPU; hasta 47,4 GB en CPU Linux x86-64. El archivo pesa 22,0 GB en disco.
- GPU recomendadas: Apple M5 Max con 64 GB de memoria unificada (unico dispositivo GPU validado). No se ha probado en GPUs NVIDIA ni AMD.
- GPU de consumo: no se dispone de datos de ejecucion en RTX 4090 u otras GPUs de consumo; la model card indica explicitamente que no se probaron GPUs bajo Linux.
- Opciones de despliegue: LiteRT-LM 0.21.0 o superior (unico runtime soportado), con backend GPU o CPU. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Moviles: no probados segun la model card.
- Latencia y throughput: 63,0 tokens/s en M5 Max con backend GPU en las condiciones descritas; velocidad en CPU no medida. La model card advierte que la velocidad sigue en ajuste.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-MoVA-36B-A4B (LiteRT-LM) | 36B / 4B | 4096 | Apache-2.0 | `.litertlm` | Hugging Face, 582 descargas |
| IFM/K2-Horizon-MoVA-36B-A4B (original) | 36B / 4B | no disponible | no disponible | no disponible | Hugging Face |
| litert-community/K2-Horizon-7B | no disponible (7B nominales) | no disponible | no disponible | `.litertlm`, 6,66 GB | Hugging Face |

El unico comparable directo mencionado en la informacion disponible es la variante original del propio modelo y la version reducida K2-Horizon-7B del mismo repositorio comunitario. No se han proporcionado datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Contexto muy limitado: los 4096 tokens se comparten entre pregunta, pensamiento y respuesta, lo que restringe el modelo a preguntas cortas. Al agotar el presupuesto de tokens la respuesta se corta sin lanzar error.
- Solo texto: sin capacidad de vision ni de audio.
- Solo ingles: no hay soporte multilingue declarado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad, por lo que no hay garantias cuantificadas sobre tasas de alucinacion.
- Sesgos: no hay informacion disponible sobre sesgos conocidos ni sobre el proceso de alineacion del modelo original.
- Licencia Apache-2.0: permite uso comercial con obligacion de incluir aviso de licencia y de cambios realizados; no se han documentado restricciones adicionales en la informacion disponible.
- Version de runtime estricta: requiere LiteRT-LM 0.21.0 o superior; no se ha probado con versiones anteriores.
- Validacion limitada: solo se ha probado en Apple M5 Max con macOS 27.3.1 y en CPU Linux x86-64; no hay datos de GPUs Linux, telefonos ni otras plataformas.
- Consumo elevado de memoria en CPU: hasta 47,4 GB, lo que puede exceder la memoria de muchos equipos.
- Rendimiento en ajuste: la model card advierte que la velocidad de inferencia sigue optimizandose.
- Modelo base sin ficha de entrenamiento publica en esta informacion: no se conocen detalles sobre datos de entrenamiento, alineacion ni evaluaciones del IFM/K2-Horizon-MoVA-36B-A4B original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/K2-Horizon-MoVA-36B-A4B
- Modelo base: https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B
- Version reducida K2-Horizon-7B: https://huggingface.co/litert-community/K2-Horizon-7B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
