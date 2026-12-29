# anoane/DeepSeek-V4.1-Flash-1214-fitq2-3.25bpw-anemone-recipe

## Resumen

DeepSeek-V4.1-Flash-1214-fitq2-3.25bpw-anemone-recipe es una receta de instalación publicada por el usuario anoane en Hugging Face, no un modelo con pesos propios. El repositorio contiene scripts, ficheros de configuración y claves de ejemplo que permiten servir el modelo DeepSeek-V4.1-Flash-1214 de DeepSeek combinando dos fuentes de pesos: los pesos originales de DeepSeek (atención, expertos compartidos, embeddings, cabeza de salida, capas draft, tablas de n-gramas y visión) y un mapa FITQ 2.0 de 3,25 bits por peso de AdrienBrault que aporta los expertos enrutados de las 40 capas MoE.

El modelo base es un transformer de mezcla de expertos (MoE) con 1 millón de tokens de ventana de contexto (según las sesiones de 1M tokens citadas en la receta) y capacidad multimodal texto-imagen en el split `pp5_fitq2`. La receta está pensada para desplegar este modelo cuantizado en hardware de gama alta: cuatro NVIDIA CMP 170HX de 64 GB (clase de cómputo 8.0) en configuración tensor-paralela `tp4_fitq2`, o esas mismas cuatro tarjetas más una RTX PRO 6000 Blackwell de 96 GB en paralelo de pipeline `pp5_fitq2`.

La relevancia de esta publicación radica en que documenta de forma detallada y reproducible un despliegue real de un MoE de gran tamaño (729,5 GB de pesos descargados, 195,32 GiB de tablas de n-gramas en memoria host) sin necesidad de generar un paquete `.anemone` de 517 GB, cargando directamente desde los dos directorios de Hugging Face con Anemone v0.0.22-beta. Es un claro ejemplo de infraestructura de inferencia open source para modelos MoE cuantizados a baja precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con 40 capas MoE enrutadas, capas de atención, expertos compartidos, tablas de n-gramas y torre de visión (modelo base DeepSeek-V4.1-Flash-1214) |
| Parametros totales | no disponible (los pesos del modelo base suman aproximadamente 729,5 GB en el repositorio combinado; el mapa FITQ 2.0 pesa 219,2 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (sesiones de 1M tokens citadas en la receta) |
| Tipos de cuantizacion | FITQ 2.0 a 3,25 bits por peso (bpw) para los expertos enrutados de las 40 capas MoE; resto de componentes en los pesos originales de DeepSeek |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 (licencia del repositorio de la receta; la licencia y condiciones de los pesos que se combinan dependen de los repositorios originales) |
| Formato de pesos | safetensors (repo original DeepSeek-V4.1-Flash-1214 y carpeta FITQ 2.0 de AdrienBrault); no hay pesos en este repositorio |

## Arquitectura y entrenamiento

La receta no define un modelo nuevo, sino que ensambla el modelo DeepSeek-V4.1-Flash-1214 de DeepSeek con un mapa de cuantización FITQ 2.0 publicado por AdrienBrault. Del repositorio oficial de DeepSeek se toman todos los componentes excepto los expertos enrutados de las 40 capas MoE: atención, expertos compartidos, embeddings, cabeza de salida, capas draft, tablas de n-gramas y torre de visión. De la carpeta FITQ 2.0 se toman únicamente los expertos enrutados, cuantizados a 3,25 bits por peso.

La receta confirma explícitamente que el despliegue es "opt-in and lossy": los expertos enrutados están cuantizados, por lo que hay una pérdida de calidad frente a los pesos originales. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO; tampoco se describen innovaciones concretas de la arquitectura más allá de lo que implica el formato MoE y la presencia de capas draft y tablas de n-gramas (compatibles con decodificación especulativa y predicción asistida por n-gramas, aunque el detalle técnico no se explicita).

El motor de inferencia empleado es Anemone v0.0.22-beta, que carga los pesos directamente desde dos directorios de Hugging Face (`--safetensors_dir` para el modelo oficial y `--fitq2_dir` para el mapa FITQ 2.0) sin conversión ni empaquetado previo. La primera puesta en marcha verifica los 219,2 GB del mapa contra su lista SHA-256 (unos 20 s según la receta; 55,2 s y 68,9 s en arranques completos).

## Capacidades

- Generación de texto en modo chat con ventana de contexto de hasta 1M tokens.
- Razonamiento multi-paso mediante arquitectura MoE, con expertos enrutados y expertos compartidos.
- Capacidad multimodal texto-imagen en el split `pp5_fitq2`, que incluye la torre de visión del modelo original.
- Decodificación asistida con capas draft y tablas de n-gramas (195,32 GiB de tablas que se mantienen en memoria host), orientada a acelerar la generación.
- Despliegue multiusuario concurrente en `pp5_fitq2` (16 sesiones simultáneas de 1M tokens) y uso monousuario o por turnos en `tp4_fitq2` (1 sesión de 1M tokens, solo texto).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de código, matemáticas o agentes: no disponibles de forma explícita en la información proporcionada, aunque el modelo base DeepSeek está orientado a generación y razonamiento.

## Casos de uso

- Atención al cliente automatizada con contexto largo: el modelo admite sesiones de hasta 1M tokens, lo que permite mantener el historial completo de una conversación extensa o un expediente de cliente sin truncar. Adecuado para el split `pp5_fitq2`, que soporta 16 sesiones simultáneas.
- Análisis de documentos extensos: el contexto de 1M tokens permite procesar informes, contratos o bases de conocimiento completas en una sola pasada, reduciendo la necesidad de fragmentar y recuperar. La receta está orientada a una máquina con 256 GiB de RAM host, lo que es coherente con cargas de documentos largos.
- Asistente de código en pipelines internos: el modelo base DeepSeek está orientado a generación de texto y el despliegue expone un endpoint HTTP con `/health` y `/models`, integrable en herramientas de desarrollo. No obstante, el detalle de soporte de tool calling no está documentado en la receta.
- Procesamiento de imágenes con preguntas en lenguaje natural en el split `pp5_fitq2`: la torre de visión del modelo original permite entrada de imágenes junto al texto, útil para revisión de capturas, tickets o diagramas.
- Despliegue de laboratorio o investigación en GPU de clase de cómputo 8.0: el split `tp4_fitq2` está diseñado para cuatro CMP 170HX de 64 GB, un hardware poco habitual pero asequible en entornos de investigación, lo que permite experimentar con un MoE de gran tamaño.
- Servicio multiusuario de pruebas: el split `pp5_fitq2` ofrece 16 sesiones de 1M tokens concurrentes, adecuado para equipos internos que necesitan evaluar el modelo en flujos reales antes de invertir en hardware más grande.
- Reproducción de recetas de cuantización: la receta documenta de forma reproducible el ensamblaje de pesos originales con un mapa FITQ 2.0 a 3,25 bpw, útil como base para validar futuras versiones del motor Anemone o del formato FITQ.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Únicos datos de rendimiento disponibles (tiempos de arranque del servidor hasta la primera respuesta en `/health`, medidos el 28 de diciembre de 2026):

| Configuracion | Desde dos carpetas | Con paquete `.anemone` |
|---|---:|---:|
| TP4_FITQ2 | 35,8 s | 35,1 s |
| PP5_FITQ2 | 49,0 s | 53,4 s |

La receta indica que las diferencias de unos segundos no son significativas y que la primera puesta en marcha añade unos 20 s de verificación SHA-256 del mapa (55,2 s y 68,9 s en total). No se aportan datos de throughput, latencia por token ni calidad comparada con los pesos originales más allá de que las respuestas greedy coinciden en tokens entre los modos con y sin paquete.

## Requisitos de hardware

- VRAM: el mapa FITQ 2.0 ocupa 219,2 GB y el total de pesos descargados es de 729,5 GB, repartidos entre cuatro CMP 170HX de 64 GB (256 GB de VRAM en `tp4_fitq2`) o esas cuatro tarjetas más una RTX PRO 6000 Blackwell de 96 GB (352 GB en `pp5_fitq2`).
- GPUs recomendadas: cuatro NVIDIA CMP 170HX de 64 GB (clase de cómputo 8.0) para `tp4_fitq2`; las mismas cuatro más una RTX PRO 6000 Blackwell de 96 GB para `pp5_fitq2`. No cabe en GPU de consumo.
- Disco: 729,5 GB preferiblemente en NVMe rápido, ya que cada arranque lee los pesos completos. Las dos carpetas pueden residir en discos distintos.
- Memoria host: entre 205 y 217 GiB libres al arrancar el servidor, porque las tablas de n-gramas (195,32 GiB) permanecen en RAM y el motor deja libre 8 GiB o una trigésima segunda parte de la memoria. Una máquina con 256 GiB es suficiente si apenas tiene otras cargas.
- Software: Linux x86-64, driver NVIDIA, CUDA 13.5 en `/usr/local/cuda`, GCC 14.2, GNU Make, git y curl; Python 3.10 o superior solo para las descargas.
- Despliegue: Anemone v0.0.22-beta (compilado desde el código fuente con `scripts/10_build.sh`); la receta incluye scripts idempotentes de verificación de host, compilación, descarga de pesos, instalación como servicio y smoke test. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se documentan tiempos de arranque y que las respuestas greedy de 341 a 400 tokens coincidían entre modos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-fitq2-3.25bpw-anemone-recipe | no disponible (receta sobre DeepSeek-V4.1-Flash-1214) | 1M tokens | FITQ 2.0 a 3,25 bpw en expertos de 40 capas MoE | AGPL-3.0 (receta) | Repositorio de receta en Hugging Face, sin pesos |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | 1M tokens | Pesos originales sin cuantizar | no disponible en esta informacion | Hugging Face oficial (revision 8108c1f477ea07125394e8be834696f6f9b13cfe) |
| AdrienBrault/DeepSeek-V4.1-Flash-1214-FITQ2-3.25bpw | no disponible | 1M tokens | FITQ 2.0 a 3,25 bpw | no disponible en esta informacion | Hugging Face (revision 72c3e85f90465da69ecb49e79e032148aa760e75) |
| anoane/DeepSeek-V4.1-Flash-1214-anemone-pp5 | no disponible | no disponible | Paquete Anemone | no disponible en esta informacion | Hugging Face (aporta `tokenizer.bin`) |

No hay datos de benchmarks ni de modelos comparables de la misma categoría fuera del propio ecosistema DeepSeek-V4.1-Flash-1214 que permitan una comparativa de rendimiento numérica.

## Limitaciones y advertencias

- Esta receta no contiene pesos: es imprescindible descargar 729,5 GB repartidos entre los repositorios de DeepSeek y AdrienBrault, más el tokenizer.
- La cuantización a 3,25 bpw de los expertos enrutados es "opt-in and lossy"; se espera degradación de calidad frente a los pesos originales, aunque la receta no cuantifica la pérdida.
- El split `tp4_fitq2` es solo texto y monousuario (una sesión de 1M tokens); la multimodalidad y la concurrencia requieren el split `pp5_fitq2` con la RTX PRO 6000 Blackwell.
- Licencia AGPL-3.0 para la receta: cualquier uso en red del software derivado obliga a redistribuir el código fuente bajo la misma licencia. Las condiciones de los pesos de DeepSeek y del mapa FITQ 2.0 no se detallan en la información proporcionada y deben verificarse antes de un uso comercial.
- Las claves incluidas en el zip son públicas (`keys/anemone-users.demo.keys`) y solo sirven para pruebas en `127.0.0.1`; antes de exponer el puerto es obligatorio regenerarlas.
- Requisitos de memoria host muy altos (205-217 GiB libres) por las tablas de n-gramas en RAM; máquinas con 256 GiB pueden quedarse cortas si tienen otras cargas.
- Hardware objetivo muy específico (CMP 170HX de clase de cómputo 8.0), poco común, lo que limita la portabilidad a otras configuraciones.
- El servidor se construye desde el código fuente de Anemone v0.0.22-beta con CUDA 13.5 y GCC 14.2, lo que ata el despliegue a versiones concretas de la cadena de herramientas.
- Idiomas soportados no documentados.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada; al ser un modelo de generación de texto de gran tamaño, deben aplicarse las precauciones habituales en producción.

## Enlaces

- Repositorio de la receta: https://huggingface.co/anoane/DeepSeek-V4.1-Flash-1214-fitq2-3.25bpw-anemone-recipe
- Mapa FITQ 2.0 de AdrienBrault: https://huggingface.co/AdrienBrault/DeepSeek-V4.1-Flash-1214-FITQ2-3.25bpw
- Modelo original de DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio de Anemone: https://github.com/anoane/anemone
- Guía de compilación de Anemone: https://github.com/anoane/anemone/blob/v0.0.22-beta/BUILD.md
- Repositorio de FITQ: https://github.com/Morrowmake/fitq
- Repositorio de tokenizer: https://huggingface.co/anoane/DeepSeek-V4.1-Flash-1214-anemone-pp5
