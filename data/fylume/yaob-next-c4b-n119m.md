# fylume/yaob-next-c4b-n119m

## Resumen

Yaob N119M-C4B 1.0.0 es un paquete completo publicado por el usuario fylume que combina un núcleo cognitivo de 4.000 millones de parámetros con una red de 119.733.309 nodos almacenados en un único store FG-MPN de solo lectura. El núcleo es Qwen3.5-4B de Alibaba Cloud, sin modificar y cuantizado únicamente a Q8_0 en formato GGUF, acompañado de su proyector de visión en F16. La red de nodos (N119M) se lee in situ sin copiarla, y el paquete incluye además el runtime MPN Studio 0.6.0 y llama.cpp b12318 para CPU en linux-x86_64 y linux-aarch64.

El objetivo del paquete es ofrecer una descarga única y autocontenida que levanta un endpoint compatible con OpenAI en 127.0.0.1:8861 sin necesidad de Python, root ni conexión a Internet tras la descarga. Cada respuesta incluye un campo `yaob` con los nodos leídos y las citas verificadas, y el sistema rechaza preguntas sobre entidades inexistentes en la red. Está pensado para despliegues offline en Linux con glibc 2.38 o superior.

Es relevante ahora porque propone un patrón híbrido poco habitual: un LLM estándar como núcleo sustituible (configurable en `config/yaob.json`) acoplado a un grafo de conocimiento empaquetado y verificable por SHA-256, con inferencia exclusivamente en CPU y un consumo medido de 16,5 GB de memoria residente con contexto de 32.768 tokens y dos peticiones concurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Núcleo LLM transformer (Qwen3.5-4B) más red FG-MPN de solo lectura con 119.733.309 nodos (119.176.842 validados) |
| Parametros totales | 4.000 millones (núcleo Qwen3.5-4B); la red de nodos no se expresa en parámetros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por defecto (configurable mediante `context_tokens`) |
| Tipos de cuantizacion | Q8_0 para el núcleo; F16 para el proyector de visión |
| Idiomas soportados | no disponible |
| Licencia | composite-see-licenses (licencia compuesta; ver avisos) |
| Formato de pesos | GGUF (núcleo y proyector), store FG-MPN propietario (red de nodos), ZIP64 con ficheros sin comprimir |

## Arquitectura y entrenamiento

El paquete no entrena ningún componente propio de Fylume: el núcleo es Qwen3.5-4B de Alibaba Cloud, convertido a GGUF y cuantizado a Q8_0, más un proyector de visión F16. La parte diferencial es la red FG-MPN (MPN, probablemente *message passing network* o grafo de nodos), un store de solo lectura con 119.733.309 nodos, de los cuales 119.176.842 están validados, que se lee in situ sin copiar ni cargar en memoria un índice vectorial. Según la model card, no hay codificador de recuperación ni componente aprendido de Fylume en el paquete.

El runtime es MPN Studio 0.6.0 (backend) junto con llama.cpp b12318 para CPU, distribuido en paquetes `.deb` para linux-x86_64 y linux-aarch64, más wheels de FG-MPN 0.2.2. El paquete se registra e importa mediante el comando `package import` de MPN Studio 0.6.0, y `verify.sh` comprueba los 863 ficheros contra sus hashes SHA-256 registrados en `manifest.json` (esquema `fylume-package/1`) y en `checksums.sha256`. El núcleo es intercambiable: se puede sustituir por otro GGUF o por cualquier servidor compatible con OpenAI sin tocar el directorio `mpn/`.

## Capacidades

- Generación de texto y respuesta a preguntas con citas verificadas: cada respuesta incluye un campo `yaob` con los nodos leídos y las citas comprobadas.
- Rechazo explícito de preguntas sobre entidades ausentes en la red (comportamiento verificado con una entidad inventada).
- Capacidad de visión mediante el proyector F16 incluido en el paquete.
- Endpoint compatible con OpenAI en `127.0.0.1:8861/v1/chat/completions`.
- Funcionamiento completamente offline tras la descarga: se registraron 20.025 llamadas de red con strace y 0 hacia direcciones no loopback.
- Sustitución del núcleo LLM por otro GGUF o por un servidor externo compatible con OpenAI mediante `config/yaob.json`.
- Verificación de integridad del paquete mediante `scripts/verify.sh` (863 ficheros, SHA-256).
- Soporte de dos peticiones concurrentes con los valores por defecto.
- No se documentan capacidades de tool calling, function calling, agentes, matemáticas o razonamiento multi-paso más allá de lo que aporte el núcleo Qwen3.5-4B.

## Casos de uso

- Preguntas y respuestas con trazabilidad documental: el modelo responde consultando la red FG-MPN y devuelve las citas verificadas en el campo `yaob`, lo que permite auditar cada afirmación contra un nodo concreto del store. Es adecuado para dominios donde la procedencia de la respuesta es requisito.
- Despliegue aislado en entornos sin Internet: el paquete no requiere conexión tras la descarga (0 conexiones no loopback registradas) ni Python ni root, por lo que encaja en instalaciones con requisitos de seguridad estrictos.
- Asistente de conocimiento sobre un corpus cerrado: con 119,7 millones de nodos en un store de solo lectura, el sistema puede cubrir un dominio amplio y rechazar consultas fuera de cobertura en lugar de alucinar.
- Análisis de documentos con imágenes: el proyector de visión F16 permite procesar entradas visuales junto con el texto del núcleo Qwen3.5-4B.
- Sustitución del núcleo según el caso de uso: al ser intercambiable por otro GGUF o por un servidor compatible con OpenAI, el mismo grafo puede servirse con distintos modelos según requisitos de latencia o calidad, manteniendo intacto el directorio `mpn/`.
- Integración en pipelines existentes: el endpoint compatible con OpenAI permite conectar clientes ya desarrollados sin cambios, apuntando a `127.0.0.1:8861`.
- Auditoría de integridad en despliegues regulados: `verify.sh` valida 863 ficheros contra SHA-256 y falla ante una modificación de un solo byte en un segmento del store (comprobado en las pruebas del autor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta mediciones operativas:

| Medicion | Valor |
|---|---|
| Memoria residente (contexto 32.768, 2 peticiones concurrentes, ARM64 CPU) | 16,5 GB (15,7 GiB) |
| Extracción del ZIP | 167 s, 864 entradas, 45.482.830.631 bytes |
| `verify.sh` (863 ficheros) | 28 s |
| `setup.sh` | 10 s (segunda ejecución sin cambios) |
| Arranque de `run.sh` | 7 s |

## Requisitos de hardware

- VRAM: no aplica; la inferencia es exclusivamente en CPU según la model card.
- Memoria RAM: 16,5 GB medidos (15,7 GiB) con contexto de 32.768 tokens y dos peticiones concurrentes; se recomienda planificar 16 GiB o reducir `context_tokens`.
- GPU: no se usa GPU para inferencia; el autor probó sobre un NVIDIA DGX Spark en ARM64 con 20 núcleos y CPU.
- Espacio en disco: 42,34 GiB para el ZIP, 42,36 GiB extraído (864 ficheros); 84,70 GiB si se conserva el ZIP junto a la carpeta extraída.
- Sistemas operativos: Linux con glibc 2.38 o superior (Ubuntu 24.04, Debian 13, Fedora 39 o posteriores), en x86-64 o ARM64.
- Opciones de despliegue: scripts propios (`scripts/setup.sh`, `scripts/run.sh`, `scripts/stop.sh`) con endpoint OpenAI-compatible; el núcleo puede sustituirse por llama-server externo o cualquier servidor compatible con OpenAI.
- Latencia y throughput: no disponibles. La model card no publica tiempos por token.
- Nota de pruebas: x86-64 no fue probado por el autor en este paquete por falta de espacio en disco en la máquina disponible; las pruebas documentadas son en ARM64.

## Comparativa con modelos similares

No hay modelos directamente comparables en la información disponible: el paquete combina un LLM estándar con un store de grafo propietario y un runtime específico. Como referencia del núcleo:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Yaob N119M-C4B (núcleo Qwen3.5-4B) | 4.000 M | 32.768 | composite-see-licenses | Paquete ZIP en Hugging Face |
| Qwen3.5-4B (original) | 4.000 M | no disponible en la informacion | licencia de Alibaba Cloud | Hugging Face |
| Qwen3-4B-Instruct-2507 | 4.000 M | no disponible en la informacion | licencia de Alibaba Cloud | Hugging Face; probado como núcleo sustituto en este paquete |

## Limitaciones y advertencias

- Licencia compuesta (`composite-see-licenses`): hay que revisar las condiciones de cada componente (Qwen3.5-4B de Alibaba Cloud, red FG-MPN y runtime MPN Studio) antes de cualquier uso comercial.
- Inferencia solo en CPU: no hay soporte GPU documentado, lo que limita el throughput frente a despliegues acelerados.
- x86-64 no fue probado por el autor en este paquete; las pruebas documentadas son exclusivamente en ARM64.
- La red de nodos es de solo lectura y no se actualiza sin regenerar el paquete; las preguntas fuera de cobertura se rechazan en lugar de responderse.
- Riesgo de alucinación del núcleo LLM en la parte generativa; el mecanismo de citas y el rechazo de entidades ausentes mitigan pero no eliminan este riesgo.
- Idiomas soportados no disponibles en la información; el comportamiento multilingüe depende del núcleo Qwen3.5-4B.
- Requiere glibc 2.38 o superior y 42,36 GiB de disco extraído; no funciona en distribuciones más antiguas.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso en producción.
- El ZIP se almacena con ficheros sin comprimir (ZIP64), por lo que la extracción es una copia y requiere el espacio completo en disco.
- No se publican benchmarks de calidad, latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/fylume/yaob-n119m-c4b-n119m
- Red de nodos (FG-MPN store): https://huggingface.co/fylume/yaob-n119m-mpn
- Núcleo Qwen3.5-4B Q8_0 GGUF y proyector de visión: https://huggingface.co/fylume/qwen3.5-4b-q8_0-gguf
- Descarga directa del ZIP: https://huggingface.co/fylume/yaob-n119m-c4b/resolve/main/yaob-n119m-c4b-1.0.0.zip
