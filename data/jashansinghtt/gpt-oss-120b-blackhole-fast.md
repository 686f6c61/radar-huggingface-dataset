# jashansinghTT/gpt-oss-120b-blackhole-fast

## Resumen

`gpt-oss-120b-blackhole-fast` es un paquete de despliegue, no un modelo entrenado desde cero: empaqueta el modelo MoE `openai/gpt-oss-120b` de OpenAI (revision `b5c939de`) para servirlo con vLLM y el plugin `vllm-tt-plugin` sobre hardware Tenstorrent Blackhole, concretamente una QuietBox 2 con cuatro chips P150 (dos placas P300C) en paralelo de tensores 4. Lo publica el usuario `jashansinghTT` bajo licencia Apache 2.0 y se distribuye a traves de `tt-model-manager` (esquema de manifiesto 5.1) y el CLI `tt`.

El interes practico es la ejecucion de un modelo de 120.000 millones de parametros totales con 131.072 tokens de contexto y hasta 32 peticiones concurrentes sobre aceleradores Tenstorrent en lugar de GPU NVIDIA, exponiendo una API compatible con OpenAI en el puerto 20000. La revision anade decodificacion fusionada multi-fila para 2 a 8 peticiones, una decodificacion batch-32 cuyo MoE opera en espacio de pares (token, experto) para 9 a 32 peticiones, un MoE de prefill enrutado y una ventana de coalescencia de prompts en el planificador.

La advertencia central del autor es de precision: los expertos enrutados usan cuantizacion BFP4 y no superan la puerta de precision de decodificacion del proyecto frente a expertos BFP8 en ninguna ruta de servicio; con una sola peticion la diferencia fue de 1,4 puntos en GSM8K sobre cuatro semillas, con resultado mixto (fallo un dia, aprobado al siguiente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (36 capas, 128 expertos, 4 activos por token) |
| Parametros totales | 120.000 millones (modelo base `openai/gpt-oss-120b`) |
| Parametros activos | 4 de 128 expertos por token (cifra exacta de parametros activos no disponible) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | BFP4 en expertos enrutados (BFP8 usado como control de precision); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos originales de `openai/gpt-oss-120b` descargados aparte; cache de tensores generada en el primer arranque (unos 75 GB) |

Datos adicionales del paquete: tamano del repositorio 1,3 GB (no contiene los pesos), libreria `vllm`, pipeline `text-generation`, hasta 32 peticiones concurrentes, cache KV de 296.960 tokens en 4.640 bloques de 64.

## Arquitectura y entrenamiento

El modelo subyacente es un transformer disperso de tipo Mixture-of-Experts con 36 capas, 128 expertos y 4 expertos activos por token, servido con vLLM y `vllm-tt-plugin` sobre los cuatro chips Blackhole de una QuietBox 2 con paralelismo de tensores 4. Esta ficha no cubre el entrenamiento del modelo base: la model card remite explicitamente a la ficha original de `openai/gpt-oss-120b` para detalles de entrenamiento y evaluacion, y no aporta numeros de tokens, composicion del dataset ni si hubo RLHF o DPO.

Las innovaciones tecnicas descritas son de inferencia. La revision incorpora decodificacion fusionada batch-1, decodificacion fusionada multi-fila para 2 a 8 peticiones con muestreo en dispositivo, una ruta batch-32 para 9 a 32 peticiones con MoE en espacio de pares (token, experto), un MoE de prefill enrutado y una ventana de coalescencia de prompts. El perfil por defecto `p150x4` prellena en fragmentos de hasta 8.192 tokens con 8 pasos de decodificacion entre fragmentos; el perfil `p150x4-throughput` sube el fragmento a 32.768 tokens sin pasos de decodificacion intermedios y usa el MoE de prefill de la release anterior por encima de 8.192 tokens. El primer arranque compila kernels para el dispositivo (varios minutos) y convierte el checkpoint en cache de tensores (unos 75 GB y unos 15 minutos), reutilizable entre revisiones.

## Capacidades

- Generacion de texto y razonamiento con control de esfuerzo mediante `reasoning_effort` (`low`, `medium`, `high`); `max_tokens` cubre razonamiento y respuesta.
- Tool calling habilitado con `--enable-auto-tool-choice --tool-call-parser openai`.
- API compatible con OpenAI en `http://127.0.0.1:20000/v1`: chat completions, completions y `/v1/models`; el identificador de modelo que debe enviarse es `openai/gpt-oss-120b`.
- Hasta 32 peticiones concurrentes con rutas de decodificacion especificas por rango de tamano de lote (1, 2-8, 9-32).
- Cache de prefijos activada en ambos perfiles (aunque esta revision no se midio con aciertos de cache).
- Muestreo en dispositivo para peticiones voraces (temperatura 0) y para `top_k` de 32 o inferior; el resto pasa a muestreo en host.
- Capacidades multimodales, de audio o de vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat y razonamiento autoalojado: el servidor expone una API compatible con OpenAI con 131.072 tokens de contexto, adecuada para asistentes conversacionales de varios turnos con documentos largos en un unico QuietBox 2.
- Agentes con tool calling: el parser `openai` y `--enable-auto-tool-choice` permiten integrar el modelo en bucles de agente que invocan funciones externas, con `reasoning_effort` ajustable para equilibrar latencia y profundidad de razonamiento.
- Generacion por lotes de hasta 32 peticiones: la ruta batch-32 con MoE en espacio de pares esta pensada para cargas de procesamiento masivo (resumenes, clasificacion, extraccion) donde interesa el rendimiento agregado y no la latencia por usuario.
- Evaluacion de hardware Tenstorrent en替代 de GPU: util para equipos que quieren medir el rendimiento real de gpt-oss-120b sobre P150x4 antes de comprometer infraestructura, con dos perfiles de servicio conmutables por `--profile`.
- Prototipado de pipelines de inferencia en vLLM: al empaquetarse con `tt-model-manager` y `vllm-tt-plugin`, sirve para validar integraciones con clientes OpenAI antes de portar cargas a produccion.
- Trafico interactivo de baja concurrencia: con una peticion y muestreo en dispositivo se obtienen 203,7 tok/s (voraz) y 15,3 tok/s con muestreo en host, lo que permite decidir la politica de muestreo segun el caso de uso.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 del paquete y del modelo base facilita su uso comercial, sujeto a las condiciones del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos (MMLU, HumanEval, etc.) en la informacion disponible. La model card solo aporta mediciones de rendimiento y una comparacion de precision parcial:

| Metrica | Resultado |
|---|---|
| Decodificacion, 1 usuario, muestreo en dispositivo (voraz) | 203,7 tok/s |
| Decodificacion, 32 usuarios, muestreo en dispositivo (voraz) | 861,1 tok/s totales |
| Decodificacion, 1 usuario, muestreo en host | 15,3 tok/s |
| Decodificacion, 32 usuarios, muestreo en host | 129,2 tok/s totales |
| GSM8K, 1 peticion, BFP4 frente a control BFP8 | 1,4 puntos por debajo (resultado mixto: fallo un dia, aprobado al siguiente) |

El perfil `p150x4-throughput` no se midio en esta revision. Tampoco se midio con aciertos de cache de prefijos.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent P150x4, es decir, una QuietBox 2 con dos placas P300C y los cuatro chips libres (ambos perfiles abren los dispositivos 0 a 3). No es ejecutable en GPU NVIDIA ni en consumer GPU.
- Memoria: la cache de tensores ocupa unos 75 GB; el repositorio de 1,3 GB no incluye los pesos, que se descargan de `openai/gpt-oss-120b` en la cache de Hugging Face.
- Software: Docker, CLI `tt` (`uv tool install tenstorrent`) o `tt-model` en solitario, y `tt-model-manager` 0.1.0 (esquema de manifiesto 5.1).
- Despliegue: `tt serve jashansinghTT/gpt-oss-120b-blackhole-fast` o `tt-model serve`; actualizacion con `tt-model pull` o `tt-model serve --refresh`; vuelta a la revision anterior con el tag `@98d34c1cc4821ecbb520c3acbb7d741e1ccb1126`.
- Arranque: compilacion de kernels en el primer inicio (varios minutos) y conversion del checkpoint a cache de tensores (unos 15 minutos, unos 75 GB); las revisiones comparten los mismos ficheros de cache.
- Throughput y latencia: ver la tabla de benchmarks; el rendimiento depende criticamente de la politica de muestreo (`top_k` de 32 o inferior o temperatura 0 para las cifras altas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gpt-oss-120b-blackhole-fast` (este paquete) | 120.000 M totales, MoE 4/128 activos | 131.072 | Tenstorrent P150x4 | Apache 2.0 | Hugging Face, via `tt-model-manager` |
| `openai/gpt-oss-120b` (modelo base) | 120.000 M totales, MoE 4/128 activos | 131.072 | GPU (segun ficha original) | Apache 2.0 | Hugging Face |
| Revision anterior `gpt-oss-120b-blackhole-fast@98d34c1cc482` | 120.000 M totales | 131.072 | Tenstorrent P150x4 | Apache 2.0 | Hugging Face |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye comparaciones con otros modelos de tamano o tarea similares; la unica comparacion documentada es frente a la revision anterior y frente a un control con expertos BFP8.

## Limitaciones y advertencias

- Precision de decodificacion: los expertos enrutados en BFP4 no superan la puerta de precision del proyecto frente a BFP8 en ninguna ruta de servicio; con una peticion la caida fue de 1,4 puntos en GSM8K sobre cuatro semillas, con resultado inestable entre ejecuciones.
- Rendimiento dependiente del muestreo: cualquier peticion con temperatura mayor que 0 sin `top_k` (el valor por defecto de OpenAI es temperatura 1, top_p 1) o con `top_k` mayor que 32 mueve todo el lote a muestreo en host y decodifica sin trazas, con caidas de 203,7 a 15,3 tok/s a un usuario y de 861,1 a 129,2 tok/s a 32 usuarios.
- Perfil `p150x4-throughput` sin medir en esta revision; el perfil por defecto es el que tiene numeros validados.
- Dependencia de hardware muy especifica: requiere los cuatro chips de una QuietBox 2 libres; no hay ruta de despliegue en GPU documentada en este paquete.
- El repositorio no contiene los pesos (1,3 GB): el primer arranque exige descargar `openai/gpt-oss-120b` y convertir el checkpoint, con unos 75 GB de cache y unos 15 minutos de proceso.
- Idiomas soportados no documentados en esta ficha; sesgos conocidos y riesgo de alucinacion no documentados en la informacion proporcionada (remitirse a la ficha del modelo base).
- La licencia Apache 2.0 es permisiva, pero el uso comercial del modelo subyacente debe verificarse contra las condiciones de `openai/gpt-oss-120b`.
- Es un paquete de servicio de terceros (autor `jashansinghTT`), con 0 descargas y 0 likes en el momento de la consulta; no es una publicacion oficial de OpenAI ni de Tenstorrent.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/jashansinghTT/gpt-oss-120b-blackhole-fast
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Revision anterior del paquete: https://huggingface.co/jashansinghTT/gpt-oss-120b-blackhole-fast/tree/98d34c1cc4821ecbb520c3acbb7d741e1ccb1126
- Tenstorrent CLI y prerrequisitos: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
