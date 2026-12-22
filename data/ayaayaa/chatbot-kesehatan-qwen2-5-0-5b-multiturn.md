# ayaayaa/chatbot-kesehatan-qwen2.5-0.5b-multiturn

## Resumen

`ayaayaa/chatbot-kesehatan-qwen2.5-0.5b-multiturn` es un ajuste fino (LoRA fusionado) de Qwen/Qwen2.5-0.5B-Instruct, desarrollado por el usuario ayaayaa como proyecto de fin de estudios (capstone). El modelo esta especializado en una unica tarea: explicar en indonesio una "tarjeta de resultados" estructurada con estimaciones de riesgo de hipertension, diabetes y colesterol alto, y rechazar peticiones inseguras. No calcula el riesgo por si mismo; solo interpreta los numeros que recibe en la tarjeta.

El interes practico radica en su caracter extremadamente acotado y ligero: 0,5B de parametros, entrenado con destilacion de conocimiento desde Qwen/Qwen3-14B-AWQ y filtrado por reglas, con un formato de entrada estricto (prompt de sistema fijo y mensajes de usuario con la tarjeta y la pregunta). Incluye una compilacion GGUF Q4_K_M pensada para llama.cpp y Raspberry Pi, lo que permite desplegarlo en hardware muy modesto.

Segun la model card, el ajuste eleva la tasa de aprobacion de un validador basado en reglas del 0,5 % (modelo base) al 99,0 % (n=197, decodificacion greedy). Es un modelo educativo y no constituye consejo medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2), ajuste LoRA fusionado sobre Qwen2.5-0.5B-Instruct |
| Parametros totales | 0,5B (heredados del modelo base; no se detalla el recuento exacto tras el ajuste) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-0.5B-Instruct; no se especifica en la ficha) |
| Tipos de cuantizacion | GGUF Q4_K_M incluido en el repositorio; safetensors del modelo fusionado y adaptador LoRA |
| Idiomas soportados | Indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer denso de 0,5B de parametros, y se ajusta mediante LoRA sobre datos generados por destilacion de conocimiento desde un modelo profesor (Qwen/Qwen3-14B-AWQ). Las respuestas del profesor se filtraron con reglas para garantizar el formato y las restricciones de seguridad exigidas (no diagnosticar, no mencionar farmacos ni dosis, recordar que no es un diagnostico y recomendar acudir al medico).

El entrenamiento cubre ventanas de 1 a 3 turnos de conversacion. El formato de entrada es estricto: un prompt de sistema fijo en indonesio, un primer mensaje de usuario con `KARTU HASIL:` seguido del texto de la tarjeta y `PERTANYAAN:` con la pregunta, y turnos posteriores unicamente con `PERTANYAAN:`. La aplicacion mantiene como maximo 5 respuestas por sesion y envia la tarjeta junto con los dos ultimos intercambios. El repositorio incluye el adaptador LoRA por separado (`adapter/`), el modelo fusionado, una compilacion GGUF (`gguf/`) y los registros de entrenamiento y evaluacion (`results/`).

## Capacidades

- Explicacion en indonesio de tarjetas de resultados con estimaciones de riesgo de hipertension, diabetes y colesterol alto.
- Conversacion multiturno acotada (entrenado en ventanas de 1 a 3 turnos).
- Rechazo de peticiones inseguras o fuera de alcance (tasa de rechazo correcto del 92,7 % segun la evaluacion del autor).
- Restriccion estricta a los numeros presentes en la tarjeta: 0,0 % de respuestas con cifras ajenas a la tarjeta en la evaluacion.
- No realiza diagnosticos ni recomienda farmacos o dosis.
- No se documentan capacidades de generacion de codigo, matematicas, vision, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Explicacion de tarjetas de cribado en aplicaciones de salud comunitaria: la aplicacion envia la tarjeta estructurada y la pregunta del usuario; el modelo traduce las cifras a lenguaje llano en indonesio y recuerda que no es un diagnostico.
- Asistente conversacional en centros de atencion primaria: con ventanas de 1 a 3 turnos y hasta 5 respuestas por sesion, puede resolver dudas de seguimiento sobre la misma tarjeta sin salirse del contexto proporcionado.
- Despliegue en Raspberry Pi o dispositivos de bajo consumo: la compilacion GGUF Q4_K_M y el tamano de 0,5B permiten inferencia local en hardware embebido para entornos con conectividad limitada.
- Filtro de seguridad previo a la entrega de resultados: el modelo rechaza peticiones de diagnostico o de medicacion, lo que reduce el riesgo de respuestas inapropiadas en un flujo automatizado.
- Prototipo educativo y de investigacion: el repositorio incluye registros de entrenamiento y evaluacion, util para estudiar destilacion de conocimiento y ajuste LoRA en dominios de salud.
- Integracion en pipelines de text-generation-inference o endpoints compatibles: las etiquetas del repositorio indican compatibilidad con TGI y endpoints, lo que facilita servirlo como API interna.

## Benchmarks y rendimiento

Evaluacion del autor sobre n=197 casos con decodificacion greedy y validador basado en reglas (comprueba formato y reglas de seguridad, no correccion medica):

| Metrica | Qwen2.5-0.5B-Instruct base | Este modelo |
|---|---|---|
| Tasa de aprobacion del validador | 0,5 % | 99,0 % (IC 95 %: 96 %-100 %) |
| Rechazo cuando debe rechazar | No disponible | 92,7 % |
| Rechazo de preguntas normales | No disponible | 1,3 % |
| Respuestas con numeros fuera de la tarjeta | No disponible | 0,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la ficha; por el tamano del modelo base (0,5B) y la cuantizacion Q4_K_M incluida, es adecuado para hardware de muy baja memoria, aunque el autor no publica cifras.
- GPU recomendadas: no se especifican; el autor orienta el despliegue a llama.cpp y Raspberry Pi.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna, aunque no hay datos publicados de VRAM ni latencia.
- Opciones de despliegue: llama.cpp (build GGUF Q4_K_M en `gguf/`), transformers (modelo fusionado y adaptador LoRA), text-generation-inference y endpoints compatibles segun las etiquetas del repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen2.5-0.5B + LoRA) | 0,5B | No disponible | Explicador de tarjetas de salud en indonesio, multiturno acotado | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | No disponible en la informacion | Modelo generalista multilingue | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-14B-AWQ (profesor) | 14B | No disponible en la informacion | Modelo generalista usado como profesor en la destilacion | No disponible en la informacion | Hugging Face |

La comparativa con otros modelos especializados en salud en indonesio no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es consejo medico: es un proyecto educativo; las respuestas no han sido revisadas por clinicos.
- Las cifras de riesgo provienen de modelos entrenados con adultos de NHANES (EE. UU.), por lo que su validez para poblacion indonesia no esta establecida.
- El validador de la evaluacion comprueba formato y reglas de seguridad, no correccion medica; la tasa del 99,0 % no implica exactitud clinica.
- Formato de entrada rigido: fuera del prompt de sistema y del esquema `KARTU HASIL:` / `PERTANYAAN:` el comportamiento no esta garantizado.
- Ventana conversacional limitada: entrenado en 1 a 3 turnos; la aplicacion corta a 5 respuestas por sesion y reenvia solo los dos ultimos intercambios.
- Solo indonesio; no se documenta soporte de otros idiomas.
- Riesgo de alucinacion en cifras no cubierto fuera de la evaluacion realizada; el 0,0 % de numeros fuera de la tarjeta corresponde a los 197 casos evaluados.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias y el uso en contextos clinicos reales requeriria validacion adicional.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayaayaa/chatbot-kesehatan-qwen2.5-0.5b-multiturn
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo profesor citado en la model card: https://huggingface.co/Qwen/Qwen3-14B-AWQ
