# luka0x12/Lyra-2-453M-Instruct

## Resumen

Lyra-2-453M-Instruct es un modelo de generacion de texto de 453 millones de parametros desarrollado por luka0x12, presentado como la variante afinada por instrucciones del modelo base Lyra-2-453M. Emplea una arquitectura propia denominada SPAN, entrenada desde cero (from-scratch) en una unica GPU RTX 3060 Ti, y soporta ingles y serbio con una ventana de contexto de 8192 tokens.

Se trata de un experimento de investigacion y aprendizaje mas que de un modelo de produccion: el propio autor advierte de que el modelo es fluido pero no fiable en cuanto a hechos, y documenta respuestas factuales incorrectas y alucinaciones (por ejemplo, afirmar que Francia es una ciudad de Alemania o inventar fundadores y fechas). Su interes radica en ser un ejemplo reproducible de entrenamiento completo desde cero de una arquitectura personalizada en hardware de consumo, con codigo de entrenamiento publico y licencia permisiva Apache-2.0.

El afinamiento por instrucciones se realizo con 1791 pasos de supervised fine-tuning sobre el checkpoint base, con la perdida enmascarada unicamente en los tokens del asistente y un formato de chat con etiquetas `<|user|>`, `<|assistant|>` y `<|eos|>`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SPAN (arquitectura propia, no detallada en la informacion disponible) |
| Parametros totales | 453M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles, serbio |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors |

Detalles adicionales relevantes: el modelo usa grouped-query attention combinada con capas con ventana (windowed layers), lo que reduce el KV cache a 41 MB con la ventana completa de 8192 tokens. El repositorio ocupa 0.0 GB segun Hugging Face, aunque el requisito de VRAM declarado (~1.1 GB a contexto completo) sugiere pesos en precision reducida o cuantizacion interna no especificada.

## Arquitectura y entrenamiento

La arquitectura SPAN es una diseno personalizado del autor (tag `custom-architecture`, `from-scratch`). La model card de la variante instruct remite a la del modelo base para la especificacion completa de SPAN, el corpus y los detalles del optimizador, que no estan disponibles en la informacion proporcionada. Lo que si se detalla es el uso de grouped-query attention y capas con ventana, lo que explicaria el bajo consumo de memoria del KV cache (41 MB a 8192 tokens).

El entrenamiento base se realizo desde cero en una unica RTX 3060 Ti. Sobre ese checkpoint se aplico un fine-tuning supervisado de 1791 pasos, con la perdida enmascarada unicamente en los tokens del asistente. No se menciona en la informacion disponible el uso de RLHF, DPO ni otras tecnicas de alineacion adicionales, ni el numero de tokens de entrenamiento o la composicion del corpus.

## Capacidades

- Generacion de texto en ingles y serbio con registro, gramatica y saludos correctos.
- Conversacion multi-turno breve en formato de chat con etiquetas `<|user|>`, `<|assistant|>` y `<|eos|>`.
- Identidad propia: el modelo es capaz de declarar su propia identidad de forma coherente.
- Razonamiento multi-paso: limitado, el autor lo identifica explicitamente como una de las capacidades que no funcionan.
- Conocimiento factual: no fiable; el modelo responde a preguntas factuales con seguridad pero incorrectamente.
- Consistencia entre turnos: no fiable, segun la evaluacion del autor.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes de chat muy ligeros en dispositivos de consumo: con ~1.1 GB de VRAM o ~2 GB de RAM en CPU, el modelo puede ejecutarse en portatiles o equipos sin GPU dedicada para dialogos cortos y de registro natural.
- Experimentacion educativa en entrenamiento desde cero: el codigo de entrenamiento es publico y el modelo se entrena en una unica RTX 3060 Ti, lo que lo convierte en un caso de estudio reproducible para quienes quieren entender el ciclo completo de preentrenamiento y SFT.
- Investigacion sobre arquitecturas personalizadas y atencion con ventana: la combinacion de grouped-query attention y capas con ventana es un objeto de estudio util para medir el ahorro de memoria del KV cache.
- Generacion de texto en serbio para prototipado: al ser uno de los pocos modelos con soporte declarado de serbio y licencia Apache-2.0, sirve como base para prototipos o para generar datos sinteticos de idioma serbio con supervision posterior.
- Evaluacion comparativa de riesgos de alucinacion: la documentacion explicita de fallos factuales lo convierte en un caso util para estudiar comportamientos de confabulacion en modelos pequenos.
- Base para fine-tuning especifico de dominio: por su licencia Apache-2.0 y tamano reducido, puede reentrenarse con SFT adicional sobre tareas cerradas (clasificacion, extraccion de entidades, formato de salida controlado) donde el conocimiento factual no sea requisito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo documenta evaluaciones cualitativas: respuestas factuales incorrectas como "France is a cultural and historical city in Germany", un fundador y una fecha inventados, y variabilidad entre muestreos para la pregunta "what is france capital" (correcta en algunas muestras y no en otras).

## Requisitos de hardware

- VRAM estimada: ~1.1 GB con contexto completo de 8192 tokens.
- Memoria en CPU: ~2 GB de RAM del sistema con el modo `--cpu`.
- KV cache: 41 MB a 8192 tokens (grouped-query attention y capas con ventana).
- GPU recomendadas: cualquier GPU consumer con al menos ~1.1 GB de VRAM libre, incluida la RTX 3060 Ti con la que se entreno.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX/RTX, Apple Silicon, iGPU con memoria compartida suficiente).
- Opciones de despliegue: se documenta un script de chat propio (`chat.py`) que instala `torch`, `safetensors`, `sentencepiece` y `numpy`; el autor no menciona soporte de vLLM, llama.cpp, Ollama ni TGI, por lo que esas opciones no estan disponibles en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Lyra-2-453M-Instruct | 453M | 8192 | Apache-2.0 | Ingles, serbio | Sin benchmarks; alucinaciones factuales documentadas | Repositorio de Hugging Face, 0 descargas |
| SmolLM2-360M-Instruct | 360M | 8192 | Apache-2.0 | Ingles | Benchmarks publicos | Amplia adopcion |
| Qwen2.5-0.5B-Instruct | ~0.5B | 32768 | Apache-2.0 | Multiidioma | Benchmarks publicos | Amplia adopcion |
| SmolLM-135M-Instruct | 135M | 2048 | Apache-2.0 | Ingles | Benchmarks publicos | Amplia adopcion |

Nota: los datos de los modelos comparables se incluyen por referencia de categoria; no provienen de la informacion proporcionada en esta busqueda. La principal diferencia de Lyra-2-453M-Instruct es su soporte declarado de serbio y su arquitectura propia, frente a modelos de la misma escala con entrenamiento y evaluacion mucho mas exhaustivos.

## Limitaciones y advertencias

- Alucinacion factual documentada y elevada: el autor avisa explicitamente de que el modelo responde con seguridad a preguntas factuales de forma incorrecta.
- Razonamiento multi-paso limitado: no fiable para tareas que requieran encadenar inferencias.
- Consistencia entre turnos no garantizada.
- Sin acceso a datos en vivo.
- Vocabulario cubierto en dos idiomas (ingles y serbio); no hay soporte declarado de castellano.
- Sin benchmarks publicados, por lo que no hay evidencia cuantitativa de calidad.
- El modelo se entreno en una unica GPU consumer y un unico autor de 14 anos; no ha pasado por evaluaciones formales de seguridad ni de sesgo.
- Licencia Apache-2.0: uso comercial permitido, pero sin garantias de fiabilidad; no se recomienda en produccion para tareas factuales o de razonamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; ecosistema de herramientas around el modelo (cuantizacion, integraciones) muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luka0x12/Lyra-2-453M-Instruct
- Modelo base: https://huggingface.co/luka0x12/Lyra-2-453M
- Codigo de entrenamiento: https://github.com/luka0x12/lyra2
- Contacto del autor: luka0x12.business@gmail.com
