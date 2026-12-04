# liangyue36/qwen3-0.6b-dictation-polish-GGUF

## Resumen

Qwen3-0.6B dictation polish es un ajuste fino de Qwen/Qwen3-0.6B (596.049.920 parámetros) desarrollado por liangyue36 para una tarea muy concreta: convertir transcripciones crudas de reconocimiento de voz en texto escrito limpio. Elimina muletillas y repeticiones, resuelve autocorrecciones del hablante (conserva solo lo dicho tras la corrección), añade puntuación y preserva los términos en inglés dentro de dictados mixtos chino-inglés. Es el modelo de posprocesado de Utter, una aplicación de dictado en local para macOS.

El modelo no es un asistente general: fue entrenado con un único system prompt fijo y responde peor con instrucciones distintas. Su interés práctico está en el despliegue local de baja latencia (unos 0,2 s por frase en un M1 Pro) y en el tamaño reducido, que permite ejecutarlo con llama.cpp en hardware de consumo. La distribución publicada es únicamente la cuantización Q8_0 en GGUF; el autor descartó Q4_0 por degradar la preservación de entidades por debajo del umbral que se fijó.

La relevancia actual es doble: por un lado, muestra cómo un modelo de 0,6B puede resolver con calidad medible una tarea de normalización de texto que muchos flujos de dictado abordan con modelos mucho mayores; por otro, documenta de forma inusualmente detallada el proceso de evaluación, la selección de la cuantización y las comprobaciones de privacidad previas a la publicación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B); sin datos específicos de capas o dimensiones en la información disponible |
| Parámetros totales | 596.049.920 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Solo Q8_0 publicada en GGUF; Q4_0 evaluada y descartada (similitud 0,948, preservación de entidades 96,6 %) |
| Idiomas soportados | Chino (zh) e inglés (en); entrenado con dictados en chino con términos técnicos en inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 1,3 GB); el ajuste se realizó en bf16 sobre el modelo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B y se somete a un ajuste fino de todos los parámetros en bf16 sobre una única RTX 4090 (pico de 6,39 GiB), con `enable_thinking=False`, cálculo de la pérdida únicamente sobre la respuesta y tasa de aprendizaje 2e-5. No hay cambios arquitectónicos: la innovación está en el dataset y en el procedimiento de selección de checkpoint.

El conjunto de entrenamiento consta de 374 pares (texto de reconocimiento de voz → texto final conservado). 324 son dictados reales del autor, limpiados y con 4 filas censuradas manualmente; los 50 restantes son anclas sintéticas, 26 de ellas correcciones a mitad de frase. Los dictados reales no se publican, pero los ejemplos sintéticos están disponibles en el dataset `liangyue36/dictation-polish-synthetic`. Se aplicó parada temprana guiada por preservación de entidades: se conserva la época 1 porque la época 2, pese a una similitud ligeramente superior (0,8364), bajaba la preservación de entidades al 96,6 %.

## Capacidades

- Normalización de dictado: eliminación de muletillas, repeticiones y contenido previo a una autocorrección.
- Resolución de correcciones del tipo "diez, no, once" quedándose con el valor final.
- Puntuación automática del texto transcrito.
- Preservación de términos en inglés en dictados mixtos chino-inglés.
- Salida restringida al texto limpio: no responde preguntas ni añade explicaciones cuando se usa el prompt previsto.
- Ejecución local mediante llama.cpp y servidor compatible con la API de chat completions.
- No dispone de tool calling, modo de razonamiento, visión ni capacidades de agente según la información disponible.

## Casos de uso

- Dictado en local para macOS: integrado en Utter, recibe la transcripción del motor de voz y devuelve texto escrito listo para insertar; los 0,2 s por frase en un M1 Pro lo hacen viable en escritura continua.
- Posprocesado de subtítulos automáticos: limpiar transcripciones de reuniones o vídeos antes de publicarlas, eliminando titubeos y aplicando puntuación con un coste de cómputo mínimo.
- Entrada de texto por voz en editores y herramientas de notas: el modelo actúa como capa final del pipeline, de modo que el usuario ve texto legible en lugar de la salida cruda del ASR.
- Normalización de transcripciones técnicas bilingües: al conservar términos ingleses dentro de frases en chino, encaja en equipos que dictan documentación técnica con nombres de APIs, siglas y comandos.
- Preprocesado para pipelines de datos: limpiar grandes volúmenes de transcripciones antes de indexarlas o analizarlas, con una cuantización Q8_0 que mantiene el 100 % de preservación de entidades en la evaluación del autor.
- Pruebas de concepto de ASR en dispositivos de gama consumer: al caber en GGUF Q8_0 y ejecutarse con llama.cpp, sirve para validar flujos de dictado sin infraestructura GPU dedicada.
- Filtro de privacidad en aplicaciones de voz: el autor verificó que aperturas que invitan a dar datos personales se devuelven sin cambios, lo que reduce el riesgo de que el modelo genere números de teléfono o correos inexistentes en el texto final.

## Benchmarks y rendimiento

Evaluación sobre 40 dictados reservados (los 40 más recientes por fecha), decodificación greedy:

| Métrica | Qwen3-0.6B zero-shot | Este modelo (bf16) |
|---|---|---|
| Similitud de caracteres con el texto conservado | 0,073 | 0,836 |
| Entidades reconocidas por voz preservadas (59) | No medida | 100 % |
| Salidas mucho más largas que la entrada | 30 / 40 | 0 / 40 |

Prueba adicional con diez correcciones a mitad de frase no vistas: 7/10 superadas, frente a 1/10 antes de añadir las 26 anclas de corrección. La cuantización Q8_0 obtiene el mismo 7/10 en Apple Silicon. Frente a las salidas bf16, Q8_0 logra una similitud de 0,9975 (32/40 idénticas) y un 100 % de preservación de entidades.

## Requisitos de hardware

- VRAM estimada: el ajuste se hizo con un pico de 6,39 GiB en bf16; la inferencia con GGUF Q8_0 sobre un modelo de 0,6B requiere del orden de 0,7-1 GB de memoria, aunque la cifra exacta no está publicada.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor valida el funcionamiento en Apple Silicon (M1 Pro) y el entrenamiento en una RTX 4090.
- Cabe en GPU de consumo: sí, con amplio margen, incluidas GPUs de gama media y portátiles.
- Despliegue: llama.cpp mediante `llama-server` (comando documentado con `-hf`), con endpoint compatible con `/v1/chat/completions`. No se documentan integraciones con vLLM, TGI ni Ollama.
- Latencia: aproximadamente 0,2 s por frase en un M1 Pro. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B dictation polish | 596 M | No disponible | Normalización de dictado | Apache-2.0 | GGUF Q8_0 en Hugging Face |
| Qwen/Qwen3-0.6B (base) | 596 M | No disponible en la información | Modelo generalista | Apache-2.0 | Pesos completos en Hugging Face |
| Conjunto sintético de entrenamiento del ajuste de 1,7B | No aplica | No aplica | Datos, no modelo | No disponible | Dataset público |

No se dispone de datos de benchmarks de modelos alternativos de normalización de dictado en la información proporcionada, por lo que la comparación cuantitativa se limita al modelo base.

## Limitaciones y advertencias

- Entrenado con los dictados de una sola persona en chino con términos técnicos en inglés; otros dominios y acentos no se han probado.
- Las correcciones expresadas como "X 不对是 Y" fallan en 3 de cada 10 casos de prueba.
- Los dictados de más de unos 300 caracteres deben cortarse previamente en las pausas; Utter lo hace, pero el modelo por sí solo no lo gestiona.
- En una prueba, una entrada que terminaba a mitad de frase recibió un número de relleno (`1234567890`) al final.
- El modelo está atado a un system prompt fijo: otras instrucciones dan resultados notablemente peores, lo que limita su reutilización fuera del caso previsto.
- No se han publicado evaluaciones de sesgo; al ser un ajuste sobre Qwen3-0.6B, hereda los sesgos del modelo base.
- Riesgo de alucinación acotado por la tarea, pero documentado en el caso del número de relleno; conviene validar la salida en flujos sensibles.
- Solo se publica Q8_0; no hay versión bf16 ni cuantizaciones menores disponibles en el repo.
- Licencia Apache-2.0, que permite uso comercial, pero sin garantías del autor sobre el rendimiento fuera del dominio evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liangyue36/qwen3-0.6b-dictation-polish-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset sintético: https://huggingface.co/datasets/liangyue36/dictation-polish-synthetic
- Aplicación Utter: https://github.com/cassieliang6709/utter
- System prompt del modelo: `system_prompt.txt` en el repositorio de Hugging Face
