# fylume/yaob-n10k-c4b

## Resumen

Yaob N10K-C4B 1.0.0 es un paquete completo publicado por el usuario fylume en Hugging Face que combina un nucleo cognitivo de 4.000 millones de parametros (Qwen3.5-4B de Alibaba Cloud, sin modificar, convertido a GGUF y cuantizado a Q8_0) con una red de conocimiento de 10.167 nodos (10.007 validados mas 160 nodos canario de diagnostico) y un router entrenado por Fylume de 3,1 millones de parametros. El paquete se distribuye como un unico ZIP de 6,49 GiB que incluye el runtime (MPN Studio 0.6.0 y llama.cpp b12318 para CPU) y expone un endpoint compatible con la API de OpenAI en `127.0.0.1:8861`.

El modelo resuelve un problema concreto: ofrecer un asistente con recuperacion de conocimiento verificable y citas, ejecutable de forma totalmente offline en Linux (x86-64 o ARM64), sin Python ni conexion a Internet tras la descarga. La innovacion principal no es el nucleo generativo (que es un Qwen3.5-4B estandar y reemplazable), sino la capa de red de nodos y el router que decide que nodos leer y verifica las citas antes de responder, devolviendo un campo `yaob` con los nodos consultados.

Es relevante ahora porque propone un patron de despliegue "todo en uno" para entornos air-gapped, con verificacion criptografica de integridad (SHA-256 y `checksums.sha256`) y trazabilidad de las respuestas mediante citas comprobadas, algo poco habitual en paquetes de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nucleo transformer (Qwen3.5-4B) + red de nodos FG-MPN + router de 3,1 M de parametros |
| Parametros totales | 4.000 millones (nucleo) + 3,1 millones (router); red de nodos: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por defecto (configurable mediante `context_tokens`) |
| Tipos de cuantizacion | Q8_0 (nucleo), F16 (encoder de embeddings y proyector de vision) |
| Idiomas soportados | no disponible |
| Licencia | other / composite-see-licenses (licencia compuesta; ver advertencias) |
| Formato de pesos | GGUF (nucleo y encoder); red de nodos en dos formatos (FG-MPN `store/` y Studio store) |

## Arquitectura y entrenamiento

El sistema tiene tres componentes. El primero es el nucleo generativo: Qwen3.5-4B de Alibaba Cloud, sin modificar, convertido a GGUF y cuantizado unicamente a Q8_0, acompanado de su proyector de vision en F16. El segundo es el encoder de recuperacion: Qwen3-Embedding-0.6B en F16 GGUF, tambien de Alibaba Cloud y sin modificar. El tercero es la red de conocimiento propia de Fylume: 10.007 nodos de conocimiento validados mas 160 nodos canario inventados para diagnostico (10.167 almacenados en total), junto con un router de 3,1 millones de parametros, que es la unica parte entrenada por Fylume.

El paquete se registra y construye mediante `package import` de MPN Studio 0.6.0. El runtime incluye MPN Studio 0.6.0 y llama.cpp b12318 compilado para CPU (linux-x86_64 y linux-aarch64), mas wheels de FG-MPN 0.2.2. La inferencia es exclusivamente en CPU. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el nucleo (al no haber sido entrenado por Fylume, se desconoce su procedimiento original). El router si fue entrenado por Fylume, pero no se detallan datos de entrenamiento ni metodologia.

## Capacidades

- Generacion de texto y respuesta a preguntas con recuperacion de conocimiento y citas verificadas.
- Respuestas con trazabilidad: cada respuesta incluye un campo `yaob` con los nodos leidos y las citas comprobadas.
- Capacidad de rechazo controlado: el sistema se niega a responder sobre entidades inexistentes (probado con un pueblo inventado, "Zorblax Quimperton").
- Soporte de vision mediante el proyector F16 del nucleo Qwen3.5-4B.
- Endpoint compatible con la API de OpenAI (`/v1/chat/completions`) en `127.0.0.1:8861`.
- Ejecucion completamente offline: cero conexiones a direcciones no loopback registradas con strace durante el flujo completo (20.029 llamadas, todas locales).
- Intercambiabilidad del nucleo: se puede sustituir por otro GGUF o por un servidor OpenAI-compatible externo (probado con Qwen3-4B-Instruct-2507 y con llama-server) sin tocar la red de nodos (`mpn/`).
- Capacidades multilingues: no disponible.
- Soporte de tool calling y agentes multi-paso: no disponible (no se documenta en la model card).

## Casos de uso

- Asistente offline en entornos air-gapped: el paquete se instala en Linux sin Python ni Internet tras la descarga y expone un endpoint local compatible con OpenAI, adecuado para redes aisladas donde no se puede depender de APIs externas.
- Atencion al cliente con respuestas citadas: el campo `yaob` devuelve los nodos leidos y las citas verificadas, lo que permite auditar cada respuesta y reducir el riesgo de afirmaciones sin respaldo documental.
- Verificacion de integridad en despliegues regulados: el ZIP se valida con SHA-256 y `checksums.sha256` (581 archivos, 6.991.753.130 bytes), y una copia con un byte alterado hace fallar la comprobacion, lo que facilita la cadena de custodia del software.
- Sustitucion de nucleo para experimentacion: al poder cambiar el GGUF del nucleo por otro modelo (por ejemplo, Qwen3-4B-Instruct-2507) manteniendo intacta la red de nodos, sirve para comparar modelos generativos sobre la misma base de conocimiento.
- Diagnostico de alucinaciones: los 160 nodos canario inventados permiten comprobar si el sistema responde sobre entidades que no existen; en las pruebas, el sistema rechazo correctamente una pregunta sobre un pueblo ficticio.
- Despliegue en hardware ARM64 de bajo consumo: probado en NVIDIA DGX Spark (ARM64, 20 nucleos, CPU) con arranque en 5 segundos y `setup.sh` en 36 segundos, adecuado para servidores edge o nodos de laboratorio.
- Integracion en pipelines existentes: al exponer la API de OpenAI en localhost, cualquier cliente compatible (SDKs de OpenAI, frameworks de agentes) puede conectarse sin adaptadores personalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta pruebas funcionales: tres preguntas de ejemplo (capital de Australia respondida con cita [1] y lectura del nodo correspondiente; comparacion de edad entre la Torre Eiffel y la Estatua de la Libertad; rechazo de una entidad inventada), tiempos de instalacion y arranque, y el registro de conexiones de red con strace.

## Requisitos de hardware

- Memoria en ejecucion con valores por defecto (contexto 32.768, dos peticiones concurrentes): 14,2 GB medidos (pico de 14,3 GB), incluyendo los archivos de modelo mapeados en memoria; se recomienda planificar 14 GiB o reducir `context_tokens`.
- Inferencia exclusivamente en CPU; no se documenta uso de GPU.
- Probado en ARM64 (NVIDIA DGX Spark, glibc 2.39, 20 nucleos). La variante x86-64 no se probo en esta build segun la model card.
- Sistema operativo: Linux con glibc 2.38 o superior (Ubuntu 24.04, Debian 13, Fedora 39 o posteriores); no requiere root, Python ni Internet tras la descarga.
- Espacio en disco: ZIP de 6,49 GiB; extraido 6,51 GiB (581 archivos); con el ZIP conservado junto a la carpeta extraida, 13,25 GiB; solo extraido, 6,76 GiB; `state/` tras `setup.sh`, 265.677.656 bytes.
- Opciones de despliegue: runtime propio (MPN Studio 0.6.0 + llama.cpp b12318) con `scripts/verify.sh`, `scripts/setup.sh`, `scripts/run.sh` y `stop.sh`; tambien admite un servidor OpenAI-compatible externo como nucleo.
- Latencia y throughput: no disponibles (solo se documentan tiempos de instalacion y arranque: `unzip` 25 s, `verify.sh` 3 s, `setup.sh` 36 s, `run.sh` 5 s).
- GPU recomendadas: no disponible (no se contempla aceleracion por GPU en esta build).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas. A modo orientativo, el nucleo es Qwen3.5-4B Q8_0 (4.000 millones de parametros, contexto 32.768 por defecto, licencia de Alibaba Cloud sin modificar), y el encoder es Qwen3-Embedding-0.6B F16; ambos son componentes publicos de Alibaba Cloud, pero no se han facilitado sus cifras de rendimiento en esta ficha. Cualquier comparacion con otros modelos de 4.000 millones o con sistemas RAG empaquetados requeriria datos que no estan disponibles.

## Limitaciones y advertencias

- Licencia compuesta (`composite-see-licenses`, etiqueta `other`): al incluir componentes de Alibaba Cloud sin modificar (Qwen3.5-4B y Qwen3-Embedding-0.6B) junto con partes propias de Fylume, las condiciones de uso comercial dependen de la licencia de cada componente; no se detallan los terminos concretos en la informacion disponible.
- Inferencia solo en CPU: no hay soporte de GPU documentado, lo que limita el throughput en cargas de produccion.
- La variante x86-64 no se probo en esta build; solo hay pruebas documentadas en ARM64.
- Riesgo de alucinacion mitigado pero no eliminado: el sistema rechaza entidades sin nodo (probado con un pueblo inventado), pero el nucleo generativo es un modelo de 4.000 millones de parametros cuyas respuestas fuera de la red de nodos no estan cubiertas por citas.
- Cobertura de conocimiento limitada a los 10.007 nodos validados; preguntas fuera de ese dominio dependen del nucleo y de su contexto.
- Idiomas soportados no disponibles: no se documenta el rendimiento multilingue.
- Dependencia de glibc 2.38 o superior: no funciona en distribuciones Linux antiguas.
- Consumo de memoria de 14 GiB con la configuracion por defecto; en maquinas con menos RAM hay que reducir `context_tokens`.
- El ZIP se almacena con los archivos de modelo sin comprimir (ZIP64), por lo que el ahorro de espacio es minimo y el disco debe planificarse en consecuencia.
- No se documentan capacidades de tool calling ni de agentes multi-paso, lo que limita su uso en flujos automatizados complejos.
- El proyecto tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, sin historial de adopcion ni soporte comunitario verificable.

## Enlaces

- Repositorio principal: https://huggingface.co/fylume/yaob-n10k-c4b
- Red de nodos (parte): https://huggingface.co/fylume/yaob-n10k-mpn
- Nucleo Qwen3.5-4B Q8_0 GGUF (parte): https://huggingface.co/fylume/qwen3.5-4b-q8_0-gguf
- Encoder Qwen3-Embedding-0.6B F16 GGUF (parte): https://huggingface.co/fylume/qwen3-embedding-0.6b-f16-gguf
- Descarga directa del ZIP: https://huggingface.co/fylume/yaob-n10k-c4b/resolve/main/yaob-n10k-c4b-1.0.0.zip
