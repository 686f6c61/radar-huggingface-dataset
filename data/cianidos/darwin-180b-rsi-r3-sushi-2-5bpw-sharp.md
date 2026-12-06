# Cianidos/Darwin-180B-RSI-R3-Sushi-2.5bpw-Sharp

## Resumen

Darwin-180B-RSI-R3-Sushi-2.5bpw-Sharp es una cuantización en formato Sushi (no GGUF ni ExLlamaV3) del modelo Darwin-180B-RSI-R3, publicada por el usuario Cianidos para su ejecución en Apple Silicon mediante la librería MLX. A pesar del "180B" en el nombre, el recuento real de parámetros en los ficheros safetensors es de 24.995.626.899 (unos 25 mil millones), lo que sugiere una arquitectura de mezcla de expertos (MoE) donde el nombre comercial hace referencia a una cifra agregada distinta del total efectivo. El modelo base pertenece a FINAL-Bench y la variante aquí descrita incorpora la plantilla de chat Qwen Sharp del mantenedor peculiar-ragdoll.

La aportación concreta de esta ficha es doble: por un lado, un empaquetado a 2,5 bits por peso (~2.5bpw) con cuantización KV a 8 bits, decodificación especulativa nativa (MTP) y caché de prefijos en SSD, orientado a contextos de hasta 262.144 tokens; por otro, la sustitución de la plantilla de chat por Sharp versión `qwen3.8-froggeric-v22.5.0`, que añade instrucciones de respuesta concisa, preserva el historial de razonamiento y ajusta las instrucciones de herramientas según el modo thinking. Los pesos son byte a byte idénticos al paquete Sushi base; solo cambia la plantilla.

Es relevante ahora porque demuestra un patrón de despliegue de modelos MoE grandes con visión y contexto largo en hardware de consumo (Apple M5 Pro con 48 GiB), usando streaming de expertos desde SSD y cuantización agresiva. La licencia de los pesos es Qwen Community License 1.0, mientras que la plantilla Sharp se publica bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), transformer con vision-language y MTP nativo; tag `qwen4_exp` |
| Parametros totales | 24.995.626.899 (~25B reales en safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configuración nativa recomendada) |
| Tipos de cuantizacion | 2,5 bits por peso (2.5bpw) en formato Sushi; KV cache a 8 bits; MTP head con KV cuantizada |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | Pesos: Qwen Community License 1.0; plantilla Sharp: Apache-2.0 |
| Formato de pesos | Sushi (52 shards safetensors + tabla n-gram), librería MLX |
| Tamano del repo | 77,3 GB (~72,05 GiB) |
| Decodificacion especulativa | MTP nativo (multi-token prediction) |
| Vision | Si (pipeline image-text-to-text) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con capacidades de visión y lenguaje (image-text-to-text), etiquetado internamente como `qwen4_exp`, lo que apunta a una variante experimental de la familia Qwen. Incorpora una cabeza MTP (multi-token prediction) que actúa como decodificador especulativo nativo, y soporta caché de prefijos en SSD para sostener contextos de 262.144 tokens sin agotar la memoria unificada. La cuantización a 2,5 bits por peso se aplica sobre los pesos originales, con los expertos residentes parcialmente en memoria (289/512 por capa en el arranque de prueba) y el resto leídos desde SSD bajo demanda, sin omitirlos ni sustituirlos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La plantilla Sharp no altera el conocimiento de los pesos: solo modifica el formato de prompt, reconoce etiquetas think en línea, ajusta las instrucciones de herramientas según el modo thinking activado o desactivado y añade guía tras errores de herramienta detectados. El autor no reclama ninguna ventaja medida de inteligencia o velocidad frente a la plantilla original de Darwin.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento con niveles de esfuerzo configurables: `off`, `low`, `medium`, `xhigh`, seleccionables en interfaz o mediante `reasoning_effort` en peticiones OpenAI y `output_config.effort` en Anthropic Messages.
- Comprensión de imágenes (vision-language, pipeline image-text-to-text).
- Soporte de tool calling / function calling con formato XML por defecto en la plantilla Sharp.
- Reconocimiento de etiquetas think en línea para control del razonamiento.
- Capacidades multilingües en inglés, coreano, chino, japonés y otras lenguas.
- Decodificación especulativa nativa mediante cabeza MTP.
- Compatibilidad con API OpenAI (`/v1`) y Anthropic Messages a través del servidor Sushi.

## Casos de uso

- Asistente conversacional de contexto largo: con 262.144 tokens de ventana, puede mantener hilos extensos con historial completo de documentos, correos o transcripciones sin truncar, útil en atención al cliente o soporte técnico especializado.
- Análisis de documentos con imágenes: al combinar visión y contexto largo, permite procesar informes escaneados, capturas de pantalla o diagramas junto con texto extenso en una sola petición.
- Agente con tool calling en pipelines: la plantilla Sharp ajusta las instrucciones de herramientas según el modo thinking y añade guía tras errores detectados, lo que facilita integrarlo en flujos de automatización con llamadas a funciones externas.
- Razonamiento con esfuerzo controlado: el vocabulario `off`/`low`/`medium`/`xhigh` permite equilibrar latencia y profundidad según la tarea, por ejemplo `low` para clasificación y `xhigh` para problemas matemáticos o de planificación.
- Desarrollo local en Apple Silicon: con 48 GiB de memoria unificada y streaming de expertos desde SSD, sirve como entorno de pruebas para investigadores que quieran evaluar modelos MoE grandes sin GPU dedicada.
- Asistente de código multilingüe: con soporte de inglés, chino, coreano y japonés, puede asistir en bases de código y documentación en esos idiomas dentro de un IDE conectado por API local.
- Prototipado de agentes multi-paso: la preservación del historial de razonamiento por defecto en la plantilla Sharp facilita cadenas de razonamiento largas con pasos intermedios visibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no reclama ventaja medida de inteligencia ni de velocidad frente a la plantilla original de Darwin; la preferencia por Sharp se basa en el uso, no en una comparación controlada. La única validación reportada son 194 comprobaciones de renderizado aisladas superadas el 2026-10-30 contra fuentes Jinja de Sushi 1.4.0.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el paquete completo ocupa ~77,36 GB / 72,05 GiB; el autor probó con un presupuesto de 40 GiB de GPU en un Mac de 48 GiB y un objetivo de residencia de 28 GiB para pesos, caché de expertos y buffers de streaming.
- GPU recomendadas: Apple Silicon de gama alta; la configuración validada es un M5 Pro con 48 GiB. No hay datos de ejecución en A100, H100 ni RTX 4090, y el formato Sushi está orientado a MLX sobre Apple Silicon.
- ¿Cabe en GPU de consumo? No en GPUs discretas convencionales según la información disponible; requiere memoria unificada de Apple Silicon y streaming desde SSD.
- Opciones de despliegue: servidor Sushi 1.4.0 (`sushi serve`) con MLX 0.32.3 y macOS 27.2; expone interfaz web, API OpenAI en `/v1` y API Anthropic Messages. No es compatible con GGUF, llama.cpp, vLLM ni TGI según el autor.
- Latencia y throughput: no disponibles. El arranque de prueba mantuvo 289/512 expertos por capa en caché, con lectura desde SSD para los ausentes; la caché de prefijos en disco se configuró con un tope de 100 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato/despliegue |
|---|---|---|---|---|---|
| Darwin-180B-RSI-R3-Sushi-2.5bpw-Sharp | ~25B reales (MoE) | 262.144 | Si | Qwen Community 1.0 (pesos) + Apache-2.0 (plantilla) | Sushi/MLX en Apple Silicon |
| Darwin-180B-RSI-R3-Sushi-2.5bpw | ~25B reales (MoE) | 262.144 | Si | Qwen Community 1.0 | Sushi/MLX en Apple Silicon |
| Darwin-180B-RSI-R3 (base) | no disponible | no disponible | Si (según etiquetas) | no disponible | Pesos originales |

La única alternativa directamente comparable en la información disponible es la variante Sushi sin plantilla Sharp, de la que esta difiere solo en el prompt-template. No se dispone de datos de benchmarks ni de otros modelos de la misma categoría para una comparación cuantitativa.

## Limitaciones y advertencias

- El nombre "180B" no corresponde al recuento real de parámetros (~25B en safetensors); conviene verificar la cifra efectiva antes de dimensionar hardware.
- El formato Sushi está atado a MLX y Apple Silicon; no es portable a GGUF, vLLM, TGI ni llama.cpp.
- La cuantización a 2,5 bits por peso puede degradar la calidad frente a los pesos originales; no se han publicado evaluaciones comparativas.
- El streaming de expertos desde SSD introduce dependencia del almacenamiento y posible latencia variable; el arranque de prueba solo retuvo 289/512 expertos por capa en caché.
- El ajuste `iogpu.wired_limit_mb=40960` es específico de un Mac de 48 GiB y no debe copiarse en equipos con menos memoria; no es una reserva ni un límite de RAM del proceso completo.
- Un prompt completo de 262K con imágenes no fue probado bajo estrés, según el autor.
- La licencia Qwen Community License 1.0 impone condiciones para uso comercial que deben revisarse antes de producción; la plantilla Sharp es Apache-2.0 pero no cubre los pesos.
- La plantilla Sharp no altera el conocimiento del modelo y el autor no reclama mejoras medidas de rendimiento; los cambios de plantilla pueden producir respuestas no idénticas byte a byte.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Solo 243 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cianidos/Darwin-180B-RSI-R3-Sushi-2.5bpw-Sharp
- Variante Sushi sin Sharp: https://huggingface.co/Cianidos/Darwin-180B-RSI-R3-Sushi-2.5bpw
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI-R3
- Plantilla Qwen Sharp: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates
- Revisión fijada de la plantilla: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates/tree/6a78b888557f8c9987f51bca98d02d8f69682044
- Plantillas base de froggeric: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
- Paper referenciado 1: https://arxiv.org/abs/2605.14386
- Paper referenciado 2: https://arxiv.org/abs/2609.20269
