# nassimjp/gemma-4-E2B-it-pashto

## Resumen

`nassimjp/gemma-4-E2B-it-pashto` es un ajuste fino (fine-tuning) del modelo Gemma 4 E2B instructivo, desarrollado por el usuario nassimjp y publicado en Hugging Face. El modelo parte de la base cuantizada en 4 bits de Unsloth (`unsloth/gemma-4-e2b-it-unsloth-bnb-4bit`) y está orientado a tareas de conversación y generación de texto en pastún (پښتو), aunque la model card declara únicamente el inglés como idioma oficial. Se distribuye bajo licencia Apache 2.0.

El modelo resuelve la necesidad de contar con un asistente conversacional que comprenda y genere pastún, un idioma con escasa representación en los grandes modelos fundacionales. Al derivar de Gemma 4 E2B, hereda la arquitectura multimodal de la familia (pipeline `image-text-to-text`) y una ventana de contexto propia de la serie E2B. El repositorio ocupa 10,3 GB y contiene 5.123.178.051 parámetros en formato safetensors.

Es relevante ahora porque demuestra el patrón de especialización lingüística mediante fine-tuning eficiente con Unsloth y TRL, que permite adaptar modelos multimodales a idiomas de bajos recursos con coste reducido. No obstante, la información publicada por el autor es mínima: no se detallan datos de entrenamiento, hiperparámetros ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, variante E2B); detalles específicos no disponibles |
| Parametros totales | 5.123.178.051 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base ajustada sobre una versión cuantizada en 4 bits (bnb-4bit); el repo publica safetensors. Otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (declarado); pastún (پښتو) como objetivo del ajuste, no declarado formalmente en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `unsloth/gemma-4-e2b-it-unsloth-bnb-4bit`, una versión del Gemma 4 E2B instructivo cuantizada en 4 bits con Unsloth. La arquitectura subyacente pertenece a la familia Gemma 4 en su variante E2B, de tipo transformer multimodal con entrada de imagen y texto (pipeline `image-text-to-text`). Los detalles concretos sobre atención, número de capas, dimensión oculta o mecanismos de atención lineal no están disponibles en la información proporcionada.

El entrenamiento se realizó con Unsloth y la librería TRL de Hugging Face, según indica el autor, logrando un entrenamiento «2x más rápido». No se especifican el número de tokens de entrenamiento, la composición del dataset, si se aplicaron técnicas de RLHF o DPO, ni los hiperparámetros utilizados. Tampoco se documenta si el ajuste preservó las capacidades multimodales originales o se centró exclusivamente en texto.

## Capacidades

- Generación de texto conversacional en pastún e inglés, heredada del ajuste sobre Gemma 4 E2B instructivo.
- Procesamiento de entrada imagen-texto según el pipeline declarado (`image-text-to-text`), aunque no se documenta si el ajuste conserva esta capacidad.
- Razonamiento y respuesta a instrucciones propias de un modelo instructivo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: orientadas a pastún e inglés; el resto de idiomas no está documentado.
- Modo de razonamiento explícito (etiquetas think), visión o audio: no disponible.

## Casos de uso

- Asistente conversacional en pastún: el modelo puede gestionar diálogos multi-turno en pastún para usuarios de Afganistán y la diáspora, aprovechando el ajuste específico sobre un modelo instructivo.
- Traducción pastún-inglés: uso como motor de traducción en aplicaciones de documentación, prensa o atención al ciudadano, con la salvedad de que la calidad no está evaluada públicamente.
- Atención al cliente localizada: despliegue en centros de contacto que atiendan a hablantes de pastún, con el modelo como primera línea de respuesta y escalado a agentes humanos.
- Generación de contenido educativo: creación de materiales de estudio, resúmenes y ejercicios en pastún para plataformas de aprendizaje.
- Procesamiento de documentos con imágenes: al heredar el pipeline image-text-to-text, podría emplearse para extraer y describir información de capturas o formularios, siempre que el ajuste no haya degradado la capacidad visual.
- Investigación lingüística: base para experimentos de adaptación de modelos multimodales a idiomas de bajos recursos, comparando el efecto del fine-tuning con Unsloth frente al modelo original.
- Prototipado rápido: al ser un modelo de 5,1 mil millones de parámetros y licencia Apache 2.0, sirve para validar productos en pastún antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 5,1 mil millones de parámetros, en fp16 requiere aproximadamente 10-11 GB de VRAM; en cuantización de 8 bits, unos 5-6 GB; en 4 bits, unos 3-4 GB. Estas cifras son estimaciones basadas en el tamaño y no proceden de la model card.
- GPU recomendadas: A100, H100 o L40S para despliegues de producción con mayor throughput; RTX 4090 o RTX 3090 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en fp16 (RTX 3060 12 GB, RTX 4070, RTX 4090) y en tarjetas de 8 GB si se emplean cuantizaciones de 4 u 8 bits.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (tag `text-generation-inference`), endpoints compatibles, y previsiblemente llama.cpp/Ollama mediante conversión a GGUF, aunque no está documentado por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| nassimjp/gemma-4-E2B-it-pashto | 5.123.178.051 | no disponible | Apache 2.0 | Ajuste en pastún sobre Gemma 4 E2B |
| unsloth/gemma-4-e2b-it-unsloth-bnb-4bit | no disponible en la información | no disponible | Apache 2.0 (heredada) | Modelo base cuantizado en 4 bits |
| Gemma 4 E2B instructivo (original) | familia E2B | no disponible | Apache 2.0 | Modelo fundacional multimodal de Google |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, por lo que se desconoce la cobertura dialectal y la calidad del pastún generado.
- Riesgo de alucinación: al ser un ajuste fino sobre un modelo instructivo, puede generar información incorrecta con aparente seguridad, especialmente en dominios especializados.
- El idioma declarado oficialmente es únicamente el inglés; el pastún es el objetivo del ajuste pero no está validado formalmente.
- No se han publicado evaluaciones de calidad, sesgos ni comparativas con el modelo base.
- El ajuste parte de una versión cuantizada en 4 bits, lo que puede introducir pérdida de precisión respecto al modelo original en fp16.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las obligaciones de atribución y las condiciones de la licencia del modelo base Gemma.
- El repositorio tiene solo 49 descargas y 0 likes, lo que indica escasa validación por parte de la comunidad.
- No se documenta si las capacidades multimodales del modelo original se conservan tras el ajuste.
- Para producción, se recomienda evaluar exhaustivamente en pastún antes de desplegar y considerar el modelo base como referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nassimjp/gemma-4-E2B-it-pashto
- Modelo base: https://huggingface.co/unsloth/gemma-4-e2b-it-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Librería TRL de Hugging Face: https://github.com/huggingface/trl
