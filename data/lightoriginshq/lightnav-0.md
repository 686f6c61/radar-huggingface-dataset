# LightOriginsHQ/LightNav-0

## Resumen

LightNav-0 es un modelo compacto de navegacion encarnada (embodied navigation) desarrollado por LightOriginsHQ, construido como un ajuste fino del modelo vision-lenguaje Qwen3-VL-4B-Instruct. Su objetivo es unificar en un unico modelo tareas de navegacion historicamente tratadas por separado: seguimiento de instrucciones en lenguaje natural (VLN), navegacion hacia objetos de vocabulario abierto (ObjectNav) y seguimiento visual de objetivos (visual tracking). Frente a aproximaciones con cabezas de prediccion especificas por tarea, LightNav-0 reutiliza la interfaz de tokens del VLM base.

La innovacion central es la separacion entre intencion espacial y trayectoria motora. El modelo emite tokens de pointing por doble canal (etiquetas apos y opos) que expresan intencion espacial independiente de la tarea, la escena y la morfologia del robot, seguidos de tres tokens de accion generados por un tokenizador de acciones con cuantizacion vectorial residual (RVQ) que se decodifican en un chunk de 10 waypoints en el marco local del robot.

Con 4.847.825.408 parametros en bf16 y licencia Apache 2.0, es relevante ahora porque demuestra que un VLM de 4B puede adaptarse a control embodied sin cabezas adicionales, manteniendo compatibilidad con `transformers` estandar y con vLLM, lo que abarata el despliegue en robotica real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL) con embeddings de tokens de navegacion; sin cabezas de prediccion especificas |
| Parametros totales | 4.847.825.408 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en bf16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `model.safetensors.index.json`), mas bundle RVQ en `.npy` y `.json` |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct |
| Entrada | Historial de frames RGB en primera persona comprimido con SlowFast, 256x448 a 4 fps, mas instruccion en lenguaje natural |
| Salida | Tokens de pointing de doble canal (apos/opos) y tres tokens de accion RVQ decodificados a 10 waypoints `[forward_m, lateral_m, yaw_rad]` |
| Tokenizador de acciones | RVQ, codebook residual 3 x 256, horizonte 10 |
| Tamano del repositorio | 9,7 GB |

## Arquitectura y entrenamiento

LightNav-0 parte del backbone Qwen3-VL de 4B parametros en bf16 y lo adapta anadiendo los tokens de trayectoria y pointing como filas ordinarias de la tabla de embeddings. Esto implica que el checkpoint carga con `transformers` sin modificaciones y que las capacidades del VLM base se preservan en gran medida. La entrada visual no es un frame aislado sino un historial de frames en primera persona comprimido mediante una estrategia SlowFast con niveles de historia configurables, lo que aporta informacion temporal necesaria para el tracking y la navegacion continua.

El mecanismo de accion se articula en dos etapas. Primero, el modelo genera tokens de pointing de doble canal que codifican intencion espacial agnostica a tarea, escena y morfologia. Segundo, un tokenizador RVQ (con codebooks `codebook_l0.npy`, `codebook_l1.npy` y `codebook_l2.npy`, cada uno de 256 codigos) traduce esa intencion en una trayectoria concreta dependiente del cuerpo del robot, usando `jacobian_weights.npy` y `alpha_per_source.json` para la decodificacion. El resultado es un chunk de 10 pasos de waypoints locales. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Navegacion por seguimiento de instrucciones (VLN): interpreta ordenes en lenguaje natural y genera trayectorias de waypoints.
- Navegacion hacia objetos de vocabulario abierto (ObjectNav): localiza objetivos descritos textualmente sin catalogo cerrado de clases.
- Seguimiento visual (visual tracking): mantiene el seguimiento de una persona u objeto descrito en la instruccion a lo largo de una secuencia de video.
- Interfaz unificada de tokens: las tres tareas comparten el mismo esquema de salida, sin cabezas separadas.
- Razonamiento espacial sobre historial visual temporal mediante compresion SlowFast.
- Generacion de trayectorias en marco local del robot con componentes de avance, desplazamiento lateral y giro (yaw).
- Soporte de inferencia offline sobre clips de video y de servicio en linea via WebSocket.
- Capacidades heredadas del VLM base Qwen3-VL-4B-Instruct (vision-lenguaje general), si bien la model card no las detalla explicitamente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Robots moviles de servicio en interiores: el modelo recibe video en primera persona a 4 fps e instrucciones como "ve a la cocina", generando chunks de waypoints que el controlador de bajo nivel ejecuta. Es adecuado por su ventana temporal SlowFast y su salida en marco local.
- Seguimiento de personas en entornos publicos: con el prompt de tracking y el cliente WebSocket de referencia, un robot puede seguir a una persona descrita por atributos ("la persona de camiseta roja") manteniendo la identidad visual a lo largo del clip.
- Navegacion hacia objetos de vocabulario abierto en almacenes: ObjectNav permite localizar articulos descritos en lenguaje natural sin reentrenar el modelo por cada nueva categoria.
- Evaluacion y benchmarking en simulacion: las recetas de Habitat VLN-CE, ObjectNav y EVT-Bench del repositorio permiten validar politicas antes de desplegar en hardware real.
- Prototipado rapido de politicas embodied: al cargar con `transformers` estandar y servir con vLLM, un equipo puede integrar el modelo en un pipeline existente sin infraestructura especifica.
- Despliegue en robots con computo limitado: con 4,8B parametros en bf16, el modelo es viable en GPUs de una sola tarjeta, lo que facilita la inferencia a bordo o en un nodo cercano.
- Investigacion en interfaces de accion: el esquema pointing + RVQ sirve como base para estudiar transferencia entre morfologias de robot sin reentrenar el VLM completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,7 GB en bf16 (tamano del repositorio); no se documentan cuantizaciones alternativas, por lo que no hay estimaciones para 8 o 4 bits.
- GPU recomendadas: A100 o H100 para servicio concurrente con vLLM; RTX 4090 (24 GB) suficiente para una instancia en bf16.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12-16 GB de VRAM para bf16 con margen para el procesamiento de video.
- Opciones de despliegue: backend `vllm_local` mediante el paquete `lightnav[vllm,video]`; servidores `lightnav-serve` para tareas `tracking` y `vln`; cliente WebSocket `lightnav-ws-client`. Compatible con `transformers` estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LightNav-0 | 4,85B | no disponible | VLN, ObjectNav, tracking en un solo modelo | Apache 2.0 | Hugging Face |
| Qwen3-VL-4B-Instruct (base) | ~4B | no disponible | Vision-lenguaje general, sin control embodied nativo | Apache 2.0 | Hugging Face |
| Alternativas especializadas en navegacion embodied | no disponible | no disponible | Una tarea por modelo, habitualmente con cabezas dedicadas | no disponible | no disponible |

La comparacion cuantitativa con otras politicas de navegacion no esta disponible en la informacion proporcionada; la referencia mas directa es el propio modelo base, del que LightNav-0 hereda el backbone y al que anade la interfaz de accion.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo ni del dataset de ajuste.
- Riesgo de alucinacion inherente al VLM base: instrucciones ambiguas o escenas fuera de distribucion pueden producir trayectorias incorrectas sin senal de incertidumbre.
- Idiomas soportados no especificados; el rendimiento en castellano no esta verificado.
- Longitud de contexto no disponible, lo que dificulta planificar instrucciones largas o historiales extensos.
- La salida depende de `eval_config.json` y del bundle RVQ: cualquier desajuste en tamano de video, pooling o niveles SlowFast respecto al entrenamiento puede degradar la politica.
- El horizonte de prediccion es de 10 waypoints; no se documenta planificacion de largo alcance.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3-VL-4B-Instruct para uso comercial.
- No hay datos publicados de latencia, throughput ni robustez en hardware real mas alla de la guia de despliegue del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LightOriginsHQ/LightNav-0
- Repositorio de codigo (inferencia, serving y evaluacion): https://github.com/lightrobo/LightNav-0
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Discord de la comunidad: https://discord.gg/zwZuD9JG
