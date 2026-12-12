# 0xPatronum/NeoHorse-1-4B-MTPLX-Optimized-Speed

## Resumen

NeoHorse-1-4B-MTPLX-Optimized-Speed es un paquete de pesos cuantizados para Apple Silicon del modelo TokenRhythm/NeoHorse-1-4B, un transformer de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) construido sobre la arquitectura qwen3_5. Lo publica el usuario 0xPatronum y no es un modelo entrenado desde cero, sino una adaptacion de inferencia: toma el modelo base, lo cuantiza a 4 bits en formato afín y le reincorpora la cabeza de prediccion multi-token (MTP) y la torre de vision procedentes de Qwen/Qwen3.5-4B.

El objetivo del paquete es habilitar decodificacion especulativa nativa en el runtime MTPLX sobre hardware Apple. El modelo base NeoHorse se distribuye solo como texto y sin la cabeza MTP, de modo que este pack la injerta para que MTPLX pueda generar borradores de tokens de forma nativa. La decodificacion es sin perdida: cada token propuesto se verifica con el modelo principal, por lo que la salida es identica a la de una decodificacion convencional.

Es relevante para desarrolladores que trabajan en equipos Mac con chip de la serie M y necesitan velocidad de generacion alta con un modelo pequeno. El autor reporta unos 143 tok/s de decodificacion con MTP en un Apple M5 Pro de 64 GB con MTPLX 3.0.0 y un prompt corto. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, familia qwen3_5 (modelo base TokenRhythm/NeoHorse-1-4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afín (4-bit affine) para los pesos del cuerpo |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, empaquetado para la libreria mlx (MTPLX) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de la familia qwen3_5 con unos 4,2 mil millones de parametros. Este repositorio no incluye informacion sobre el entrenamiento original de NeoHorse-1-4B (numero de tokens, composicion del dataset, uso de RLHF o DPO); esos datos corresponden al modelo base TokenRhythm/NeoHorse-1-4B y no se detallan en la informacion disponible.

La innovacion tecnica del pack es la reincorporacion de la cabeza de prediccion multi-token (MTP) y de la torre de vision de Qwen/Qwen3.5-4B sobre los pesos de NeoHorse. Con la cabeza MTP, el runtime MTPLX puede generar borradores de tokens que despues verifica el modelo principal, lo que acelera la decodificacion sin alterar la salida. El autor advierte de que, como la cabeza se entreno con el modelo base y no con NeoHorse, la tasa de aceptacion de los borradores puede ser algo inferior a la de una cabeza emparejada. Los pesos del cuerpo estan cuantizados a 4 bits afín mediante MTPLX Forge, siguiendo el estilo de los niveles oficiales Optimized Speed / Balance / Quality.

## Capacidades

- Generacion de texto y conversacion (pipeline text-generation, etiqueta conversational).
- Decodificacion especulativa nativa mediante cabeza MTP, con verificacion de cada token (salida sin perdida).
- Capacidades de vision potenciales gracias a la torre de vision injertada de Qwen/Qwen3.5-4B; la model card no detalla su funcionamiento ni su calidad en este pack.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento o thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Reescritura rapida de textos en local: el autor indica que el nivel Optimized Speed es el mas rapido y adecuado para reescrituras breves; con unos 143 tok/s en un M5 Pro, la latencia percibida es baja para tareas cortas.
- Asistentes de escritura en equipos Mac: al ejecutarse sobre Apple Silicon con MLX, permite integrar generacion de texto en aplicaciones de escritorio sin depender de la nube.
- Prototipado de pipelines de generacion de texto: util para validar prompts y flujos conversacionales en local antes de desplegar en infraestructura mayor.
- Experimentacion con decodificacion especulativa: sirve como banco de pruebas para estudiar el efecto de la cabeza MTP y la tasa de aceptacion en MTPLX.
- Tareas de vision experimental: la torre de vision injertada permite explorar casos multimodales, aunque sin garantias de calidad documentadas.
- Inferencia en entornos con privacidad de datos: al correr en local sobre el chip del equipo, los datos no salen del dispositivo, lo que encaja en escenarios con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento medido es la velocidad de decodificacion.

| Metrica | Valor | Entorno |
|---|---|---|
| Velocidad de decodificacion con MTP | ~143 tok/s | Apple M5 Pro, 64 GB, MTPLX 3.0.0, prompt corto |

## Requisitos de hardware

- VRAM / memoria unificada: el modelo ocupa 3,1 GB en disco con pesos de 4 bits; en ejecucion necesita al menos esa cantidad de memoria unificada mas el overhead del runtime.
- Hardware objetivo: Apple Silicon (etiqueta apple-silicon). La medicion del autor se hizo en un Apple M5 Pro con 64 GB.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el pack esta pensado para MLX y Apple Silicon, no para CUDA.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente (el tamano de 3,1 GB lo hace viable en configuraciones modestas de la serie M).
- Opciones de despliegue: runtime MTPLX (`mtplx serve --model ./NeoHorse-1-4B-MTPLX-Optimized-Speed`). Otros motores como vLLM, llama.cpp, Ollama o TGI no se mencionan para este pack.
- Latencia y throughput: aproximadamente 143 tok/s de decodificacion con MTP en el entorno medido; no se aportan datos de latencia de primer token.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de benchmarks que permitan una comparacion cuantitativa fiable. Se ofrece una comparacion estructural.

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| NeoHorse-1-4B-MTPLX-Optimized-Speed (este) | ~4,2 B | no disponible | Apache-2.0 | safetensors, MLX/MTPLX | Cuantizado 4 bits, MTP y vision injertados, orientado a Apple Silicon |
| TokenRhythm/NeoHorse-1-4B (base) | ~4,2 B | no disponible | no disponible | no disponible | Modelo original, solo texto y sin cabeza MTP |
| Qwen/Qwen3.5-4B | ~4 B (segun nombre) | no disponible | no disponible | no disponible | Origen de la cabeza MTP y la torre de vision injertadas |

## Limitaciones y advertencias

- La cabeza MTP se entreno con el modelo base, no con NeoHorse; la tasa de aceptacion de los borradores puede ser inferior a la de una cabeza emparejada, lo que reduce la ganancia de velocidad.
- La decodificacion es sin perdida solo en el sentido de que los tokens se verifican; la calidad final depende del modelo subyacente NeoHorse-1-4B, del que no hay benchmarks publicados en esta informacion.
- El pack esta atado al runtime MTPLX y a Apple Silicon; no es portable directamente a CUDA ni a otros motores sin conversion.
- No se documentan idiomas soportados, longitud de contexto ni sesgos conocidos; no es posible evaluar su comportamiento multilingue.
- La torre de vision se injerta desde otro modelo; no hay informacion sobre el rendimiento real de las capacidades multimodales en este pack.
- Aunque la licencia es Apache-2.0 (siguiendo NeoHorse-1-4B y Qwen3.5-4B), conviene verificar las condiciones de los modelos de origen antes de un uso comercial en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo de ~4 B, es esperable en tareas factuales, pero no hay datos que lo respalden aqui.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/0xPatronum/NeoHorse-1-4B-MTPLX-Optimized-Speed
- Modelo base: https://huggingface.co/TokenRhythm/NeoHorse-1-4B
- Modelo de origen de la cabeza MTP y la torre de vision: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio MTPLX: https://github.com/youssofal/MTPLX
