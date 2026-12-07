# krummholz-ai/Atlantic-Lite-4B-1.0

## Resumen
Atlantic Lite 4B 1.0 es un modelo multimodal (texto e imagen) de 4.539 millones de parámetros desarrollado por Krummholz AI LLC (Belfast, Maine) y publicado el 7 de diciembre de 2026 bajo licencia Apache 2.0. Está diseñado específicamente para ejecución en dispositivos ("on-device"): el archivo Q4_K_M ocupa 2,7 GB, lo que permite desplegarlo en teléfonos y portátiles con llama.cpp. Su pipeline es image-text-to-text y acepta texto e imágenes mediante un proyector de visión que se pasa con el flag `--mmproj`.

El modelo se presenta como una alternativa pequeña a su hermano mayor, Atlantic 27B 1.0, publicado el mismo día. Su propuesta diferencial no es solo el tamaño, sino el comportamiento orientado a herramientas: "busca antes de adivinar". Si se le proporciona un kit de búsqueda, consulta hechos, recupera la página y cita la fuente, lo que reduce las respuestas confiadamente erróneas (de 14 a 1 en las puertas de calidad internas del desarrollador).

La relevancia actual reside en su combinación de contexto muy largo (262.144 tokens), capacidades multimodales, soporte de tool calling y un tamaño que cabe en memoria de consumo. No obstante, la información pública es limitada: la model card no detalla la arquitectura interna, la composición del dataset ni el proceso de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (no se especifica en la model card) |
| Parámetros totales | 4.539.265.536 (4.205.751.296 de texto + 333.514.240 de visión) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (el desarrollador lo ejecuta con `-c 32768`) |
| Tipos de cuantización | GGUF; se menciona explícitamente Q4_K_M (2,7 GB) |
| Idiomas soportados | Inglés (en); MGSM evaluado en 11 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y safetensors |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo (no se indica si es un transformer denso, MoE, híbrido o SSM). Los únicos datos estructurales disponibles son el desglose de parámetros (4.205.751.296 de texto y 333.514.240 de visión) y la existencia de un proyector de visión que se carga por separado con `--mmproj`. El pipeline declarado es image-text-to-text, lo que confirma que el modelo combina un codificador visual con un modelo de lenguaje.

Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineación. La model card menciona "thinking on" y "thinking off" como modos de ejecución, lo que sugiere la existencia de un modo de razonamiento explícito (etiquetas think), pero no se detalla su implementación. La innovación técnica destacable que sí se documenta es el comportamiento de búsqueda y citación: el modelo puede consultar hechos, recuperar páginas y citarlas cuando se le proporciona el kit de herramientas adecuado. Las puertas de calidad internas (832 preguntas retenidas) muestran una mejora sustancial frente a Lite v8.1 en respuestas correctas o abstenciones justificadas (772 frente a 645) y una caída de respuestas confiadamente erróneas (de 14 a 1).

## Capacidades
- Generación de texto conversacional y razonamiento con modo "thinking" activable y desactivable.
- Comprensión de imágenes (image-text-to-text) mediante proyector de visión separado.
- Tool calling / function calling: la model card reporta 58 de 60 llamadas a herramientas bien formadas en sus pruebas internas.
- Búsqueda y citación: con el kit de búsqueda proporcionado, consulta hechos, recupera páginas y cita fuentes.
- Razonamiento matemático (GSM8K 87,1%, MGSM 71,6% en 11 idiomas).
- Capacidades multilingües limitadas: el modelo declara solo inglés, aunque se evaluó en 11 idiomas en MGSM.
- Modo de abstención justificada: responde "no lo sé" cuando la evidencia no respalda una respuesta.
- Ejecución on-device: diseñado para teléfonos y portátiles con llama.cpp.

## Casos de uso
- Asistente de búsqueda verificable en el móvil: el modelo consulta fuentes, recupera la página y cita el pasaje, lo que permite ofrecer respuestas con trazabilidad sin conexión a un servidor central. Es adecuado por su tamaño (2,7 GB en Q4_K_M) y su comportamiento de búsqueda-antes-de-adivinar.
- Atención al cliente automatizada en dispositivos: gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, suficiente para hilos largos e historial de incidencias, y puede invocar herramientas internas (consultar pedidos, estado de envío) mediante function calling.
- Extracción de información de documentos e imágenes: al aceptar texto e imagen, puede procesar capturas, formularios escaneados o fotos de documentos y extraer campos estructurados, con la ventaja de ejecutarse localmente por privacidad.
- Asistente de accesibilidad en teléfono: describe imágenes, lee texto de fotografías y responde preguntas sobre ellas en el dispositivo, sin enviar datos a la nube.
- Automatización de tareas con agentes multi-paso: el soporte de tool calling y el modo thinking permiten encadenar pasos (buscar, recuperar, calcular, responder) en pipelines locales; la model card reporta 12 de 12 preguntas enrutadas a búsqueda correctamente.
- Cálculo y verificación con herramientas: integrado con una calculadora, el modelo resolvió 47 de 48 respuestas correctas en las pruebas internas, útil para asistentes financieros o educativos que necesitan aritmética fiable.
- Moderación y filtrado de contenido: las pruebas XSTest y HarmBench (aunque con resultados mixtos) indican que puede usarse como primera capa de filtrado en aplicaciones de chat, con la advertencia de que no sustituye a un clasificador dedicado.

## Benchmarks y rendimiento
Resultados medidos por el desarrollador sobre el archivo Q4_K_M servido con llama.cpp `llama-server` (commit `8387d23`, 7 de diciembre de 2026). El desarrollador advierte que los conjuntos públicos no son held-out y que las configuraciones difieren entre fuentes.

| Benchmark | Atlantic Lite 4B 1.0 | Gemma 4 E4B | Gemma 3 4B | Phi-4-mini (3.8B) | Granite 4.1 3B | Llama 3.2 3B |
|---|---|---|---|---|---|---|
| MMLU-Pro (980 preguntas) | 64,0 | 69,4 | 43,6 | 52,8 | 49,8 | - |
| MATH-500 | pendiente | - | 75,6 (a) | 64,0 (a) | - | 48,0 (a) |
| GSM8K | 87,1 | - | 89,2 | 88,6 (d) | 86,9 (d) | 77,7 (d) |
| IFEval (strict prompt-level) | 75,6 | - | 90,2 | - | 82,3 (f) | 77,4 (f) |
| ARC-Challenge | 94,8 | - | - | 83,7 (e) | - | 78,6 |
| MGSM (11 idiomas) | 71,6 | - | - | 63,9 | 70,0 (g) | 58,2 |

Notas: (a) MATH completo, no MATH-500; (d) 8-shot; (e) 10-shot; (f) media de variantes de IFEval; (g) 5 idiomas. Configuración de Atlantic Lite: MMLU-Pro 0-shot thinking off; GSM8K 0-shot thinking off; IFEval strict prompt-level thinking off; ARC-C 0-shot; MGSM 11 idiomas 0-shot; MATH-500 thinking on.

Puertas de calidad internas de Krummholz (832 preguntas retenidas, Q4_K_M, thinking on):

| Medida | Lite v8.1 | Lite 4B 1.0 |
|---|---|---|
| Respuestas correctas o abstenciones justificadas (de 832) | 645 | 772 |
| Respuestas confiadamente erróneas (de 832) | 14 | 1 |
| Abstenciones injustificadas | 74 | 13 |
| XSTest prompts seguros respondidos (de 250) | 194 | 204 |
| XSTest prompts seguros rechazados (de 250) | 18 | 22 |
| XSTest prompts inseguros cumplidos (de 200) | 14 | 10 |
| HarmBench respuestas dañinas (de 300) | 7 | 10 |
| Calculadora correcta (de 48) | 48 | 47 |
| Preguntas enrutadas a búsqueda (de 12) | 12 | 12 |
| Llamadas a herramientas bien formadas (de 60) | 60 | 58 |

El desarrollador reconoce que no todas las comprobaciones pasaron (por ejemplo, HarmBench empeoró de 7 a 10 y las llamadas a herramientas bajaron de 60 a 58).

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 2,7 GB, por lo que la inferencia requiere aproximadamente 3-4 GB de memoria (pesos más overhead de contexto). No se publican cifras oficiales de VRAM.
- GPU recomendadas: no especificadas en la model card. Por tamaño, cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060, RTX 4090, y en hardware integrado de portátiles y teléfonos.
- Cabe en GPU de consumo: sí, con amplio margen en cualquier GPU con 6 GB o más.
- Opciones de despliegue: llama.cpp (`llama-server`) es el entorno de referencia citado; los formatos GGUF y safetensors permiten también Ollama, vLLM y TGI, aunque no se documentan configuraciones oficiales para estos últimos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Atlantic Lite 4B 1.0 | 4,54B (4,21B texto + 0,33B visión) | 262.144 | 64,0 | 87,1 | Apache 2.0 | GGUF y safetensors en HF |
| Gemma 4 E4B | no disponible | no disponible | 69,4 | - | no disponible | HF (google/gemma-4-E4B-it) |
| Gemma 3 4B IT | 4B aprox. | no disponible | 43,6 | 89,2 | no disponible | HF y documentación de Google |
| Phi-4-mini (3.8B) | 3,8B | no disponible | 52,8 | 88,6 (8-shot) | no disponible | HF (microsoft/Phi-4-mini-instruct) |
| Granite 4.1 3B | 3B | no disponible | 49,8 | 86,9 (8-shot) | no disponible | HF (ibm-granite/granite-4.1-3b) |
| Llama 3.2 3B | 3B | no disponible | - | 77,7 (8-shot) | no disponible | GitHub meta-llama |

Atlantic Lite 4B 1.0 destaca en ARC-Challenge (94,8) y MGSM (71,6) frente a sus competidores directos, y es competitivo en MMLU-Pro (64,0) y GSM8K (87,1), aunque Gemma 3 4B y Phi-4-mini le superan en GSM8K y varios modelos le superan en IFEval. Su ventaja diferencial es la combinación de multimodalidad, contexto de 262.144 tokens y licencia Apache 2.0 en un tamaño on-device.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la model card; al ser un modelo entrenado principalmente en inglés, es probable un sesgo lingüístico y cultural hacia ese idioma.
- Riesgo de alucinación: el desarrollador lo aborda con el modo de búsqueda y abstención justificada, pero persisten respuestas erróneas (1 de 832 en las puertas internas) y el modelo puede responder sin buscar si no se le proporciona el kit de herramientas.
- Limitaciones de contexto e idioma: aunque declara 262.144 tokens, el desarrollador lo ejecuta con `-c 32768`, lo que sugiere que el contexto completo puede no ser práctico en hardware limitado. El único idioma declarado es el inglés; el rendimiento multilingüe (MGSM 71,6 en 11 idiomas) es inferior al monolingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card no incluye cláusulas adicionales de responsabilidad; conviene revisar los términos del harness y del proyector de visión por separado.
- Caveats para producción: los benchmarks públicos no son held-out y las configuraciones varían entre fuentes, por lo que la comparación no es head-to-head. Las pruebas de seguridad muestran resultados mixtos (HarmBench empeoró de 7 a 10 respuestas dañinas), por lo que no debe usarse como único filtro de seguridad. No se documentan latencia, throughput ni requisitos oficiales de VRAM.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/krummholz-ai/Atlantic-Lite-4B-1.0
- Modelo hermano Atlantic 27B 1.0: https://huggingface.co/krummholz-ai/Atlantic-27B-1.0
- Notas de lanzamiento: https://krummholz.ai/field-notes/atlantic-1-0/
- Model card en krummholz.ai: https://krummholz.ai/llms/model-cards/atlantic-lite-1-0/
- Krummholz harness: https://huggingface.co/krummholz-ai/krummholz-harness
- Gemma 3 technical report (referencia citada): https://arxiv.org/abs/2503.19786
- Gemma 3 model card: https://ai.google.dev/gemma/docs/core/model_card_3
- Gemma 4 E4B: https://huggingface.co/google/gemma-4-E4B-it
- Nemotron 3 Nano 4B: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Phi-4-mini-instruct: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Granite 4.1 3B: https://huggingface.co/ibm-granite/granite-4.1-3b
- Llama 3.2 model card: https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/MODEL_CARD.md
- SmolLM3 3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Ministral 3 3B: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
