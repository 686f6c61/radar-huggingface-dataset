# cyttic/exp44-crnn-mishneh-ft-unlab-f2-seed44

## Resumen

`exp44-crnn-mishneh-ft-unlab-f2-seed44` es un modelo de reconocimiento de texto manuscrito (HTR, por sus siglas en inglés *Handwritten Text Recognition*) desarrollado por el usuario `cyttic` (grupo CYTTIC) y publicado en Hugging Face. Se trata de un lector CRNN con decodificación CTC entrenado para transcribir líneas de manuscrito hebreo sefardí del siglo XV procedentes del *Mishneh Torah* conservado en la British Library (Or. 10037). El modelo es el resultado de un ajuste fino (*finetune*) a partir del checkpoint `cyttic/exp44-crnn-mishneh-pre-unlab-f2-seed44`, ejecutado con semilla 44 sobre el *fold* 2 de una validación cruzada de un experimento denominado `exp44` (método de páginas sin etiquetar).

El problema que resuelve es acotado pero técnicamente específico: la transcripción automática de líneas de un manuscrito hebreo histórico concreto, empleando únicamente 153 líneas transcritas de 2 páginas como datos de entrenamiento/ajuste. Es relevante para la comunidad de humanidades digitales y HTR porque demuestra hasta qué punto un método de aprendizaje con páginas no etiquetadas (`unlabelled-pages method`) puede reducir la necesidad de transcripción manual en proyectos de recuperación de patrimonio documental. El modelo tiene 5.329.926 parámetros y se distribuye en formato safetensors bajo licencia MIT; no se declaran idiomas soportados en los metadatos del Hub.

La relevancia práctica del modelo es, por tanto, la de un artefacto de investigación reproducible vinculado a un experimento concreto (HTR Winter School 2025, grupo de hebreo dirigido por Bianca Plattner), más que la de un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con decodificacion CTC para reconocimiento de lineas de texto manuscrito |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (el modelo procesa imagenes de linea, no secuencias de texto con ventana de contexto) |
| Tipos de cuantizacion | no disponible; pesos en safetensors sin cuantizaciones publicadas en el repositorio |
| Idiomas soportados | no disponible en metadatos del Hub; el dominio de entrenamiento es hebreo sefardi manuscrito |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CRNN-CTC: una red convolucional que extrae características de la imagen de cada línea manuscrita, seguida de una componente recurrente y una cabeza de salida entrenada con la función de pérdida CTC, que permite alinear secuencia de imagen y secuencia de caracteres sin necesidad de segmentación previa a nivel de carácter. Se trata de un ajuste fino sobre el checkpoint `cyttic/exp44-crnn-mishneh-pre-unlab-f2-seed44`, ejecutado con semilla 44 en el *fold* 2 del experimento `exp44`, que corresponde al denominado método de páginas sin etiquetar.

Los datos de entrenamiento declarados son 153 líneas transcritas pertenecientes a 2 páginas del manuscrito *Mishneh Torah*, British Library Or. 10037 (siglo XV, escritura sefardí). Las transcripciones provienen de la HTR Winter School 2025 (grupo de hebreo, dirigido por Bianca Plattner) bajo licencia CC BY-SA 4.0, y las imágenes de la British Library / The National Library of Israel en el marco del proyecto «Ktiv». El modelo card indica explícitamente que las imágenes de líneas y los conjuntos sintéticos no se publican en el repositorio. No se informa del número de tokens ni de etapas de RLHF/DPO, que no aplican a este tipo de modelo de reconocimiento de imagen.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea sobre imágenes del manuscrito *Mishneh Torah* (Or. 10037, escritura sefardí del siglo XV).
- Transcripción de hebreo manuscrito con alineamiento CTC, lo que permite emitir directamente la secuencia de caracteres sin segmentación previa.
- Evaluación de calidad reportada en las páginas de desarrollo (2 páginas, 152 líneas, decodificación voraz): CER de 0,0317 y WER de 0,1368.
- No se declara soporte de *tool calling*, funciones de agente, razonamiento multi-paso, visión general (más allá de la lectura de líneas manuscritas) ni audio.
- No se declaran capacidades multilingües adicionales al dominio hebreo del manuscrito.

## Casos de uso

- Transcripción asistida de manuscritos hebreos históricos: digitalización de líneas del *Mishneh Torah* Or. 10037 para proyectos de edición diplomática, aprovechando el CER de 0,0317 reportado en las páginas de desarrollo (2 páginas / 152 líneas).
- Investigación en HTR de bajo recurso: reproducción del experimento `exp44` (`c_f2_ft_s44`) para evaluar el método de páginas sin etiquetar con 153 líneas transcritas, sirviendo como referencia en publicaciones sobre HTR de hebreo sefardí.
- Aprendizaje activo en proyectos de patrimonio documental: uso del modelo como transcritor inicial de líneas no etiquetadas que después revisa un paleógrafo humano, reduciendo horas de transcripción manual sobre manuscritos de la misma colección (British Library / Ktiv).
- Baselines comparativos para *fold* 2 del experimento exp44: el checkpoint fijado con semilla 44 permite reproducir resultados de validación cruzada frente a los checkpoints `pre-unlab` y los de otros *folds*.
- Integración en *pipelines* de transcripción de colecciones hebreas con formatos TEI/ALTO: el modelo emite la secuencia cruda de caracteres y puede envolverse en herramientas de exportación documental (no se incluye en el repo ningún script de este tipo, pero el uso de safetensors permite cargarlo en PyTorch estándar).
- Docencia en HTR, transcribiendo líneas del manuscrito sefardí del siglo XV como ejemplo didáctico de pipeline CRNN-CTC con pocos datos anotados, alineado con los materiales de la HTR Winter School 2025.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| CER | 0,0317 | 2 páginas de desarrollo, 152 líneas | Decodificacion greedy |
| WER | 0,1368 | 2 páginas de desarrollo, 152 líneas | Decodificacion greedy |

No se han publicado resultados de benchmarks comparativos con otros modelos de HTR en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5,33 millones de parámetros, el modelo requiere menos de 1 GB en fp32 (aproximadamente 21 MB solo de pesos) y algo más añadiendo activaciones y buffers de imagen de línea; cabe con holgura en cualquier GPU con al menos 2 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna, incluyendo NVIDIA RTX 4090, A100, H100, así como GPUs de gama media y consumo (GTX 1660, RTX 3060); también funciona en CPU para lotes pequeños.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer actual y en muchas integradas; el cuello de botella es el tamaño de las imágenes de línea, no el número de parámetros.
- Opciones de despliegue: el repositorio publica pesos en `safetensors` sin cuantizaciones; puede cargarse en PyTorch. No se proporciona integración con llama.cpp, Ollama, vLLM ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables a este CRNN).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables (CRNN-CTC de HTR sobre hebreo sefardí) en la información proporcionada.

| Modelo | Parametros | Arquitectura | Contexto / datos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp44-crnn-mishneh-ft-unlab-f2-seed44` | 5.329.926 | CRNN + CTC | 153 lineas de 2 paginas; CER 0,0317 / WER 0,1368 en dev | MIT | Hugging Face |
| `cyttic/exp44-crnn-mishneh-pre-unlab-f2-seed44` | no disponible | CRNN + CTC | checkpoint previo del mismo experimento | no disponible | Hugging Face |
| Otros modelos HTR de hebreo sefardí | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de propósito muy restringido: entrenado sobre 153 líneas de 2 páginas de un único manuscrito. La generalización a otras manos, siglos, encuadernaciones o manuscritos hebreos no está garantizada.
- Las páginas de desarrollo con CER 0,0317 y WER 0,1368 son solo 2 páginas y 152 líneas, con decodificación voraz; la varianza del error en otros corpus puede ser alta.
- Riesgo de alucinación en el sentido de sustituciones o lecturas plausibles pero incorrectas en zonas dañadas, borrosas o de tinta degradada, típico de los modelos CRNN-CTC.
- No se publican ni las imágenes de líneas ni los conjuntos sintéticos usados en el entrenamiento, lo que dificulta la reproducibilidad completa del experimento.
- Los metadatos del Hub no declarados como idioma; asumir soporte multilingüe (más allá del hebreo sefardí) no es justificable con la información disponible.
- Licencia MIT sobre los pesos, pero las transcripciones de origen estuvieron bajo CC BY-SA 4.0 (HTR Winter School 2025) y las imágenes pertenecen a la British Library / National Library of Israel (proyecto Ktiv): deben verificarse los términos de reutilización de esas fuentes antes de uso comercial o redistribución.
- No hay integración con ecosistemas de inferencia (llama.cpp, vLLM, TGI, Ollama), por lo que su despliegue en producción exige cargar safetensors en PyTorch y construir el pipeline de imágenes manualmente.
- El número de descargas reportado es 0, lo que indica ausencia de uso productivo registrado en el Hub; cualquier uso en producción exige validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-unlab-f2-seed44
- Checkpoint previo (pre-unlab, fold 2, seed 44): https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-unlab-f2-seed44
- Repositorio de transcripciones HTR Winter School 2025 (grupo de hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Manuscrito *Mishneh Torah*, British Library Or. 10037 (proyecto Ktiv): no disponible
- Paper o blog del experimento exp44: no disponible
