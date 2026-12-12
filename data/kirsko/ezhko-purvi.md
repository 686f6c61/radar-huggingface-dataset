# Kirsko/ezhko-purvi

## Resumen

Ezhko Purvi (Ежко Първи) es un chatbot en búlgaro implementado como red neuronal de impulsos (spiking neural network, SNN) con la librería snnTorch. Lo desarrolla Kristiyan Zaynelov (usuario Kirsko) y se publica bajo una licencia restringida a investigación y educación. El modelo se entrena desde cero sobre los mismos datos que Kirsko Purvi (conversaciones, preguntas sobre sí mismo, aritmética y correcciones del tipo "está mal"), pero con una identidad propia.

La arquitectura es deliberadamente compacta: 6.568.069 parámetros, tokenizador a nivel de carácter (129 símbolos) y tres capas de neuronas LSTM con impulsos (snn.SLSTM) de 512 unidades cada una, seguidas de neuronas de salida snn.Leaky. La red procesa el texto letra a letra, de modo que cada carácter constituye un paso temporal, y las capas intercambian únicamente impulsos binarios (0 o 1).

Su relevancia es fundamentalmente didáctica y de investigación: demuestra que un modelo SNN de tamaño reducido puede sostener un chatbot conversacional y resolver aritmética básica, con una implementación en JavaScript equivalente para ejecutarse en el navegador. No es un modelo de propósito general ni compite con los transformers convencionales en amplitud de conocimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de impulsos (SNN): embedding → 3 capas snn.SLSTM de 512 → salida snn.Leaky |
| Parametros totales | 6.568.069 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesamiento carácter a carácter, sin ventana declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | búlgaro (bg) |
| Licencia | research-and-education-only (solo investigación y educación; uso comercial no permitido) |
| Formato de pesos | safetensors y PyTorch (librería pytorch); pesos en el directorio `model/` |

## Arquitectura y entrenamiento

La red, denominada SpikingLM en el código, emplea un tokenizador a nivel de carácter (129 tokens) y una pila de tres capas snn.SLSTM con 512 neuronas cada una, más una capa de salida de neuronas snn.Leaky. La información circula entre capas exclusivamente como impulsos binarios; la membrana de las neuronas de salida proporciona la puntuación para predecir el siguiente carácter. El modelo lee el texto letra a letra y cada letra equivale a un paso temporal.

El entrenamiento se realiza con retropropagación en el tiempo (BPTT) usando el gradiente subrogado `fast_sigmoid`, sobre una NVIDIA A10G mediante HuggingFace Jobs, con un total aproximado de 3,5 horas. Durante el ajuste fino, los ejercicios de aritmética y los nombres se regeneran cada 1500 pasos para que el modelo aprenda la regla y no memorice los ejemplos. Los datos de entrenamiento provienen de Kirsko Purvi con la identidad sustituida.

## Capacidades

- Generación de texto conversacional en búlgaro, carácter a carácter.
- Respuesta a preguntas sobre su propia identidad ("me llamo...").
- Aritmética básica: suma y resta hasta 99 y hasta 999, multiplicación hasta 20×20 y división sin resto.
- Corrección de cuentas erróneas: ante un cálculo incorrecto, se disculpa y lo corrige.
- Repetición de nombres desconocidos facilitados por el usuario.
- Interfaz web con visualización en vivo de los impulsos y versión en JavaScript puro (`ezhko.js`) ejecutable en el navegador.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio según la información disponible.

## Casos de uso

- Demostración educativa de redes neuronales de impulsos: el modelo sirve para explicar en clase cómo funciona una SNN con snnTorch, con visualización de los impulsos en la interfaz web.
- Investigación en eficiencia energética de SNN: permite experimentar con arquitecturas basadas en impulsos binarios en un caso conversacional acotado.
- Prototipado de chatbots en búlgaro: útil para validar pipelines de conversación multi-turno en ese idioma antes de escalar a modelos mayores.
- Práctica de aritmética asistida: puede emplearse como tutor elemental de sumas, restas, multiplicaciones hasta 20×20 y divisiones exactas.
- Evaluación de corrección de errores: el mecanismo de disculpa y rectificación ante cuentas erróneas sirve para estudiar comportamiento de autocorrección.
- Despliegue en el navegador sin backend: la versión `ezhko.js` permite integrar un chatbot SNN en una página web sin infraestructura de servidor.
- Docencia sobre tokenización a nivel de carácter: caso práctico de modelo que procesa texto letra a letra como pasos temporales.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (ejemplos no vistos durante el entrenamiento):

| Prueba | Resultado |
|---|---|
| Preguntas formuladas de forma nueva | 70/74 |
| Suma hasta 99 | 294/300 |
| Resta hasta 99 | 290/300 |
| Suma hasta 999 | 265/300 |
| Resta hasta 999 | 272/300 |
| Multiplicación hasta 20×20 | 423/441 |
| División sin resto | 233/287 |
| Cuenta errónea → se disculpa y corrige | 124/155 |
| Repetición de nombre desconocido | 34/50 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 6,57 millones de parámetros los pesos ocupan del orden de decenas de MB en fp32, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna; el entrenamiento se realizó en una NVIDIA A10G. Para inferencia basta CPU.
- Cabe en GPU consumer: sí, en cualquier modelo (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: scripts propios `chat.py` (terminal) y `app.py` (interfaz web en http://127.0.0.1:7861) con PyTorch y snnTorch; versión en JavaScript (`ezhko.js`) para el navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables con otros modelos SNN conversacionales en la información proporcionada. Como referencia estructural:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ezhko Purvi | 6.568.069 | no disponible | research-and-education-only | Hugging Face (repo de 0,0 GB, 0 descargas) |
| Kirsko Purvi | no disponible en esta ficha | no disponible | no disponible | Hugging Face (modelo base de datos) |
| Alternativas SNN conversacionales | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo muy pequeño (6,57 M de parámetros) con conocimiento y vocabulario limitados al búlgaro.
- Errores frecuentes en división con resto, multiplicación de dos cifras y nombres poco habituales, según reconoce el propio autor.
- Tokenización a nivel de carácter: sin ventana de contexto declarada, lo que limita conversaciones largas y coherentes.
- Riesgo de alucinación y de respuestas incoherentes fuera de los dominios entrenados (conversación básica, identidad, aritmética).
- Solo soporta búlgaro; no hay capacidades multilingües documentadas.
- Licencia restrictiva: únicamente investigación y educación; el uso comercial no está permitido y se exige atribución al autor.
- Repositorio sin descargas ni likes y con tamaño de 0,0 GB en el momento de la consulta; verificar la disponibilidad real de los pesos antes de usarlo en producción.
- No apto para producción: carece de soporte de tool calling, agentes, visión o audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kirsko/ezhko-purvi
- Demo en el navegador (Space): https://huggingface.co/spaces/Kirsko/ezhko-purvi
- Modelo base de datos: https://huggingface.co/Kirsko/krisko-purvi
- snnTorch (librería): https://github.com/jeshraghian/snntorch
- Licencia: https://huggingface.co/Kirsko/ezhko-purvi/blob/main/LICENSE
