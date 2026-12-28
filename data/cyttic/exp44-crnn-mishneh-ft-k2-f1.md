# cyttic/exp44-crnn-mishneh-ft-k2-f1

## Resumen

exp44-crnn-mishneh-ft-k2-f1 es un modelo de reconocimiento automático de texto manuscrito (HTR, por sus siglas en inglés) desarrollado por el usuario cyttic en Hugging Face. Concretamente, es un lector CRNN (red neuronal convolucional recurrente) con decodificación CTC, ajustado (fine-tuned) a partir del checkpoint `cyttic/exp44-crnn-mishneh-pre-k2-f1` con la semilla 42 y sobre el pliegue (fold) 1. No es un modelo de lenguaje generativo, sino un modelo de visión especializado en transcribir líneas de manuscrito hebreo.

El modelo forma parte del experimento exp44, que evalúa el llamado "método de páginas sin etiquetar" (unlabelled-pages method) sobre un segundo manuscrito. El corpus de entrenamiento consta de 153 líneas transcritas procedentes de 2 páginas del *Mishneh Torah*, manuscrito conservado en la British Library de Londres (Or. 10037, siglo XV, escritura sefardí). Las transcripciones provienen del grupo de hebreo de la HTR Winter School 2025, liderado por Bianca Plattner.

Su relevancia es de nicho: se trata de una pieza de investigación en HTR para hebreo histórico, con un total de 5.329.926 parámetros y licencia MIT, publicada el 28 de diciembre de 2026 sin descargas ni likes registrados. Sirve como evidencia reproducible de un método de ajuste con datos muy escasos (2 páginas) y de su rendimiento en un pliegue concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con decodificación CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponible (entrenado sobre manuscrito hebreo del *Mishneh Torah*) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CRNN con decodificación CTC, una arquitectura clásica para reconocimiento de texto en imágenes: una parte convolucional extrae características de la imagen de la línea y una parte recurrente modela la secuencia, mientras que la capa CTC produce la transcripción sin necesidad de alineamiento carácter a carácter. Cuenta con 5.329.926 parámetros totales. No se dispone de información detallada sobre el número de capas, dimensiones de las características, unidades recurrentes ni sobre la composición exacta del conjunto sintético que acompaña a las líneas reales.

El ajuste se realizó a partir de `cyttic/exp44-crnn-mishneh-pre-k2-f1` con la semilla 42 y sobre el fold 1. Los datos de entrenamiento son 153 líneas transcritas correspondientes a 2 páginas del manuscrito *Mishneh Torah* de la British Library (Or. 10037, siglo XV, escritura sefardí). Las imágenes de línea y los conjuntos sintéticos no se publican junto al modelo. Las transcripciones proceden de la HTR Winter School 2025 (grupo de hebreo, dirigido por Bianca Plattner) y las imágenes del proyecto Ktiv (British Library / National Library of Israel). No se indica si se aplicó RLHF, DPO ni otra técnica de alineamiento, algo esperable en un modelo de HTR.

## Capacidades

- Transcripción automática de líneas de manuscrito hebreo mediante decodificación CTC.
- Reconocimiento de escritura sefardí del siglo XV sobre el manuscrito *Mishneh Torah*.
- Ajuste fino con muy pocos datos (153 líneas de 2 páginas), lo que sugiere utilidad como demostración de transferencia con escaso etiquetado.
- No dispone de generación de texto libre, razonamiento, código ni matemáticas.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agentes ni de razonamiento multi-paso.
- No se documentan capacidades multilingües ni de visión general fuera del reconocimiento de líneas.
- No se documenta capacidad especial alguna (modo de pensamiento, audio, etc.).

## Casos de uso

- Transcripción asistida de manuscritos hebreos: el modelo puede procesar imágenes de líneas del *Mishneh Torah* y producir transcripciones con un CER de 0,0446 y un WER de 0,2147 en las 2 páginas de desarrollo, útiles como borrador para revisión humana.
- Investigación en HTR con datos escasos: sirve para reproducir el experimento exp44 (método de páginas sin etiquetar) en un fold concreto (fold 1, semilla 42) y comparar resultados con el checkpoint pre-entrenado.
- Generación de transcripciones de referencia para proyectos de humanidades digitales: su salida puede usarse como punto de partida en la catalogación del fondo Or. 10037 de la British Library.
- Evaluación de pipelines CTC para hebreo histórico: el CER y el WER publicados permiten comparar variantes de arquitectura o de preprocesado de imagen en el mismo conjunto de desarrollo.
- Estudio de transferencia entre manuscritos: al estar ajustado a partir de un modelo previo (`pre-k2-f1`), permite analizar cómo evoluciona el rendimiento al pasar a un segundo manuscrito.
- Integración como componente de un sistema de búsqueda en manuscritos: sus transcripciones pueden indexarse para búsqueda por texto sobre el corpus digitalizado.

## Benchmarks y rendimiento

Datos publicados en la model card, sobre las 2 páginas de desarrollo (152 líneas, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.0446 |
| WER (Word Error Rate) | 0.2147 |
| Lineas de desarrollo | 152 (2 paginas) |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 5.329.926 parámetros, el despliegue cabe con holgura en GPU de consumo.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: con un modelo de este tamaño, la inferencia es viable en cualquier GPU consumer moderna; no se han publicado requisitos específicos.
- Opciones de despliegue: no disponibles formalmente; los pesos se publican en safetensors, por lo que el despliegue dependerá del código de inferencia asociado al experimento, no incluido en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp44-crnn-mishneh-ft-k2-f1 | 5.329.926 | no disponible (reconocimiento de lineas) | CER 0.0446, WER 0.2147 (2 paginas, 152 lineas) | MIT | Hugging Face |
| cyttic/exp44-crnn-mishneh-pre-k2-f1 | no disponible | no disponible | no disponible | no disponible | referenciado en la model card |
| Otros modelos de HTR hebreo | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; procede de un único manuscrito (Or. 10037, siglo XV, escritura sefardí), por lo que su generalización a otros manuscritos, épocas o estilos caligráficos no está garantizada.
- Riesgo de alucinación: propio de los modelos CTC sobre texto manuscrito; se recomienda revisión humana de las transcripciones.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados más allá del hebreo del manuscrito; se desconoce el comportamiento fuera de ese dominio.
- Restricciones de licencia: el modelo se publica con licencia MIT; sin embargo, las transcripciones de entrenamiento están bajo CC BY-SA 4.0 y las imágenes pertenecen a la British Library / National Library of Israel (proyecto Ktiv), por lo que su reutilización debe respetar esas condiciones.
- Caveats para producción: los datos de rendimiento provienen de solo 152 líneas de 2 páginas con decodificación greedy; las imágenes de línea y los conjuntos sintéticos no se publican, lo que dificulta la reproducción de extremo a extremo. No hay pipeline declarado ni código de inferencia en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-k2-f1
- Checkpoint previo: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k2-f1
- Transcripciones (HTR Winter School 2025, grupo de hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Imágenes: proyecto Ktiv, The British Library / The National Library of Israel (sin URL directa en la información proporcionada)
