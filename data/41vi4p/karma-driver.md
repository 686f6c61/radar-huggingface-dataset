# 41vi4p/karma-driver

## Resumen

Karma driver es un ajuste fino (fine-tune) del modelo FunctionGemma 270M de Google, desarrollado por el usuario 41vi4p, diseñado para funcionar como selector de herramientas (tool router) dentro del asistente on-device Karma. Su tarea es concreta: dada una petición del usuario y una lista de 42 declaraciones de herramientas del teléfono (poner una alarma, buscar un archivo, llamar a alguien), el modelo decide qué función invocar o responde `no_call` si ninguna es necesaria. No genera la respuesta final que lee el usuario; solo propone la llamada, que el código de la aplicación valida antes de ejecutarla.

El modelo se distribuye en formato LiteRT-LM (`karma-driver.litertlm`) con pesos de 8 bits, pensado para ejecutarse íntegramente en el dispositivo Android sin enviar datos a la nube. Está entrenado con 32.000 peticiones sintéticas en inglés y hinglish, etiquetadas por construcción, sin datos reales de usuarios. Su relevancia radica en demostrar que un modelo de 270 millones de parámetros puede superar a un modelo mayor (Gemma 4 E2B) en una tarea acotada de function calling cuando se especializa con datos del dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de FunctionGemma 270M; detalles de capas no disponibles) |
| Parametros totales | 270 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.536 tokens (cache_length usado en la conversion) |
| Tipos de cuantizacion | Pesos de 8 bits (8-bit weights) |
| Idiomas soportados | Ingles (en), hinglish (hi) |
| Licencia | Gemma Terms of Use (Model Derivative) |
| Formato de pesos | LiteRT-LM (`.litertlm`), SHA-256 `7192d9d0cd30b6c00bb5b00dd764e5f6c711c151ef2a3f0552f359bf363b6723` |

## Arquitectura y entrenamiento

El modelo parte de `google/functiongemma-270m-it`, un transformer de 270 millones de parámetros especializado en function calling. La conversión a LiteRT-LM se realizó con `litert-torch export_hf --litert_lm_model_type_override=function_gemma --cache_length=1536 --prefill_lengths=32,128,512`, con pesos cuantizados a 8 bits para reducir el tamaño del repositorio (0,3 GB) y permitir la inferencia en móvil.

El ajuste fino se llevó a cabo con 32.000 peticiones generadas en inglés y hinglish, etiquetadas por construcción con las 42 declaraciones de herramientas de Karma. No se emplearon datos reales de usuarios. El prompt de desarrollador es la cadena "You are a model that can do function calling with the following functions" seguida de las declaraciones, y el turno de usuario contiene la petición. El modelo responde con una llamada FunctionGemma, `ask_person`, `find_tools` o la palabra `no_call`. La decodificación recomendada es greedy (top-k 1). El autor indica que solo se realizó una ejecución de entrenamiento.

## Capacidades

- Selección de herramientas (tool routing) entre 42 declaraciones de funciones de teléfono: alarmas, búsqueda de archivos, llamadas, etc.
- Decisión explícita de no invocar ninguna herramienta mediante la salida `no_call`.
- Soporte de function calling en el formato de FunctionGemma.
- Salidas auxiliares `ask_person` (pedir aclaración a la persona) y `find_tools` (buscar herramientas disponibles).
- Capacidad multilingüe limitada a inglés y hinglish.
- Ejecución on-device mediante LiteRT-LM en Android, sin salida de datos del dispositivo.
- No genera texto visible para el usuario: solo propone la llamada, que la aplicación valida y ejecuta.

## Casos de uso

- Asistente de voz on-device: el modelo recibe la transcripción del usuario y la lista de herramientas del teléfono, y devuelve la llamada correcta (por ejemplo, poner una alarma) o `no_call` si la petición es conversacional. Es adecuado porque su tamaño de 270M y su cuantización a 8 bits permiten latencias de 0,6 a 1,2 s en un Moto G86 Power.
- Automatización de tareas del sistema Android: integrado en una app de asistente, enruta peticiones como "busca el PDF de ayer" hacia la herramienta de búsqueda de archivos sin requerir conectividad.
- Enrutado de peticiones en inglés y hinglish: útil para usuarios que mezclan ambos idiomas, ya que el entrenamiento cubre explícitamente hinglish.
- Filtrado de peticiones que no requieren herramienta: la salida `no_call` evita invocaciones erróneas en conversaciones generales, con solo 7 falsos positivos sobre 570 peticiones en la medición del autor.
- Componente de un pipeline de agentes con validación externa: el código de la app comprueba la llamada propuesta antes de ejecutarla, lo que permite usar el modelo como primer paso de un sistema con verificación.
- Prototipado de asistentes móviles sin nube: al no salir datos del dispositivo, encaja en escenarios con requisitos de privacidad estrictos.
- Investigación sobre function calling en modelos pequeños: sirve como referencia de que un fine-tune de 270M puede superar a un modelo mayor en una tarea acotada.

## Benchmarks y rendimiento

El autor reporta una medición dentro de la app Karma en un Moto G86 Power, con un paso por petición sobre 570 peticiones escritas a mano y excluidas del entrenamiento, incluyendo el fallback de la app a Gemma 4 E2B y la reparación de palabras mal copiadas:

| Modelo | Aciertos | Llamadas cuando no se quería ninguna |
|---|---|---|
| Karma driver (con fallback y reparación de la app) | 515 / 570 | 7 |
| Gemma 4 E2B eligiendo solo | 442 / 570 | 42 |

Latencia: 0,6 a 1,2 s por paso cuando la lista de herramientas ya ha sido leída. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0,3 GB con pesos de 8 bits; la inferencia cabe holgadamente en la memoria de un smartphone moderno.
- GPU recomendadas: no aplica para servidor; el modelo está pensado para CPU/NPU de Android mediante LiteRT-LM.
- Cabe en GPU de consumo: sí, aunque su destino principal es el dispositivo móvil; con 270M de parámetros y 8 bits es viable en cualquier GPU de consumo mediante conversión a otros formatos.
- Opciones de despliegue: LiteRT-LM (formato nativo `.litertlm`); no se indica soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: 0,6 a 1,2 s por paso en un Moto G86 Power, decodificación greedy (top-k 1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Karma driver | 270M | 1.536 tokens | 515/570 aciertos, 7 falsos positivos | Gemma Terms of Use | Hugging Face (`41vi4p/karma-driver`) |
| Gemma 4 E2B | No disponible | No disponible | 442/570 aciertos, 42 falsos positivos | Gemma Terms of Use | Google |
| FunctionGemma 270M (base) | 270M | No disponible | No disponible | Gemma Terms of Use | Hugging Face (`google/functiongemma-270m-it`) |

## Limitaciones y advertencias

- Conoce únicamente las 42 herramientas de Karma; con otras listas de funciones rechaza o produce salidas corruptas.
- Copia palabras desconocidas de forma casi correcta en ocasiones; la app repara esos errores a partir de la frase del usuario.
- 150 de las 570 peticiones de evaluación fueron escritas por el mismo autor que las plantillas de entrenamiento, lo que puede inflar la medición.
- Solo se realizó una ejecución de entrenamiento; no hay evidencia de robustez más allá de esa configuración.
- Licencia Gemma Terms of Use: es un Model Derivative y su uso implica aceptar los términos, incluida la Prohibited Use Policy; revisar restricciones para uso comercial.
- Riesgo de alucinación en la selección de herramienta: puede proponer llamadas innecesarias (7 casos en la evaluación), por lo que la validación externa en la app es imprescindible.
- Contexto limitado a 1.536 tokens, suficiente para la lista de herramientas y una petición, pero no para conversaciones largas.
- Soporte idiomático restringido a inglés y hinglish; no se garantiza comportamiento en castellano.
- No genera la respuesta final al usuario; no debe usarse como modelo conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/41vi4p/karma-driver
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Gemma Terms of Use: https://gemma.ai/resources/terms
