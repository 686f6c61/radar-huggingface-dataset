# areeb455/qwen3-1.7b-hinglish-fc

## Resumen

Qwen3-1.7B Hinglish-FC es un ajuste fino con QLoRA del modelo Qwen/Qwen3-1.7B, desarrollado por el usuario areeb455, especializado en convertir peticiones en Hinglish (mezcla de hindi e inglés escrita en alfabeto latino, tal como se escribe en mensajería en India) en llamadas a herramientas (function calling) correctas. El modelo también formula una pregunta breve en Hinglish cuando falta algún dato obligatorio para ejecutar la herramienta.

El problema que resuelve es concreto: los modelos generalistas fallan al interpretar code-mixing, fechas relativas ("kal", "1 Jan"), cantidades escritas en palabras ("paanch hazaar") y nombres de ciudades o códigos de ciudad informales. Según la model card, el ajuste eleva la tasa de respuestas exactamente correctas del 19% del Qwen3-1.7B base al 82% en un conjunto de 100 peticiones reservadas sobre 11 herramientas de viajes y compras.

Es relevante porque demuestra que un ajuste fino pequeño (1.907 ejemplos sintéticos, 79 minutos en una T4 gratuita de Colab) puede convertir un modelo de 1,7B en un componente fiable de agentes para mercados lingüísticamente mixtos, con licencia Apache 2.0 y despliegue sencillo en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 1,7B (según el nombre del modelo base Qwen/Qwen3-1.7B; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Base ajustado con QLoRA en 4 bits; el repo publica pesos safetensors en precisión completa del adaptador fusionado. No se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | Hindi (hi) e inglés (en), en particular Hinglish en alfabeto latino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de 1,7B parámetros, y se ajusta mediante QLoRA: base cuantizada en 4 bits con adaptadores LoRA de rango 16 aplicados a todas las capas lineales, usando Unsloth y TRL. El entrenamiento duró 2 épocas con batch efectivo de 8, tasa de aprendizaje 2e-4 con decaimiento coseno y pérdida calculada solo sobre la respuesta. Todo el proceso consumió 79 minutos en una T4 gratuita de Colab.

Los datos son 1.907 ejemplos sintéticos de Hinglish generados con Gemini y filtrados automáticamente (esquemas de herramientas, fechas válidas, nombres de ciudad estándar, precios, cupones, nombres y números de pedido presentes en el mensaje). Se eliminaron duplicados y ejemplos cercanos al conjunto de test. La mezcla es 70% llamadas completas a herramientas, 10% preguntas de aclaración, 10% sin herramienta, 5% dos llamadas y 5% correcciones a mitad del mensaje, con niveles ligero, medio y pesado de Hinglish, erratas y formas abreviadas. 507 de los ejemplos se dirigieron específicamente a los errores del primer ajuste.

La generación se hace con `enable_thinking=False` y las llamadas se devuelven en el formato de Qwen `<tool_call>{json}</tool_call>`. El modelo se entrenó con la lista de herramientas (`tools.json`) y el prompt de sistema (`system_prompt.txt`) del repositorio de GitHub del autor, ambos incluidos en el repo de Hugging Face.

## Capacidades

- Generación de llamadas a funciones en formato `<tool_call>{json}</tool_call>` a partir de peticiones en Hinglish.
- Formulación de preguntas de aclaración en Hinglish cuando falta un dato obligatorio (100% en el conjunto de evaluación).
- Distinción entre llamar a una herramienta, preguntar o no usar herramienta (97% de acierto en la elección).
- Resolución de fechas relativas y expresiones temporales en hindi ("kal dopahar 2 baje", "1 Jan") a fechas ISO.
- Interpretación de cantidades escritas en palabras ("paanch hazaar" → 5000) y de nombres de ciudad informales o abreviados.
- Soporte de dos llamadas a herramientas en una misma respuesta (5% de la mezcla de entrenamiento).
- Manejo de correcciones a mitad del mensaje.
- Conversación sin herramienta (chit-chat) en Hinglish, aunque las respuestas son breves y pueden ser vagas.
- Capacidad multilingüe limitada a hindi e inglés en registro coloquial; no se midió el function calling en inglés tras el ajuste.
- No dispone de visión, audio ni modo de razonamiento extendido (se desactiva con `enable_thinking=False`).

## Casos de uso

- Asistentes de reserva de vuelos en India: el modelo traduce peticiones como "Lucknow se Bombay jaane ki flight 1 Jan, budget paanch hazaar" a `search_flights(origin="Lucknow", destination="Mumbai", date="2027-01-01", max_price=5000)`, lo que permite construir un chatbot de viajes que entienda el lenguaje real de los usuarios.
- Reserva de transporte por aplicación: interpreta "kal dopahar 2 baje Koramangala se airport tak SUV book karo" y genera `book_cab` con origen, destino, hora y tipo de vehículo, integrable en un flujo de reserva con confirmación posterior.
- Atención al cliente por chat en comercio electrónico: el modelo gestiona peticiones de pedidos, cupones y devoluciones en Hinglish y pregunta por los datos que faltan (número de pedido, dirección) en lugar de inventarlos.
- Agentes conversacionales para banca o telecomunicaciones en mercados indios: con 11 herramientas de viajes y compras como referencia, el patrón se traslada a consulta de saldo, recargas o cambios de plan, donde la mezcla hindi-inglés es la norma.
- Enrutamiento de intenciones en pipelines de voz a texto: como el modelo decide entre llamar, preguntar o no usar herramienta con un 97% de acierto, puede actuar como clasificador previo antes de invocar servicios backend.
- Prototipado rápido en hardware limitado: al ser un modelo de 1,7B con licencia Apache 2.0, se puede desplegar en una GPU de consumo o en CPU cuantizada para validar un producto de agentes antes de escalar a un modelo mayor.
- Evaluación de calidad de datos sintéticos: el repositorio y el conjunto de evaluación sirven como referencia para medir cuánto mejora un ajuste QLoRA en una tarea de function calling con code-mixing.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 100 peticiones Hinglish reservadas, con 11 herramientas. "Exactamente correcto" significa elección correcta (llamar, preguntar o no usar herramienta), función correcta y todos los argumentos correctos.

| Medida | Qwen3-1.7B | Qwen3.5-2B | Este modelo |
|---|---|---|---|
| Respuesta completa exactamente correcta | 19% | 47% | 82% |
| Elección correcta (llamar / preguntar / sin herramienta) | 33% | 81% | 97% |
| Argumentos correctos | 18% | 68% | 91% |
| Fechas correctas | 13% | 63% | 87% |
| Pregunta cuando falta información | 60% | 50% | 100% |

El autor advierte que, con 100 peticiones, cada cifra tiene una incertidumbre aproximada de ±5 a ±9 puntos. Dos ejecuciones de entrenamiento de la versión anterior obtuvieron 68% y 72%.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 3,5 GB en safetensors. En fp16 se estiman en torno a 3,5-4 GB de VRAM; en cuantización de 8 bits, unos 2 GB; en 4 bits, alrededor de 1-1,5 GB. Estas cifras son estimaciones a partir del tamaño del modelo base de 1,7B, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para fp16; una RTX 3060, RTX 4060 o RTX 4090 lo ejecuta con holgura. En entornos de servidor, A100, H100 o L4 son sobredimensionadas para este tamaño y resultan útiles solo por el throughput agregado.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más en fp16 y en tarjetas con 2 GB en cuantización de 4 bits. El propio ajuste se entrenó en una T4 de 16 GB.
- Opciones de despliegue: transformers (método documentado en la model card), text-generation-inference (el repo está marcado como endpoints_compatible), y en principio vLLM, llama.cpp u Ollama si se convierten los pesos a GGUF, aunque el autor no publica esas conversiones.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Respuesta exacta en el test Hinglish | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B (base) | 1,7B | No disponible | 19% | Apache 2.0 | Hugging Face |
| Qwen3.5-2B | 2B | No disponible | 47% | No disponible | No disponible |
| Qwen3-1.7B Hinglish-FC (este modelo) | 1,7B | No disponible | 82% | Apache 2.0 | Hugging Face |

La comparación se limita a los tres modelos evaluados por el autor en la misma prueba; no se han publicado comparativas con otros ajustes de function calling en Hinglish.

## Limitaciones y advertencias

- El conjunto de evaluación tiene 100 peticiones, con ±5 a ±9 puntos de incertidumbre por métrica; la variabilidad entre ejecuciones de entrenamiento de la versión previa fue de 68% a 72%.
- Errores residuales documentados: fechas de inicio de hotel expresadas como "20 se", algunos códigos de ciudad ("ccu", "bglr"), palabras de clase de tren ("chair car") y uso ocasional de una herramienta para preguntas generales.
- Las respuestas sin herramienta (chit-chat) son cortas y pueden ser vagas.
- Solo se probó en modo de un turno y con 11 herramientas de viajes y compras; no se midió el function calling en inglés tras el ajuste.
- El modelo solo genera llamadas; la aplicación debe validar los argumentos antes de ejecutar acciones, especialmente reservas o pagos.
- Riesgo de alucinación en argumentos: fechas, precios o identificadores pueden ser incorrectos pese a la tasa del 91% en argumentos, por lo que se requiere validación en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 heredada del modelo base, pero los datos de entrenamiento se generaron con la API de Gemini; el autor recomienda revisar los términos de la API de Gemini antes de un uso comercial.
- El repo tiene 59 descargas y 0 likes en el momento de la consulta, lo que indica un modelo poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/areeb455/qwen3-1.7b-hinglish-fc
- Repositorio GitHub del autor (lista de herramientas, prompt de sistema y evaluación): https://github.com/Areeb455/hinglish-fc
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
