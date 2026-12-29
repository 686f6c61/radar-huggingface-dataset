# cyttic/exp44-crnn-mishneh-ft-selftrain-f1-seed44

## Resumen

`cyttic/exp44-crnn-mishneh-ft-selftrain-f1-seed44` es un modelo de reconocimiento de texto manuscrito (HTR) basado en una red neuronal recurrente convolucional (CRNN) con decodificación CTC, publicado por el autor `cyttic` en Hugging Face. Se trata de un fine-tuning del modelo `cyttic/exp44-crnn-mishneh-pre-k2-f1-seed44` (seed 44, fold 1) orientado a la transcripción de líneas de un manuscrito hebreo sefardí del siglo XV: el *Mishneh Torah* conservado en la British Library (Or. 10037).

El modelo forma parte del experimento `exp44`, que evalúa un método de autoentrenamiento sobre páginas no etiquetadas: se parte de 153 líneas transcritas de 2 páginas y se añaden 265 líneas de otras páginas cuyas etiquetas fueron generadas por el propio modelo de 2 páginas. El resultado es un lector CRNN-CTC que alcanza un CER de 0,0365 y un WER de 0,1714 en las páginas de desarrollo (2 páginas, 152 líneas, decodificación greedy).

Su relevancia es acotada pero útil para la comunidad de humanidades digitales: demuestra que el autoetrenamiento con pseudoetiquetas permite adaptar un lector HTR a un manuscrito concreto con muy pocas líneas transcritas manualmente. No es un modelo de propósito general, sino un artefacto de investigación especializado en un único manuscrito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre escritura hebrea sefardi) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CRNN con salida CTC, una arquitectura clásica en HTR: las capas convolucionales extraen características de la imagen de la línea manuscrita y las capas recurrentes modelan la secuencia antes de decodificar caracteres con CTC. El checkpoint indicado en la model card corresponde al fine-tuning desde `cyttic/exp44-crnn-mishneh-pre-k2-f1-seed44`, con semilla 44 y fold 1.

El entrenamiento combina 153 líneas transcritas manualmente de 2 páginas con 265 líneas de otras páginas cuyas etiquetas fueron producidas por el modelo entrenado con esas 2 páginas (autoetrenamiento). Las transcripciones provienen del grupo de hebreo de la HTR Winter School 2025 (liderado por Bianca Plattner, repositorio `HTR-School-Vienna/2025-hebrew`, CC BY-SA 4.0) y las imágenes del proyecto Ktiv (British Library / National Library of Israel). No se publican en el repositorio ni las imágenes de línea ni los conjuntos sintéticos. No hay información sobre RLHF, DPO ni datos adicionales de preentrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea sobre escritura hebrea sefardí del siglo XV.
- Transcripción con decodificación CTC greedy; el CER reportado en desarrollo es 0,0365 y el WER 0,1714.
- Especialización en un único manuscrito: *Mishneh Torah*, British Library Or. 10037.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües declaradas ni modo de razonamiento.
- No procesa audio ni vídeo; la entrada es una imagen de línea.

## Casos de uso

- Transcripción asistida de manuscritos hebreos: el modelo convierte imágenes de línea en texto con un CER bajo (0,0365 en desarrollo), lo que permite generar borradores de transcripción revisables por paleógrafos.
- Investigación en autoetrenamiento para HTR: sirve como referencia reproducible (semilla 44, fold 1) para comparar métodos de pseudoetiquetado con muy pocos datos anotados.
- Digitalización de fondos de la British Library o la National Library of Israel: puede aplicarse a páginas del mismo códice Or. 10037 para acelerar la catalogación.
- Evaluación de pipelines HTR: útil como baseline especializado frente a lectores genéricos en un dominio concreto de escritura sefardí.
- Generación de datos de entrenamiento: sus salidas pueden usarse como pseudoetiquetas para iterar el autoetrenamiento sobre más páginas del manuscrito.
- Docencia y formación en humanidades digitales: ejemplo práctico de fine-tuning CRNN-CTC con datos escasos para cursos de HTR.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,0365 | Desarrollo (2 paginas, 152 lineas, greedy) |
| WER | 0,1714 | Desarrollo (2 paginas, 152 lineas, greedy) |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de las metricas de desarrollo anteriores.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; con 5,33 M de parametros el modelo es muy pequeno y cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no disponibles; por tamano, cualquier GPU con al menos unos pocos GB de VRAM es suficiente, incluida una RTX 4090 o GPUs integradas.
- Cabe en GPU consumer: si, por el reducido numero de parametros.
- Opciones de despliegue: no disponibles; al ser un CRNN-CTC con pesos safetensors, requerira el codigo de inferencia del autor (no publicado en la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp44-crnn-mishneh-ft-selftrain-f1-seed44 | 5,33 M | no disponible | CER 0,0365 / WER 0,1714 en desarrollo | MIT | Hugging Face |
| cyttic/exp44-crnn-mishneh-pre-k2-f1-seed44 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Lectores HTR genericos (p. ej. Kraken, Transkribus) | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos comparativos suficientes en la informacion proporcionada para una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- El modelo esta especializado en un unico manuscrito (Mishneh Torah, Or. 10037); su rendimiento fuera de ese codice no esta documentado.
- Las imagenes de linea y los conjuntos sinteticos no se publican, por lo que no es posible reproducir el entrenamiento ni verificar el dominio exacto de aplicacion.
- No se declaran sesgos conocidos, pero al entrenarse con un corpus muy pequeno (153 lineas manuales + 265 pseudoetiquetadas) puede sobreajustar a la mano y estilo del escriba.
- Riesgo de alucinacion en la transcripcion: los errores de CTC pueden producir caracteres plausibles pero incorrectos, especialmente en abreviaturas o palabras raras.
- No se especifican idiomas soportados; se asume hebreo sefardi, pero no hay confirmacion explicita.
- Licencia MIT para el modelo, pero las transcripciones de origen son CC BY-SA 4.0 y las imagenes pertenecen a la British Library / National Library of Israel, con posibles restricciones adicionales de uso.
- No hay codigo de inferencia ni pipeline declarado en el Hub, lo que dificulta el despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-selftrain-f1-seed44
- Modelo base: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k2-f1-seed44
- Repositorio de transcripciones (HTR Winter School 2025, grupo hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto Ktiv (imagenes): no disponible como enlace directo en la informacion proporcionada
