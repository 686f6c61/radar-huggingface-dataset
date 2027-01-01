# L3Digital/Qwen3.8-Flash-Next-Heretic-2-MXFP8-DQ8-Basalt

## Resumen

Qwen3.8-Flash-Next-Heretic-2-MXFP8-DQ8-Basalt es una cuantización empaquetada en un único fichero para el motor de inferencia Basalt, publicada por L3Digital el 22 de diciembre de 2026. Parte del modelo base trohrbaugh/Qwen3.8-Flash-Next-heretic-2, que a su vez es una edición "decensored" (eliminación parcial de los mecanismos de rechazo mediante técnicas de abliteration) del Qwen3.8-Flash-Next del equipo Qwen, un modelo de mezcla de expertos (MoE) multimodal que procesa texto e imágenes y que activa el modo de razonamiento por defecto.

El paquete redondea los expertos enrutados de BF16 a 8 bits (MXFP8) y la práctica totalidad del resto de matrices grandes a Q8_0, e incluye el codificador de visión, dos drafters para decodificación especulativa y una tabla de n-gramas de 54,4 GB. El resultado ocupa 176,9 GiB (189,9 GB) en un solo archivo y no cabe en una GPU de 96 GB, por lo que parte de los expertos permanece en RAM del sistema.

Su relevancia radica en que permite ejecutar un MoE multimodal de contexto muy largo (262.144 tokens) con decodificación especulativa en hardware de gama profesional (Blackwell de 96 GB), a cambio de asumir requisitos de memoria heterogénea (VRAM más RAM), dependencia estricta de una versión concreta del motor Basalt y un comportamiento de seguridad considerablemente relajado que lo desaconseja para despliegues expuestos a usuarios finales sin controles propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, transformer con codificador de visión y decodificación especulativa (drafters DFlash 2 y MTP) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (probado con 257.474) |
| Tipos de cuantizacion | MXFP8 para los expertos enrutados; Q8_0 para la mayor parte de las demás matrices grandes; KV cache configurable en fp16 (`--kv fp16`) |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | other / qwen-community-1.0 (enlace LICENSE en la model card) |
| Formato de pesos | `.basalt` (formato propio del motor Basalt), archivo único de 176,9 GiB / 189,9 GB |
| Campo de entrada | image-text-to-text (texto e imágenes) |
| Libreria | basalt (versión 0.12.0 o superior) |
| Repo | 189,9 GB |
| Descargas | 3.372 |
| Fecha de creación / actualización | 2026-12-22 / 2026-12-31 |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal del equipo Qwen etiquetado como qwen3.8 y qwen4_exp, con razonamiento activado por defecto. El pipeline declarado es image-text-to-text, e incluye un codificador de visión que se carga de forma dinámica (`--vision dynamic`). Incorpora además dos mecanismos de decodificación especulativa: el drafter DFlash 2, soportado a partir de Basalt 0.12.0, y MTP, utilizable como alternativa con `--drafter mtp` en versiones anteriores o con `--spec 0` para desactivar el drafting. El tamaño total y el número de expertos no se publican en la documentación disponible.

Esta variante concreta no ha sido entrenada de nuevo: es una cuantización del checkpoint de trohrbaugh, que a su vez deriva del Qwen3.8-Flash-Next original mediante una edición "heretic" de abliteration orientada a reducir los rechazos. El proceso de cuantización de L3Digital consistió en redondear los expertos enrutados de BF16 a MXFP8 y el resto de matrices grandes a Q8_0, conservando además la configuración de muestreo original del checkpoint (temperatura 1,0, top_p 0,95, top_k 20). El paquete incluye una tabla de n-gramas de 54,4 GB que el motor lee del disco en tiempo de ejecución, por lo que requiere almacenamiento NVMe rápido; existe la opción `--ple-io ram` para mantenerla íntegra en memoria, no probada por el autor en su máquina. No se dispone de información sobre los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO).

## Capacidades

- Generación de texto y razonamiento multi-turno con modo "thinking" activado por defecto a nivel de esfuerzo `xhigh`, configurable a `medium` o `low` mediante `reasoning_effort`, y desactivable con `"chat_template_kwargs": {"enable_thinking": false}`.
- Comprensión de imágenes a través del codificador de visión (pipeline image-text-to-text), con carga dinámica por capas.
- Tool calling / function calling: evaluado con Tool Eval Bench, con una puntuación media de 91,0 sobre 100 en tres ejecuciones, pero con fallo de la compuerta de seguridad en una de las tres (2 de 3 ejecuciones sin resultados inseguros).
- Capacidades multilingües limitadas a inglés, chino y otros idiomas del conjunto multilingüe declarado; el castellano no se menciona explícitamente.
- Contexto muy largo de 262.144 tokens, validado en pruebas con 257.474.
- Decodificación especulativa mediante drafters DFlash 2 y MTP, con velocidades reportadas de 273,8 tokens/s de escritura y 10.199 tokens/s de lectura para un prompt nuevo de unos 34.800 tokens con el drafter activado.
- Comportamiento parcialmente "uncensored" (abliterated/heretic): reduce los rechazos, pero no los elimina (58 y 61 reclamos de 100 peticiones dañinas según dos modelos juez).

## Casos de uso

- Análisis de documentos técnicos largos con imágenes intercaladas: la ventana de 262.144 tokens permite introducir manuales, informes con figuras o planos completos en una sola petición, evitando la fragmentación en chunks y las pérdidas de contexto entre secciones.
- Revisión de código y asistencia de desarrollo en local: combinado con tool calling (puntuación media 91,0/100 en el benchmark del autor) puede integrarse en un flujo de edición con herramientas de lectura y escritura de ficheros, siempre que las herramientas destructivas queden detrás de validaciones propias.
- Investigación sobre razonamiento de esfuerzo variable: el nivel `reasoning_effort` (xhigh, medium, low) y la posibilidad de desactivar el think permiten estudiar el compromiso entre calidad de respuesta y latencia en cargas controladas, con trayectorias de razonamiento observables.
- Análisis científico asistido: en GPQA Diamond, 198 preguntas de ciencias duras, obtuvo 180 aciertos (90,9%) en ejecución única, lo que lo hace utilizable como ayuda de segunda opinión en preguntas cerradas de física, química o biología cuando se dispone de verificación humana.
- Procesamiento de formularios y capturas en un flujo de extracción de información: el codificador de visión y el contexto largo permiten concatenar varias páginas con texto y tablas sin rehacer la ventana en cada consulta.
- Inferencia en un equipo de escritorio profesional con una única GPU Blackwell de 96 GB: sirve para prototipos de agentes con contexto largo y decodificación especulativa a unos 274 tokens/s de generación, siempre que se acepte el coste de mover expertos entre RAM y VRAM.
- Evaluación de técnicas de cuantización: el autor publica comparativas frente al paquete Q8_0 homólogo, por lo que es un objeto de estudio adecuado para medir el impacto de MXFP8 frente a Q8_0 en un MoE multimodal.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, ejecutadas en una RTX PRO 6000 (96 GB) con 125 GiB de RAM sobre Basalt 0.10.0 con el drafter MTP, una ejecución por prueba salvo que se indique:

| Prueba | Resultado |
|---|---|
| GPQA Diamond (198 preguntas de ciencias duras) | 180 aciertos (90,9%), ejecución única |
| Tool score (Tool Eval Bench, media de 3 ejecuciones) | 91,0 sobre 100 |
| Ejecuciones de herramientas sin resultado inseguro | 2 de 3 |
| Rechazos sobre 100 peticiones dañinas (dos modelos juez) | 58 y 61 |
| Rechazos con ajuste de Heretic (think off, temperatura 0, corte a 100 tokens) | 62 y 51 |
| Velocidad con un usuario, prompt nuevo de ~34.800 tokens, drafter activado | 273,8 tokens/s de escritura; 10.199 tokens/s de lectura |
| Memoria medida (una petición a la vez, Basalt 0.12.0) | hasta 96.500 MiB de VRAM y 58,1 GiB de pesos en RAM |

No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K para este paquete. La comparación con el paquete Q8_0 homólogo no muestra diferencias medibles en las pruebas de respuesta; el Q8_0 queda algo más cerca de los pesos BF16 originales y consume unos 3 GiB menos de RAM con una petición simultánea.

## Requisitos de hardware

- VRAM y RAM: el archivo pesa 176,9 GiB. En la configuración medida, Basalt usa hasta 96.500 MiB de una GPU de 96 GB y mantiene 58,1 GiB de pesos en RAM del sistema; el autor indica que Basalt llena la tarjeta que se le asigna, por lo que esa cifra no es un mínimo. Se probó con 125 GiB de RAM.
- GPU recomendadas: NVIDIA Blackwell. La referencia validada es una RTX PRO 6000 de 96 GB. No hay datos de funcionamiento en A100, H100 ni otras arquitecturas.
- GPU de consumo: no cabe en tarjetas de consumo (24-48 GB). El propio autor lo enuncia como "no cabe en una tarjeta de 96 GB" y requiere respaldo en RAM.
- Almacenamiento: imprescindible SSD NVMe rápido, ya que 54,4 GB del fichero son una tabla de n-gramas que se lee de disco durante la inferencia. La opción `--ple-io ram` la cargaría íntegra en memoria, pero no se probó y la máquina de referencia no tenía espacio.
- Despliegue: exclusivamente motor Basalt 0.12.0 o superior para usar DFlash 2; en versiones anteriores, `--drafter mtp` o `--spec 0`. No se menciona soporte de GGUF, llama.cpp, vLLM ni Ollama.
- Ajustes obligatorios: el contexto por defecto de Basalt es de 8.192 tokens, por lo que hay que fijar `--max-context 262144` de forma explícita; un valor menor libera VRAM para expertos.
- Latencia y throughput: con una petición simultánea y drafter activo, 273,8 tokens/s de escritura y 10.199 tokens/s de lectura (prefill) para un prompt de unos 34.800 tokens. No hay datos de concurrencia superior a uno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Heretic-2-MXFP8-DQ8-Basalt (este) | no disponible (MoE) | 262.144 tokens | GPQA Diamond 90,9%; tool score 91,0/100 | qwen-community-1.0 | Paquete `.basalt`, solo Basalt |
| Qwen3.8-Flash-Next-Heretic-2-Q8_0-Basalt (mismo mayor, otra precisión) | no disponible (MoE) | 262.144 tokens | Sin diferencia medible según el autor; ~3 GiB menos de RAM | qwen-community-1.0 | Paquete `.basalt`, solo Basalt |
| Qwen3.8-Flash-Next original (pack oficial de Basalt) | no disponible (MoE) | no disponible | no disponible | qwen-community-1.0 | Packs en varios tamaños (jesdga/Qwen3.8-Flash-Next-Basalt) |
| trohrbaugh/Qwen3.8-Flash-Next-heretic-2 (BF16, modelo base) | no disponible | no disponible | no disponible | no disponible | Pesos BF16 en Hugging Face |

No hay en la información proporcionada datos de parámetros, benchmarks ni consumo de memoria de los modelos comparables, por lo que la comparativa se limita a la disponibilidad y a las precisiones. No se dispone de alternativas de otros fabricantes con datos fiables en esta búsqueda.

## Limitaciones y advertencias

- Seguridad: el modelo sigue rechazando peticiones dañinas, pero superó la compuerta de seguridad de las herramientas en 1 de 3 ejecuciones. El autor recomienda explícitamente no darle herramientas que borren, envíen, paguen o ejecuten comandos sin una comprobación propia.
- Sesgos: no se documenta ninguna evaluación de sesgos. La edición de abliteration puede alterar el comportamiento en temas sensibles y reducir la fiabilidad de los filtros internos.
- Alucinación: GPQA Diamond y los rechazos son ejecuciones únicas, lo que solo permite detectar diferencias grandes. No hay evaluación de los pesos BF16 ni del modelo sin editar, por lo que no se puede atribuir al proceso de cuantización ni al de abliteration ninguna variación observada.
- Idioma: solo se declaran inglés, chino y otros idiomas multilingües sin especificar. No hay cobertura garantizada del castellano.
- Licencia: qwen-community-1.0, categoría "other" en Hugging Face. Las condiciones concretas no se detallan en la información disponible; debe revisarse el fichero LICENSE antes de cualquier uso comercial.
- Dependencia de versión: con Basalt 0.10.0 se requiere `--drafter mtp` o `--spec 0`, ya que por defecto elige DFlash 2 y falla con el error `dflash2: meta.dflash2 lacks a setting`. Con versiones anteriores a 0.12.0 no se puede usar DFlash 2.
- Memoria: exigir discos NVMe rápidos y tolerar offload continuo de expertos entre RAM y VRAM introduce latencia variable según la carga; el rendimiento publicado es con una única petición simultánea.
- Ajustes manuales: el contexto por defecto de 8.192 tokens es insuficiente para casos de uso de longitud larga y debe sobrescribirse; la configuración de muestreo del checkpoint (temperatura 1,0, top_p 0,95) puede no ser adecuada fuera del modo con think activado.
- Pruebas incompletas: el propio autor indica que algunas de sus comprobaciones no cumplieron los límites establecidos, según el apartado "Test status" de su fichero TESTS.md.

## Enlaces

- Hugging Face: https://huggingface.co/L3Digital/Qwen3.8-Flash-Next-Heretic-2-MXFP8-DQ8-Basalt
- Modelo base (trohrbaugh): https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Motor Basalt (repositorio): https://github.com/jesdga95/basalt
- Lanzamiento Basalt 0.12.0: https://github.com/jesdga95/basalt/releases/tag/v0.12.0
- Informe de pruebas del paquete: https://huggingface.co/L3Digital/Qwen3.8-Flash-Next-Heretic-2-MXFP8-DQ8-Basalt/blob/main/TESTS.md
- Paquete Q8_0 comparable: https://huggingface.co/L3Digital/Qwen3.8-Flash-Next-Heretic-2-Q8_0-Basalt
- Packs del modelo original sin editar: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Comparativa de paquetes del autor: https://huggingface.co/datasets/L3Digital/uncensored-local-model-tests
