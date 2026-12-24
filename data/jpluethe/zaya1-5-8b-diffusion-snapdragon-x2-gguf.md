# Jpluethe/ZAYA1.5-8B-Diffusion-Snapdragon-X2-GGUF

## Resumen
ZAYA1.5-8B-Diffusion-Snapdragon-X2-GGUF es un repositorio de Hugging Face de un proyecto de investigacion independiente de Jpluethe que prepara la conversion a GGUF del modelo Zyphra/ZAYA1.5-8B-Diffusion para ARM64 Linux, orientado al portatil ASUS Zenbook A16 con Snapdragon X2 Elite Extreme y 48 GB de memoria compartida.

El objetivo declarado es preservar la capa de salida de difusion y la cabeza Markov del checkpoint original de Zyphra para que el mismo modelo pueda usarse tanto en decodificacion ordinaria como en los dos modos de decodificacion TiDAR implementados en el PR #35031 de llama.cpp. En la fecha de actualizacion (24 de diciembre de 2026) el repositorio esta marcado como pre-release y no contiene pesos publicados: solo documenta el plan experimental, la verificacion de cabecera de los tensores y mediciones preliminares.

Su relevancia actual es limitada pero tecnica: actua como registro de trabajo abierto sobre decodificacion especulativa con modelos de difusion en hardware Snapdragon, y advierte de que las mediciones iniciales muestran divergencias entre la decodificacion ordinaria y los modos TiDAR en parte de las peticiones evaluadas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Heredada del modelo base Zyphra/ZAYA1.5-8B-Diffusion, con cabeza de difusion y cabeza Markov; el checkpoint se orienta a decodificacion TiDAR de llama.cpp |
| Parametros totales | 8B segun el nombre del modelo base (no confirmado en informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF, con cuantizacion mencionada pero no especificada; el autor cita una conversion local de 6,45 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base Zyphra) |
| Formato de pesos | GGUF para ARM64 Linux; los pesos originales del modelo base son safetensors (no confirmado en informacion proporcionada) |

## Arquitectura y entrenamiento
El repositorio no entrena un modelo nuevo: parte del checkpoint original de Zyphra/ZAYA1.5-8B-Diffusion, un modelo de 8B parametros con mecanismo de salida por difusion y cabeza Markov. El trabajo de Jpluethe consiste en una conversion a GGUF para ARM64 Linux que conserve esos tensores especificos y un block size concreto, de modo que llama.cpp pueda activar los dos modos de decodificacion TiDAR del PR #35031 ademas de la decodificacion greedy ordinaria.

No se han descrito datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO en la informacion disponible. El autor indica que la verificacion de cabecera y el plan de experimentos estan en su repositorio de GitHub, y que las mediciones iniciales en el portatil muestran que ambos modos TiDAR aceptaron borradores y coincidieron con la decodificacion greedy ordinaria en tres prompts cortos de chat, aunque resultaron mas lentos con cuatro hilos de CPU y difirieron de la decodificacion ordinaria en tres de 14 peticiones de completado brutas.

## Capacidades
- Generacion de texto autoregresiva mediante decodificacion greedy ordinaria.
- Decodificacion especulativa TiDAR en dos modos, si el runtime llama.cpp soporta el PR #35031 y el modelo GGUF conserva los tensores y el block size correctos.
- Compatibilidad potencial con completados brutos (raw completion) ademas de formato chat.
- Inferencia en ARM64 Linux sobre CPU Snapdragon X2 Elite Extreme con memoria compartida (48 GB configurados en el equipo de prueba).
- Capacidades del modelo base Zyphra/ZAYA1.5-8B-Diffusion: no detalladas en la informacion provideda en este repositorio.

## Casos de uso
- Evaluacion de decodificacion especulativa en portatiles ARM: usar el repositorio como base para comparar throughput y tasa de aceptacion de TiDAR frente a decodificacion greedy en Snapdragon X2 Elite Extreme, con los comandos de llama.cpp documentados por el autor.
- Prototipado de inferencia local en ASUS Zenbook A16: la conversion local de 6,45 GB permite cargar el modelo en el equipo de referencia y medir latencia con cuatro hilos de CPU.
- Investigacion sobre divergencias entre modos de decodificacion: las mediciones iniciales muestran discrepancias en 3 de 14 completados, idoneo para construir suites de veracidad de borradores.
- Pruebas de integracion con llama.cpp: seguir el PR #35031 para incorporar los tensores de difusion y la cabeza Markov en flujos de decodificacion especulativa.
- Reproduccion de experimentos: el repositorio documenta el plan, la verificacion de cabecera y los resultados, lo que permite a terceros reproducir o refutar las mediciones iniciales.
- Base para futuras conversiones GGUF de ZAYA1.5-8B-Diffusion: una vez verificado el block size tras la cuantizacion, la conversion serviria de plantilla para otros modelos con capas de difusion compatibles con TiDAR.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es cualitativo: con cuatro hilos de CPU, ambos modos TiDAR resultaron mas lentos que la decodificacion ordinaria; se aceptaron borradores y se observo acuerdo con decodificacion greedy en tres prompts cortos de chat, y discrepancia en tres de 14 peticiones de completado brutas.

## Requisitos de hardware
- Memoria: el autor cita una conversion local GGUF de 6,45 GB; el equipo de referencia tiene 48 GB de memoria compartida. Requisitos minimos no confirmados.
- Hardware de prueba: ASUS Zenbook A16 con Snapdragon X2 Elite Extreme (ARM64).
- GPU compatible: la informacion disponible solo documenta ejecucion en CPU ARM64; GPU dedicada (A100, H100, RTX 4090) no esta confirmada.
- Despliegue: llama.cpp (rama del PR #35031 para TiDAR); soporte de vLLM, Ollama o TGI no disponible.
- Latencia y throughput: no se han publicado cifras; con cuatro hilos de CPU los modos TiDAR son mas lentos que la decodificacion ordinaria.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jpluethe/ZAYA1.5-8B-Diffusion-Snapdragon-X2-GGUF | 8B (segun nombre) | no disponible | solo mediciones cualitativas; TiDAR mas lento en 4 hilos CPU | Apache 2.0 | Pre-release sin pesos publicados; repo experimental |
| Zyphra/ZAYA1.5-8B-Diffusion | 8B (segun nombre) | no disponible | no disponible en informacion proporcionada | Apache 2.0 | Checkpoint original disponible en Hugging Face |
| Otros GGUF para Snapdragon X2 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El repositorio esta en estado pre-release y no incluye pesos publicados; no es directamente desplegable como modelo.
- Actividad muy reciente (creado el 23 de diciembre de 2026, actualizado al dia siguiente), sin descargas ni likes, y sin revision por terceros.
- Las mediciones iniciales reportan discrepancias en 3 de 14 peticiones de completado entre decodificacion ordinaria y modos TiDAR, por lo que la salida puede no ser equivalente segun el modo de decodificacion.
- No hay datos de sesgos, multilingue, contexto o cuantizaciones especificas; el material disponible es insuficiente para evaluar calidad o seguridad en produccion.
- La licencia Apache 2.0 procede del modelo base; cualquier convertido puede redescargar las obligaciones de atribucion del autor original de Zyphra.
- Cualquier uso en produccion debe esperar a la finalizacion de los criterios de release: verificacion de tensores de borrador y block size tras conversion y cuantizacion, firmas/hashes, comandos de lanzamiento y limitaciones medidas.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Jpluethe/ZAYA1.5-8B-Diffusion-Snapdragon-X2-GGUF
- Modelo base Zyphra/ZAYA1.5-8B-Diffusion: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Checkpoint concreto de Zyphra: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion/tree/78515d407392a24f39c3791254ec3e149de85153
- Repositorio de proyecto: https://github.com/JLuethe/snapdragon-x2-zaya-diffusion
- Mediciones iniciales A16: https://github.com/JLuethe/snapdragon-x2-zaya-diffusion/tree/main/results
- llama.cpp PR #35031: https://github.com/ggml-org/llama.cpp/pull/35031
