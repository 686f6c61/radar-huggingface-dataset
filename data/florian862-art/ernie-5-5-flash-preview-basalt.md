# florian862-art/ERNIE-5.5-Flash-Preview-Basalt

## Resumen

ERNIE-5.5-Flash-Preview-Basalt es un empaquetado cuantizado del modelo Baidu ERNIE-5.5-Flash-Preview, desarrollado por el usuario florian862-art y publicado en Hugging Face. Se distribuye como un unico archivo `.basalt` de 155,3 GiB (166,7 GB) que contiene un tronco denso en `Q8_0`/BF16/F32, expertos enrutados en `MXFP4` con escalas `UE8M0` preservadas bit a bit del modelo original, tokenizador, plantilla de chat y un borrador especulativo de tres etapas DSpark.

El modelo es un transformer MoE con 42 capas y 512 expertos enrutados por capa, orientado a generacion de texto en ingles y chino. Su relevancia principal es tecnica: permite ejecutar en una estacion de trabajo con 192 GB de RAM y una o dos GPU Blackwell una arquitectura MoE de gran escala sin recuantizar los expertos, manteniendo el rendimiento del modelo original y soportando contexto de hasta 1M de tokens mediante YaRN.

La ficha describe tanto el paquete de inferencia como el modelo subyacente. No se dispone de informacion publica sobre el numero total de parametros, el numero de parametros activos ni los resultados de benchmarks, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (42 capas MoE con 512 expertos enrutados por capa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M tokens con YaRN; ejemplo de configuracion con 262.144 tokens y KV en fp8 |
| Tipos de cuantizacion | MXFP4 en expertos enrutados (escalas UE8M0), tronco denso en Q8_0, BF16 y F32; KV cache en fp8 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt` v2, archivo unico autocontenido); derivado del checkpoint `baidu/ERNIE-5.5-Flash-Preview` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con 42 capas MoE, cada una con 512 expertos enrutados. El paquete Basalt conserva los codigos `MXFP4` y las escalas `UE8M0` de los expertos enrutados bit a bit respecto al checkpoint original de Baidu, lo que evita la perdida adicional de precision que implicaria una recuantizacion. El tronco denso, la parte no enrutada, se almacena en `Q8_0`, BF16 o F32 segun la componente.

El motor Basalt integra tres caracteristicas adicionales: decodificacion especulativa DSpark de tres etapas con hasta 7 tokens por ventana, soporte de razonamiento mediante etiquetas think con un parametro `reasoning_effort` que acepta los valores `none`, `low`, `medium`, `high` y `max`, y llamadas a herramientas en paralelo mediante XML con etiquetas tool_call. No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se utilizaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Modo de razonamiento configurable mediante etiquetas think y el parametro `reasoning_effort` con cinco niveles (`none`, `low`, `medium`, `high`, `max`).
- Llamada a herramientas en paralelo mediante XML con etiquetas tool_call.
- Contexto extenso de hasta 1M tokens mediante YaRN, con soporte de KV cache en fp8.
- Decodificacion especulativa DSpark de tres etapas integrada en el paquete, con hasta 7 tokens por ventana y verificacion de salida.
- Capacidad de agentes y razonamiento multi-paso derivada del soporte de tool calling y del modo de razonamiento.
- No incluye vision: la version preview de Baidu es solo de texto.

## Casos de uso

- Generacion de codigo asistida: el soporte de tool calling en paralelo y el modo de razonamiento permiten integrar el modelo en IDE o en pipelines de CI/CD que consulten herramientas externas (linters, ejecutores de tests) y reciban respuestas estructuradas.
- Atencion al cliente multilingue en ingles y chino: la ventana de contexto de hasta 1M tokens permite mantener historicos largos de conversacion y documentos de referencia sin truncar.
- Procesamiento de documentos extensos: analisis de informes, contratos o registros con cientos de miles de tokens gracias al contexto ampliado con YaRN y a la KV cache en fp8 (aproximadamente 1,13 GiB a 262K).
- Agentes autonomos con multi-step reasoning: el parametro `reasoning_effort` permite ajustar la profundidad de razonamiento por consulta, y el tool calling XML en paralelo reduce la latencia en tareas que requieren varias llamadas.
- Despliegue local en estaciones de trabajo Blackwell: con 192 GB de RAM y una o dos GPU de 16-32 GB en modo peer, el paquete ofrece inferencia a nivel de produccion sin servidor en la nube.
- Evaluacion e investigacion de tecnicas MoE: la preservacion bit a bit de los expertos MXFP4 convierte este paquete en banco de pruebas para estudiar el impacto de la cuantizacion en arquitecturas MoE de gran escala.
- Asistentes de programacion con ventana de contexto larga: la combinacion de 1M tokens y decodificacion especulativa permite incluir repositorios completos como contexto manteniendo latencia controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM del sistema: aproximadamente 192 GB recomendados para cargar el paquete completo; el README indica unos 152,6 GiB de RAM+VRAM en uso.
- VRAM: 16-32 GB por GPU en una o dos GPU Blackwell (`sm_120`). Con KV cache en fp8, se estiman unos 1,13 GiB de VRAM a 262K tokens de contexto.
- GPU recomendadas: NVIDIA Blackwell (arquitectura `sm_120`), series RTX 50 o equivalentes profesionales; el modo de dos GPU se configura con `"gpu": "0,1"` y `"gpu-mode": "peer"`.
- No cabe en GPUs de consumo anteriores a Blackwell sin adaptar el motor, y en cualquier caso requiere del orden de 150 GiB de memoria combinada.
- Opciones de despliegue: motor Basalt (`bin/basalt serve`), con configuracion `basalt_config.json` version 2. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles numericamente; la decodificacion especulativa DSpark con `--spec 8` y hasta 7 tokens por ventana es la optimizacion incluida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-Basalt | no disponible (42 capas MoE, 512 expertos) | hasta 1M (YaRN) | Basalt (.basalt) | Apache 2.0 | Hugging Face, 166,7 GB |
| ERNIE-5.5-Flash-Preview-STQ-Basalt | no disponible | hasta 1M (YaRN) | Basalt (.basalt) | Apache 2.0 | Hugging Face, 108,5 GiB, requiere PR #2335 de Basalt |
| baidu/ERNIE-5.5-Flash-Preview | no disponible | no disponible | safetensors (original) | no disponible | Hugging Face, modelo base |

Respecto al modelo base de Baidu, este paquete es una conversion determinista con expertos MXFP4 nativos y un borrador especulativo anadido, asi que hereda las capacidades del original con un formato pensado para estaciones de trabajo. Frente a la variante STQ del mismo autor, este paquete es unos 46,8 GiB mayor pero evita la recuantizacion de los expertos y se aproxima mas al comportamiento del checkpoint original. No se dispone de datos de rendimiento cuantitativos para comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Solo se soportan ingles y chino; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- No dispone de vision; la version preview de Baidu es exclusivamente de texto.
- No hay resultados de benchmarks publicados que permitan estimar calidad frente a otros modelos.
- Requiere 192 GB de RAM y GPU Blackwell (`sm_120`); no es viable en hardware convencional ni en GPUs de generaciones anteriores sin adaptaciones.
- Depende exclusivamente del motor Basalt, no de runtimes de proposito general; el despliegue se limita a esa herramienta.
- El paquete STQ alternativo requiere aplicar el PR #2335 de Basalt, lo que anade una dependencia de codigo no fusionado en el momento de la publicacion.
- La licencia Apache 2.0 se declara en el repositorio; conviene verificar las condiciones de licencia del modelo base de Baidu antes de uso comercial.
- Riesgo de alucinacion propio de los modelos generativos sin evaluacion publicada; se recomienda validacion en produccion.
- El archivo pesa 166,7 GB, lo que exige almacenamiento local considerable y una descarga con `hf download`.

## Enlaces

- Hugging Face: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-Basalt
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Port completo de ERNIE-5.5-Flash: https://github.com/jesdga95/basalt/pull/687
- Variante STQ-Basalt: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-STQ-Basalt
- PR #2335 de Basalt: https://github.com/jesdga95/basalt/pull/2335
- Contribuciones del autor: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
- Licencia en el repositorio: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-Basalt/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/florian862-art
