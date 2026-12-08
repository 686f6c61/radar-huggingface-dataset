# Fatal777/adaption_kavach_combined_v1

## Resumen

Kavach-4B es un adaptador LoRA de detección de estafas construido sobre el modelo base Qwen/Qwen3.5-4B. Lo desarrolla el usuario Fatal777 en el marco del Adaptive Intelligence Challenge de Adaption, con datos generados mediante Adaptive Data y entrenamiento supervisado con AutoScientist. El modelo recibe un mensaje que un usuario en India haya podido recibir (SMS, WhatsApp, correo electrónico o transcripción de llamada) y devuelve un veredicto estructurado en el mismo idioma y escritura del mensaje, clasificándolo como estafa, sospechoso o seguro, con el tipo de fraude, la justificación y los pasos a seguir.

El problema que aborda es el fraude digital dirigido a población india: arrestos digitales falsos, alertas de KYC, solicitudes de cobro por UPI, falsos mensajes de aduanas, estafas de empleo, inversión y lotería, entre más de veinte patrones documentados. Al ser un adaptador de rango 32 sobre un modelo de 4.000 millones de parámetros, el peso del adaptador es reducido (el repositorio ocupa 0,2 GB) y puede ejecutarse en un portátil o, cuantizado, en un teléfono, de modo que los mensajes no tienen que salir del dispositivo.

La relevancia actual está en que iguala en precisión a un modelo de referencia de 31.000 millones de parámetros (Gemma-4-31B-it) sobre un conjunto de evaluación de 80 mensajes escritos a mano, y reduce los falsos positivos sobre mensajes legítimos del 44 % al 4 % respecto a su propio modelo base con las mismas instrucciones. La arquitectura subyacente es la del modelo Qwen3.5-4B, que es de clase visión-lenguaje; el adaptador modifica únicamente la torre de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r 32, alpha 64) sobre transformer Qwen3.5-4B (clase visión-lenguaje) |
| Parametros totales | 4B (modelo base) + adaptador LoRA de rango 32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona uso cuantizado en teléfono, sin especificar formatos) |
| Idiomas soportados | en, hi, ta, bn, te, mr (inglés, hindi, tamil, bengalí, telugu, marathi; incluye hinglish en los datos) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un modelo de la clase visión-lenguaje de Qwen. Los pesos del adaptador se ubican bajo `model.language_model`, por lo que es necesario cargar el modelo base con `AutoModelForImageTextToText`; una carga con `AutoModelForCausalLM` deja el adaptador sin enganchar sin producir error y se obtiene el modelo base sin adaptar. La configuración LoRA usa rango 32, alpha 64, dropout 0, aplicada a todas las proyecciones de atención y MLP, con tasa de aprendizaje 2e-4, programación coseno, calentamiento del 3 % y 3 épocas. La pérdida de entrenamiento pasó de 2,03 a 0,47; una primera ejecución con la tasa por defecto (1e-5) quedó infraentrenada (de 2,03 a 1,86) y fue descartada.

Los datos de entrenamiento son 2.157 filas sintéticas generadas con Adaptive Data. La fase Invent produjo unas 1.200 filas a partir de una especificación escrita de más de 20 patrones de fraude indio (arresto digital, alertas de KYC y banca, solicitudes de cobro UPI, mensajería y aduanas, estafas de empleo y tareas, grupos de inversión y criptomonedas, corte de electricidad, aplicaciones de préstamo, sextorsión, lotería, falso servicio de atención al cliente, entre otros), con una mezcla del 45 % inglés, 30 % hinglish y 25 % hindi, además de mensajes legítimos que parecen alarmantes. La fase Expand localizó entre el 10 % y el 12 % de las filas a tamil, bengalí, telugu y marathi. Se añadió un conjunto de equilibrio de 550 filas (75 % legítimas, 25 % sospechosas) porque el primer conjunto resultó 84 % estafa. La mezcla final es 67 % estafa, 21 % seguro y 12 % sospechoso. Todas las respuestas siguen un formato fijo con reglas de seguridad: nunca indicar que se pulse un enlace, se llame a un número del mensaje ni se comparta un OTP o PIN, y dirigir a las víctimas al 1930 o a cybercrime.gov.in.

## Capacidades

- Clasificación de mensajes en tres clases (estafa, sospechoso, seguro) con veredicto, nivel de riesgo, tipo de estafa, justificación y pasos a seguir en formato fijo.
- Detección de más de 20 patrones de fraude indio: arresto digital, KYC y banca, UPI, aduanas, empleo, inversión, criptomonedas, electricidad, préstamos, sextorsión, lotería y falso soporte.
- Respuesta en el mismo idioma y escritura del mensaje de entrada: inglés, hinglish, hindi, tamil, bengalí, telugu y marathi.
- Funciona sin system prompt; el adaptador incorpora el comportamiento directamente.
- Capacidad de señalar la línea de ayuda 1930 y el portal cybercrime.gov.in en las respuestas de estafa (en el 87 % de los casos evaluados).
- No requiere etiquetas think: la inferencia se realiza con `enable_thinking=False`.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso; el adaptador está especializado en una única tarea de clasificación y explicación.

## Casos de uso

- Filtro en el dispositivo para SMS y WhatsApp: integrado en una aplicación móvil Android con el modelo cuantizado, clasifica los mensajes entrantes antes de que el usuario interactúe con ellos, sin enviar contenido a servidores externos.
- Pasarela de moderación en aplicaciones de mensajería: el adaptador puede desplegarse en el backend para marcar conversaciones sospechosas y añadir avisos automáticos en hindi, tamil o bengalí según el idioma del usuario.
- Asistente de atención al ciudadano: un chatbot que recibe la transcripción de una llamada o un mensaje reenviado y devuelve un veredicto con instrucciones claras, útil en líneas de ayuda o portales de denuncia.
- Formación y concienciación: generar ejemplos etiquetados de estafas reales para talleres de seguridad, ya que el modelo explica por qué un mensaje es fraudulento y qué hacer.
- Protección de personas mayores: una aplicación sencilla que el cuidador o familiar configura para reenviar mensajes dudosos y recibir una evaluación con pasos concretos antes de que la víctima actúe.
- Análisis forense ligero en ONG y cuerpos de voluntariado: procesar lotes de mensajes reportados por la comunidad para priorizar los casos de mayor riesgo y derivarlos a las autoridades.
- Integración en teclados o clientes de correo: un complemento que evalúa el mensaje antes de responder o de pulsar un enlace, con la ventaja de que el modelo de 4B cabe en hardware de consumo.

## Benchmarks y rendimiento

Evaluación sobre 80 mensajes escritos a mano e independientes del conjunto de entrenamiento: 45 estafas, 10 sospechosos y 25 mensajes legítimos que parecen alarmantes (OTP bancarios reales, recordatorios de KYC, avisos de entrega). Idiomas: inglés, hinglish, hindi, tamil, bengalí, telugu y marathi.

| Modelo | Tamano | Prompt | Precisión 3 clases | F1 (no seguro) | Recuperación de estafas | Falsas alarmas en legítimos | Formato | Línea de ayuda en respuestas de estafa |
|---|---|---|---|---|---|---|---|---|
| Kavach-4B | 4B | ninguno | 0,938 | 0,982 | 1,00 | 0,04 | 1,00 | 0,87 |
| Qwen3.5-4B (base) | 4B | instrucciones completas de Kavach | 0,800 | 0,909 | 1,00 | 0,44 | 1,00 | 0,93 |
| Qwen3.5-4B (base) | 4B | ninguno | 0,300 | 0,347 | 0,13 | 0,28 | 0,00 | 0,00 |
| Gemma-4-31B-it (referencia) | 31B | instrucciones completas de Kavach | 0,938 | 0,982 | 1,00 | 0,08 | 1,00 | 1,00 |

Kavach y el modelo base se ejecutaron en una Kaggle T4 en fp16 con decodificación voraz; Gemma se ejecutó en la inferencia alojada de Adaption. El "win rate" del informe automático de Adaption es una medida distinta (comparación juzgada sobre prompts generales) y no corresponde a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 4B en bf16 se requiere aproximadamente 8-10 GB, y en fp16 similar; el adaptador añade un peso despreciable (repositorio de 0,2 GB).
- GPU recomendadas: Kaggle T4 (fp16, sin bfloat16) validada por el autor; GPU con soporte bfloat16 para mayor comodidad. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, por el tamaño del modelo base de 4B; el autor indica que puede ejecutarse en un portátil y, cuantizado, en un teléfono.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained` y `merge_and_unload`), usando `AutoModelForImageTextToText`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La generación se realiza con `max_new_tokens=320` y decodificación voraz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión 3 clases (evaluación Kavach) | Falsas alarmas en legítimos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kavach-4B | 4B + LoRA r 32 | no disponible | 0,938 | 0,04 | other | Hugging Face |
| Qwen3.5-4B (base) con instrucciones | 4B | no disponible | 0,800 | 0,44 | según modelo base | Hugging Face |
| Qwen3.5-4B (base) sin prompt | 4B | no disponible | 0,300 | 0,28 | según modelo base | Hugging Face |
| Gemma-4-31B-it con instrucciones | 31B | no disponible | 0,938 | 0,08 | según modelo base | Hugging Face |

Kavach iguala en precisión a un modelo casi ocho veces mayor y reduce a la mitad su tasa de falsas alarmas, con la ventaja de no necesitar system prompt y de poder ejecutarse en hardware mucho más modesto.

## Limitaciones y advertencias

- Los datos de entrenamiento son sintéticos y el conjunto de prueba real es pequeño (80 mensajes) y escrito por una sola persona.
- La cobertura de tamil, bengalí, telugu y marathi es más fina que la de inglés, hinglish e hindi.
- Aparecen patrones de estafa nuevos constantemente; un veredicto de seguro debe tratarse como una segunda opinión, no como una garantía.
- No sustituye a la denuncia oficial: si se ha perdido dinero o datos, hay que llamar al 1930 o usar cybercrime.gov.in de inmediato.
- La licencia es "other" y no se detallan sus términos; es necesario revisar las condiciones del autor y del modelo base antes de un uso comercial.
- Riesgo de alucinación inherente a un modelo de 4B: puede justificar incorrectamente un veredicto o inventar detalles del tipo de estafa.
- El adaptador solo se engancha correctamente si se carga con `AutoModelForImageTextToText`; una carga con `AutoModelForCausalLM` devuelve silenciosamente el modelo base sin adaptador.
- La línea de ayuda 1930 o cybercrime.gov.in aparece en el 87 % de las respuestas de estafa, por debajo del 93 % del modelo base con instrucciones.
- No se documentan sesgos específicos ni evaluación de robustez frente a ataques adversariales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fatal777/adaption_kavach_combined_v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo de referencia Gemma-4-31B-it: no disponible en la información proporcionada
- Adaptive Intelligence Challenge de Adaption: no disponible en la información proporcionada
- Portal de denuncia cybercrime.gov.in: https://cybercrime.gov.in
- Línea de ayuda 1930: no disponible como enlace web en la información proporcionada
