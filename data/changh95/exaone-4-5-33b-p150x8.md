# changh95/exaone-4.5-33b-p150x8

## Resumen

EXAONE-4.5-33B es un modelo de lenguaje denso de 33.000 millones de parametros desarrollado por LG AI Research, empaquetado en este repositorio por el usuario changh95 para su despliegue sobre hardware Tenstorrent Blackhole. Se trata de un modelo de razonamiento con modo de pensamiento activado por defecto, arquitectura transformer con atencion hibrida (ventana deslizante combinada con atencion global) y una ventana de contexto de 131.072 tokens. Esta ficha describe el paquete de despliegue, no el modelo original: los pesos son los de `LGAI-EXAONE/EXAONE-4.5-33B`, fijados al commit `570aa4b15a4f45ba1133072b45f50198f6e3b4fd`.

El interes de esta publicacion es la integracion con aceleradores Tenstorrent: el contenedor sirve el modelo sobre ocho placas Blackhole P150 en una malla logica 1x8 con paralelismo tensorial de grado 8, a traves de vLLM 0.25.1 y el plugin `vllm-tt-plugin`. El servidor expone una API compatible con OpenAI en el puerto 20000 y admite hasta 32 secuencias concurrentes, con una cache KV de aproximadamente 133.000 tokens para este perfil.

Es relevante ahora porque demuestra la viabilidad de servir un modelo denso de 33B con contexto largo en hardware no-GPU (ASIC de Tenstorrent) con rendimiento medido y reproducible, incluyendo correcciones especificas para bugs de paginacion de prefill en el codigo de servicio. El repositorio ocupa 5,0 GB porque contiene el codigo del modelo y el manifiesto del contenedor, no los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (sliding-window + global) |
| Parametros totales | 33B |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (pesos originales de LGAI-EXAONE); contenedor Docker para despliegue |
| Hardware objetivo | 8 x Tenstorrent Blackhole P150 (malla 1x8, TP=8) |
| Concurrencia maxima | 32 secuencias |
| Cache KV del perfil | ~133.000 tokens |
| Motor de inferencia | vLLM 0.25.1 + vllm-tt-plugin (commit `ba73d09`, rama `solar-fixes`) |
| Backend de kernels | tt-metal commit `f72689310a45c3fbc753a2dc3d4f06dbe3161e77` |
| Empaquetado | tt-model-manager 0.1.0, esquema de manifiesto 5.1 |
| Fecha de construccion | 2026-09-12T07:16:06+00:00 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 33B parametros con un esquema de atencion hibrido que combina ventanas deslizantes locales con capas de atencion global, lo que permite sostener un contexto de 131.072 tokens con un coste de atencion controlado. Es un modelo de razonamiento: genera etiquetas think por defecto, de modo que el modo de pensamiento esta activo salvo que se desactive explicitamente en la plantilla de chat.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni sobre las fases de alineacion (RLHF, DPO u otras) en la informacion proporcionada. Tampoco se detallan innovaciones de decodificacion especulativa ni tecnicas de atencion lineal mas alla del esquema hibrido. Lo que si documenta el repositorio es la capa de servicio: el plugin de Tenstorrent implementa paralelismo tensorial sobre la malla 1x8, muestreo en dispositivo limitado a la fase de decodificacion (`sample_on_device_mode: decode_only`) y captura de trazas de prefill para longitudes de 128 y 1024 tokens. La version del backend incluida corrige un bug en el codigo compartido de tablas de paginas de prefill: el relleno del ultimo bloque podia escribirse en bloques KV no pertenecientes a la peticion, produciendo respuestas corruptas o no deterministas en prompts de mas de 128 tokens.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento activado por defecto (etiquetas think).
- Conversacion multi-turno con contexto muy largo: hasta 131.072 tokens de ventana.
- Servicio concurrente de hasta 32 secuencias simultaneas con planificacion por parte de vLLM.
- API compatible con OpenAI, lo que permite integrarlo con clientes y SDKs existentes sin cambios.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.
- Capacidades de codigo y matematicas: no documentadas en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos: con 131.072 tokens de contexto, el modelo puede procesar contratos, informes o expedientes completos en una sola peticion sin fragmentacion, manteniendo coherencia entre secciones distantes del texto.
- Asistentes de razonamiento por lotes: el modo de pensamiento activado por defecto lo hace adecuado para tareas de analisis que requieren cadenas de razonamiento explicitas, como clasificacion de casos complejos o generacion de justificaciones auditables.
- Servicio interno multiusuario sobre infraestructura Tenstorrent: con 32 secuencias concurrentes y un throughput agregado de hasta 1.174 tok/s en decodificacion (celda 32 usuarios, 128/128 tokens), es viable como backend de un asistente corporativo de carga media.
- Procesamiento por lotes de prompts medianos: para lotes de 16 usuarios con prompts de 1.024 tokens, el sistema sostiene 567 tok/s agregados con un tiempo hasta el primer token medio de 2.794 ms, adecuado para pipelines de resumen o extraccion de informacion.
- Evaluacion y prototipado de hardware alternativo: sirve como banco de pruebas para medir el rendimiento real de Blackhole P150 frente a GPUs en cargas de LLM denso con contexto largo.
- Despliegue en entornos con restricciones de suministro de GPU: al ejecutarse sobre ASIC de Tenstorrent, permite servir un modelo de 33B en infraestructura no dependiente de NVIDIA, util en escenarios de diversificacion de hardware.
- Chat interactivo de baja concurrencia: en regimen de 1 a 4 usuarios, la decodificacion se mantiene entre 34 y 37 tok/s por usuario, suficiente para interaccion en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El repositorio solo incluye mediciones de rendimiento del servicio, tomadas el 2026-09-12 con decodificacion greedy y pesos reales.

Decodificacion por usuario (tokens por segundo):

| Usuarios \ in/out | 128/128 | 1024/128 | 4096/128 | 16384/128 | 32768/128 |
|---|---|---|---|---|---|
| 1 | 37,2 | 35,1 | 31,6 | 28,4 | 25,0 |
| 8 | 37,2 | 35,6 | 31,7 | 28,7 | 25,2 |
| 16 | 37,0 | 35,5 | 31,5 | 28,6 | 25,2 |
| 32 | 36,7 | 34,6 | no medido | no medido | no medido |

Throughput agregado (tokens por segundo):

| Usuarios \ in/out | 128/128 | 1024/128 | 4096/128 | 16384/128 | 32768/128 |
|---|---|---|---|---|---|
| 1 | 37 | 35 | 32 | 28 | 25 |
| 8 | 297 | 285 | 253 | 230 | 202 |
| 16 | 593 | 567 | 504 | 457 | 404 |
| 32 | 1.174 | 1.107 | no medido | no medido | no medido |

Tiempo hasta el primer token, media por usuario (ms):

| Usuarios \ in/out | 128/128 | 1024/128 | 4096/128 | 16384/128 | 32768/128 |
|---|---|---|---|---|---|
| 1 | 77 | 169 | 489 | 2.206 | 5.224 |
| 8 | 532 | 1.374 | 4.485 | 18.708 | 35.054 |
| 16 | 1.086 | 2.794 | 11.318 | 28.071 | 60.324 |
| 32 | 2.046 | 6.054 | no medido | no medido | no medido |

Notas de medicion: las celdas de 32 usuarios con prompts de 4.096 tokens o mas no se midieron porque exceden la cache KV de 133K tokens del perfil y el planificador se bloqueo en lugar de encolar. El paso de decodificacion del modelo desnudo a lote 1 es de aproximadamente 28 ms (36 tok/s). Con muestreo en host la tasa oscilaba entre 23 y 30 tok/s; con muestreo en dispositivo, tres repeticiones de las celdas clave coincidieron dentro del 1 %.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta sobre memoria de los ASIC Blackhole P150, no sobre VRAM de GPU. La cache KV del perfil es de aproximadamente 133.000 tokens.
- Hardware requerido: 8 placas Tenstorrent Blackhole P150 en malla logica 1x8 con paralelismo tensorial de grado 8. No se documenta soporte para otras configuraciones.
- GPU consumer: no procede; este paquete no esta pensado para GPUs NVIDIA ni AMD.
- Despliegue: mediante `tt-model pull changh95/exaone-4.5-33b-p150x8 --with-weights` y `tt-model serve changh95/exaone-4.5-33b-p150x8`, con servidor compatible OpenAI en el puerto 20000. El primer arranque compila kernels para el dispositivo y tarda varios minutos.
- Alternativas en GPU: no documentadas en este repositorio; los pesos originales de LGAI-EXAONE pueden servirse con vLLM u otros motores en GPU, pero esa via no se detalla aqui.
- Latencia y throughput: 36 tok/s por usuario en decodificacion a lote 1; hasta 1.174 tok/s agregados con 32 usuarios y prompts de 128 tokens; el tiempo hasta el primer token escala con la longitud del prompt y el numero de usuarios porque el servidor hace prefill de uno en uno.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de calidad ni comparaciones con otros modelos de la misma categoria. Como referencia de categoria, el modelo base compite con otros LLM densos de 30-35B parametros con contexto largo, pero no se aportan cifras que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La licencia no esta indicada en este repositorio; la licencia aplicable es la del modelo original `LGAI-EXAONE/EXAONE-4.5-33B`, que debe consultarse antes de cualquier uso comercial.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tasas de alucinacion. Como modelo de razonamiento con modo de pensamiento activo, puede generar cadenas de razonamiento largas que incrementan el consumo de tokens de salida.
- El perfil de servicio limita la cache KV a unos 133.000 tokens: con 32 usuarios concurrentes y prompts de 4.096 tokens o mas, el planificador se bloquea en lugar de encolar peticiones. En produccion hay que limitar la concurrencia o la longitud de prompt para evitar este fallo.
- El prefill es secuencial por usuario, por lo que el tiempo hasta el primer token crece linealmente con el numero de usuarios en cola: 60 s en el peor caso medido (16 usuarios, prompts de 32.768 tokens).
- El paquete esta atado a una configuracion de hardware muy concreta (8 x Blackhole P150). No hay garantia de funcionamiento en otras mallas ni en GPUs.
- La version anterior del backend tenia un bug de corrupcion de respuestas en prompts de mas de 128 tokens; este contenedor incluye la correccion, pero cualquier despliegue basado en el commit anterior de tt-metal debe actualizarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no cuenta con pipeline declarado; se trata de un artefacto de despliegue, no de un modelo publicado con validacion comunitaria.
- Los pesos se descargan aparte del contenedor y se fijan a un commit concreto; conviene verificar el hash si se requiere reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/changh95/exaone-4.5-33b-p150x8
- Modelo original: https://huggingface.co/LGAI-EXAONE/EXAONE-4.5-33B
- Herramienta de empaquetado tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Commit de tt-metal: https://github.com/tenstorrent/tt-metal/commit/f72689310a45c3fbc753a2dc3d4f06dbe3161e77
- Release de vLLM v0.25.1: https://github.com/vllm-project/vllm/releases/tag/v0.25.1
- Plugin vllm-tt-plugin (rama solar-fixes): https://github.com/changh95/vllm-tt-plugin/commit/ba73d09d69766de64f345e84b08c36c4da51862b
