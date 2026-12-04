# Hmzakhalid/quickputer-25m

## Resumen

Quickputer es un modelo de lenguaje de 24,8 millones de parámetros desarrollado por Hmzakhalid que se ejecuta íntegramente en un microcontrolador ESP32-S3, concretamente en el M5Stack Cardputer. No requiere tarjeta SD, Wi-Fi ni conexión a un teléfono: los pesos se almacenan cuantizados a 2 bits (6,4 MB) en la flash de 8 MB del propio dispositivo y se leen en su sitio durante la inferencia. El modelo genera texto a unos 4 tokens por segundo y muestra en pantalla, en tiempo real, las palabras a las que atiende y las tres candidatas entre las que elige.

El modelo se entrenó desde cero sobre texto web educativo (FineWeb-Edu) y después se destiló desde Qwen3-4B-Instruct-2507 para adquirir comportamiento conversacional. Es un ejercicio de TinyML aplicado a generación de lenguaje: demuestra que un transformer de escala muy reducida, con entrenamiento consciente de cuantización, puede mantener conversaciones breves y responder preguntas cotidianas simples dentro de las restricciones de memoria y cómputo de un microcontrolador de bajo coste.

Su relevancia actual reside en la viabilidad de la inferencia totalmente local y sin conectividad en hardware embebido, un nicho donde hasta ahora predominaban modelos aún más pequeños (como TinyTalk-2, de 8M) o soluciones basadas en clasificación. Quickputer mejora sustancialmente a su predecesor en precisión sobre preguntas simples, aunque con limitaciones severas de razonamiento y aritmética que lo confinan a experimentación y docencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles de capas y dimensiones no disponibles) |
| Parámetros totales | 24,8 M (24.800.000) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la atención crece con la conversación; se observa degradación de velocidad en respuestas largas) |
| Tipos de cuantización | 2 bits por peso, entrenamiento consciente de cuantización (QAT); pesos empaquetados en 6,4 MB |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario de firmware para flasheo directo (`quickputer-full-8MB.bin`); formato de pesos intermedio no disponible |

## Arquitectura y entrenamiento

La información disponible no detalla la configuración interna del transformer (número de capas, dimensión del modelo, cabezas de atención). Sí se especifica que es un modelo decoder-only entrenado desde cero sobre el dataset HuggingFaceFW/fineweb-edu, es decir, texto web filtrado por valor educativo. Posteriormente se aplicó destilación desde Qwen3-4B-Instruct-2507 para dotarlo de comportamiento conversacional, en un proceso iterativo de tres rondas: la ronda 1 usó prompts de chat difíciles, la ronda 2 se centró en preguntas simples y la ronda 3 produjo la versión final.

La innovación técnica principal es el entrenamiento consciente de cuantización a 2 bits, que permite almacenar los 24,8M de pesos en 6,4 MB y leerlos directamente desde la flash del ESP32-S3 sin descompresión completa en RAM. El motor de inferencia está incluido en el repositorio, junto con el código de entrenamiento y el firmware. La velocidad medida en el dispositivo es de 3,95 tokens/s para el modelo solo, con un desglose por token de 232 ms en matrices, 9 ms en atención y 12 ms en MLP; durante el chat baja a 3,8-3,9 tokens/s en respuestas cortas y a unos 3,6 en historias largas, ya que la atención crece con el contexto.

## Capacidades

- Generación de texto conversacional breve en inglés: respuestas fluidas a preguntas cotidianas simples (capitales, fenómenos naturales, datos básicos).
- Aritmética limitada a las tablas entrenadas: sumas hasta 20 + 20 (393 de 441 correctas) y productos hasta 12 x 12 (129 de 169 correctas); fuera de esas tablas falla con frecuencia.
- Narración breve: puede generar historias cortas y coherentes a nivel superficial.
- Visualización de atención y distribución de probabilidad en pantalla: muestra las palabras a las que atiende el token más reciente (cian para las del usuario, verde para las propias) y las tres candidatas con sus probabilidades.
- Ejecución totalmente offline en el dispositivo, sin SD, Wi-Fi ni telefonía.
- Control de generación: tecla de interrupción de respuesta y decodificación con muestreo (temperatura 0,2, top-10, penalización de repetición 1,1) o greedy.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Demostración educativa de TinyML: sirve para ilustrar en aulas y talleres cómo un transformer cuantizado a 2 bits cabe en 6,4 MB y se ejecuta en un microcontrolador, mostrando atención y probabilidades en pantalla para explicar el funcionamiento interno de un modelo de lenguaje.
- Prototipado de interfaces conversacionales embebidas: permite validar la experiencia de usuario (teclado, pantalla, latencia de unos 10 segundos por intercambio) antes de invertir en hardware con más memoria o en modelos mayores.
- Dispositivos sin conectividad en entornos aislados: al no requerir red ni tarjeta, encaja en escenarios donde la privacidad o la ausencia de infraestructura impiden usar servicios en la nube, siempre que las consultas sean simples y en inglés.
- Juguete o gadget conversacional: el formato Cardputer con teclado y pantalla lo hace adecuado para productos de entretenimiento de bajo coste que respondan a preguntas básicas.
- Investigación en destilación y cuantización extrema: el repositorio incluye el código de entrenamiento y del motor de inferencia, lo que permite reproducir el pipeline de destilación desde Qwen3-4B y experimentar con QAT a 2 bits.
- Evaluación comparativa de modelos ultra pequeños: su conjunto de 161 preguntas y 106 preguntas nunca vistas, con un scorer automático, sirve como banco de pruebas para comparar alternativas en la misma franja de tamaño.

## Benchmarks y rendimiento

| Modelo | 161 preguntas de test | 106 nunca vistas en entrenamiento |
|---|---|---|
| TinyTalk-2 (8M, chatbot previo para Cardputer) | 21 | 13 |
| Quickputer ronda 1 (prompts de chat difíciles) | 22 | 9 |
| Quickputer ronda 2 (preguntas simples) | 53 | 19 |
| Quickputer ronda 3 (final) | 59 | 28 |

Con el muestreo del dispositivo (temperatura 0,2, top-10, penalización 1,1), Quickputer obtiene 60 y 30 respectivamente. Frente a TinyTalk-2 gana 52 respuestas y pierde 14 sobre las 161 (test de signos, p < 0,001), y gana 24 y pierde 9 sobre las 106 (p = 0,01). La ronda 3 mejora a la ronda 2 en todos los cortes, pero sin significación estadística (p = 0,09). La evaluación se hizo con decodificación greedy y el mismo scorer automático para todos los modelos, con los modelos propios ejecutados bit a bit mediante la aritmética del Cardputer en una compilación de PC del motor.

Aritmética: 393 de 441 sumas correctas y 129 de 169 multiplicaciones correctas dentro de las tablas entrenadas; fuera de ellas, mayoritariamente incorrecto. Velocidad en dispositivo: 3,95 tokens/s para el modelo solo; 3,8-3,9 tokens/s en respuestas cortas y ~3,6 en historias largas.

## Requisitos de hardware

- Hardware objetivo: M5Stack Cardputer (ESP32-S3, 8 MB de flash) con cable USB-C de datos; probado en el Cardputer original, con soporte de teclado para el Cardputer ADV no verificado.
- VRAM: no aplica; el modelo reside en 6,4 MB de flash y se lee en su sitio, sin GPU ni RAM dedicada.
- GPU recomendadas: ninguna; la inferencia ocurre en el microcontrolador. Para reproducir el entrenamiento o el motor en PC no se especifican requisitos.
- Cabe en GPU de consumo: no aplica al despliegue previsto; el modelo es demasiado pequeño para aprovechar una GPU convencional.
- Opciones de despliegue: flasheo del binario `quickputer-full-8MB.bin` en la dirección 0x0 con esptool 5 (o herramientas web de Espressif); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: unos 4 tokens/s; cada intercambio completo tarda aproximadamente 10 segundos y una pregunta de 20 tokens tarda unos 5 segundos antes de la primera palabra, porque la lectura de la pregunta va a la misma velocidad que la escritura.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (161 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quickputer | 24,8 M | No disponible | 59/161 (60 con muestreo) | Apache 2.0 | Hugging Face, firmware incluido |
| TinyTalk-2 | 8 M | No disponible | 21/161 | No disponible en la información | Hugging Face, chatbot previo para Cardputer |
| Qwen3-4B-Instruct-2507 | 4.000 M (aproximado) | No disponible | No evaluado con este scorer | No disponible en la información | Usado como profesor en la destilación; no es un competidor directo en el dispositivo |

La comparación significativa es con TinyTalk-2, el único chatbot previo para el mismo hardware: Quickputer casi triplica su número de respuestas correctas con el mismo scorer y el mismo dispositivo. Qwen3-4B-Instruct-2507 se incluye solo como referencia del profesor usado en la destilación, no como alternativa desplegable en el Cardputer.

## Limitaciones y advertencias

- Precisión baja: acierta aproximadamente un tercio de las preguntas de test y alrededor de una cuarta parte cuando la formulación es nueva; el propio autor advierte que inventa respuestas con frecuencia.
- Alucinación evidente: el ejemplo documentado sobre las abejas y la "absorción de chytropin" muestra invención de términos; también falla en aritmética fuera de las tablas entrenadas (7 × 8 = 48).
- Solo inglés: no hay soporte multilingüe declarado.
- Contexto y velocidad limitados: la atención crece con la conversación y reduce el throughput en respuestas largas; no se documenta la longitud máxima de contexto.
- Sin capacidades de agente, tool calling, visión ni audio.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no está pensado para producción por su fiabilidad; cualquier despliegue comercial requeriría validación adicional y gestión de expectativas.
- El flasheo reemplaza todo el contenido del dispositivo; es imprescindible hacer copia de seguridad previa.
- El soporte del teclado en Cardputer ADV no ha sido probado.
- Los benchmarks proceden del propio autor y usan un scorer automático sobre las primeras 30 palabras, con un conjunto de preguntas limitado; no son comparables con evaluaciones estándar como MMLU o HumanEval.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hmzakhalid/quickputer-25m
- TinyTalk-2 (modelo comparable): https://huggingface.co/TheREZOR/TinyTalk-2
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Modelo profesor (destilación): Qwen3-4B-Instruct-2507 (referencia en la model card, sin enlace directo proporcionado)
- Herramienta de flasheo: esptool (https://github.com/espressif/esptool)
- Página de flasheo web de Espressif: https://espressif.github.io/esptool-js/
