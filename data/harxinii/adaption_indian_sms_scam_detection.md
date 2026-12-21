# harxinii/adaption_indian_sms_scam_detection

## Resumen

ScamShield es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario harxinii. Su proposito es clasificar mensajes SMS, de WhatsApp o relacionados con UPI como SCAM, SUSPICIOUS o SAFE, explicar los indicios de fraude y sugerir una accion concreta, respondiendo en el mismo idioma y escritura del mensaje recibido. El adaptador ocupa 0,2 GB en el repositorio y se distribuye en formato safetensors con pesos LoRA.

El modelo se entrena con datos sinteticos generados en la plataforma Adaption, con un conjunto v2 de 1.500 filas y una mezcla de cinco variantes linguisticas: ingles, hinglish, hindi en devanagari, tamil romanizado y tamil. Cubre mas de 14 tipologias de fraude habituales en India, como KYC falso, solicitudes de OTP/PIN, "arresto digital", tarifas de mensajeria y aduanas, multas de trafico, ofertas de empleo a tiempo parcial, grupos de inversión en criptomonedas, solicitudes UPI collect y enlaces APK.

Su relevancia radica en que es un ejemplo de adaptacion de bajo coste (LoRA sobre un modelo de 2B) orientada a un caso de uso concreto de seguridad ciudadana, con un formato de salida estructurado y corto disenado para usuarios no tecnicos. No obstante, el propio autor reconoce que el adaptador aun no supera al modelo base en la evaluacion interna (47 frente a 53) y que el conjunto de entrenamiento esta desequilibrado hacia la clase SCAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-2B |
| Parametros totales | No disponible (adaptador de 0,2 GB; parametros del base no especificados en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles, hindi (devanagari), tamil (y variantes hinglish y tamil romanizado) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-2B, un modelo de generacion de texto de 2.000 millones de parametros. El adaptador se publica con la libreria peft y se carga sobre el modelo base; no se distribuyen pesos completos. El repositorio pesa 0,2 GB.

El entrenamiento se realizo en dos iteraciones documentadas por el autor. La primera (Run 1) uso el conjunto v2 mas unas 2.000 filas de aumento general, con una tasa de aprendizaje de 1e-5, y la perdida apenas bajo de 1,45 a 1,22, con una tasa de victoria frente al base de 61 frente a 39. La segunda (Run 2, el modelo publicado) uso el conjunto v2 limpio de 1.500 filas sin aumento, tasa de aprendizaje de 1e-4 y 3 epocas, con una perdida que bajo de 3,0 a 0,6 y una tasa de victoria de 53 frente a 47. El conjunto v2 tiene una distribucion real de 76,5% SCAM, 15,9% SAFE y 7,6% SUSPICIOUS, mas desequilibrada que la especificacion solicitada (40/40/20). No se documenta el uso de RLHF ni DPO.

## Capacidades

- Clasificacion de mensajes como SCAM, SUSPICIOUS o SAFE con una puntuacion de riesgo (0-100).
- Identificacion del tipo de fraude (mas de 14 tipologias: KYC falso, OTP/PIN/CVV, arresto digital, aduanas, multas, empleo a tiempo parcial, cripto, UPI collect, soporte falso, APK, prestamos, loterias, suplantacion familiar, PAN/Aadhaar).
- Explicacion de los indicios de fraude ("red flags") y recomendacion de accion (no hacer clic, no compartir OTP, denunciar en cybercrime.gov.in o llamar al 1930).
- Respuesta en el mismo idioma y escritura del mensaje de entrada (ingles, hinglish, hindi, tamil romanizado, tamil).
- Formato de salida estructurado y corto de cinco lineas (Verdict, Risk, Scam type, Red flags, What to do).
- Generacion de texto conversacional y capacidad multilingue limitada a los idiomas declarados.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Filtrado de SMS fraudulentos en el dispositivo: el adaptador puede integrarse en una aplicacion Android para evaluar mensajes entrantes localmente y mostrar una advertencia sin enviar datos a la nube, gracias a su tamano reducido (0,2 GB) y a su formato de salida corto.
- Atencion al cliente en banca o telecomunicaciones: un bot puede usar el modelo para explicar a usuarios por que un mensaje es sospechoso y que pasos seguir, respondiendo en hindi o tamil segun el idioma del cliente.
- Moderacion de mensajes en plataformas de mensajeria: integracion en un pipeline que clasifique automaticamente mensajes reportados por usuarios y priorice los de mayor riesgo para revision humana.
- Educacion y concienciacion: generacion de explicaciones sencillas en el mismo idioma del usuario para campanas de prevencion del fraude, aprovechando el formato de cinco lineas pensado para usuarios no tecnicos.
- Soporte a lineas de ayuda (helpline 1930): asistencia a operadores con una primera evaluacion rapida del mensaje recibido y una recomendacion estandarizada de accion.
- Analisis de mensajes UPI collect y solicitudes de pago: el modelo cubre explicitamente solicitudes UPI collect y "escanea el QR para recibir dinero", por lo que puede usarse para advertir a usuarios antes de autorizar un pago.
- Deteccion de enlaces APK y suplantacion familiar: el modelo identifica enlaces APK maliciosos y mensajes que suplantan a familiares, util para filtros corporativos o familiares de mensajeria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta unicamente una evaluacion interna en su propio conjunto de datos:

| Run | Datos | Tasa de aprendizaje | Perdida de entrenamiento | Tasa de victoria (base vs ScamShield) |
|---|---|---|---|---|
| Run 1 | v2 + ~2.000 filas de aumento | 1e-5 | ~1,45 -> ~1,22 | 61 vs 39 |
| Run 2 (publicado) | v2 limpio, 1.500 filas | 1e-4 | ~3,0 -> ~0,6 | 53 vs 47 |

El modelo publicado no supera al base en la evaluacion del juez de AutoScientist (47 frente a 53), aunque reduce la brecha respecto al Run 1 de 22 puntos a 6.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa 0,2 GB y se carga sobre Qwen/Qwen3.5-2B, cuyo requisito de VRAM depende de la cuantizacion del base (no documentada).
- GPU recomendadas: no disponible. Por el tamano del modelo base (2B), es probable que quepa en GPU de consumo, pero no se documenta.
- Cabe en GPU de consumo: no disponible de forma explicita.
- Opciones de despliegue: no se documentan opciones como vLLM, llama.cpp, Ollama o TGI. La libreria declarada es peft, por lo que el despliegue requiere cargar el adaptador sobre el modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. El unico punto de comparacion documentado es el propio modelo base Qwen/Qwen3.5-2B, frente al cual el adaptador obtiene una tasa de victoria de 47 frente a 53 en la evaluacion interna del autor.

## Limitaciones y advertencias

- Entrenado con datos sinteticos; los fraudes reales cambian rapidamente y el modelo puede no generalizar a patrones nuevos.
- El conjunto de entrenamiento esta desequilibrado hacia SCAM (76,5% SCAM, 15,9% SAFE, 7,6% SUSPICIOUS), por lo que puede marcar como fraudulentos mensajes genuinos.
- El modelo publicado no supera al base en la evaluacion interna del autor (47 frente a 53); una causa probable es que el juez prefiere respuestas mas largas y ScamShield responde en un formato corto de cinco lineas.
- La licencia es "other"; no se detallan las restricciones para uso comercial en la informacion disponible.
- El soporte linguistico se limita a ingles, hindi y tamil (con variantes romanizadas); no se documentan otros idiomas.
- El modelo es una ayuda, no una garantia: el propio autor recomienda contactar con el banco por su app o numero oficial o llamar al 1930 de ciberdelincuencia de India ante dudas.
- No se documentan sesgos especificos mas alla del desequilibrio de clases del conjunto de entrenamiento.
- Riesgo de alucinacion en las explicaciones y recomendaciones generadas, no evaluado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/harxinii/adaption_indian_sms_scam_detection
- Web del proyecto: https://scamshield-harini-sankar.netlify.app/
- GitHub: https://github.com/harxiniii/ScamShield
- Plataforma Adaption: https://adaptionlabs.ai
