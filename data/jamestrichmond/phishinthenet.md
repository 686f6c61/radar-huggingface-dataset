# jamestrichmond/phishinthenet

## Resumen

Phish In The .Net (también escrito phishinthenet) es un adaptador LoRA de clasificación de texto y seguridad entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Lo desarrolla jamestrichmond (James T. Richmond) como participación en la competición White Circle HALO, en la pista ft-inkling. El modelo recibe un SMS o un correo electrónico sospechoso y devuelve un veredicto en JSON estricto: explica qué es el mensaje, enumera las señales concretas de suplantación si las hay y propone exactamente una forma segura de verificar.

El problema que aborda es el triaje de phishing para usuarios que no han crecido con internet y necesitan apoyo para detectar intentos de robo de credenciales, dinero o identidad. La innovación principal no es la capacidad bruta del modelo, sino el ajuste fino sobre un corpus pequeño y revisado por humanos (402 filas) para que el modelo deje de disparar falsas alarmas ante mensajes legítimos pero urgentes: la tasa de falsa alarma baja de 0,861 en el base con prompt de tarea a 0,361 en el modelo ajustado.

Se trata de un adaptador de rango 32 y alpha 64, con 30.905.896 bytes de pesos, pensado para cargarse junto al modelo base mediante PEFT. Su relevancia actual es doble: demuestra que un ajuste fino muy pequeño puede mejorar sustancialmente la calibración de un modelo en una tarea de seguridad, y sirve como ejemplo reproducible de un pipeline de SFT con evaluación congelada y esquema de salida estricto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | no disponible (adaptador de 30.905.896 bytes; el base es `Inkling-2-Mini`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se sirve en safetensors; el base se carga en bfloat16) |
| Idiomas soportados | inglés (SMS y correo electrónico); multilingüe no probado |
| Licencia | other |
| Formato de pesos | safetensors (`adapter_model.safetensors` y `adapter_config.json`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre `thinkingmachines/Inkling-2-Mini`, un modelo de lenguaje de la familia Inkling. El entrenamiento es SFT supervisado con 20 épocas, warmup de 4 pasos y semilla 17, ejecutado en una sola GPU H200 sobre la imagen Halo 1.3.1. El resultado son 60 pasos de optimizador sobre un corpus de 402 filas revisadas por humanos (`jamestrichmond/phishinthenet-sft`), donde cada fila contiene el prompt de servicio exacto junto con un veredicto dorado en JSON estricto. La pérdida de entrenamiento final fue 0,564, con un tiempo de pared de 2015 segundos y un pico de memoria de 49,73 GiB en evaluación.

La receta empleada es `competition/infra/sft_messagecheck_r32-20ep.yaml`, construida sobre la receta verificada de LoRA de una sola GPU para Inkling-2-Mini del repositorio Halo, sin modificaciones salvo el dataset, la semilla, las épocas y la ruta de salida. El checkpoint de entrada es la raíz del repositorio, con copias idénticas en bytes del brazo `lora-r32-20ep` (SHA-256 `e5af3e22af2b334291dcd6fb6bc13923db1d05c7922f0fae9b35d8372717087a`). Las subcarpetas `lora-3ep`, `lora-r32-2ep`, `lora-r32-3ep` y `lora-r32-10ep` conservan el historial del barrido y corresponden a brazos descartados.

## Capacidades

- Clasificación de texto de seguridad: distingue entre mensajes de suplantación, mensajes legítimos pero urgentes y casos no concluyentes.
- Salida en JSON estricto con el esquema `{"response_type": "explain" | "verify" | "follow_up", "signs": [...], "next_action": ..., "explanation": "..."}`.
- Explicación del veredicto: identifica qué es el mensaje y nombra las señales concretas de suplantación cuando existen.
- Propuesta de una única acción de verificación segura cuando el veredicto es de riesgo.
- Formulación de una pregunta de seguimiento dirigida cuando el texto por sí solo no permite decidir, en lugar de adivinar.
- Calibración ante urgencia: la urgencia por sí sola no dispara una alarma; se exige evidencia.
- No es un sistema de reporte ni un clasificador binario de spam: su función es el triaje explicativo.

## Casos de uso

- Triaje de correos sospechosos en una bandeja de entrada personal: el modelo recibe el texto del correo y devuelve un veredicto JSON con las señales de suplantación y una acción de verificación concreta, lo que permite al usuario decidir sin conocimientos técnicos.
- Filtro previo en herramientas de mensajería para personas mayores: integrado en un asistente que reenvía el SMS recibido y recibe una explicación en lenguaje claro junto con un único paso seguro que seguir.
- Formación en ciberseguridad: uso del modelo como corrector interactivo que explica por qué un mensaje concreto es o no un intento de phishing, con las señales enumeradas de forma explícita.
- Enrutado en un sistema de soporte: clasificar mensajes entrantes de usuarios que reportan posibles fraudes y derivar solo los casos con evidencia de suplantación, reduciendo la carga de falsos positivos gracias a la menor tasa de falsa alarma.
- Generación de material de concienciación: producir explicaciones estructuradas de ejemplos de phishing para campañas internas, reutilizando el campo `explanation` del JSON.
- Prototipado de asistentes de verificación: emplear el adaptador como componente de un pipeline mayor que, dado un veredicto `verify`, ejecute la acción de verificación propuesta (por ejemplo, contactar por un canal alternativo).
- Investigación sobre calibración: servir como caso de estudio reproducible de cómo un SFT de 402 filas y 60 pasos reduce la tasa de falsa alarma de 0,861 a 0,361 en un modelo base.

## Benchmarks y rendimiento

Evaluación sobre un conjunto congelado de 36 casos (12 de suplantación, 12 legítimos pero urgentes, 12 no concluyentes), con tres semillas de decodificación (17, 43 y 101) por brazo, prompt, esquema y decodificación idénticos (do_sample, temperatura 0,2, top_p 1,0, top_k 0, max_new_tokens 1024):

| Brazo | Acierto global | Suplantación | Legítimo-urgente | No concluyente | Fallos de parseo (de 108) | Tasa de falsa alarma | Confusión |
|---|---|---|---|---|---|---|---|
| Base + prompt neutro | 0/108 (0,000) | 0/36 | 0/36 | 0/36 | 106 | 1,000 | 0/0 |
| Base + prompt de tarea | 6/108 (0,0556) | 1/36 | 5/36 | 0/36 | 87 | 0,861 | 0/0 |
| Ajustado + prompt de tarea (este modelo) | 46/108 (0,4259) | 6/36 | 23/36 | 17/36 | 0 | 0,361 | 0/0 |

El ajuste hizo al modelo menos propenso a disparar alarmas, no más: la tasa de falsa alarma sobre mensajes legítimos pero urgentes cayó de 0,861 a 0,361, ninguna generación de ningún brazo confundió legítimo con sospechoso en ninguna dirección, y todas las completaciones del modelo ajustado se parsearon como JSON válido según el esquema (las del base se truncan dentro de su canal de razonamiento con el límite compartido de 1024 tokens). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 30.905.896 bytes (unos 0,03 GB); el repositorio completo pesa 0,2 GB.
- El entrenamiento se ejecutó en una única GPU H200 con la imagen Halo 1.3.1, con un pico de memoria de 49,73 GiB en evaluación y unos 34 minutos de extremo a extremo.
- Para inferencia hay que cargar el modelo base `thinkingmachines/Inkling-2-Mini` en bfloat16 con `device_map="cuda"`; la VRAM necesaria depende del tamaño del base, que no se detalla en la información disponible.
- No se especifican GPU de consumo compatibles; dado que el ejemplo de uso emplea bfloat16 y `device_map="cuda"`, se asume una GPU con memoria suficiente para el base completo, sin datos concretos sobre RTX 4090 u otras.
- Despliegue mediante `transformers` y `peft` (`PeftModel.from_pretrained`); no se documentan opciones con vLLM, llama.cpp, Ollama o TGI.
- No se publican datos de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phish In The .Net (este modelo) | Adaptador LoRA de 30,9 MB sobre Inkling-2-Mini | no disponible | Clasificación de phishing con JSON estricto | other | Hugging Face, 9 descargas |
| Base + prompt de tarea (mismo base, sin ajuste) | Inkling-2-Mini | no disponible | Igual tarea sin ajuste | según el base | Referencia interna del propio estudio |
| Base + prompt neutro (mismo base, sin ajuste) | Inkling-2-Mini | no disponible | Sin instrucciones de tarea | según el base | Referencia interna del propio estudio |

No se dispone de información sobre otros adaptadores de phishing comparables ni sobre modelos de clasificación de seguridad de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Solo maneja textos en inglés de SMS y correo electrónico; no procesa imágenes, adjuntos, códigos QR ni audio en directo.
- El triaje de llamadas telefónicas mediante micrófono y speech-to-text es hoja de ruta, no una capacidad medida de este checkpoint.
- La rúbrica de evaluación determinista compara palabras clave agrupadas por significado, por lo que un veredicto correcto con una formulación inesperada puede fallar un caso; es el principal modo de fallo residual en el grupo de suplantación.
- El modelo se seleccionó sobre un conjunto de desarrollo de solo 16 casos; el conjunto de retención se redactó y congeló antes del ajuste.
- No probado en mensajes multilingües, paráfrasis adversariales, tráfico real en producción ni aclaración interactiva multiturno.
- La tasa de falsa alarma sigue siendo de 0,361 sobre mensajes legítimos pero urgentes, lo que implica que más de un tercio de esos casos se marcarían incorrectamente.
- La licencia es "other": hay que revisar los términos concretos antes de cualquier uso comercial, y también los del modelo base.
- El modelo no es un sistema de reporte; no debe presentarse como tal en producción.
- Riesgo de alucinación en las explicaciones: el campo `explanation` puede describir señales que no están presentes en el texto original.
- El adaptador requiere cargar el modelo base completo, con el coste de memoria y computación asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamestrichmond/phishinthenet
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de SFT: https://huggingface.co/datasets/jamestrichmond/phishinthenet-sft
