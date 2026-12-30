# infosave/GLM-5.4-cmf

## Resumen

GLM-5.4-cmf es una cuantización del modelo multimodal GLM-5.4 (zai-org/GLM-5.4) publicada por el usuario infosave en formato CMF, un formato propietario diseñado para el motor de inferencia cortiq, escrito en Rust y sin dependencias de Python. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con 754.000 millones de parámetros, 78 capas (28 de ellas ejecutadas dos veces), 256 expertos enrutados más uno compartido, con 8 expertos activos por token, y capacidad de entrada de imagen y texto.

El paquete redistribuye los pesos en cuatro variantes de archivo único (entre 207,3 GB y 394,7 GB), con cuantizaciones q2tp y q4tp aplicadas por bloques y opciones de poda de expertos orientadas a código. El motor cortiq reparte los expertos entre VRAM y memoria del sistema, permitiendo ejecutar el modelo en una única GPU profesional de 96 GB (RTX PRO 6000 Blackwell) con 176 GB de RAM, algo impracticable con los pesos originales sin cuantizar.

Es relevante ahora porque demuestra un flujo de despliegue viable para modelos MoE de clase frontera en hardware de una sola máquina, con decodificación especulativa mediante una capa draft incluida en todos los archivos y una velocidad medida de 28,8 tokens/s en modo normal y 41,5 tokens/s en modo código.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con 78 capas, 28 de ellas ejecutadas dos veces, 256 expertos enrutados + 1 compartido, 8 expertos activos por token, y capa draft para decodificación especulativa |
| Parámetros totales | 754.000 millones (modelo base GLM-5.4) |
| Parámetros activos | 8 expertos enrutados por token (valor numérico no disponible) |
| Longitud de contexto | Ventana evaluada de 32.768 tokens; no disponible el máximo soportado |
| Tipos de cuantización | q2tp-v2 y q4tp (cuantización por bloques, etiquetas gptq); formato CMF |
| Idiomas soportados | Inglés, chino, ruso |
| Licencia | glm-5.4-license (licencia personalizada, categoría "other") |
| Formato de pesos | CMF (archivo único con checksum SHA-256); no se ofrece safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base GLM-5.4 es un transformer MoE de 754.000 millones de parámetros con 78 capas, de las cuales 28 se ejecutan dos veces, y 257 expertos por capa (256 enrutados más uno compartido), con 8 expertos activados por token. Incluye una capa draft propia que habilita decodificación especulativa durante la generación, y una torre de visión para el procesamiento de imágenes. La cuantización CMF de infosave mantiene los expertos de visión y la capa draft en todas las variantes de archivo.

El paquete aplica cuantización por bloques (q2tp-v2 o q4tp, etiquetas gptq) y una poda opcional de expertos guiada por el router. En los archivos "code" se conservan 192 de los 256 expertos, elegidos capa por capa según el peso del router, reteniendo el 91 % de la masa de enrutamiento en código, el 86 % en trazas de agentes y el 84 % en chat. El motor cortiq coloca los expertos más usados en la GPU (6.485 de 14.592 en el caso medido) y el resto en RAM del sistema; un experto que no cabe ni en GPU ni en RAM se lee del archivo en cada uso. No se dispone de información sobre los datos de entrenamiento del modelo base, número de tokens, composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en inglés, chino y ruso.
- Programación: resolución de tareas de código validadas con tests ocultos (18 de 20 tareas resueltas en la medición del autor).
- Entrada de imagen y texto (pipeline image-text-to-text), con carga de la torre de visión tras el arranque (40–50 s de espera adicional en la primera imagen).
- Modo de codificación acelerado (`CMF_GLM_KEEP=card`): sesga la selección hacia los expertos más frecuentes en el perfil, con ganancia de velocidad a costa de precisión fuera de código.
- Decodificación especulativa mediante capa draft incluida en todos los archivos.
- Procesamiento de peticiones concurrentes: 2 y 4 peticiones simultáneas medidas.
- No se detalla en la información disponible soporte de tool calling, function calling ni flujos de agentes, aunque el perfil de enrutamiento cubre trazas de agentes (86 %).

## Casos de uso

- Generación de código en un pipeline local: el archivo `glm54-code-q2tp.cmf` resuelve 18 de 20 tareas de programación verificadas con tests ocultos, lo que permite integrarlo como asistente de código en estaciones de trabajo con una RTX PRO 6000 y 176 GB de RAM.
- Asistencia de programación en tiempo interactivo: la decodificación de 28,8 tokens/s en preguntas nuevas de código (41,5 tokens/s en modo codificación) y un tiempo de primera palabra de 0,50 s son compatibles con completado iterativo en el editor mediante `cortiq serve`.
- Procesamiento de prompts largos: la lectura de prompts de 5.177 y 17.926 tokens a 846 y 636 tokens/s permite analizar diffs extensos, documentos técnicos o ficheros de código completos dentro de una ventana de 32.768 tokens.
- Inferencia por lotes moderada: con 2 y 4 peticiones simultáneas se obtienen 33,0 y 36,5 tokens/s agregados con una latencia de primera palabra de 0,8–0,9 s, adecuado para servicios internos de generación de texto.
- Despliegue en hardware no NVIDIA: el backend Vulkan (17,6 tokens/s en la misma máquina) permite ejecutar el modelo en GPU de AMD o Intel con un `cargo install` sin la feature CUDA, útil para evitar dependencia de CUDA.
- Tareas multimodales sobre imágenes: al tratarse de un pipeline image-text-to-text con torre de visión incluida en todos los archivos, puede describir o analizar imágenes en inglés, chino y ruso tras el arranque inicial.
- Flujos que requieren distribución de memoria granular: el reparto automático de expertos entre VRAM y RAM con perfil de enrutamiento permite ajustar el consumo entre 207 GB y 207,3 GB de disco y 176 GB de RAM medidos, útil cuando la GPU está limitada a 96 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor únicamente reporta mediciones propias de velocidad y resolución de tareas en una RTX PRO 6000 Blackwell (96 GB) con 176 GB de RAM:

| Métrica (glm54-code-q2tp, ventana 32.768) | Todos los expertos | Modo codificación |
|---|---:|---:|
| Respuestas a preguntas nuevas de código (tok/s) | 28,8 | 41,5 |
| Respuestas a otras preguntas nuevas (tok/s) | 23,7 | 32,9 |
| Tiempo hasta la primera palabra (s) | 0,50 | 0,35 |
| Lectura de prompt de 1.324 / 5.177 / 17.926 tokens (tok/s) | 432 / 846 / 636 | 485 / 875 / 642 |
| 2 / 4 peticiones simultáneas (tok/s agregados) | 33,0 / 36,5 | no disponible |
| Primera palabra con 2 / 4 peticiones (s) | 0,8 / 0,9 | no disponible |
| Tareas de código resueltas con tests ocultos | 18 de 20 | no disponible |
| Expertos en GPU de 14.592 | 6.485 | no disponible |

Otras mediciones del autor: decodificación de 17,6 tokens/s con Vulkan en la misma máquina, y de 28,8 tokens/s con CUDA; las dos últimas filas de velocidad en modo codificación varían hasta un 13 % entre ejecuciones.

## Requisitos de hardware

- VRAM estimada: el autor informa de 6.485 de 14.592 expertos residentes en una GPU de 96 GB (RTX PRO 6000 Blackwell), con el resto en RAM; no se indican requisitos mínimos de VRAM para otras configuraciones.
- Memoria del sistema: 176 GB medidos, de los cuales 142 GB son expertos en RAM; el archivo `glm54-code-q2tp` necesita la configuración medida con 176 GB. Otros archivos requieren aproximadamente 190 GB de RAM (`glm54-q2tp`), 215 GB (`glm54-code-q4tp`) y 310 GB (`glm54-q4tp`).
- GPU recomendadas: el autor reporta pruebas en RTX PRO 6000 Blackwell (96 GB) y en una configuración con cuatro Tesla V100 (sección CUDA · four Tesla V100 de la documentación); no se detallan otras GPUs recomendadas.
- Despliegue en GPU de consumo: no disponible; no se reportan pruebas en RTX 4090 ni similares.
- Disco: 207,3 GB de NVMe para el archivo code q2tp; cada arranque lee el archivo completo, aproximadamente 10 minutos a 0,37 GB/s según la unidad del autor.
- Opciones de despliegue: motor cortiq (Rust) 0.9.71 o superior, compilado con `--features cuda` o sin feature para Vulkan; no hay soporte reportado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 28,8 tokens/s en decodificación con CUDA (41,5 en modo codificación), 17,6 tokens/s con Vulkan, 0,50 s hasta la primera palabra; primera imagen tras arranque con 40–50 s adicionales.

## Comparativa con modelos similares

La información disponible solo permite comparar variantes del propio GLM-5.4-cmf; no se aportan datos de modelos alternativos (DeepSeek, Llama, Qwen de escala similar), por lo que la comparación con terceros es no disponible.

| Variante | Tamaño en disco | Expertos por capa | RAM necesaria | Uso recomendado |
|---|---:|---|---:|---|
| glm54-code-q2tp.cmf | 207,3 GB | 192 de 256, q2tp-v2 | 176 GB medidos | Código; probado en RTX PRO 6000 |
| glm54-code-q4tp.cmf | 299,1 GB | 192 de 256, q4tp | ~215 GB | Código, más fiel al original |
| glm54-q2tp.cmf | 272,3 GB | 256 de 256, q2tp-v2 | ~190 GB | Cualquier tarea |
| glm54-q4tp.cmf | 394,7 GB | 256 de 256, q4tp | ~310 GB | Cualquier tarea, máxima fidelidad |

## Limitaciones y advertencias

- Los archivos "code" están podados a 192 de 256 expertos; fuera de código la precisión se degrada según el propio autor, que recomienda un archivo con todos los expertos para preguntas generales.
- El modo codificación (`CMF_GLM_KEEP=card`) sesga el enrutamiento y el autor advierte de que "en trazas de agentes y chat se pierde mucho" y solo debe usarse para escribir código.
- Licencia personalizada glm-5.4-license: es necesario revisar su texto para confirmar si se permite uso comercial.
- No hay resultados de benchmarks estandarizados publicados; las únicas métricas son las del autor en una máquina concreta y no verificadas de forma independiente.
- Los tiempos de arranque son de unos 10 minutos con el disco del autor (0,37 GB/s) y la primera imagen añade 40–50 s, lo que limita reinicios frecuentes.
- El tamaño del repositorio (1.173,5 GB) exige almacenamiento NVMe de gran capacidad.
- Dependencia exclusiva del motor cortiq en versión 0.9.71 o superior; no es compatible con librerías habituales de inferencia del ecosistema Python.
- Idiomas declarados: inglés, chino y ruso; no se declara castellano.
- Las variantes q2tp implican pérdida de precisión frente a q4tp, y el autor solo mide velocidad, no calidad, en la comparación entre cuantizaciones.
- El motor puede leer expertos del archivo en cada uso si no caben en GPU ni en RAM, con la penalización de latencia correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/GLM-5.4-cmf
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
- Repositorio del formato CMF: https://github.com/infosave2007/cmf
- Crate cortiq-core en crates.io: https://crates.io/crates/cortiq-core
- Repositorio de badges de descargas: https://raw.githubusercontent.com/infosave2007/cmf/badges/model-downloads.json
- Licencia (archivo LICENSE del repositorio del modelo): https://huggingface.co/infosave/GLM-5.4-cmf/blob/main/LICENSE
