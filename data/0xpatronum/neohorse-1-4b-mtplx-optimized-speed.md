# 0xPatronum/NeoHorse-1-4B-MTPLX-Optimized-Speed

## Resumen

NeoHorse-1-4B-MTPLX-Optimized-Speed es un pack cuantizado en 4 bits del modelo TokenRhythm/NeoHorse-1-4B, publicado por el usuario 0xPatronum para su uso con MTPLX, un runtime de decodificacion especulativa orientado a Apple Silicon. El paquete anade de vuelta la cabeza de prediccion multi-token (MTP) y el vision tower procedentes de Qwen/Qwen3.5-4B, que la release original de NeoHorse no incluia, de modo que MTPLX puede generar borradores de tokens de forma nativa.

El modelo resuelve un problema muy concreto: acelerar la inferencia de un modelo de 4B en hardware Apple mediante decodificacion especulativa sin perdida de calidad, ya que cada token propuesto se verifica con el modelo principal. El resultado medido por el autor es de aproximadamente 143 tokens por segundo en decodificacion con MTP sobre Apple Silicon con MTPLX 3.0.0 y un prompt corto.

Es relevante ahora porque demuestra el patron de reutilizar cabezas MTP de un modelo base (Qwen3.5-4B) para habilitar speculative decoding en derivados que las omiten, todo bajo licencia Apache-2.0 y con pesos en formato MLX safetensors de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B, segun la model card) con cabeza MTP anadida |
| Parametros totales | No disponible (el ID indica 4B, dato no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine (cuantizacion MTPLX Forge) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El paquete parte de TokenRhythm/NeoHorse-1-4B, un modelo de generacion de texto de aproximadamente 4B parametros segun su identificador, y lo cuantiza con MTPLX Forge en 4 bits afines, siguiendo el estilo de los tiers oficiales Optimized Speed / Balance / Quality. Sobre esa base, el autor injerta la cabeza de prediccion multi-token (MTP) y el vision tower de Qwen/Qwen3.5-4B, que la release original de NeoHorse no incluia.

La innovacion tecnica principal es la decodificacion especulativa nativa mediante MTPLX: la cabeza MTP propone tokens que el modelo principal verifica, por lo que la salida es identica a la decodificacion estandar. Como la cabeza se entreno sobre el modelo base y no sobre NeoHorse, la tasa de aceptacion puede ser algo inferior a la de una cabeza emparejada. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation).
- Decodificacion especulativa con MTP para acelerar la inferencia en Apple Silicon.
- Vision: el paquete reincorpora el vision tower de Qwen3.5-4B, aunque la model card no detalla tareas de vision concretas.
- Razonamiento, codigo y matematicas: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Reescritura rapida de texto en local: el propio autor indica que el tier Optimized Speed es el mas rapido y adecuado para reescrituras breves, con unos 143 tok/s en Apple Silicon.
- Asistentes conversacionales en Mac: el modelo se sirve con `mtplx serve` sobre Apple Silicon, lo que permite desplegar un chatbot local sin GPU dedicada.
- Prototipado de aplicaciones de texto en portatiles Apple: con 3.1 GB en disco y 4 bits, cabe en equipos con memoria unificada moderada para pruebas de concepto.
- Evaluacion de decodificacion especulativa: util como banco de pruebas para medir tasas de aceptacion de cabezas MTP injertadas frente a cabezas emparejadas.
- Generacion de texto en entornos con restricciones de red o privacidad: al ejecutarse localmente con pesos descargados via `hf download`, permite procesar texto sin enviar datos a la nube.
- Base para pipelines de vision-lenguaje experimentales: al reincorporar el vision tower de Qwen3.5-4B, puede servir para explorar tareas multimodales, aunque sin garantias documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la velocidad medida por el autor: aproximadamente 143 tok/s en decodificacion con MTP sobre Apple Silicon, MTPLX 3.0.0 y prompt corto.

## Requisitos de hardware

- VRAM/memoria: el repo ocupa 3.3 GB y los pesos en disco 3.1 GB en 4 bits; se requiere memoria unificada suficiente para cargar los pesos mas el contexto (no se especifica la cifra exacta).
- Hardware objetivo: Apple Silicon (tags `apple-silicon`, `mlx`).
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por el formato MLX/MTPLX segun la informacion disponible.
- Cabe en consumer hardware Apple: si, en equipos Apple Silicon con memoria unificada suficiente para 3.1 GB de pesos.
- Opciones de despliegue: MTPLX (`mtplx serve --model ./NeoHorse-1-4B-MTPLX-Optimized-Speed`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 143 tok/s en decodificacion con MTP (prompt corto, MTPLX 3.0.0, Apple Silicon).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeoHorse-1-4B-MTPLX-Optimized-Speed | ~4B (segun ID, no verificado) | No disponible | ~143 tok/s en Apple Silicon con MTP | Apache-2.0 | Hugging Face, formato MLX |
| TokenRhythm/NeoHorse-1-4B (base) | ~4B (segun ID) | No disponible | Sin cabeza MTP ni vision tower | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (origen de la cabeza MTP) | ~4B (segun ID) | No disponible | No disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de contexto para establecer una comparativa cuantitativa mas alla de la procedencia de los componentes.

## Limitaciones y advertencias

- La cabeza MTP se entreno sobre Qwen3.5-4B y no sobre NeoHorse, por lo que la tasa de aceptacion en decodificacion especulativa puede ser inferior a la de una cabeza emparejada.
- El paquete esta orientado exclusivamente a Apple Silicon y al runtime MTPLX; no es directamente desplegable en GPUs NVIDIA ni en servidores Linux convencionales.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- El vision tower se injerta desde Qwen3.5-4B sin documentacion sobre su calidad o calibracion en este paquete.
- Licencia Apache-2.0: permite uso comercial, pero el credito del modelo corresponde a TokenRhythm y al equipo de Qwen.
- El modelo tiene 44 descargas y 0 likes, por lo que es un artefacto reciente y poco validado por la comunidad.
- Los parametros totales no estan verificados; el tamano de 4B proviene unicamente del identificador.

## Enlaces

- Hugging Face: https://huggingface.co/0xPatronum/NeoHorse-1-4B-MTPLX-Optimized-Speed
- Modelo base: https://huggingface.co/TokenRhythm/NeoHorse-1-4B
- Modelo origen de la cabeza MTP y vision tower: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio MTPLX: https://github.com/youssofal/MTPLX
