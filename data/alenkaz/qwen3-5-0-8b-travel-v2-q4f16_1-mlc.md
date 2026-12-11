# alenkaz/qwen3.5-0.8b-travel-v2-q4f16_1-MLC

## Resumen

qwen3.5-0.8b-travel-v2 es un ajuste fino completo del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario alenkaz, orientado especificamente a actuar como orquestador de un agente de planificacion de viajes llamado "Kam?". No es un modelo conversacional general: su funcion es leer una peticion en esloveno o ingles y decidir la accion correcta (invocar una herramienta con argumentos concretos, pedir fechas si faltan, rechazar reservas o pagos, o reconducir preguntas fuera de tema). El modelo se distribuye en formato q4f16_1 para MLC-LLM y WebLLM, lo que permite ejecutarlo integramente en el navegador mediante WebGPU.

La relevancia de esta ficha es doble: por un lado, demuestra el patron de especializar un modelo muy pequeno (0,8B) para una tarea acotada de tool calling con datos verificados por construccion; por otro, ilustra el despliegue de inferencia local en el cliente sin servidor. El modelo conserva la torre de vision del base congelada y solo se entrena el modelo de texto, con unas 5.400 conversaciones en esloveno e ingles y 2 epocas de entrenamiento.

La licencia es Apache 2.0 y el repositorio ocupa 0,4 GB. El autor reporta una mejora sustancial frente al base en su benchmark de desarrollo interno (36% frente a 94%), aunque advierte que esa cifra es optimista porque los datos de la v2 se ampliaron tras analizar los fallos de dicho benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-0.8B; ajuste fino del modelo de texto, torre de vision congelada) |
| Parametros totales | 0,8B (heredados del base Qwen/Qwen3.5-0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configurado via `context_window_size` en WebLLM) |
| Tipos de cuantizacion | q4f16_1 (pesos de 4 bits, activaciones float16) |
| Idiomas soportados | esloveno (sl), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC-LLM (q4f16_1), compatible con WebLLM y WebGPU |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de 0,8B parametros con torre de vision. El ajuste fino es completo sobre el modelo de texto, manteniendo la torre de vision congelada, durante 2 epocas y calculando la perdida unicamente sobre los turnos del asistente. El formato de salida es q4f16_1, identico en layout al de `mlc-ai/Qwen3.5-0.8B-q4f16_1-MLC`, lo que permite reutilizar la libreria WebGPU precompilada de WebLLM para el modelo base. El autor indica que la conversion se hizo con una reimplementacion del conversor q4f16_1 de MLC, verificada contra los ficheros oficiales del base: layouts, escalas y tensores no cuantizados byte a byte identicos, y solo un 0,05% de los valores de 4 bits difieren en un paso de redondeo.

Los datos de entrenamiento consisten en aproximadamente 5.400 conversaciones en ingles y esloveno. Las primeras reacciones se generaron por codigo con etiquetas correctas por construccion (cada etiqueta de fecha verificada por el conversor de fechas de la aplicacion) y las conversaciones se construyeron a partir de resultados reales de herramientas, conservandose solo aquellas que pasaban la verificacion factual de la app. Los argumentos de fecha se dejan en las palabras del usuario (por ejemplo, "od petka do nedelje" o "this weekend") y es la aplicacion quien los convierte. El prompt se renderiza con la plantilla de chat del modelo base, incluyendo la lista de herramientas y `enable_thinking: false`; las llamadas a herramientas salen en el formato XML de Qwen (`<tool_call><function=…><parameter=…>`).

## Capacidades

- Orquestacion de tool calling: emite llamadas en formato XML de Qwen con funcion y parametros, para herramientas de descubrimiento de viajes, trenes y autobuses, vuelos, meteorologia, mejor epoca para viajar y rutas por carretera.
- Gestion de peticiones incompletas: pide las fechas cuando no se han especificado.
- Politica de rechazo: se niega a reservar o pagar, y reconduce preguntas fuera de tema hacia el ambito de viajes.
- Multilinguee limitado a esloveno e ingles, con deteccion implicita del idioma de la peticion.
- Modo sin razonamiento explicito (`enable_thinking: false`), entrenado para responder directamente con la accion.
- No es un modelo de chat general: no se entrena para redactar respuestas largas a partir de resultados extensos de herramientas.

## Casos de uso

- Orquestador de agente de viajes en navegador: el modelo se carga con WebLLM sobre WebGPU y decide que herramienta invocar en cada turno; encaja porque su tamano (0,8B en q4f16_1) permite inferencia local sin servidor y su entrenamiento esta centrado en la seleccion de herramienta y argumentos.
- Descubrimiento de destinos y actividades: ante una peticion como "que ver en Liubliana este fin de semana", emite la llamada a la herramienta de descubrimiento con los parametros de fecha en las palabras del usuario, que la app normaliza.
- Consulta de transporte (trenes, autobuses, vuelos): traduce la peticion a la herramienta y argumentos correctos (origen, destino, fechas), dejando que el backend de datos (Transitous, Kiwi.com) devuelva horarios y precios reales.
- Consulta meteorologica y mejor epoca: invoca la herramienta de clima o de estacionalidad con la ubicacion y el rango temporal extraidos de la frase del usuario.
- Planificacion de rutas por carretera: genera la llamada a la herramienta de road trip con origen, destino y fechas, apoyandose en OSRM para el calculo.
- Clarificacion de fechas en conversaciones multi-turno: si el usuario no indica fechas, el modelo responde pidiendolas en lugar de inventarlas, lo que reduce errores en etapas posteriores del pipeline.
- Moderacion de alcance en un asistente vertical: rechaza reservas y pagos y reconduce consultas fuera de tema, actuando como capa de control antes de llegar a herramientas sensibles.

## Benchmarks y rendimiento

| Evaluacion | Modelo base 0.8B | qwen3.5-0.8b-travel-v2 (v1 sin ajustar) | qwen3.5-0.8b-travel-v2 (v2) |
|---|---|---|---|
| Benchmark de desarrollo propio (47 casos, en y sl) | 36% | 81% | 94% |

El autor advierte que el 94% es optimista porque los datos de la v2 se ampliaron tras inspeccionar los fallos de ese mismo benchmark, y que aun falta un conjunto de test held-out. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,4 GB en q4f16_1, por lo que la inferencia cabe holgadamente en GPUs integradas y dedicadas de gama baja; el limite practico lo marca el soporte de WebGPU del navegador.
- GPU recomendadas: cualquier GPU con WebGPU funcional (Chrome/Edge en Windows, macOS con Metal, Android con Vulkan); en escritorio se recomienda una GPU dedicada reciente para mantener latencias bajas con contexto de 16.384 tokens.
- Cabe en GPU de consumo: si, al ser un modelo de 0,8B en 4 bits; el requisito real es el soporte de WebGPU, no la VRAM.
- Opciones de despliegue: WebLLM (`@mlc-ai/web-llm` 0.2.89) con la libreria precompilada `Qwen3.5-0.8B-q4f16_1_cs1k-webgpu.wasm`; tambien puede ejecutarse con MLC-LLM nativo usando el mismo formato de pesos.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| qwen3.5-0.8b-travel-v2 (este) | 0,8B | 16.384 | MLC q4f16_1 / WebLLM | Apache 2.0 | Especializado en orquestacion de viajes (sl, en) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible en la informacion | safetensors y conversiones | Apache 2.0 | Modelo generalista; 36% en el benchmark de desarrollo del autor |
| mlc-ai/Qwen3.5-0.8B-q4f16_1-MLC | 0,8B | no disponible en la informacion | MLC q4f16_1 / WebLLM | Apache 2.0 | Conversion oficial del base para WebLLM, sin ajuste de tarea |

No se dispone de datos de benchmarks estandar para establecer una comparacion cuantitativa con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo de chat: las respuestas libres largas a partir de resultados extensos de herramientas son poco fiables; por eso la aplicacion redacta esas respuestas por codigo a partir de plantillas.
- Riesgo de alucinacion en hechos: el diseno mitiga esto dejando que la app inyecte datos reales (horarios, precios, enlaces) desde las herramientas, pero el modelo por si solo no garantiza veracidad factual.
- Cobertura linguistica limitada a esloveno e ingles; no se ha entrenado para otros idiomas.
- Sesgo conocido en los datos v1/v2: la expresion "I don't mind rain" se etiqueto como deseo de lluvia; la aplicacion corrige este caso por codigo, pero el modelo puede reproducir el error en otros contextos similares.
- La evaluacion de 94% es optimista (datos de la v2 derivados del analisis de fallos del benchmark) y no existe aun un conjunto de test held-out.
- El contexto de 16.384 tokens debe configurarse explicitamente en WebLLM; valores distintos pueden degradar el comportamiento entrenado.
- Requiere soporte de WebGPU en el cliente; navegadores o dispositivos sin WebGPU no pueden ejecutarlo con WebLLM.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende de datos de terceros con licencias propias (OpenStreetMap ODbL, Wikidata CC0, Wikivoyage/Wikipedia CC BY-SA, Open-Meteo, Transitous, OSRM, Kiwi.com) cuyas condiciones deben respetarse en el producto final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alenkaz/qwen3.5-0.8b-travel-v2-q4f16_1-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Conversion oficial del base para WebLLM: https://huggingface.co/mlc-ai/Qwen3.5-0.8B-q4f16_1-MLC
- Libreria WebGPU precompilada: https://raw.githubusercontent.com/mlc-ai/binary-mlc-llm-libs/main/web-llm-models/v0_2_87/base/Qwen3.5-0.8B-q4f16_1_cs1k-webgpu.wasm
- WebLLM (`@mlc-ai/web-llm`): https://www.npmjs.com/package/@mlc-ai/web-llm
- Repositorio MLC-LLM: https://github.com/mlc-ai/mlc-llm
- Repositorio de librerias binarias MLC: https://github.com/mlc-ai/binary-mlc-llm-libs
