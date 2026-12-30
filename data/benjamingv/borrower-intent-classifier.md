# BenjaminGV/borrower-intent-classifier

## Resumen

`BenjaminGV/borrower-intent-classifier` es un clasificador de texto en inglés, hindi y tamil que etiqueta la respuesta de un prestatario a un recordatorio de cuota de prestamo (EMI) en una de ocho intenciones: `promise_to_pay`, `already_paid`, `financial_hardship`, `refuses_to_pay`, `dispute`, `wrong_person`, `call_back_later` y `asks_for_details`. Lo desarrolla BenjaminGV como proyecto de portafolio y esta construido sobre `google/muril-base-cased`, un transformer BERT multilingue con 237.562.376 parametros, afinado para clasificacion de secuencias.

El modelo funciona como un ensamblado de dos mitades: la mitad afinada de MuRIL y un modelo TF-IDF basado en coincidencia de palabras y subpalabras, cuyas probabilidades se promedian con un 50 % de peso para cada mitad. Ambas se entrenaron con las mismas 1.493 respuestas sinteticas generadas con Claude. Es relevante porque ofrece inferencia en CPU sin coste por llamada y sin enviar los mensajes a terceros, con una macro F1 de 0,866 a 0,874 en conjuntos de prueba generados por distintos LLM.

La salida incluye una etiqueta `unclear` cuando la confianza baja de 0,5, pensada para que un agente vuelva a preguntar al prestatario en lugar de actuar sobre una clasificacion dudosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT multilingue (MuRIL) afinado para clasificacion de secuencias, ensamblado con un clasificador TF-IDF |
| Parametros totales | 237.562.376 (mitad MuRIL) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de `google/muril-base-cased`) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precision completa; el TF-IDF se reentrena al cargar) |
| Idiomas soportados | Ingles, hindi y tamil en escritura latina (Hinglish y Tanglish); sin devanagari ni escritura tamil |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (mitad MuRIL) mas TF-IDF reentrenado desde `tfidf_train.jsonl` |

## Arquitectura y entrenamiento

El modelo combina dos componentes. La primera mitad es un fine-tuning de `google/muril-base-cased`, un transformer BERT entrenado por Google para 17 idiomas indios y sus transliteraciones en escritura latina. La segunda mitad es un clasificador TF-IDF que captura coincidencias de palabras y fragmentos de palabras, util para variantes Hinglish/Tanglish escritas en letras latinas. Al cargar el modelo con la libreria de Hugging Face solo se carga la mitad MuRIL; la mitad TF-IDF se reentrena en aproximadamente un segundo a partir de `tfidf_train.jsonl`, por lo que el repositorio no contiene ficheros pickle. Las probabilidades de ambos clasificadores se promedian con un 50 % de peso sobre la mitad afinada.

El conjunto de entrenamiento consta de 1.493 respuestas sinteticas escritas con Claude. La mitad TF-IDF se entrena sobre el mismo conjunto. El autor indica que ni el entrenamiento ni el ajuste utilizaron respuestas de ChatGPT o Gemini, y que el modelo se evaluo en cuatro conjuntos de prueba: 192 respuestas de Claude, 408 de Qwen y GPT-OSS (usadas para elegir el modelo y el umbral), 504 de ChatGPT y 504 de Gemini.

## Capacidades

- Clasificacion de texto en 8 etiquetas de intencion relacionadas con cobranza de prestamos (EMI).
- Deteccion de mezclas linguisticas escritas en caracteres latinos: ingles, Hinglish y Tanglish.
- Salida con `unclear` por debajo de 0,5 de confianza, pensada para escalado a un agente humano.
- Inferencia en CPU sin coste por llamada, apta para entornos con requisitos de privacidad.
- Una unica etiqueta por respuesta; no hay clasificacion multilabel.
- No dispone de soporte de tool calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Automatizacion de cobranza en centros de llamadas: un agente conversacional puede enrutar la respuesta entrante de un prestatario a la etiqueta correcta (promesa de pago, disputa, dificultad economica) antes de decidir la accion, manteniendo los datos en local.
- Triaje previo de bandejas de entrada: clasificar miles de respuestas de cobranza antes de asignarlas a agentes humanos, reservando las etiquetas `dispute`, `refuses_to_pay` y `financial_hardship` para revision humana, tal como recomienda el autor.
- Sistemas multilingues en India: atender mensajes en Hinglish y Tanglish escritos en alfabeto latino sin depender de infraestructura en la nube ni de API de terceros.
- Aplicacion en zonas con conectividad limitada o requisitos de privacidad: al ejecutarse en CPU con inferencia local, permite desplegar el clasificador en entornos donde no se pueden enviar mensajes a proveedores externos.
- Filtrado y gap analysis en tutoria: el umbral de `unclear` sirve para identificar respuestas ambiguas y reencolarlas para revision o para reentrenar el modelo con ejemplos corregidos.
- Linea base para investigacion en NLP financiero multilingue: permite comparar modelos ligeros frente a LLM grandes (el autor reporta 0,970 de macro F1 con gpt-oss-120b) en el mismo conjunto de datos sinteticos.
- Pruebas A/B fuera de linea: al no tener coste por llamada, se puede evaluar un clasificador sobre lotes historicos de respuestas antes de integrarlo en producción.

## Benchmarks y rendimiento

El autor reporta macro F1 en cuatro conjuntos de prueba sinteticos. La columna "Mitad afinada sola" corresponde a la evaluacion usando solo `pipeline("text-classification")`.

| Test set | Este modelo | Media de 3 ejecuciones | Mitad afinada sola |
| --- | --- | --- | --- |
| Claude (192 respuestas, similares a entrenamiento) | 0.874 | 0.868 ± 0.011 | 0.795 |
| Qwen y GPT-OSS (408 respuestas, usadas para elegir modelo y umbral) | 0.872 | 0.853 ± 0.019 | 0.813 |
| ChatGPT (504 respuestas) | 0.866 | 0.835 ± 0.028 | 0.878 |
| Gemini (504 respuestas) | 0.871 | 0.845 ± 0.022 | 0.856 |

Calibracion y comportamiento del umbral 0,5:

| Test set | Confianza en las etiquetas asignadas | Acierto cuando hay confianza |
| --- | --- | --- |
| Claude | 70 % | 93 % |
| Qwen y GPT-OSS | 65 % | 95 % |
| ChatGPT | 59 % | 96 % |
| Gemini | 68 % | 97 % |

Prueba de estres con transcripciones simuladas: macro F1 de 0,868 sobre 1.008 respuestas sinteticas; 641 aceptadas con umbral 0,5, con 22 errores, incluida una falsa promesa de pago. Al unir un par de palabras en cada respuesta, la macro F1 cae a 0,834. El autor matiza que estas alteraciones simuladas no miden el rendimiento sobre habla real.

Referencia externa reportada en la model card: `gpt-oss-120b`, con solo las reglas de etiquetas, obtuvo 0,970 en respuestas de ChatGPT y 0,927 en respuestas de Gemini.

## Requisitos de hardware

- VRAM / RAM estimada: no disponible de forma explicita; con 237,56 M de parametros y pesos safetensors en precision completa, la mitad MuRIL ocupa aproximadamente 1 GB en memoria (el repositorio pesa 1 GB).
- GPU recomendadas: no disponible. El autor enfatiza que el modelo se puede ejecutar en CPU corriente.
- Cabe en GPU de consumo: no hay requisitos publicados, pero el tamano de 237,56 M de parametros es compatible con GPUs de gama media y alta (RTX 3060, 4090, etc.). No hay datos de throughput verificados.
- Opciones de despliegue: `pipeline("text-classification")` y `AutoModel` cargan solo la mitad MuRIL. Para usar el ensamblado completo, el autor proporciona `src/predict.py` y el fichero `tfidf_train.jsonl` en el repositorio GitHub. No hay mencion a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el reentrenamiento del clasificador TF-IDF al cargar tarda "alrededor de un segundo segun el autor"; no hay cifras de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (macro F1) | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| `BenjaminGV/borrower-intent-classifier` | 237,56 M (mitad MuRIL) | No disponible | 0,866 - 0,874 en 4 conjuntos | Apache 2.0 | Hugging Face y GitHub |
| `google/muril-base-cased` | 237,56 M (base) | No disponible | Base sin fine-tuning para esta tarea | Apache 2.0 | Hugging Face |
| `gpt-oss-120b` (referencia del autor) | 120 B | No disponible | 0,927 - 0,970 segun el conjunto | No disponible en esta ficha | Referencia de terceros |

## Limitaciones y advertencias

- Todos los datos de entrenamiento y prueba son sinteticos, escritos por modelos de IA. No se ha usado ninguna respuesta real de prestatario; el comportamiento con habla o mensajes reales puede diferir.
- Solo cubre caracteres latinos: no procesa devanagari ni escritura tamil.
- Una sola etiqueta por respuesta. Algunas respuestas no son clasificables a partir del texto, por ejemplo "I never applied for this loan" puede ser una disputa o un numero equivocado.
- El modelo se distribuye como proyecto de portafolio, no como producto; el autor recomienda que disputas, negativas de pago y situaciones de dificultad economica pasen a revision humana.
- La mitad afinada sola obtiene peor macro F1 que el ensamblado en los conjuntos de Claude (0,795 frente a 0,874) y Qwen/GPT-OSS (0,813 frente a 0,872); cargar solo con `pipeline` reduce el rendimiento.
- La prueba de estres con transcripciones simuladas degrada la macro F1 a 0,834 al unir pares de palabras, y no mide rendimiento sobre habla real.
- La calibracion es imperfecta: entre el 30 % y el 41 % de las respuestas quedan por debajo del umbral 0,5 segun el conjunto, etiquetadas como `unclear`.
- Licencia Apache 2.0: permite uso comercial siempre que se mantenga la atribucion y se cumplan las condiciones de la licencia. No se han publicado datos sobre sesgos especificos del modelo.
- No hay informacion sobre longitud de contexto, tipos de cuantizacion, sesgos conocidos ni idiomas adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BenjaminGV/borrower-intent-classifier
- Demo interactivo: https://huggingface.co/spaces/BenjaminGV/borrower-intent-classifier
- Repositorio del proyecto: https://github.com/benjamingeorgevarghese/borrower-intent-classifier
- Informe completo de la prueba de estres: https://github.com/benjamingeorgevarghese/borrower-intent-classifier/blob/29cc840317ad12952e7b11a32d36b797dd5429c2/results/stress_ensemble.json
- Modelo base: https://huggingface.co/google/muril-base-cased
