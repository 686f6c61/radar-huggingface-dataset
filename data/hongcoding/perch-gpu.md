# hongcoding/perch-gpu

## Resumen

perch-gpu es una caja de herramientas escrita en Rust para acelerar la inferencia local de modelos de lenguaje sobre GPU mediante Ollama. No es un modelo de lenguaje: es una librería de código (con el repositorio vacío en cuanto a pesos, 0,0 GB) que resuelve tres problemas habituales al ejecutar LLM en local, como el reajuste forzado de capas GPU, la descarga silenciosa del modelo de la VRAM y la contención de memoria entre inferencias concurrentes.

La librería se extrae del entorno de producción de la aplicación 栖木 Perch, un banco de trabajo de IA local para macOS, y se distribuye bajo licencia MIT. Se integra como dependencia de Cargo mediante tres módulos: `status`, que consulta el endpoint `/api/ps` de Ollama para informar de la residencia real en VRAM; `warmup`, que realiza un precalentamiento con `keep_alive` para evitar la recarga en frío; y `scheduler`, que serializa la inferencia local para no competir por la memoria de la GPU.

Su relevancia radica en que, según las mediciones del autor sobre Apple Silicon con backend Metal, el precalentamiento y la permanencia del modelo reducen la latencia del primer token de 3–5 segundos a 0,04–0,18 segundos, con un coste de unos 0,4 GB de VRAM para un modelo de 0,6B de parámetros. Está orientado a desarrolladores que despliegan modelos locales en Ollama y necesitan un control fiable de la memoria y la concurrencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (es una libreria de software en Rust, no un modelo de lenguaje) |
| Parametros totales | No disponible (repositorio de 0,0 GB; sin pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (se documenta un ejemplo con contexto de 4096 tokens en el modelo qwen3-06b) |
| Tipos de cuantizacion | No disponible (la libreria no gestiona cuantizaciones propias; delega en Ollama) |
| Idiomas soportados | zh, en (documentacion y ejemplos) |
| Licencia | MIT |
| Formato de pesos | No disponible (no incluye pesos; interactua con modelos servidos por Ollama) |

## Arquitectura y entrenamiento

perch-gpu no tiene arquitectura de modelo ni datos de entrenamiento, ya que es una librería de software. Su diseño se organiza en tres módulos que actúan sobre la API de Ollama: `status` lee `/api/ps` para obtener el porcentaje de residencia real en VRAM a partir de los bytes reportados por el servidor; `warmup` lanza una petición de precalentamiento con `keep_alive` configurable (el ejemplo usa 30 minutos) sin enviar nunca el parámetro `num_gpu`; y `scheduler` implementa adquisición de permisos con concurrencia local limitada a 1 y concurrencia controlada en la nube, junto con una caché de metadatos.

Las decisiones tecnicas destacan por evitar suposiciones: la libreria no intenta adivinar la asignación de capas GPU, sino que deja que Ollama elija backend (Metal o CUDA) y consulta la residencia real. Las pruebas de cargo cubren siete tests unitarios y uno de documentación, con casos de residencia real, caída a CPU, ausencia de modelos, precalentamiento sin `num_gpu`, serialización de concurrencia e invalidación de caché. Se documenta que las peticiones de precalentamiento nunca salen de loopback y no se registran en el historial de conversación.

## Capacidades

- Diagnóstico de la residencia real en VRAM de los modelos activos en Ollama mediante el endpoint `/api/ps`, con porcentaje y bytes utilizados.
- Precalentamiento de modelos y configuración de `keep_alive` para mantenerlos cargados en memoria.
- Serialización de inferencias locales para evitar contención de VRAM entre peticiones concurrentes.
- Control de concurrencia diferenciado entre entorno local (concurrencia 1) y nube (concurrencia configurable).
- Caché de metadatos para consultas repetidas del estado de GPU.
- Integración en proyectos Rust mediante Cargo como dependencia desde el repositorio de Hugging Face.
- Uso sobre backends Metal (Apple Silicon) y CUDA mediante la selección automática de Ollama.
- No incorpora capacidades de generación, razonamiento, tool calling ni visión propias; todas ellas dependen del modelo servido por Ollama.

## Casos de uso

- Diagnóstico de rendimiento en equipos locales: consultar `status::query_status` permite verificar si un modelo está realmente cargado en GPU o ha caído a CPU, y presenta la residencia real en lugar de una estimación.
- Reducción de la latencia de la primera token en aplicaciones interactivas: invocar `warmup_model` al inicio de la sesión deja el modelo residente y reduce el primer token de 3–5 segundos a 0,04–0,18 segundos según las mediciones del autor.
- Servicios de chat local con sesiones largas: el parámetro `keep_alive` (por ejemplo, 30 minutos) evita que Ollama descargue el modelo entre turnos y mantiene un rendimiento estable.
- Coordinación de múltiples usuarios o procesos sobre una misma GPU: `scheduler::acquire(false)` serializa las inferencias locales para impedir que dos peticiones compitan por la VRAM o provoquen un error de memoria.
- Automatización de pipelines de desarrollo: integrar la librería en herramientas de pruebas y benchmarks ayuda a medir la ocupación real de GPU y la estabilidad del servicio entre ejecuciones.
- Despliegues híbridos local-nube: el scheduler permite mantener concurrencia 1 en local y un número mayor de peticiones en servicios remotos, con una planificación coherente entre ambos entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos en la información disponible. El autor ofrece las siguientes mediciones de latencia del primer token en Apple Silicon con backend Metal:

| Estado | Latencia del primer token |
|---|---|
| Carga en frío (modelo descargado) | 3–5 s |
| Carga caliente (precalentamiento y permanencia) | 0,04–0,18 s |

La mejora documentada es de 20 a 70 veces, con un coste de aproximadamente 0,4 GB de VRAM retenida para el modelo de ejemplo `qwen3-06b`. No se proporcionan datos de throughput ni de otros modelos o hardware.

## Requisitos de hardware

- La propia librería no consume GPU de forma directa; el consumo depende del modelo servido por Ollama.
- Según la documentación, con un modelo de 0,6B de parámetros se retienen alrededor de 0,4 GB de VRAM cuando se mantiene en caliente.
- Apple Silicon con backend Metal: entorno probado por el autor, con resultados de latencia documentados.
- GPU NVIDIA con CUDA: soportado por Ollama, aunque no se documentan pruebas específicas.
- GPU de consumo: no se especifican modelos concretos ni requisitos mínimos; la ocupación depende del modelo elegido.
- Despliegue: el cliente se distribuye como dependencia de Cargo y se conecta por defecto al servidor local de Ollama en `http://127.0.0.1:11434`.
- No se publican datos de throughput ni de latencia para hardware distinto al Apple Silicon del ejemplo.

## Comparativa con modelos similares

No disponible. perch-gpu es una librería de cliente para Ollama y no existe información sobre alternativas comparables en el material proporcionado.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni incluye pesos; su utilidad depende por completo de un servidor Ollama operativo.
- Las mediciones de latencia proceden de Apple Silicon con Metal y de un modelo de 0,6B; no se han publicado resultados en CUDA ni con modelos de mayor tamaño.
- La concurrencia local está limitada a 1 por diseño; los escenarios que requieran paralelismo local necesitarán servicios externos o colas gestionadas por la aplicación.
- El repositorio tiene un tamaño de 0,0 GB y no incluye artefactos de modelo; la integración se realiza por git como dependencia de Cargo, no mediante descarga de un binario versionado.
- La documentación y los ejemplos están en chino e inglés; no hay traducción al castellano.
- El autor anuncia la adaptación para Windows como trabajo en curso, por lo que en ese sistema operativo la compatibilidad no está confirmada.
- Licencia MIT: permite uso comercial y modificación con atribución; no impone restricciones adicionales.
- No se han publicado resultados de benchmarks de modelos ni comparativas formales frente a otras herramientas.

## Enlaces

- [Repositorio perch-gpu en Hugging Face](https://huggingface.co/hongcoding/perch-gpu)
- [Aplicacion 栖木 Perch](https://huggingface.co/datasets/hongcoding/perch)
- [Framework perch-ultrafast](https://huggingface.co/hongcoding/perch-ultrafast)
- [Coleccion Perch en Hugging Face](https://huggingface.co/collections/hongcoding/perch-ai-workbench-and-ultrafast-framework)
