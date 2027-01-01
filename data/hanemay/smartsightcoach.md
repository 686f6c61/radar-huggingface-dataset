# hanemay/smartsightCoach

## Resumen

SmartSight Coach es un conjunto de fine-tunes LoRA sobre el checkpoint con entrenamiento consciente de cuantizacion de Google, `google/gemma-4-E2B-it-qat-q4_0-unquantized`, orientado a un entrenador personal de fitness y nutricion que se ejecuta integramente en el telefono, sin cuenta de usuario ni llamadas a servidor. Lo mantiene Niclas Bade (usuario de Hugging Face `hanemay`) y se distribuye en formato `.litertlm` para inferencia en Android e iOS mediante LiteRT-LM.

El repositorio recoge el mejor checkpoint vigente y algunos hitos anteriores superados. El campeon actual es `smart-coach-vision.litertlm` (v248, "Bastion"), promovido el 1 de enero de 2027, con 1.573.635.744 bytes, 560 tokens visuales suaves y un vocabulario recortado a 61.888 tokens. La tarea cubierta incluye lectura de etiquetas nutricionales desde fotos, estimacion de grasa corporal, conteo de repeticiones en video y generacion de texto de coaching.

Su relevancia radica en el despliegue: un modelo multimodal de 2.000 millones de parametros efectivos, afinado con LoRA y cuantizado en int4, que cabe en un movil y se evalua con protocolos de lectura ciega sobre datos reales, con resultados publicados por superficie (vision y texto) en lugar de benchmarks generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de vision mas modelo de lenguaje) sobre `google/gemma-4-E2B-it-qat-q4_0-unquantized`; detalles internos no disponibles |
| Parametros totales | no disponible (el identificador del modelo base indica 2B, sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (checkpoint base con quantization-aware training) y fp32 para el entrenamiento y la media de pesos; el archivo `.litertlm` empaquetado no declara el esquema exacto |
| Idiomas soportados | no disponible |
| Licencia | cc0-1.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) para inferencia en dispositivo; el repositorio ocupa 27,7 GB y contiene checkpoints de varias rondas |

## Arquitectura y entrenamiento

El modelo parte de un checkpoint de Gemma 4 E2B-it entrenado con quantization-aware training, cuyos pesos estan condicionados para sobrevivir al redondeo a 4 bits. Sobre esa base se aplican adaptadores LoRA con rango 32 y alpha 64 durante 3 epocas a `lr 1.2e-4`. El campeon v248 se obtuvo como media uniforme en fp32 de dos modelos entrenados con semillas 4788 y 8547, sin ninguna otra edicion de pesos; la media se declaro antes de ejecutar la ronda. La ronda modifico los objetivos de entrenamiento de grasa corporal, las visitas, las lineas de indicacion, la perdida de distancia entre digitos, el aumento de fotos y las filas de lectura de etiquetas (7.828 frente a 1.241 en el control), ademas de las filas de texto de todas las hojas.

La evaluacion se hizo con el mismo lote, prompt y backend sobre RTX 5090 alquiladas, y el texto de coaching lo leyeron anotadores a ciegas. La torre de vision se entrena superficie por superficie (grasa corporal, fotos de comidas, lectura de etiquetas nutricionales), midiendo cada una contra datos reservados antes de publicarla. No consta informacion sobre tokens de entrenamiento totales, composicion del dataset, RLHF o DPO.

## Capacidades

- Generacion de texto de coaching de fitness y nutricion, validada con lectura manual a ciegas (128 de 128 en texto de coaching y 47 de 48 en casos de dia dificiles en la version v248).
- Vision por imagen: estimacion de porcentaje de grasa corporal a partir de fotografias reales, con rechazo explicito de fotografias que no son de cuerpo (30 de 30).
- Lectura de etiquetas nutricionales: 29 de 32 etiquetas con las kilocalorias correctas.
- Analisis de video de series y repeticiones: 36,9 de 100 repeticiones reservadas en la version v248 (40,6 en v247).
- Respuestas de regresion sobre planes y progresiones, con 49,8 de 130 casos leidos correctamente.
- Consultas sobre el dispositivo y sobre el propio coach, con 2,62 de 8 aciertos.
- Conteo de repeticiones y numeros de carga en respuestas de texto: 100 de 100 en respuestas de carga.
- Ejecucion integra en dispositivo, sin cuenta ni ida y vuelta a servidor.
- Soporte de tool calling, agentes o modo de razonamiento: no documentado en la informacion disponible.

## Casos de uso

- Seguimiento de composicion corporal: el usuario sube una foto y el modelo devuelve un porcentaje estimado, con un error medio de 2,063 puntos porcentuales y un sesgo de -0,158 puntos en 185 fotografias reales, y rechaza imagenes que no son de cuerpo.
- Registro de comidas por foto de etiqueta: convierte kilocalorias visibles en el envase en datos de diario; lee correctamente 29 de 32 etiquetas, la superficie con mayor mejora de la version v248.
- Asistente de entrenamiento en el movil: responde sobre cargas, series y progresiones sin conexion, con 100 de 100 aciertos en numeros de carga y 181 de 300 en respuestas de nutricion; el despliegue en `.litertlm` elimina la dependencia de servidor y los costes de API.
- Analisis de video de ejercicio: procesa fotogramas con 560 tokens visuales para puntuar la forma y contar repeticiones; util como primera pasada automatica antes de la revision humana, dado que la precision en repeticiones reservadas es del 36,9 %.
- Coaching conversacional multi-turno con objetivos dieteticos: las 128 respuestas de coaching se consideraron correctas en lectura ciega, lo que permite usar el modelo como capa de redaccion sobre datos ya calculados por reglas.
- Consulta de privacidad y dispositivo: responde a preguntas del tipo "que datos se guardan" con 2,62 de 8 aciertos, adecuado como primer nivel de soporte dentro de la app.
- Funcion de regression planning en apps de seguimiento: 49,8 de 130 casos resueltos, suficiente para recomendar la interfaz como asistencia sugerida y no como decision automatica.

## Benchmarks y rendimiento

Evaluacion propia del autor, con conteo por superficies y lectura manual ciega. Se compara el campeon v248 (Bastion) con el v247 (Atlas):

| Superficie | v247 (Atlas) | v248 (Bastion) |
|---|---|---|
| Grasa corporal, dentro de 2 puntos, 185 fotos reales | 123/185 | 116/185 |
| Grasa corporal, dentro de 2 puntos, 47 fotos delgadas | 29/47 | 30/47 |
| Grasa corporal, dentro de 2 puntos, 75 fotos entre 13 y 30% | 46/75 | 44/75 |
| Error medio, 185 fotos reales | 1,939 pp | 2,063 pp |
| Sesgo (negativo = lee bajo) | +0,404 pp | -0,158 pp |
| Pendiente de regresion (1,0 ideal) | 0,7769 | 0,7684 |
| Amplitud maxima de atractor | 12,0 pp | 12,5 pp |
| Rechazo de fotos que no son de cuerpo | 30/30 | 30/30 |
| Etiquetas nutricionales, kcal correctas de 32 | 23 | 29 |
| Total de vision | 176 | 175 |
| Texto de coaching, lectura manual de 128 | 128 | 128 |
| Casos de dia dificiles, lectura manual de 48 | 48 | 47 |
| Sonda de referencia de dia, de 1.200 | 1.199 | 1.186 |
| Preguntas de dispositivo y coaching, de 8 | 1,88 | 2,62 |
| Respuestas de nutricion, lectura manual de 300 | 165 | 181 |
| Respuestas de carga, lectura manual de 100 | 99 | 100 |
| Casos de regresion, lectura manual de 130 | 37,5 | 49,8 |
| Total de texto | 327,92 | 329,30 |
| Total contado (vision mas texto) | 503,92 | 504,30 |
| Video de series, repeticiones reservadas, de 100 (fuera de los totales) | 40,6 | 36,9 |

No se han publicado resultados en benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. El artefacto distribuido en dispositivo ocupa 1.573.635.744 bytes, lo que da una cota inferior de memoria del orden de 1,5 GB para el archivo; el repositorio completo ocupa 27,7 GB por incluir varios checkpoints.
- GPU recomendadas: no hay requisitos publicados. El entrenamiento y la evaluacion se ejecutaron en RTX 5090 alquiladas.
- Cabe en GPU de consumo: el modelo esta disenado para ejecutarse en el telefono con LiteRT-LM, por lo que en principio tambien entra en GPUs de consumo; no se publican mediciones concretas por tarjeta.
- Opciones de despliegue: LiteRT-LM (`.litertlm`, Android e iOS) es la unica ruta documentada. No hay artefactos GGUF, safetensors de inferencia directa, vLLM, TGI, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. No se publican tiempos por token ni repeticiones por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hanemay/smartsightCoach (v248) | no disponible (base E2B) | no disponible | multimodal en dispositivo, fitness y nutricion | cc0-1.0 | `.litertlm` en Hugging Face |
| google/gemma-4-E2B-it-qat-q4_0-unquantized | no especificado en la informacion | no disponible | modelo base generalista, cuantizacion aware | no disponible en esta ficha | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada otros modelos comparables especializados en fitness y nutricion en dispositivo.

## Limitaciones y advertencias

- La precision en conteo de repeticiones sobre video es baja: 36,9 de 100 repeticiones reservadas, y empeoro respecto a v247 (40,6). En 168 de 232 respuestas se copia la misma puntuacion y etiqueta a todos los fotogramas de la repeticion.
- La estimacion de grasa corporal empeoro su error medio (2,063 frente a 1,939 pp) y su acierto dentro de 2 puntos (116 frente a 123 de 185); la perdida se concentra en el rango alto, con 4 de 19 aciertos por encima del 20 %.
- Persisten atractores: la respuesta mas repetida en v248 es 15,5, emitida 12 veces sobre verdades entre 8,5 y 21,0.
- La sonda de referencia de dia bajo de 1.199 a 1.186 de 1.200, con 13 respuestas que no se pudieron parsear; los casos de dia dificiles pasaron de 48 a 47 de 48.
- Las preguntas sobre dispositivo y coaching siguen siendo flojas: 2,62 de 8, aunque mejoran respecto a 1,88.
- Licencia cc0-1.0 en este repositorio, pero el checkpoint base es de Google y su licencia de uso no se detalla en la informacion disponible; conviene verificarla antes de uso comercial.
- Los pesos provienen de un checkpoint quantized-aware y el artefacto final es int4: el redondeo adicional de la conversion a `.litertlm` no esta cuantificado en las metricas publicadas.
- El modelo esta afinado sobre datos y superficies concretas (fotos de cuerpo, etiquetas nutricionales, texto de entrenamiento); no hay evidencia de generalizacion a otras tareas ni de comportamiento multilingue, cuyo soporte figura como no disponible.
- Riesgo de alucinacion no evaluado de forma generalista; los resultados publicados son conteos sobre conjuntos concretos, no benchmarks estandarizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hanemay/smartsightCoach
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Pagina del producto del coach: https://www.smartsight.app/ai-coach
- Perfil del autor: https://www.linkedin.com/in/niclas-bade/
