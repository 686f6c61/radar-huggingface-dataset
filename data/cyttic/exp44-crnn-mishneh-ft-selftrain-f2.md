# cyttic/exp44-crnn-mishneh-ft-selftrain-f2

## Resumen

`cyttic/exp44-crnn-mishneh-ft-selftrain-f2` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) basado en una arquitectura CRNN con decodificación CTC, desarrollado por el usuario `cyttic` como parte de una serie experimental denominada `exp44`. No es un modelo de lenguaje generativo, sino un lector de líneas de manuscrito que transcribe imágenes de texto hebreo manuscrito a caracteres.

Se trata de un ajuste fino (*finetune*) realizado a partir de `cyttic/exp44-crnn-mishneh-pre-k2-f2` con semilla 42 y fold 2, entrenado con 153 líneas transcritas de 2 páginas del manuscrito *Mishneh Torah* (British Library, Or. 10037, siglo XV, escritura sefardí) junto con 258 líneas adicionales de otras páginas cuyas etiquetas fueron generadas por el propio modelo de 2 páginas (método de autoentrenamiento con páginas no etiquetadas).

Su relevancia es acotada y de nicho: documenta un experimento reproducible de autoentrenamiento para HTR en escritura hebrea, con un CER de 0,0304 y un WER de 0,1385 en páginas de desarrollo en modo greedy. El modelo tiene 5.329.926 parámetros y pesos en formato safetensors bajo licencia MIT, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de transcripcion de lineas, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (manuscrito en hebreo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, un diseño estándar en reconocimiento de texto manuscrito a nivel de línea: capas convolucionales extraen características de la imagen de la línea y una parte recurrente modela la secuencia antes de que la capa CTC produzca la alineación entre tramas y caracteres sin necesidad de transcripción a nivel de carácter. El modelo parte de `cyttic/exp44-crnn-mishneh-pre-k2-f2` y se ajusta con semilla 42 en el fold 2.

El entrenamiento sigue el método de páginas no etiquetadas de `exp44` (run `b_f2_ft_s42`): se combinan 153 líneas transcritas manualmente de 2 páginas con 258 etiquetas generadas automáticamente por el modelo de 2 páginas sobre otras páginas. No se indica el número de tokens ni si hubo RLHF o DPO (no aplica en un modelo HTR). Las imágenes de líneas y los conjuntos sintéticos no se publican en el repositorio.

## Capacidades

- Transcripción de líneas de manuscrito hebreo (escritura sefardí del siglo XV) a texto.
- Lectura automática de texto manuscrito (HTR) mediante decodificación CTC.
- Autoentrenamiento con etiquetas pseudo-generadas por un modelo previo de 2 páginas.
- Evaluación con métricas CER y WER (CER 0,0304; WER 0,1385 en páginas de desarrollo, decodificación greedy).
- No consta soporte de tool calling, agentes, razonamiento multi-paso ni generación de texto libre.
- No consta soporte multilingüe más allá del manuscrito hebreo objetivo.
- No consta modo *thinking* ni capacidades de visión fuera de la lectura de la imagen de línea.

## Casos de uso

- Digitalización de manuscritos hebreos históricos: transcripción automática de líneas del *Mishneh Torah* y otros textos sefardíes con escritura similar para acelerar la creación de ediciones digitales.
- Proyectos de humanidades digitales: generación de transcripciones preliminares que luego revisan paleógrafos, reduciendo el tiempo de etiquetado manual.
- Autoentrenamiento semisupervisado en HTR: servir como referencia reproducible del método de páginas no etiquetadas de `exp44`, comparando el efecto de las etiquetas pseudo-generadas frente a un modelo base.
- Evaluación de calidad de OCR/HTR en colecciones patrimoniales: medir CER y WER por página para priorizar qué folios necesitan transcripción manual.
- Punto de partida para ajustes finos adicionales: reutilizar los pesos como modelo preentrenado en experimentos con otros manuscritos o folds (semilla y fold distintos).
- Integración en pipelines de catalogación: procesar lotes de imágenes de líneas y exportar texto plano o TEI para bases de datos bibliográficas.
- Investigación en reconocimiento de escrituras históricas: comparar CRNN-CTC con modelos transformer o híbridos en un corpus pequeño y con fuentes de imagen restringidas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,0304 | 2 páginas de desarrollo (152 líneas, decodificación greedy) |
| WER | 0,1385 | 2 páginas de desarrollo (152 líneas, decodificación greedy) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que el modelo es de reconocimiento de texto manuscrito y no de lenguaje general. No hay comparativa numérica con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 5,3 millones de parámetros es un modelo muy pequeño que cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer (RTX 3060, RTX 4090, etc.) o incluso inferencia en CPU debería ser suficiente.
- Cabe en GPUs consumer: sí, previsiblemente en toda la gama actual por su reducido número de parámetros.
- Opciones de despliegue: no disponible; el formato es safetensors y no se publican scripts de inferencia, por lo que probablemente requiere el código de entrenamiento/inferencia del repositorio `cyttic/exp44-crnn-mishneh-pre-k2-f2`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp44-crnn-mishneh-ft-selftrain-f2 | 5.329.926 | no disponible | CER 0,0304 / WER 0,1385 (dev, greedy) | MIT | Hugging Face |
| cyttic/exp44-crnn-mishneh-pre-k2-f2 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Modelos HTR generales (p. ej. Kraken, Transkribus) | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay suficientes datos en la información proporcionada para una comparativa cuantitativa con alternativas; la única referencia directa es el modelo preentrenado del que deriva.

## Limitaciones y advertencias

- Entrenado con un corpus muy pequeño (153 líneas transcritas más 258 pseudo-etiquetas); el rendimiento está medido sobre las mismas 2 páginas de desarrollo, por lo que puede no generalizar bien a otras páginas o escribas.
- La evaluación es en modo greedy y sobre un conjunto de desarrollo de 152 líneas, no sobre un conjunto de test independiente.
- No se publican las imágenes de líneas ni los conjuntos sintéticos, lo que dificulta la reproducibilidad completa del experimento.
- Depende del modelo previo `cyttic/exp44-crnn-mishneh-pre-k2-f2` y de las etiquetas generadas por el modelo de 2 páginas; errores de esas etiquetas pueden propagarse al ajuste fino.
- No consta capacidad multilingüe ni uso fuera de manuscritos en hebreo de características similares.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar los términos de las transcripciones de origen (CC BY-SA 4.0 del HTR Winter School 2025, grupo de hebreo) y de las imágenes del proyecto Ktiv (British Library / National Library of Israel).
- Riesgo de alucinación de lecturas: como todo modelo HTR, puede producir transcripciones plausibles pero incorrectas en zonas degradadas o abreviaturas, por lo que requiere revisión humana en producción.
- Con 0 descargas y 0 likes en Hugging Face, no hay evidencia pública de uso ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-selftrain-f2
- Repositorio de transcripciones HTR Winter School 2025 (hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Modelo previo: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k2-f2
- Proyecto Ktiv (imágenes, British Library / National Library of Israel): no disponible como enlace específico en la información proporcionada.
