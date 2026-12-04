# bartowski/Sico-GUI-9B-GGUF

## Resumen

Sico-GUI-9B es un modelo de lenguaje y visión (vision-language) de 8.953.803.264 parámetros, desarrollado por Microsoft y fine-tuneado a partir de Qwen3.5-9B. Su propósito específico es actuar como agente autónomo sobre teléfonos Android: recibe texto de tarea e imágenes de pantalla (screenshots) y responde con razonamiento seguido de una acción estructurada de tipo tap, type, scroll o navigate. Resuelve el problema del "computer use" en dispositivos móviles, donde el modelo debe interpretar la interfaz gráfica y decidir la siguiente interacción de forma secuencial.

La versión aquí descrita es la cuantización GGUF publicada por bartowski, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp (release b12969). Incluye cuantizaciones imatrix y un fichero mmproj separado para el procesamiento multimodal. El modelo está etiquetado para inglés y licencia MIT, lo que facilita su adopción tanto en investigación como en productos comerciales.

Su relevancia actual radica en la combinación de un tamaño contenido (9B) con capacidades de agente visual sobre GUI, un nicho tradicionalmente dominado por modelos mucho mayores. Al estar disponible en GGUF, se puede desplegar en estaciones de trabajo con GPU de consumo o incluso en entornos con CPU, lo que reduce la barrera para prototipar agentes móviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (fine-tune de Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_K_S, Q4_0, IQ4_XS, IQ3_M, Q3_K_L (imatrix) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (con fichero mmproj para visión) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer decoder-only, y se fine-tunea para la tarea de agente GUI en Android. La entrada combina texto de instrucción con imágenes de pantalla; la salida es una secuencia de razonamiento seguida de una acción estructurada (tap, type, scroll, navigate). El pipeline declarado es `image-text-to-text`, y el soporte de imagen requiere el fichero mmproj adicional que acompaña a las cuantizaciones GGUF. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La cuantización de bartowski utiliza llama.cpp b12969 con calibración imatrix, lo que mejora la retención de calidad en cuantizaciones bajas. El formato de prompt sigue el esquema ChatML de Qwen (`<|im_start|>` / `<|im_end|>`) con apertura de etiquetas think en el turno del asistente, e incluye una plantilla específica para definición de herramientas y llamadas a funciones con bloques XML `tool_call` y `function`. No se emplea decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento encadenado previo a la acción (etiquetas think).
- Comprensión de imágenes de pantalla (screenshots) de interfaces Android.
- Emisión de acciones estructuradas de GUI: tap, type, scroll y navigate.
- Soporte de tool calling / function calling con formato XML específico.
- Comportamiento de agente multi-paso: interpreta el estado de la pantalla y decide la siguiente acción de forma iterativa.
- Capacidades multilingües limitadas al inglés según la model card.
- Procesamiento multimodal imagen-texto mediante fichero mmproj separado.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo interpreta capturas de pantalla y genera secuencias de tap/type/scroll para recorrer flujos de UI, sustituyendo scripts frágiles basados en coordenadas fijas.
- Asistentes de accesibilidad: un agente que lee la pantalla y ejecuta acciones dictadas por el usuario mediante lenguaje natural, útil para personas con dificultades motoras.
- RPA móvil en empresas: automatización de tareas repetitivas en apps corporativas (registro de gastos, aprobación de formularios) sin depender de APIs internas, usando la GUI como interfaz.
- Agentes de soporte remoto: diagnóstico guiado donde el modelo observa la pantalla del usuario y propone o ejecuta pasos de resolución.
- Investigación en agentes computer-use: banco de pruebas para estudiar planificación multi-paso y grounding visual en dominios móviles con un modelo de 9B desplegable en local.
- Prototipado de automatizaciones en CI: integración en pipelines que levantan emuladores Android y validan flujos de la app mediante acciones generadas por el modelo.
- Extracción de información de pantallas: dado un screenshot, el modelo razona sobre los elementos visibles y decide qué campo rellenar o qué botón pulsar en tareas de scraping interactivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB para Q4_K_M (5,80 GB de pesos) más overhead del fichero mmproj y del contexto; en torno a 10 GB para Q8_0 (9,53 GB); unos 18 GB para bf16 (17,92 GB).
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para las cuantizaciones altas y bf16; GPUs con 8 GB o más para Q4/IQ4.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando Q4_K_M o inferiores; las cuantizaciones Q6 y Q8 requieren 10-12 GB.
- Opciones de despliegue: llama.cpp (versión b12969 o superior), Ollama y otros frontends compatibles con GGUF; el modelo está marcado como `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Sico-GUI-9B (esta ficha) | 8,95B | no disponible | MIT | GGUF + mmproj | Agente GUI Android |
| Qwen3.5-9B (base) | ~9B | no disponible | no disponible | safetensors | LLM generalista |
| Alternativas GUI-agent de 9B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado y etiquetado únicamente para inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación en la interpretación de pantallas: puede identificar elementos inexistentes o generar coordenadas incorrectas, lo que en un agente real puede provocar acciones erróneas.
- Específico para Android: no está validado para interfaces de escritorio, iOS u otras plataformas.
- Requiere el fichero mmproj para el procesamiento de imágenes; sin él, el modelo no puede interpretar screenshots.
- La licencia MIT permite uso comercial, pero el modelo base Qwen3.5-9B puede tener sus propias condiciones que conviene revisar.
- No se documentan sesgos específicos ni evaluación de seguridad en la información disponible.
- Para producción, es recomendable validar el comportamiento del agente en entornos controlados antes de permitir acciones reales sobre dispositivos.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/bartowski/Sico-GUI-9B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp b12969: https://github.com/ggml-org/llama.cpp/releases/tag/b12969
- Cuantización recomendada Q4_K_M: https://huggingface.co/bartowski/Sico-GUI-9B-GGUF/blob/main/Sico-GUI-9B-Q4_K_M.gguf
