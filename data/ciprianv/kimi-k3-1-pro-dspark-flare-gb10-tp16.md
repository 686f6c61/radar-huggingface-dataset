# ciprianv/kimi-k3.1-pro-dspark-flare-gb10-tp16

## Resumen

Kimi-K3.1-Pro Flare GB10 TP16 es un paquete de despliegue (runtime core) del modelo base `moonshotai/Kimi-K3.1-Pro`, publicado por el usuario `ciprianv` bajo licencia MIT. No se trata de un modelo entrenado desde cero, sino de una preparacion especifica del checkpoint de Kimi-K3.1-Pro junto con el binario del runtime Flare compilado para servir el modelo en un cluster de 16 nodos NVIDIA DGX Spark GB10 (arquitectura SM121) con paralelismo tensorial de grado 16 sobre la red RoCE. El paquete incluye el binario `flare-linux-x86_64` con las modificaciones de transporte GB10 TP16 necesarias, y no funciona con binarios Flare upstream.

El modelo incorpora una preparacion de decodificacion especulativa basada en el checkpoint draft `Inferact/Kimi-K3.1-Pro-DSpark`, con soporte para NST3 fijo (3 tokens draft) y un modo adaptativo opcional de 7 tokens draft. Segun la model card, el sistema alcanza aproximadamente 700 tok/s en prefill y entre 24 y 40 tok/s en decodificacion segun el tipo de carga (prosa, codigo o salida estructurada), con una capacidad total de KV cache de 2,2 millones de tokens repartida en 550K por stream con 4 streams concurrentes.

El interes del paquete es operativo: permite ejecutar un modelo de gran tamano en hardware de consumo/prosumer (DGX Spark) mediante una topologia de 16 nodos y tensor parallelism sobre RoCE, algo poco habitual. La metadata de safetensors declara 55.948.923 parametros, un dato que probablemente refleja solo un subconjunto de tensores del paquete (por ejemplo, cabeceras o componentes auxiliares) y no el total del modelo base, dado que el repositorio ocupa 1503,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Kimi-K3.1-Pro; runtime Flare con decodificacion especulativa MTP) |
| Parametros totales | 55.948.923 segun safetensors del repo (no representativo del modelo base completo; no disponible el total real) |
| Parametros activos | no disponible |
| Longitud de contexto | 2,2M tokens de capacidad KV total; 550K por stream con C4 (4 streams concurrentes) |
| Tipos de cuantizacion | 8-bit (tag `8-bit` en Hugging Face) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors; runtime binario `flare-linux-x86_64`; libreria `flare` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Kimi-K3.1-Pro en la documentacion proporcionada (tipo de transformer, numero de capas, dimensiones, atencion, etc.). El paquete es una preparacion de inferencia, no un entrenamiento: no hay datos sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO.

La innovacion tecnica documentada se centra en el runtime y el despliegue. El sistema usa decodificacion especulativa basada en un modelo draft (`Inferact/Kimi-K3.1-Pro-DSpark`) con dos configuraciones: NST3 fijo (3 tokens draft, `--mtp-draft-tokens 3 --no-mtp-adaptive-verification --no-history-drafts`) y un modo adaptativo opcional con 7 tokens draft (`--mtp-draft-tokens 7 --mtp-adaptive-verification`). El runtime Flare incorpora personalizaciones de transporte para GB10/SM121 y tensor parallelism de grado 16 sobre RoCE, con un binario especifico requerido en los 16 nodos; los binarios upstream fallan la verificacion de confianza o la conexion de transporte. La topologia exige un nodo head (rank 0) que expone una API compatible con OpenAI en el puerto 8000 y 15 nodos peer (ranks 1 a 15) conectados por rendezvous.

## Capacidades

- Generacion de texto en modo servidor con API compatible con OpenAI en el nodo head.
- Decodificacion especulativa con modelo draft DSpark para acelerar la generacion (NST3 fijo o adaptativo de 7 tokens).
- Cargas diferenciadas por tipo de salida: la model card reporta velocidades distintas para prosa, codigo y salida estructurada.
- Contexto largo: capacidad KV de 2,2M tokens totales y 550K por stream con 4 streams concurrentes.
- Servicio multi-stream (C4: 4 streams concurrentes).
- Capacidades multilingues: no disponibles.
- Tool calling, function calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia self-hosted en cluster DGX Spark: desplegar el modelo en 16 nodos GB10 con TP16 sobre RoCE para ofrecer una API compatible con OpenAI en el nodo head, adecuado para equipos que ya disponen de este hardware y quieren evitar dependencia de la nube.
- Generacion de codigo en produccion: la model card reporta 30 tok/s en cargas de codigo y 40 tok/s en salida estructurada, lo que lo hace apto para asistentes de codigo y generacion de parches con formato controlado.
- Procesamiento de documentos largos: con 550K tokens por stream en configuracion C4, permite analizar contratos, informes o bases de codigo extensas en una sola ventana sin trocear el contexto.
- Atencion al cliente automatizada multi-turno: los 4 streams concurrentes y el contexto largo permiten mantener conversaciones con historial extenso y baja degradacion (la caida de throughput a 128K es del 8,7% en codigo y del 15,0% en prosa).
- Investigacion sobre decodificacion especulativa: el paquete expone dos configuraciones de draft (NST3 fijo y adaptativo de 7 tokens), util para medir el impacto de la especulacion en throughput y tasa de aceptacion.
- Despliegue on-premise con requisitos de soberania de datos: al ser licencia MIT y ejecutarse en hardware local, permite mantener los datos dentro de la infraestructura propia sin enviarlos a terceros.
- Evaluacion de latencia en contextos largos: los datos de escalado por profundidad (4k, 64k, 128k) permiten planificar dimensionamiento de clusters para cargas con contexto variable.

## Benchmarks y rendimiento

La model card no incluye benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Los unicos datos de rendimiento publicados son de throughput del runtime:

| Metrica | Valor |
|---|---|
| Prefill | ~700 tok/s |
| Decodificacion, prosa | 24 tok/s |
| Decodificacion, codigo | 30 tok/s |
| Decodificacion, salida estructurada | 40 tok/s |
| Capacidad KV total | 2,2M tokens |
| Capacidad KV por stream (C4) | 550K tokens |

Escalado de decodificacion con la profundidad de contexto (C1, generaciones de 2.048 tokens, en caliente):

| Carga | 4k | 64k | 128k |
|---|---|---|---|
| Codigo | 29,97 tok/s | 27,82 tok/s (−7,2%) | 27,37 tok/s (−8,7%) |
| Prosa | 25,73 tok/s | 24,33 tok/s (−5,4%) | 21,86 tok/s (−15,0%) |

No se han publicado resultados de benchmarks de calidad (razonamiento, codigo, matematicas) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: 16 nodos NVIDIA DGX Spark con GB10 (SM121), un rank por nodo, tensor parallelism de grado 16 sobre RoCE.
- Memoria: el lanzamiento recomendado usa `--memory-limit=-2G` por nodo; el repositorio ocupa 1503,6 GB, por lo que se requiere almacenamiento compartido (NFS) o cache local en cada nodo (`~/.cache/flare`).
- VRAM estimada por nodo: no disponible de forma explicita; el despliegue esta disenado para la memoria unificada de GB10 y no para GPUs discretas convencionales.
- GPU de consumo: no se documenta soporte para RTX 4090 u otras GPU consumer; el binario esta compilado especificamente para GB10/SM121 y los binarios upstream no son compatibles.
- Opciones de despliegue: exclusivamente el runtime Flare con el binario incluido en el repositorio; se requiere instalar `flare-linux-x86_64` como `flare` en los 16 nodos.
- Red: fabric RoCE con un puerto de rendezvous (por ejemplo 29911) accesible desde todos los nodos.
- Latencia y throughput: ~700 tok/s prefill; 24-40 tok/s decodificacion segun carga; 27,37-29,97 tok/s en codigo a 4k-128k de contexto.
- Aviso de seguridad: en la primera carga, Flare solicita revisar y aceptar al publicador (firma `ciprianv`, huella en `publisher.json`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ciprianv/kimi-k3.1-pro-dspark-flare-gb10-tp16 | No disponible (repo de 1503,6 GB; safetensors declara 55.948.923) | 2,2M KV totales; 550K por stream en C4 | MIT | Hugging Face, runtime Flare para 16x DGX Spark GB10 |
| moonshotai/Kimi-K3.1-Pro (modelo base) | No disponible | No disponible | No disponible | Hugging Face |
| Inferact/Kimi-K3.1-Pro-DSpark (draft) | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento ni especificaciones del modelo base ni del draft en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El paquete esta atado a hardware muy especifico: 16 nodos DGX Spark GB10 (SM121) con TP16 sobre RoCE. No es portable a otras GPU ni a configuraciones de menor numero de nodos segun la documentacion.
- Los binarios Flare upstream no funcionan con este core: fallan la verificacion de confianza o la conexion de transporte. Es obligatorio usar el binario incluido.
- El dato de parametros de safetensors (55.948.923) no es representativo del modelo completo; no debe citarse como tamano real del modelo.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni calidad en tareas de razonamiento o matematicas.
- La licencia MIT del paquete no aclara automaticamente la licencia del modelo base ni del draft; conviene verificar las condiciones de `moonshotai/Kimi-K3.1-Pro` e `Inferact/Kimi-K3.1-Pro-DSpark` antes de un uso comercial.
- El repositorio tiene 0 descargas y 5 likes en el momento de la consulta, y el autor es un particular (`ciprianv`), no un laboratorio. El soporte y el mantenimiento no estan garantizados.
- La primera carga exige aceptar al publicador mediante firma criptografica; en entornos de produccion conviene auditar el binario y el `publisher.json`.
- El rendimiento reportado corresponde a la configuracion del autor; no hay verificacion independiente de las cifras.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ciprianv/kimi-k3.1-pro-dspark-flare-gb10-tp16
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Checkpoint draft: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark
- Runtime upstream: https://github.com/NVIDIA/hyperflare-inference
- Fork del runtime: https://github.com/ciprianveg/gb10-hyperflare (rama `k31-gb10-tp16`)
