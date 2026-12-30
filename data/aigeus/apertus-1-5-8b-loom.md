# Aigeus/apertus-1.5-8b-loom

## Resumen

Aigeus/apertus-1.5-8b-loom es un paquete de despliegue (no un conjunto de pesos nuevo) para el modelo de texto Apertus 1.5 8B, portado al formato Loom. Lo publica el usuario Aigeus y su funcion es servir como espejo en Hugging Face del programa Loom para Apertus 1.5 8B Text, de modo que pueda ejecutarse con el motor Loom (`loom-serve`) o con `halogen-flash-server` 0.25.0 sobre hardware AMD con ROCm (objetivo declarado: gfx1151, Strix Halo).

El modelo subyacente es un transformer de 8.000 millones de parametros cuantizado en Q4_K_M (4,71 GiB de pesos), con soporte de tool calling en formato nativo Apertus y una ventana de contexto entrenada de hasta 262.144 tokens, aunque el preset de este paquete la limita deliberadamente a 8.192 tokens para caber en unos 11 GiB de memoria GPU. Es relevante ahora porque permite desplegar un modelo de 8B con tool calling estructurado en una unica maquina Strix Halo de 128 GB, con 4 sesiones concurrentes y latencias medidas de 1.643-1.698 tok/s en prefill y 41,2-41,5 tok/s en decodificacion.

La relevancia practica es de infraestructura: el repositorio no duplica los pesos (estan en Colby/apertus-v1.5-8b-text-Q4_K_M-GGUF) sino que aporta la configuracion de servidor, el renderizador de herramientas compatible con la plantilla oficial y las pruebas de validacion sobre el motor de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante en la informacion disponible) |
| Parametros totales | 8B (segun el nombre del modelo y el repositorio base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens en entrenamiento; 8.192 tokens por sesion en este paquete (pool KV de 12.288 posiciones compartido) |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se documentan otras variantes en este repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (descarga externa, 5.059.027.136 bytes / 4,71 GiB) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo mas alla de tratarse de un modelo de texto de 8.000 millones de parametros portado a Loom desde un GGUF Q4_K_M publico. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La unica referencia a capacidad de contexto es que el modelo fue entrenado para hasta 262.144 tokens.

Las innovaciones tecnicas documentadas son de la capa de despliegue, no del modelo: el paquete Loom implementa un renderizador de esquemas de herramientas que genera un bloque de tipos TypeScript identico al de la plantilla de chat oficial (soporta campos anulables, enums, listas de tipos, arrays de cadenas y objetos, objetos anidados, uniones `oneOf` y valores por defecto escalares), un parser de llamadas en formato nativo Apertus con entradas `{"name": arguments}` delimitadas por las etiquetas de prefijo y sufijo de herramientas, y una capa de opciones de muestreo que aplica temperatura, top_p, top_k, semilla, min_p, presence_penalty, frequency_penalty y repeat_penalty.

## Capacidades

- Generacion de texto y chat conversacional multi-turno; es el modelo de chat ordinario (con Deliberation desactivada) de la familia Apertus 1.5.
- Tool calling en formato nativo Apertus: llamadas estructuradas como `{"name": arguments}` dentro de las etiquetas de prefijo y sufijo de herramientas.
- Renderizado de declaraciones de herramientas en el formato TypeScript de la plantilla oficial, con soporte de `nullable`, `enum`, `oneOf`, arrays, objetos anidados y valores por defecto.
- `tool_choice` en modo `auto` (u omitido) y `none`; el modo forzado y el forzado por nombre se rechazan con HTTP 400.
- Respuestas con preambulo y llamada a herramienta simultaneos (contenido y `tool_calls` en la misma respuesta) y streaming de llamadas a herramienta en el delta.
- Consumo de resultados de herramienta como mensajes `tool` y continuacion de la conversacion con esa informacion.
- Sin niveles de razonamiento (Deliberation desactivada en este paquete), sin vision, sin audio y sin `logprobs`.
- Multilingue: no disponible como dato explicito; la model card no enumera idiomas.

## Casos de uso

- Atencion al cliente automatizada: 4 sesiones concurrentes con 8.192 tokens de contexto cada una permiten mantener conversaciones multi-turno densas, con el historial compartiendo un pool KV de 12.288 posiciones junto con la cache de prefijos.
- Agentes con herramientas en produccion: el renderizador genera los esquemas TypeScript que el modelo interpreta, de modo que definiciones de funciones con objetos anidados y uniones `oneOf` se traducen a llamadas validas `{"name": arguments}`.
- Backlots de consulta a APIs estructuradas: el modelo emite la llamada, el servidor acepta el resultado como mensaje `tool` y el modelo responde usando los datos devueltos, lo que permite encadenar paso intermedio y respuesta final en una misma sesion.
- Ejecucion local en escritorio AMD: con unos 11 GiB de memoria GPU cabe en una maquina Strix Halo de 128 GB, habilitando un asistente de codigo y documentacion sin depender de la nube.
- Automatizacion de pipelines internos con llamadas a herramientas encadenadas: el streaming de `delta.tool_call` permite mostrar progreso y ejecutar herramientas antes de que termine la generacion.
- Optimizacion de latencia con cache de prefijos: con prompts largos y repetidos (por ejemplo, un preambulo de 1.641 tokens), la cache reduce el tiempo hasta el primer token a unos 0,03 s.
- Prototipado rapido de esquemas de herramientas: las pruebas documentadas con un esquema `get_weather` se pueden replicar con nuevos esquemas (enums, nullable, objetos anidados) para validar el comportamiento del parser antes de exponerlo a usuarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son mediciones de inferencia con `ghcr.io/peonist-ai/halogen-flash-server:0.25.0` en un GMKtec EVO-X2 (Ryzen AI Max+ 395, 128 GB), un cliente, decodificacion greedy, prompt frio de 1.641 tokens y respuesta de 63-107 tokens:

| Clientes | Tokens de prompt | Prefill (tok/s) | Decode (tok/s) |
|---|---:|---:|---:|
| 1 | 1641 | 1643-1698 | 41,2-41,5 |

Con un acierto en la cache de prefijos sobre el mismo prompt, el tiempo de prompt pasa a ser despreciable (unos 0,03 s hasta el primer token). Arranque del paquete: 2,2 s (`rows 4, context 8192, prefix cache on, sessions 4`).

## Requisitos de hardware

- Memoria GPU estimada: unos 11 GiB en total, repartidos en 4,7 GiB de pesos, 1,5 GiB de pool KV para 12.288 posiciones y unos 3,5 GiB de espacio de trabajo.
- GPU objetivo declarada: AMD con ROCm en arquitectura gfx1151 (Strix Halo, Ryzen AI Max+ 395, 128 GB de memoria unificada).
- No cabe en GPU de consumidor convencional con menos de 11 GiB de VRAM; si el hardware dispone de al menos 11 GiB utiles, el cuello de botella pasa a ser el limite de 4 filas de los kernels.
- Limites del motor: `HALOGEN_KV_SLOTS` no debe superarse de 4 (los kernels estan construidos para un maximo de 4 filas); las peticiones por encima esperan en cola.
- Despliegue: `loom-serve` (Loom 0.3.0, modo `native`) o `halogen-flash-server` 0.25.0 con `HALOGEN_CHECKPOINT` apuntando a la carpeta del paquete. En Fedora con Podman: `--security-opt label=disable`, `--security-opt seccomp=unconfined`, `--device /dev/kfd --device /dev/dri --group-add keep-groups`.
- Latencia y throughput: los valores de la tabla anterior (41,2-41,5 tok/s de decodificacion en un Strix Halo, un cliente).
- Compatibilidad con otros runtimes (llama.cpp, Ollama, vLLM, TGI): no documentada en este repositorio, ya que el paquete esta construido para Loom y halogen-flash-server.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aigeus/apertus-1.5-8b-loom | 8B (Q4_K_M) | 8.192 en preset (262.144 en entrenamiento) | 41,2-41,5 tok/s decode; prefill 1.643-1.698 tok/s (Strix Halo) | Apache-2.0 | Repo de paquete Loom; pesos en Colby/apertus-v1.5-8b-text-Q4_K_M-GGUF |
| Colby/apertus-v1.5-8b-text-Q4_K_M-GGUF | 8B (Q4_K_M) | no disponible | no disponible | Apache-2.0 | Pesos GGUF completos (5.059.027.136 bytes) |
| Otros modelos de 8B cuantizados Q4_K_M | 8B | no disponible | no disponible | depende del modelo | no disponible |

No se dispone de datos de benchmarks ni de comparativas con otros modelos de la misma categoria en la informacion proporcionada, por lo que la comparacion se limita a parametros y licencia.

## Limitaciones y advertencias

- El paquete no contiene los pesos: es necesario descargarlos del repositorio de Colby y verificarlos con el SHA-256 indicado (`a037df8d87ff6caacee794ee85f55342f2152e0d359b7389033300c3bee5f299`).
- El modelo se ofrece con Deliberation desactivada: no hay niveles de razonamiento ni modo de pensamiento; si se necesita reflexion deliberativa, este paquete no la proporciona.
- Sin `tool_choice` forzado ni forzado por nombre (el motor devuelve HTTP 400); solo funcionan `auto` y `none`.
- No soporta `logprobs` ni `top_logprobs`, drafting (decodificacion especulativa) ni mensajes de rol `developer`.
- La ventana efectiva es de 8.192 tokens por sesion, pero el pool KV de 12.288 posiciones es compartido entre las 4 sesiones y la cache de prefijos, de modo que las 4 sesiones no pueden mantener simultaneamente historiales completos de 8.192 tokens.
- Es obligatorio enviar `max_tokens` en cada peticion: el valor por defecto de `halogen-flash-server` 0.25.0 es 8.192, que no cabe en el contexto una vez contado el prompt (se rechaza con HTTP 400). Alternativa: `HALOGEN_MAX_TOKENS_DEFAULT=4096`.
- `HALOGEN_KV_SLOTS` no puede superar 4; los kernels estan construidos para 4 filas como maximo.
- Solo texto: no hay entrada de imagen ni de audio. No se documenta que el modelo sea multimodal.
- Riesgo de alucinacion y sesgos: no se documenta informacion sobre sesgos ni evaluaciones de seguridad en la model card.
- El renderizador de herramientas ignora las palabras clave de JSON Schema que la plantilla no lee (`allOf`, `anyOf`, `$ref`, `additionalProperties`), por lo que esquemas complejos pueden perder restricciones.
- `nullable: true` solo se aplica a cadenas sin enum y a arrays; los numeros, enteros, booleanos y objetos lo ignoran.
- Licencia Apache-2.0 en el paquete y en el repositorio de pesos, pero conviene revisar los terminos del modelo base Apertus 1.5 en su repositorio original.
- Repositorio con 0 descargas y 0 me gusta en el momento de la consulta: no hay senales de comunidad ni de mantenimiento mas alla de la actualizacion del 27 de diciembre de 2026.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Aigeus/apertus-1.5-8b-loom
- Pesos GGUF: https://huggingface.co/Colby/apertus-v1.5-8b-text-Q4_K_M-GGUF
- Revision especifica de los pesos: https://huggingface.co/Colby/apertus-v1.5-8b-text-Q4_K_M-GGUF/resolve/248ec68a63e219e3f061e4c946fc8a20d63b9975/apertus-v1.5-8b-text-q4_k_m.gguf
- Paquete original (Textiles PR 41): https://github.com/peonist-ai/textiles/pull/41
- Imagen del servidor: ghcr.io/peonist-ai/halogen-flash-server:0.25.0
