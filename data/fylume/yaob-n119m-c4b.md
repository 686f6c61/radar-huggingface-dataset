# fylume/yaob-n119m-c4b

## Resumen

Yaob N119M-C4B 1.0.0 es un paquete completo distribuido por el usuario fylume en Hugging Face que combina un nucleo cognitivo de 4.000 millones de parametros con una red de nodos documental de gran tamano. El nucleo es Qwen3.5-4B de Alibaba Cloud, sin modificar, convertido a GGUF y cuantizado a Q8_0; Fylume no lo entrena ni lo altera, y puede sustituirse por cualquier otro GGUF o servidor compatible con OpenAI. La parte propia del proyecto es la red N119M: 119.733.309 nodos almacenados (119.176.842 validados) en un store FG-MPN de solo lectura que se lee in situ, sin copiarlo.

El paquete se presenta como una descarga unica: un ZIP64 de 45.460.416.174 bytes (42,34 GiB) con el nucleo, la red, el runtime (backend de MPN Studio 0.6.0 y llama.cpp b12318 para CPU en linux-x86_64 y linux-aarch64) y scripts de verificacion, instalacion y arranque. Tras ejecutar `scripts/setup.sh` y `scripts/run.sh` se obtiene un endpoint compatible con OpenAI en `127.0.0.1:8861`. La inferencia es exclusivamente en CPU y el consumo medido con los valores por defecto (contexto de 32.768 tokens y dos peticiones concurrentes) es de 16,5 GB de memoria residente (15,7 GiB) en ARM64.

Su relevancia radica en el enfoque: un sistema de respuesta con citas verificadas sobre una base de nodos estructurada, orientado a funcionar sin conexion a Internet tras la descarga y sin Python ni privilegios de root, sobre Linux con glibc 2.38 o superior. No hay encoder de recuperacion ni componente aprendido de Fylume en el paquete; la recuperacion se hace sobre el store FG-MPN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nucleo transformer (Qwen3.5-4B de Alibaba Cloud, sin modificar) mas red de nodos FG-MPN de solo lectura; no disponible el detalle arquitectonico del nucleo |
| Parametros totales | 4.000 millones en el nucleo (Qwen3.5-4B); la red N119M tiene 119.733.309 nodos almacenados (119.176.842 validados), no parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens por defecto (configurable mediante `context_tokens`) |
| Tipos de cuantizacion | Q8_0 para el nucleo; proyector de vision en F16; red FG-MPN almacenada sin comprimir |
| Idiomas soportados | No disponible de forma explicita en la informacion proporcionada |
| Licencia | `other`, `composite-see-licenses` (licencia compuesta; requiere revisar las licencias de cada componente) |
| Formato de pesos | GGUF para el nucleo; store FG-MPN propio para la red; distribucion en ZIP64 con `manifest.json` (esquema `fylume-package/1`) y `checksums.sha256` |

Otros datos tecnicos: tamano del repositorio 90,9 GB; ZIP de 42,34 GiB; extraido 45.482.830.631 bytes en 864 archivos (42,36 GiB); nucleo Qwen3.5-4B Q8_0 de 4.610.580.384 bytes mas proyector de vision F16 de 672.423.488 bytes; red FG-MPN de 39.855.423.467 bytes en 329 archivos; runtime MPN Studio 0.6.0 backend, llama.cpp b12318 (CPU) y wheels FG-MPN 0.2.2; verificacion de 863 archivos frente a SHA-256.

## Arquitectura y entrenamiento

El paquete ensambla dos piezas. Por un lado, el nucleo linguistico es Qwen3.5-4B de Alibaba Cloud, tomado sin modificar, convertido a GGUF y cuantizado unicamente a Q8_0, acompanado de su proyector de vision en F16; Fylume no ha entrenado este componente y lo declara reemplazable. Por otro, la red N119M es un store FG-MPN de solo lectura con 119.733.309 nodos (119.176.842 validados) que se lee en su sitio sin copia. No hay encoder de recuperacion ni componente aprendido por Fylume en este paquete.

El runtime lo componen el backend de MPN Studio 0.6.0 y llama.cpp b12318 para CPU, empaquetados para linux-x86_64 y linux-aarch64 a partir de los `.deb` publicados, junto con las wheels FG-MPN 0.2.2. La integridad se garantiza con `manifest.json`, `checksums.sha256` y `scripts/verify.sh`, que comprueba los 863 archivos del paquete contra sus hashes SHA-256 registrados. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste (RLHF, DPO) del nucleo, mas alla de que es un modelo de Alibaba Cloud sin modificar.

## Capacidades

- Generacion de texto y respuesta a preguntas con citas: las respuestas incluyen un campo `yaob` con los nodos leidos y las citas verificadas.
- Rechazo explicito cuando no existe nodo de respaldo: en las pruebas, el sistema se nego a responder sobre un municipio inventado ("Zorblax Quimperton") al no encontrar nodo.
- Vision: el paquete incluye el proyector de vision F16 del nucleo Qwen3.5-4B.
- Endpoint compatible con OpenAI (`/v1/chat/completions`) en `127.0.0.1:8861`, con identificador de modelo `yaob-n119m-c4b`.
- Funcionamiento sin conexion: tras la descarga, no requiere Internet; se registraron 20.025 llamadas de red durante el flujo completo, ninguna fuera de loopback.
- Sustitucion del nucleo: `config/yaob.json` permite cambiar el GGUF o apuntar a cualquier servidor compatible con OpenAI sin tocar `mpn/`.
- Integracion con MPN Studio: el paquete se registra mediante `package import` de MPN Studio 0.6.0 y puede incorporarse a una biblioteca de MPN Studio.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles de forma explicita; el nucleo Qwen3.5-4B es de Alibaba Cloud, pero no se documentan idiomas soportados.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Preguntas y respuestas con citas verificables sobre un corpus cerrado: el sistema recupera nodos del store FG-MPN y devuelve la respuesta junto a las citas comprobadas, lo que permite auditar cada afirmacion contra el nodo de origen (por ejemplo, en las pruebas respondio "Kolkata" con la cita del nodo de Sujata Nahar).
- Despliegue en entornos aislados o air-gapped: al funcionar sin Internet tras la descarga y sin Python ni root, encaja en instalaciones con Linux glibc 2.38 o superior (Ubuntu 24.04, Debian 13, Fedora 39 o posteriores) donde no se permite trafico saliente.
- Mitigacion de alucinaciones en dominios acotados: el comportamiento de rechazo cuando no hay nodo de respaldo lo hace adecuado para asistentes internos que deben abstenerse ante preguntas fuera de su base documental.
- Sustitucion del modelo base segun el caso: al permitir cambiar el nucleo por otro GGUF o un servidor compatible con OpenAI sin modificar la red, se puede ajustar el equilibrio entre calidad linguistica y recursos disponibles.
- Prototipado de asistentes conversacionales en CPU: con 16,5 GB de memoria residente y contexto de 32.768 tokens, puede ejecutarse en estaciones de trabajo ARM64 o x86-64 sin GPU, por ejemplo en un NVIDIA DGX Spark con inferencia en CPU.
- Auditoria e inspeccion de la red documental: los repositorios separados (`fylume/yaob-n119m-mpn` y `fylume/qwen3.5-4b-q8_0-gguf`) permiten a usuarios avanzados ensamblar o examinar las piezas por separado, util para validar el contenido del store.
- Verificacion de integridad en cadena de suministro: `verify.sh` comprueba los 863 archivos contra SHA-256 (en las pruebas detecto un cambio de un byte en un segmento del store), lo que sirve para validar instalaciones antes de ponerlas en servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento aportados son operativos: extraccion del ZIP en 167 s (864 entradas, 45.482.830.631 bytes), `verify.sh` en 28 s para 863 archivos, `setup.sh` en 10 s, `run.sh` listo en 7 s, y 16,5 GB (15,7 GiB) de memoria residente con contexto de 32.768 y dos peticiones concurrentes en ARM64 CPU. En una prueba con un llama-server externo como nucleo, los procesos del paquete consumieron 2.019 MiB de PSS.

## Requisitos de hardware

- Memoria: 16,5 GB (15,7 GiB) de memoria residente medida en ARM64 CPU con los valores por defecto (contexto de 32.768, dos peticiones concurrentes); se recomienda planificar 16 GiB o reducir `context_tokens`.
- Inferencia: exclusivamente en CPU; no se documenta soporte de GPU para este paquete.
- GPU recomendadas: no disponible; el paquete no usa GPU. La prueba de referencia se hizo en un NVIDIA DGX Spark (20 nucleos, ARM64, glibc 2.39) con inferencia en CPU.
- Cabe en GPU de consumo: no aplica, al ser CPU-only.
- Sistema operativo: Linux con glibc 2.38 o superior (Ubuntu 24.04, Debian 13, Fedora 39 o posteriores), en x86-64 o ARM64; sin root, sin Python y sin Internet tras la descarga.
- Almacenamiento: 42,36 GiB extraidos (864 archivos); 84,70 GiB si se conserva el ZIP junto a la carpeta extraida; 42,36 GiB si se elimina el ZIP o se extrae en streaming.
- Opciones de despliegue: scripts `scripts/verify.sh`, `scripts/setup.sh`, `scripts/run.sh` y `scripts/stop.sh`; backend de MPN Studio 0.6.0; llama.cpp b12318 (CPU); endpoint compatible con OpenAI en `127.0.0.1:8861`; posibilidad de usar un llama-server externo como nucleo.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Caveat de plataforma: x86-64 no se probo para este paquete (la maquina x86-64 disponible tenia unos 20 GB libres, insuficientes para extraer el ZIP de 45 GB); las pruebas documentadas son en ARM64.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni comparaciones con otros modelos, y la naturaleza del paquete (nucleo Qwen3.5-4B sin modificar mas red de nodos FG-MPN) no tiene una categoria de comparacion directa documentada. Como referencia estructural, el nucleo es Qwen3.5-4B de Alibaba Cloud y, segun la model card, puede sustituirse por otro GGUF como Qwen3-4B-Instruct-2507, que se probo con exito como reemplazo.

## Limitaciones y advertencias

- La licencia es `other` con nombre `composite-see-licenses`: es una licencia compuesta y hay que revisar por separado las condiciones de cada componente (nucleo Qwen3.5-4B de Alibaba Cloud, red FG-MPN, runtime) antes de cualquier uso comercial.
- El nucleo Qwen3.5-4B no ha sido entrenado por Fylume; sus sesgos y riesgos de alucinacion son los del modelo original de Alibaba Cloud, y la informacion proporcionada no detalla sesgos conocidos.
- La mitigacion de alucinaciones depende de la cobertura de la red: si no existe nodo, el sistema se niega a responder, lo que puede producir rechazos en preguntas legitimas fuera del store.
- Idiomas soportados no documentados de forma explicita; no se puede asumir cobertura multilingue sin verificarla.
- Inferencia solo en CPU: no hay soporte de GPU documentado, lo que limita el throughput en cargas concurrentes.
- x86-64 no fue probado para este paquete; solo hay pruebas documentadas en ARM64 (NVIDIA DGX Spark). El binario x86-64 se incluye, pero no se ha validado el flujo completo.
- Requiere Linux con glibc 2.38 o superior; no funciona en distribuciones mas antiguas (hay mensajes de error especificos para glibc demasiado antigua).
- La verificacion de integridad del ZIP completo no se ejecuto sobre una copia del ZIP de 45 GB por falta de disco; se comprobo el hash del ZIP y, en pruebas extra, la deteccion de un cambio de un byte en un segmento del store extraido.
- El ZIP ocupa 42,34 GiB y la extraccion otros 42,36 GiB; si se conserva el ZIP junto a la carpeta extraida se necesitan 84,70 GiB.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion registrada es 2026-11-23; se trata de un proyecto con muy poca validacion externa.
- No hay informacion sobre soporte de tool calling, agentes, modo de razonamiento extendido ni datos de entrenamiento del nucleo.

## Enlaces

- Repositorio principal: https://huggingface.co/fylume/yaob-n119m-c4b
- Red de nodos (FG-MPN store): https://huggingface.co/fylume/yaob-n119m-mpn
- Nucleo Qwen3.5-4B Q8_0 GGUF y proyector de vision: https://huggingface.co/fylume/qwen3.5-4b-q8_0-gguf
- Descarga directa del ZIP: https://huggingface.co/fylume/yaob-n119m-c4b/resolve/main/yaob-n119m-c4b-1.0.0.zip
- SHA-256 del ZIP: `0edd6033662b20a7252347bf36d76aa59c408f16eb2748426910a903a53d90b0`
- Papers, blogs, repositorios de codigo y demos adicionales: no disponibles en la informacion proporcionada.
