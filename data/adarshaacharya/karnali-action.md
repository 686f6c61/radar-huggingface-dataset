# adarshaacharya/karnali-action

## Resumen

Karnali Action es un modelo abierto pequeño especializado en selección de herramientas (tool calling) a partir de peticiones en nepalí, tanto en escritura devanagari como romanizada, con mezcla de inglés. Lo desarrolla adarshaacharya y se publica como un fine-tuning de google/gemma-4-E2B-it en formato GGUF para llama.cpp. Resuelve un problema muy concreto: dado un mensaje de usuario y una lista de herramientas definidas por la aplicación, devolver la llamada de herramienta correcta con todos sus detalles, o bien una de cuatro respuestas cortas de control (`none`, `unclear`, `several`, `done`).

El modelo se distribuye en dos piezas que deben cargarse conjuntamente: una base cuantizada a Q6 (`karnali-action-1.0-base-q6.gguf`, 1,85 GB) y un adaptador LoRA (`karnali-action-1.0-lora.gguf`, 97 MB), con un requisito de memoria aproximado de 2,3 GB. Está pensado para ejecutarse sin conexión en ordenadores convencionales, lo que lo hace relevante para aplicaciones locales en nepalí donde la latencia de red o la disponibilidad de APIs no son viables.

La ficha se basa únicamente en la información publicada en la model card y en los metadatos del repositorio; no se han verificado parámetros exactos ni resultados de benchmarks públicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de google/gemma-4-E2B-it; arquitectura interna no detallada en la información disponible) |
| Parámetros totales | No disponible (el recuento de parámetros del repositorio no está verificado; el modelo base se denomina "E2B", pero no se aporta cifra exacta) |
| Parámetros activos | No disponible |
| Longitud de contexto | 8192 tokens en el ejemplo de despliegue (`-c 8192`) |
| Tipos de cuantización | Q6 (archivo base `karnali-action-1.0-base-q6.gguf`); LoRA en GGUF |
| Idiomas soportados | Nepalí (devanagari y romanizado), inglés y mezcla de ambos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un modelo de Google DeepMind con licencia Apache 2.0, y se adapta mediante un fine-tuning con LoRA para la tarea de selección de herramientas en nepalí. La distribución en GGUF separa la base cuantizada a Q6 del adaptador LoRA, que se carga con la opción `--lora` de llama.cpp; ambos archivos son necesarios para el funcionamiento previsto.

Los datos de entrenamiento combinan ejemplos propios con porciones de Amazon MASSIVE (con SLURP) y ai4bharat/IndicVoices, ambos con licencia CC BY 4.0 y modificados por el autor. La model card indica que la mayoría de los mensajes y respuestas de las pruebas internas fueron generados por IA, y que todas las filas de evaluación emplean las herramientas de una única aplicación de calendario y vida diaria. No se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo se entrenó con un `system-prompt.txt` concreto que la aplicación debe enviar literalmente, y admite el parámetro `enable_thinking` en la plantilla de chat (etiquetas think) para desactivar el modo de razonamiento.

## Capacidades

- Selección de herramientas (tool calling / function calling) a partir de un mensaje de usuario y una lista de herramientas definidas por la aplicación.
- Comprensión de nepalí en devanagari, en romanización y en mensajes mixtos nepalí-inglés.
- Generación de llamadas de herramienta con argumentos, incluidos nombres de parámetros y valores.
- Respuestas de control para casos límite: `none` (ninguna herramienta encaja), `unclear` (ambigüedad entre dos herramientas), `several` (varias peticiones distintas en un mensaje) y `done` (no queda nada por hacer).
- Modo de razonamiento desactivable mediante `enable_thinking: False` en la plantilla de chat.
- Adaptador LoRA opcional `english-letters-1.0-lora.gguf` (48 MB, CC BY-SA 4.0) para reescribir palabras inglesas en alfabeto latino dentro de texto nepalí.
- No es un chatbot: su función es la selección de acción, no la conversación abierta.

## Casos de uso

- Asistentes de voz en nepalí: el modelo recibe la transcripción de un sistema de reconocimiento de voz (por ejemplo, Karnali Speech) y elige la herramienta adecuada; la model card recomienda convertir antes las palabras numéricas a cifras con la librería `nepali_numbers` para evitar errores en minutos y cantidades.
- Aplicaciones de calendario y vida diaria: con 46 herramientas definidas, el modelo resuelve peticiones del tipo "¿hay autobús mañana a Pokhara?" devolviendo la llamada a `search_bus` con los argumentos; en las pruebas del autor acierta el detalle completo en el 80,9 % de 975 mensajes.
- Integración de nuevas herramientas: el modelo generaliza a herramientas no vistas en entrenamiento, con un 83,0 % de acierto completo en 300 mensajes de prueba, lo que permite añadir funcionalidades sin reentrenar.
- Despliegue offline en dispositivos modestos: con ~2,3 GB de memoria y llama.cpp, puede ejecutarse en un portátil sin GPU dedicada; el primer mensaje tarda unos 20 segundos con 46 herramientas y los siguientes alrededor de 1 segundo en un Apple M2 Pro.
- Peticiones por voz con rechazo seguro: cuando ninguna herramienta encaja, el modelo responde `none` en el 92,7 % de 368 mensajes hablados, evitando acciones no deseadas.
- Normalización de texto mixto nepalí-inglés: con el LoRA opcional `english-letters-1.0-lora.gguf` se reescriben palabras inglesas en alfabeto latino dentro de frases en devanagari, útil para preprocesar entradas antes de mostrarlas al usuario.
- Filtrado previo en pipelines de agentes: ante un mensaje con varias peticiones distintas, el modelo devuelve `several` y no ejecuta ninguna, lo que permite dividir la solicitud en etapas posteriores.

## Benchmarks y rendimiento

Los datos disponibles son pruebas internas del autor, no benchmarks públicos. Todas las filas emplean las herramientas de una aplicación de calendario y vida diaria; la primera incluye una pequeña comprobación de horas, fechas y cantidades en código, y las filas de voz se midieron con los dos archivos unidos en uno.

| Prueba | Mensajes | Acierto |
|---|---:|---:|
| Aplicación con 46 herramientas, todos los detalles correctos | 975 | 80,9 % |
| Herramientas nunca vistas en entrenamiento, todos los detalles correctos | 300 | 83,0 % |
| Peticiones habladas, herramienta correcta | 146 | 82,9 % |
| Peticiones habladas sin herramienta adecuada, no hace nada | 368 | 92,7 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- Memoria estimada: unos 2,3 GB según la model card (base Q6 de 1,85 GB más LoRA de 97 MB y overhead de ejecución).
- GPU recomendadas: no se especifican; el autor reporta tiempos en un Apple M2 Pro sin indicar GPU dedicada. El modelo está pensado para ejecutarse en ordenadores convencionales.
- ¿Cabe en GPU de consumo? No hay datos oficiales de VRAM; por tamaño de archivo (1,85 GB + 97 MB) es compatible con tarjetas de consumo de gama media y alta, pero no se aporta confirmación del autor.
- Opciones de despliegue: llama.cpp, concretamente `llama-server -m karnali-action-1.0-base-q6.gguf --lora karnali-action-1.0-lora.gguf --jinja -c 8192 --port 8080`.
- Latencia y throughput: primer mensaje de unos 20 segundos con 46 herramientas sin chip gráfico; mensajes posteriores de aproximadamente 1 segundo en Apple M2 Pro. No se aporta throughput en tokens por segundo.
- El LoRA opcional `english-letters-1.0-lora.gguf` ocupa 48 MB adicionales y se usa en lugar del LoRA principal.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. El propio autor aporta un único punto de referencia: para peticiones largas dirigidas a otro software, el modelo base Gemma 4 E2B sin el fine-tuning acertó la herramienta en 186 de 188 casos, frente a 166 de 188 de Karnali Action.

| Modelo | Base | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|
| Karnali Action | google/gemma-4-E2B-it | Selección de herramientas en nepalí | Apache 2.0 | GGUF en Hugging Face |
| Gemma 4 E2B (sin fine-tuning) | — | Modelo generalista | Apache 2.0 | Hugging Face |

No disponible para el resto de alternativas.

## Limitaciones y advertencias

- El autor estima que elige una acción incorrecta en aproximadamente 1 de cada 10 peticiones; recomienda confirmación del usuario antes de guardar, enviar o pagar.
- Los números escritos en palabras se leen mal con frecuencia: en 75 mensajes de prueba acertó 39 con cifras en palabras, frente a 75 de 75 cuando se convierten antes a cifras.
- Punto débil en peticiones largas dirigidas a otro software: 166 de 188 aciertos frente a 186 de Gemma 4 E2B sin ajuste.
- Solo procesa un tipo de acción por mensaje: si hay varias peticiones distintas, responde `several` y no ejecuta ninguna.
- Solo cubre nepalí e inglés, y no es un chatbot; su uso previsto es la selección de herramientas.
- Las fechas y cantidades se devuelven en palabras del usuario y su significado (por ejemplo, "bholi = tomorrow"); el cálculo de la fecha debe hacerse en código.
- El LoRA opcional de letras inglesas "a veces se equivoca" y requiere revisión palabra por palabra.
- Los resultados publicados son pruebas internas generadas en su mayoría por IA, no benchmarks públicos, y no están verificados por terceros.
- Licencia Apache 2.0: permite uso, modificación y distribución comercial, incluidos productos de pago, con la obligación de conservar la licencia y el archivo NOTICE. El LoRA opcional usa CC BY-SA 4.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adarshaacharya/karnali-action
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Karnali Speech (modelo relacionado del mismo autor): https://huggingface.co/adarshaacharya/karnali-speech
- Dataset Amazon MASSIVE: https://github.com/alexa/massive
- Dataset SLURP: https://github.com/pswietojanski/slurp
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- OpenStreetMap (topónimos, ODbL 1.0): https://www.openstreetmap.org/copyright
- wordfreq (CC BY-SA 4.0): https://github.com/rspeer/wordfreq
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
