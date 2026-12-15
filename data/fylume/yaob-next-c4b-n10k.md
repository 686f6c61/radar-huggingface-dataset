# fylume/yaob-next-c4b-n10k

## Resumen

Yaob N10K-C4B 1.0.0 es un paquete completo de inferencia offline publicado por el autor fylume que combina un nucleo de lenguaje de 4.000 millones de parametros (Qwen3.5-4B de Alibaba Cloud, sin modificar, convertido a GGUF y cuantizado a Q8_0) con una red de conocimiento de 10.167 nodos y un router entrenado de 3,1 millones de parametros. El objetivo es ofrecer un asistente con recuperacion de conocimiento verificable y citas, ejecutandose integramente en CPU sobre Linux sin conexion a Internet tras la descarga.

La propuesta es inusual: no es un modelo entrenado de cero, sino un ensamblaje reproducible (esquema `fylume-package/1`) que empaqueta el nucleo, un encoder de recuperacion (Qwen3-Embedding-0.6B en F16), la red de nodos en formato FG-MPN y un runtime basado en llama.cpp b12318. La unica parte aprendida por Fylume es el router de 3,1 M de parametros. El paquete se distribuye como un unico ZIP de 6,49 GiB y expone un endpoint compatible con OpenAI en `127.0.0.1:8861`.

Es relevante ahora porque ejemplifica una tendencia de despliegue: empaquetar modelos abiertos existentes junto con capas de recuperacion estructurada y trazabilidad de citas, orientado a entornos air-gapped y auditoria de respuestas. El contexto por defecto es de 32.768 tokens y el consumo medido en ARM64 es de 14,2 GB de memoria residente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nucleo transformer denso (Qwen3.5-4B) + encoder de embeddings (Qwen3-Embedding-0.6B) + router MLP de 3,1 M de parametros sobre red de nodos FG-MPN |
| Parametros totales | ~4.000 M (nucleo) + ~600 M (encoder) + 3,1 M (router); no disponible el total agregado exacto |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por defecto (configurable) |
| Tipos de cuantizacion | Q8_0 (nucleo), F16 (encoder y proyector de vision) |
| Idiomas soportados | no disponible |
| Licencia | other / composite-see-licenses (licencia compuesta; ver advertencias) |
| Formato de pesos | GGUF (nucleo y encoder), FG-MPN `store/` para la red de nodos, ZIP64 como contenedor de distribucion |

## Arquitectura y entrenamiento

El sistema es un ensamblaje de tres componentes. El nucleo es Qwen3.5-4B de Alibaba Cloud, sin modificar por Fylume, convertido a GGUF y cuantizado exclusivamente a Q8_0, acompanado de un proyector de vision F16 de 672.423.488 bytes. El encoder de recuperacion es Qwen3-Embedding-0.6B en F16 (1.197.629.728 bytes). La red de conocimiento contiene 10.007 nodos validados mas 160 nodos canario de diagnostico inventados (10.167 almacenados en total), distribuidos en 37 archivos que suman 166.747.754 bytes, en dos formatos: FG-MPN `store/` y el almacen de MPN Studio.

El unico componente entrenado por Fylume es el router de 3,1 millones de parametros, que decide que nodos leer para cada consulta. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El runtime es MPN Studio 0.6.0 backend junto con llama.cpp b12318 compilado para CPU en linux-x86_64 y linux-aarch64, mas wheels de FG-MPN 0.2.2. La inferencia es exclusivamente en CPU. El paquete se registra y construye mediante `package import` de MPN Studio 0.6.0, con fijado de versiones y hashes en `manifest.json` y `checksums.sha256`.

## Capacidades

- Generacion de texto y respuesta a preguntas con recuperacion aumentada sobre la red de nodos, devolviendo un campo `yaob` con los nodos leidos y las citas verificadas.
- Razonamiento basico y comparacion de hechos cuando existe nodo relevante (por ejemplo, comparar fechas de dos monumentos).
- Rechazo explicito cuando no hay nodo que respalde la respuesta (comportamiento verificado con una localidad inventada).
- Capacidades multimodales heredadas del nucleo: el paquete incluye el proyector de vision F16 de Qwen3.5-4B.
- Endpoint compatible con OpenAI (`/v1/chat/completions`) en `127.0.0.1:8861`.
- Funcionamiento completamente offline tras la descarga: 20.029 llamadas de red registradas con strace, 0 a direcciones no loopback.
- Intercambiabilidad del nucleo: `config/yaob.json` permite sustituir el GGUF por otro o apuntar a cualquier servidor compatible con OpenAI sin tocar `mpn/`.
- No se documenta soporte de tool calling, function calling, modo thinking ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente offline en entornos air-gapped: el paquete no requiere Internet tras la descarga y se ejecuta en CPU, lo que lo hace adecuado para instalaciones industriales, sanitarias o de defensa con Linux (glibc 2.38 o superior) y sin acceso a red.
- Atencion al cliente con trazabilidad: cada respuesta incluye el campo `yaob` con los nodos leidos y las citas verificadas, lo que permite auditar por que el sistema respondio lo que respondio y reducir el riesgo de afirmaciones sin respaldo.
- Base de conocimiento interna consultable: los 10.007 nodos validados pueden cubrir un dominio acotado y el router decide que nodos leer por consulta, con contexto de 32.768 tokens para conversaciones multi-turno.
- Verificacion de integridad en despliegues regulados: `scripts/verify.sh` comprueba 580 archivos en 3 segundos y `checksums.sha256` cubre cada archivo extraido; util para pipelines de aprobacion de software.
- Diagnostico y monitorizacion del propio sistema: los 160 nodos canario inventados permiten detectar si el modelo alucina o si el router recupera nodos que no deberian activarse.
- Sustitucion controlada del nucleo: al ser el nucleo un GGUF estandar, un equipo puede cambiar Qwen3.5-4B por otro modelo (verificado con Qwen3-4B-Instruct-2507) manteniendo intacta la red de nodos y el router.
- Integracion en herramientas existentes: al exponer una API compatible con OpenAI, puede conectarse a clientes y orquestadores que ya hablan ese protocolo sin adaptadores adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta pruebas funcionales: tres preguntas a traves del endpoint en ARM64 (NVIDIA DGX Spark, 20 nucleos, CPU), con acierto en "What is the capital of Australia?" (Canberra, cita [1]), acierto en la comparacion Eiffel Tower / Statue of Liberty y rechazo correcto ante una localidad inventada. Tambien se verifico que un byte alterado en el ZIP hace fallar la comprobacion SHA-256 y `verify.sh` con codigo de salida 1.

## Requisitos de hardware

- Memoria: 14,2 GB residentes medidos (pico 14,3 GB) en ARM64 CPU con contexto de 32.768 tokens y dos peticiones concurrentes, incluyendo los archivos de modelo mapeados en memoria. Planificar 14 GiB o reducir `context_tokens`.
- Disco: ZIP de 6.966.756.341 bytes (6,49 GiB); extraido 6.991.753.130 bytes en 581 archivos (6,51 GiB); `state/` tras `setup.sh` ocupa 265.677.656 bytes medidos; si se conserva el ZIP junto a la carpeta extraida, 13,25 GiB en total.
- GPU: no se usa GPU; la inferencia es solo CPU. No hay datos de VRAM porque no aplica en este despliegue.
- CPU y sistema: Linux con glibc 2.38 o superior (Ubuntu 24.04, Debian 13, Fedora 39 o posterior). Probado en ARM64 (NVIDIA DGX Spark, glibc 2.39, 20 nucleos). x86-64 no se probo en esta build.
- Despliegue: runtime propio con `scripts/verify.sh`, `scripts/setup.sh`, `scripts/run.sh` y `stop.sh`; llama.cpp b12318 (CPU) para linux-x86_64 y linux-aarch64; MPN Studio 0.6.0 backend; wheels FG-MPN 0.2.2. No se mencionan vLLM, Ollama ni TGI.
- Tiempos medidos: `unzip` 25 s; `verify.sh` 3 s para 580 archivos; `setup.sh` 36 s (segunda ejecucion sin trabajo); `run.sh` listo en 5 s. No se documenta throughput ni latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yaob N10K-C4B 1.0.0 | ~4.000 M nucleo + 600 M encoder + 3,1 M router | 32.768 | Paquete offline con RAG estructurado y citas | other / composite-see-licenses | ZIP unico en Hugging Face |
| Qwen3.5-4B (nucleo, sin modificar) | ~4.000 M | no disponible | LLM denso multimodal | licencia de Alibaba Cloud (no disponible el detalle) | GGUF Q8_0 en el mismo repo |
| Qwen3-4B-Instruct-2507 | ~4.000 M | no disponible | LLM denso de instrucciones | no disponible | Probado como sustituto del nucleo |
| Qwen3-Embedding-0.6B | ~600 M | no disponible | Modelo de embeddings | no disponible | F16 GGUF en el mismo repo |

No se dispone de datos de rendimiento comparativo (benchmarks) para establecer diferencias cuantitativas entre estas opciones.

## Limitaciones y advertencias

- La licencia es `other` con nombre `composite-see-licenses`: es una licencia compuesta que agrega las condiciones de los componentes de terceros (Qwen3.5-4B y Qwen3-Embedding-0.6B). No se detallan en la informacion disponible las restricciones concretas para uso comercial; hay que revisar las licencias de cada componente antes de produccion.
- El nucleo no esta entrenado por Fylume y puede sustituirse; las capacidades reales de lenguaje, razonamiento y codigo dependen de Qwen3.5-4B, no del paquete.
- La red de conocimiento es finita (10.007 nodos validados): las preguntas fuera de esos nodos se rechazan, lo que limita la cobertura a dominios acotados.
- Riesgo de alucinacion del nucleo en preguntas sin nodo de respaldo; el sistema mitiga con rechazo explicito, pero el comportamiento depende de la configuracion.
- Inferencia solo en CPU: el throughput sera bajo en comparacion con despliegues en GPU; no hay datos de latencia por token.
- x86-64 no se probo en esta build; solo ARM64 esta verificado de extremo a extremo.
- Requiere glibc 2.38 o superior, lo que excluye distribuciones antiguas.
- El ZIP se almacena en ZIP64 y los archivos de modelo y red van sin comprimir; la extraccion es una copia simple y el espacio en disco debe planificarse en consecuencia.
- No se documentan idiomas soportados; no hay garantia de calidad multilingue.
- No se documenta soporte de tool calling ni de agentes; no asumir esas capacidades en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fylume/yaob-n10k-c4b
- Red de nodos (FG-MPN store y MPN Studio): https://huggingface.co/fylume/yaob-n10k-mpn
- Nucleo Qwen3.5-4B Q8_0 GGUF y proyector de vision: https://huggingface.co/fylume/qwen3.5-4b-q8_0-gguf
- Encoder Qwen3-Embedding-0.6B F16 GGUF: https://huggingface.co/fylume/qwen3-embedding-0.6b-f16-gguf
- Descarga directa del paquete: https://huggingface.co/fylume/yaob-n10k-c4b/resolve/main/yaob-n10k-c4b-1.0.0.zip
