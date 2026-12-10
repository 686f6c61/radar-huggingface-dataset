# MoneyDuck/sleighreader-plus

## Resumen

sleighreader-plus es un adaptador LoRA para el modelo de OCR datalab-to/chandra-ocr-2, desarrollado por el usuario MoneyDuck (Team 3) en el contexto del BDS Christmas Hackathon de diciembre de 2026. Su proposito es transcribir fotografias de cartas manuscritas sinteticas, ampliando el trabajo previo del adaptador Chriz94/sleighreader con una ronda adicional de entrenamiento centrada en escrituras no latinas.

El adaptador mantiene la misma forma LoRA que su predecesor (rango 16, alpha 32) y anade 485 cartas sinteticas en hebreo, coreano, tailandes, griego y arabe generadas con el generador publico CNielsen94/synthetic-handwriting, ademas de 500 cartas de replay del propio hackathon. El entrenamiento consistio en una sola pasada de 184 pasos con tasa de aprendizaje 6e-5 sobre una unica GPU NVIDIA L4.

Es relevante como ejemplo de especializacion ligera sobre un modelo OCR base mediante PEFT: el repositorio ocupa apenas 0,1 GB y mejora el character error rate en los cinco sistemas de escritura adicionales (de 0,1305 a 0,1164) y en el conjunto global de cartas (de 0,0447 a 0,0410) sobre 299 cartas sinteticas reservadas para evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (base: chandra-ocr-2) |
| Parametros totales | no disponible (adaptador LoRA; rango 16, alpha 32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Entrenado para hebreo, coreano, tailandes, griego y arabe (manuscrito); idiomas del modelo base no disponibles |
| Licencia | OpenRAIL-M modificada (AI Pubs Open RAIL-M), con restricciones de uso del parrafo 5 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre chandra-ocr-2, un modelo OCR del que no se detallan en la informacion disponible ni la arquitectura interna, ni el numero de parametros, ni la ventana de contexto. El adaptador en si es un LoRA de rango 16 y alpha 32, cargable con la libreria PEFT mediante `PeftModel.from_pretrained` o fusionable con `merge_and_unload()` para servirlo con vLLM.

El entrenamiento partio del adaptador Chriz94/sleighreader y anadio 485 cartas sinteticas en hebreo, coreano, tailandes, griego y arabe, cada una vista dos veces (una de ellas como vista en gris de alto contraste), mas 500 cartas liberadas por el hackathon como replay. Se realizo una unica pasada de 184 pasos con tasa de aprendizaje 6e-5 sobre una NVIDIA L4. El prompt de inferencia es fijo: "Transcribe this handwritten letter exactly as written, line by line. Keep the writer's own spelling and punctuation, even when it is wrong. Leave out crossed-out words. Output only the text.", con imagenes redimensionadas para caber en 1600 x 1600.

## Capacidades

- Transcripcion OCR de cartas manuscritas fotografias, linea a linea.
- Preservacion de la ortografia y puntuacion original del autor, incluso si son incorrectas.
- Omision de palabras tachadas en la transcripcion.
- Cobertura de escritura manuscrita en hebreo, coreano, tailandes, griego y arabe (ampliacion respecto al adaptador predecesor).
- Salida de solo texto, sin formato adicional.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento.

## Casos de uso

- Digitalizacion de archivos historicos manuscritos: el adaptador transcribe cartas fotografias conservando la ortografia original, util para proyectos de humanidades digitales que necesitan fidelidad al texto fuente.
- Procesamiento de correspondencia multilingue: al cubrir hebreo, coreano, tailandes, griego y arabe, permite lotes de cartas en varios sistemas de escritura con un unico modelo y prompt.
- Pipelines de ingestion documental con vLLM: tras `merge_and_unload()`, el adaptador puede servirse en vLLM para procesar volumenes de imagenes de cartas con latencia de servidor.
- Investigacion en OCR manuscrito: sirve como punto de partida reproducible (LoRA r16/alpha32) para experimentar con datos sinteticos generados por CNielsen94/synthetic-handwriting.
- Prototipos de bajo coste: el repositorio de 0,1 GB y el entrenamiento en una sola L4 lo hacen adecuado para equipos con recursos limitados que quieran adaptar OCR a dominios concretos.
- Limpieza de transcripciones con tachones: la instruccion de omitir palabras tachadas resulta util en documentos borrador o epistolares donde el autor corrige sobre la marcha.

## Benchmarks y rendimiento

Resultados sobre 299 cartas sinteticas reservadas (character error rate, menor es mejor):

| Conjunto evaluado | sleighreader | sleighreader-plus |
|---|---|---|
| Cinco sistemas de escritura adicionales | 0,1305 | 0,1164 |
| Todas las cartas | 0,0447 | 0,0410 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base chandra-ocr-2, no documentado).
- GPU de entrenamiento utilizada: una NVIDIA L4 (184 pasos, una pasada).
- GPU recomendadas: no disponibles; el entrenamiento documentado empleo una L4.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: PEFT (`PeftModel.from_pretrained`) o fusion con `merge_and_unload()` y servicio con vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (cartas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sleighreader-plus | LoRA r16/alpha32 sobre chandra-ocr-2 | no disponible | 0,0410 global; 0,1164 cinco scripts | OpenRAIL-M modificada | Hugging Face |
| Chriz94/sleighreader | LoRA r16/alpha32 sobre chandra-ocr-2 | no disponible | 0,0447 global; 0,1305 cinco scripts | OpenRAIL-M (segun herencia) | Hugging Face |
| datalab-to/chandra-ocr-2 | no disponible | no disponible | no disponible | OpenRAIL-M modificada | Hugging Face |

## Limitaciones y advertencias

- Entrenado exclusivamente con cartas sinteticas; el rendimiento sobre manuscritos reales no esta validado en la informacion disponible.
- El conjunto de evaluacion tambien es sintetico (299 cartas), por lo que las cifras de CER pueden no trasladarse a documentos reales.
- La mejora en los cinco scripts adicionales es modesta (0,1305 a 0,1164); el CER sigue siendo alto en esos idiomas frente al 0,0410 global.
- Riesgo de alucinacion en la transcripcion: al ser un modelo generativo, puede inventar o alterar texto en imagenes de baja calidad.
- Depende de un prompt fijo y de imagenes redimensionadas a 1600 x 1600; desviarse de esa configuracion puede degradar resultados.
- Licencia OpenRAIL-M modificada con restricciones de uso basadas en el parrafo 5; es obligatorio revisar el fichero LICENSE antes de cualquier uso comercial.
- Es un derivado de chandra-ocr-2 y de sleighreader; los creditos deben mantenerse (Datalab y organizadores del hackathon).
- Sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MoneyDuck/sleighreader-plus
- Modelo base: https://huggingface.co/datalab-to/chandra-ocr-2
- Adaptador predecesor: https://huggingface.co/Chriz94/sleighreader
- Generador de manuscritos sinteticos: https://github.com/CNielsen94/synthetic-handwriting
