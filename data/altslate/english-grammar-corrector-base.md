# altslate/english-grammar-corrector-base

## Resumen

`altslate/english-grammar-corrector-base` es un modelo de corrección gramatical del inglés (GEC, *grammatical error correction*) desarrollado por el usuario altslate y publicado en Hugging Face. Está construido sobre `google/flan-t5-base`, un transformer encoder-decoder de tipo T5 con unos 247,6 millones de parámetros, y se distribuye con licencia Apache-2.0, lo que permite uso comercial sin restricciones de tipo no comercial. El modelo se publica como un ajuste fino (fine-tune) del checkpoint base de Google y se orienta a la tarea de text2text generation con etiquetas de corrección gramatical.

Su rasgo diferencial es que ofrece dos modos explícitos de operación mediante prefijos en la entrada: `Fix grammar:` aplica ediciones mínimas conservando la redacción original, y `Make fluent:` reescribe la oración para que suene natural a un hablante nativo. Esta separación entre corrección conservadora y reescritura de fluidez es poco habitual en los modelos GEC disponibles y resulta útil para pipelines donde se quiere controlar cuánto se altera el texto.

El modelo es relevante porque combina un tamaño moderado (apto para GPU de consumo), una licencia permisiva y unos resultados competitivos en precisión frente a alternativas más grandes o con licencias restrictivas como CC BY-NC-SA o CC BY-NC. El autor reporta métricas en CoNLL-2014 (F0.5 de 0.524) y JFLEG (GLEU de 0.612), entrenándose exclusivamente con datos de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5, base de google/flan-t5-base) |
| Parametros totales | 247.577.856 (~250M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta ~160 tokens por oración (según limitaciones del autor); ventana de entrada del T5 base: 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantización estándar de transformers, no se documentan formatos concretos) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1.0 GB |
| Modelo base | google/flan-t5-base |
| Pipeline | text2text-generation |
| Fecha de creacion | 2026-12-15 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura T5 (Text-to-Text Transfer Transformer) en su variante base de FLAN-T5, un encoder-decoder con mecanismo de atención estándar y entrenamiento multitarea previo de Google. El ajuste fino se realizó en tres fases documentadas por el autor: primero un SFT con 1 millón de pares de C4_200M (Google, CC BY 4.0) más un 10% de oraciones sin cambios; después una fase de destilación con aproximadamente 96.000 correcciones mínimas y 57.000 correcciones de fluidez generadas por el modelo Ornith-1.5-35B-A3B (MIT) sobre oraciones de estilo aprendiz, fuentes ruidosas de C4_200M y oraciones limpias (para enseñar al modelo a no tocar texto correcto); y finalmente un ajuste fino conjunto de ambos modos.

El autor señala que el modelo nunca fue entrenado con JFLEG, W&I+LOCNESS, CoNLL, NUCLE ni Lang-8, lo que refuerza la validez de las métricas de evaluación reportadas. También documenta dos hallazgos negativos de la destilación: la destilación on-policy desde los dos expertos de modo único no aportó mejora (el modelo conjunto ya igualaba a ambos), y entrenar con corrupciones de estilo aprendiz usando la oración original como objetivo empeoró el resultado. No se menciona uso de RLHF ni DPO.

## Capacidades

- Corrección gramatical del inglés en dos modos: `Fix grammar:` (ediciones mínimas) y `Make fluent:` (reescritura para fluidez nativa).
- Generación de texto text2text mediante la interfaz estándar de T5 (encoder-decoder).
- Detección y corrección de errores de aprendices de inglés y de texto web.
- Capacidad de dejar intactas oraciones ya correctas (entrenado con oraciones limpias como objetivo).
- Decodificación con beam search (el ejemplo del autor usa `num_beams=4`, `max_new_tokens=256`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no; solo inglés.

## Casos de uso

- Corrección de textos de estudiantes de inglés: el modelo está específicamente ajustado con errores de estilo aprendiz, por lo que puede integrarse en plataformas de aprendizaje de idiomas para señalar y corregir errores gramaticales en redacciones, con el modo `Fix grammar:` para mantener la redacción del alumno.
- Limpieza de contenido generado por usuarios en foros y comentarios: el modo `Fix grammar:` corrige errores sin reescribir el estilo, adecuado para preprocesar texto antes de indexarlo o analizarlo.
- Normalización de texto web ruidoso: entrenado con fuentes ruidosas de C4_200M, puede usarse para limpiar titulares, descripciones de productos o metadatos antes de alimentar otros modelos.
- Reescritura para fluidez en herramientas de edición: el modo `Make fluent:` sirve para sugerir versiones más naturales de frases en asistentes de escritura, con la advertencia de que puede reescribir más de lo deseado.
- Filtrado de calidad en pipelines de datos: al poder dejar intactas oraciones correctas, puede emplearse como paso de verificación para descartar o marcar texto con errores gramaticales en conjuntos de entrenamiento.
- Corrección por lotes en entornos con recursos limitados: con ~250M de parámetros y licencia Apache-2.0, es viable desplegarlo en GPU de consumo o incluso CPU para procesar grandes volúmenes de oraciones cortas (hasta ~160 tokens) sin coste de licencia.
- Integración en correctores de correo o documentación técnica: para revisar frases sueltas en inglés antes de enviar, con control del grado de intervención mediante el prefijo de modo.

## Benchmarks y rendimiento

El autor publica resultados en dos conjuntos de test retenidos (nunca usados en entrenamiento ni ajuste), con una única ejecución:

| Modelo | Licencia | JFLEG test GLEU | CoNLL-2014 test P / R / F0.5 |
|---|---|---|---|
| **Este modelo** | Apache-2.0 | .612 | .634 / .310 / **.524** |
| vennify/t5-base-grammar-correction | CC BY-NC-SA | **.665** | .608 / .301 / .505 |
| arsentev-ai/t5-alternative-grammar-correction (783M) | MIT | .587 | .544 / .428 / .516 |
| grammarly/coedit-large (770M) | CC BY-NC | .593 | .491 / .412 / .473 |
| visheratin/t5-efficient-mini-grammar-correction | MIT | .576 | .522 / .358 / .478 |

Notas metodológicas del autor: CoNLL-2014 se puntúa con ERRANT F0.5 frente al M2 oficial de dos anotadores; JFLEG se puntúa con GLEU frente a 4 referencias (la línea base de copiar la entrada obtiene .402). El modelo usó `Fix grammar:` para CoNLL y `Make fluent:` para JFLEG, con los modos elegidos en los conjuntos de desarrollo (BEA-2019 dev, JFLEG dev). Los ficheros de test están tokenizados con PTB y todos los modelos se puntuaron con entrada detokenizada y salida re-tokenizada, o con entrada cruda si puntuaba mejor.

El autor destaca que el modelo prioriza precisión sobre recall: detecta aproximadamente dos tercios menos de errores anotados en CoNLL que la alternativa de 783M, pero cuando edita, la edición suele ser correcta (.634 de precisión frente a .544). También advierte que vennify obtiene mejor GLEU en JFLEG, aunque sugiere que JFLEG pudo formar parte de sus datos de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): en torno a 1 GB para los pesos (~250M parámetros × 4 bytes), más overhead de activaciones; en fp16/bf16 aproximadamente 0,5 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; funciona en RTX 3060, RTX 4090, A100, H100, T4, etc. El modelo es pequeño y no requiere GPUs de datacenter.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para cargas por lotes moderadas.
- Opciones de despliegue: la model card muestra uso con `transformers` (`AutoModelForSeq2SeqLM`, `AutoTokenizer`). No se documentan explícitamente vLLM, llama.cpp, Ollama ni TGI; al ser un T5 en safetensors, es compatible con frameworks de inferencia estándar de transformers, pero no hay confirmación del autor sobre esos motores concretos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Licencia | JFLEG GLEU | CoNLL F0.5 | Disponibilidad |
|---|---|---|---|---|---|
| **altslate/english-grammar-corrector-base** | ~250M | Apache-2.0 | .612 | .524 | Hugging Face |
| vennify/t5-base-grammar-correction | ~250M (T5 base) | CC BY-NC-SA | .665 | .505 | Hugging Face |
| arsentev-ai/t5-alternative-grammar-correction | ~783M | MIT | .587 | .516 | Hugging Face |
| grammarly/coedit-large | ~770M | CC BY-NC | .593 | .473 | Hugging Face |
| visheratin/t5-efficient-mini-grammar-correction | no disponible | MIT | .576 | .478 | Hugging Face |

Diferencias clave: este modelo es el único de la comparativa con licencia Apache-2.0 (plenamente comercial), frente a las restricciones no comerciales de vennify (CC BY-NC-SA) y grammarly (CC BY-NC). En CoNLL-2014 obtiene el mejor F0.5 (.524) y la mejor precisión (.634) de la tabla, aunque su recall (.310) es el más bajo. En JFLEG queda por detrás de vennify (.612 frente a .665), pero por delante de las alternativas más grandes (arsentev y grammarly). Frente a arsentev (783M, tres veces más grande), este modelo es más preciso pero detecta menos errores.

## Limitaciones y advertencias

- Solo inglés y una oración cada vez, con un límite práctico de unos 160 tokens; no está pensado para documentos largos ni para corrección a nivel de párrafo.
- Ajustado a errores de aprendices y texto web; puede no generalizar bien a otros dominios o registros muy formales.
- El modo `Make fluent:` puede reescribir más de lo que el usuario desea, alterando el estilo original.
- Puede pasar por alto errores, especialmente en oraciones largas o inusuales; el recall en CoNLL-2014 es bajo (.310).
- Riesgo de alucinación no evaluado explícitamente en la información disponible; al ser un modelo de reescritura, conviene revisar las salidas en contextos sensibles.
- Licencia Apache-2.0: permite uso comercial sin restricciones de tipo no comercial, pero se recomienda revisar las condiciones de los datos de entrenamiento derivados (C4_200M con CC BY 4.0 y ODC-BY) y del modelo base (flan-t5-base, Apache-2.0).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni validación independiente de las métricas reportadas.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a entradas adversarias.

## Enlaces

- Hugging Face: https://huggingface.co/altslate/english-grammar-corrector-base
- Modelo base: https://huggingface.co/google/flan-t5-base
- Dataset C4_200M (referenciado en el entrenamiento): https://huggingface.co/datasets/liweili/c4_200m
- Modelo Ornith-1.5-35B-A3B (destilación, MIT): no se proporciona enlace en la información disponible
- Repositorio de benchmarks ERRANT (CoNLL-2014): no se proporciona enlace en la información disponible
- Modelo comparable vennify/t5-base-grammar-correction: https://huggingface.co/vennify/t5-base-grammar-correction
- Modelo comparable grammarly/coedit-large: https://huggingface.co/grammarly/coedit-large
