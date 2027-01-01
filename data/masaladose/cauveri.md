# masaladose/cauveri

## Resumen

Cauveri es un modelo de reconocimiento automático del habla (ASR) multilingüe desarrollado por Nandan (usuario de Hugging Face `masaladose`) y orientado a lenguas de la India: hindi, canarés, tamil, telugu, malabar y urdu, además de inglés. Su propósito es transcribir audio en estos siete idiomas con un único checkpoint, evitando la fragmentación habitual de mantener un modelo por lengua en entornos con hablantes multilingües.

El modelo se distribuye con licencia Apache 2.0, es compatible con la librería `transformers` y con la API de inferencia de Hugging Face (`endpoints_compatible`), y su pipeline declarado es `automatic-speech-recognition`. La model card reporta resultados de WER y CER sobre Vaani-Benchmark-V1.0, FLEURS, IndicSUPERB/Kathbath y Voice of India/Monsoon Hindi, con una métrica agregada de 21,04 WER medio en FLEURS.

Es relevante ahora porque las lenguas indic representadas están poco cubiertas por los sistemas ASR comerciales de uso común, y porque el autor documenta explícitamente una metodología de evaluación (normalizador de palabras que preserva marcas combinantes, intervalos de confianza por bootstrap, auditoría de fuga de datos) que permite reproducir y auditar las cifras. El registro no ofrece datos de arquitectura ni de tamaño de parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint base citado en la model card: SraVaani-1.5) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo ASR; la model card no especifica ventana de audio) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | hi, kn, ta, te, ml, ur, en |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible en la información proporcionada (librería declarada: transformers) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo: no se indica número de parámetros, tipo de encoder/decoder, mecanismo de atención ni duración máxima de audio. La model card sí menciona que el checkpoint se construye sobre el modelo base **SraVaani-1.5**, cuyo conjunto de datos de entrenamiento original no ha sido divulgado al autor. No se detalla el volumen de horas de audio, la composición del corpus de entrenamiento ni si se aplicaron técnicas como fine-tuning supervisado, RLHF o destilación.

Un detalle técnico destacable documentado por el autor es el **normalizador de palabras**: preserva las marcas combinantes de las escrituras indic, frente al atajo habitual `re.sub(r"[^\w\s]", " ", text)`, que sustituye los signos vocálicos indic por espacios y fragmenta las palabras (una frase de seis palabras en canarés pasa a 21 tokens), colapsando el WER hacia el CER. Sobre las mismas hipótesis, ambos normalizadores difieren en ±0,44 WER para urdu e inglés, pero entre 11 y 17 puntos para escrituras indic. Todas las cifras reportadas usan el normalizador que preserva palabras, y los detalles completos (definición del normalizador, auditoría de fuga en el conjunto de test, intervalos de confianza y comandos de reproducción) están en `EVAL_METHODOLOGY.md` del repositorio del proyecto.

## Capacidades

- Transcripción de voz a texto en siete idiomas: hindi, canarés, tamil, telugu, malabar, urdu e inglés.
- Manejo de escrituras indic con normalización de texto que respeta signos vocálicos y marcas combinantes.
- Evaluación multi-referencia: el modelo se ha puntuado contra tres transcripciones humanas independientes por segmento con el toolkit oficial Vaani-Benchmark-V1.0.
- Rendimiento zero-shot en dominios no vistos: nunca se entrenó con Kathbath y aun así obtiene 7,35 WER en test-known y 8,17 WER en test-unknown.
- Compatibilidad con `transformers` y con los endpoints de inferencia de Hugging Face.
- No se documentan capacidades de detección de idioma, diarización de hablantes, puntuación, marcas de tiempo ni function calling/tool calling.

## Casos de uso

- Transcripción de atención al cliente en India: un único modelo cubre hindi, tamil, telugu, canarés, malabar, urdu e inglés, lo que resulta adecuado para centros de contacto con usuarios que alternan entre lenguas en la misma conversación.
- Subtitulado y archivado de contenido audiovisual regional: con 9,51 OI-WER en Voice of India/Monsoon Hindi, el modelo es utilizable para generar transcripciones en hindi de material de dominio público y para enriquecer catálogos de vídeo con texto indexable.
- Evaluación interna de sistemas ASR propios: la publicación de un normalizador de palabras que preserva marcas indic permite reutilizar su definición como referencia en comparaciones propias sobre lenguas indic, evitando el sesgo de métricas que colapsan WER y CER.
- Documentación clínica o administrativa dictada en hindi e inglés: los 9,99 WER (CER 4,53) en hindi según FLEURS indican una precisión aprovechable para dictado con revisión humana posterior en entornos con vocabulario acotado.
- Telefonía y mensajería de voz en organizaciones con usuarios de múltiples estados: los idiomas d​ravidianos y el urdu están cubiertos en el mismo checkpoint, lo que simplifica el despliegue frente a mantener cinco sistemas distintos.
- Investigación comparativa en ASR de bajos recursos: el modelo sirve como línea base publicada, con intervalos de confianza bootstrap (B = 5000, similla `20261231`) y auditoría de fuga de datos, para trabajos sobre indic ASR.
- Prototipado rápido con la API de inferencia de Hugging Face: la etiqueta `endpoints_compatible` y el tamaño no declarado permiten integrarlo en un endpoint gestionado sin gestionar infraestructura propia.

## Benchmarks y rendimiento

Vaani-Benchmark-V1.0 (ARTPARK, IISc Bengaluru; alineamiento multi-referencia contra tres transcripciones humanas por segmento):

| Idioma | Segmentos | WER |
|---|---:|---:|
| Hindi | 5.050 | 11,8 |
| Inglés | 2.118 | 6,9 |
| Malabar | 611 | 15,0 |
| Tamil | 879 | 16,3 |
| Telugu | 1.356 | 18,6 |
| Urdu | 261 | 21,9 |
| Canarés | 851 | 24,7 |

Total: 11.126 segmentos.

FLEURS (test, 100 clips × 7 idiomas). WER medio 21,04 con intervalo de confianza bootstrap del 95 % [19,92; 22,18], CER medio 7,90, semilla `20261231`, B = 5000:

| Idioma | WER | CER |
|---|---:|---:|
| Hindi | 9,99 | 4,53 |
| Canarés | 17,38 | 4,96 |
| Tamil | 26,36 | 8,44 |
| Telugu | 20,03 | 6,28 |
| Malabar | 22,34 | 6,28 |
| Urdu | 27,88 | 12,26 |
| Inglés | 23,30 | 12,58 |

IndicSUPERB / Kathbath (zero-shot, sin entrenamiento en Kathbath): 7,35 WER en test-known (15.435 clips) y 8,17 WER en test-unknown (9.626 clips).

Voice of India / Monsoon Hindi: 9,51 OI-WER con el scorer oficial `voi_oiwer` (753 clips, partición pública).

No se aportan comparaciones numéricas con otros modelos; el autor indica que solo las reclama cuando el mismo scorer se ha usado en ambos lados.

## Requisitos de hardware

- VRAM estimada: no disponible. La información no declara número de parámetros ni cuantizaciones, por lo que no se puede calcular el consumo de memoria.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no determinado por la información disponible.
- Opciones de despliegue: la model card declara `library_name: transformers` y la etiqueta `endpoints_compatible` (inferencia gestionada en Hugging Face). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publican mediciones de RTF ni de tiempo por clip.

## Comparativa con modelos similares

No se han publicado resultados de benchmarks frente a modelos similares en la información disponible. La model card solo compara sus propias cifras bajo distintos conjuntos de evaluación y advierte de que las comparaciones de línea base únicamente se reclaman cuando el mismo scorer se ha aplicado a ambos lados. La tabla siguiente recoge los datos internos de evaluación, que sí están disponibles:

| Conjunto | Idioma | WER | CER |
|---|---|---:|---:|
| Vaani-Benchmark-V1.0 | Hindi | 11,8 | no disponible |
| Vaani-Benchmark-V1.0 | Inglés | 6,9 | no disponible |
| Vaani-Benchmark-V1.0 | Canarés | 24,7 | no disponible |
| FLEURS (100 clips) | Hindi | 9,99 | 4,53 |
| FLEURS (100 clips) | Urdu | 27,88 | 12,26 |
| Kathbath zero-shot | Hindi | 7,35 / 8,17 | no disponible |
| Voice of India / Monsoon | Hindi | 9,51 (OI-WER) | no disponible |

## Limitaciones y advertencias

- Las cifras de FLEURS se calculan con 100 clips por idioma, no con la partición completa de test, por lo que su varianza es mayor de lo habitual.
- El conjunto de datos de entrenamiento original del checkpoint base SraVaani-1.5 no ha sido divulgado al autor, lo que impide auditar posibles solapamientos con los conjuntos de evaluación.
- Se reporta una auditoría de fuga en el conjunto de test en `EVAL_METHODOLOGY.md`, pero el contenido de dicha auditoría no está en la información proporcionada.
- El WER varía drásticamente según la métrica de normalización: los atajos de limpieza que eliminan marcas combinantes indic pueden infravalorar el WER real entre 11 y 17 puntos. Cualquier comparación con terceros debe usar el mismo normalizador.
- Urdu (21,9 WER en Vaani; 27,88 en FLEURS), canarés (24,7) y tamil (26,36 en FLEURS) presentan un rendimiento sensiblemente peor que hindi; no se recomienda su uso en producción en esas lenguas sin validación adicional.
- El inglés obtiene 23,30 WER en FLEURS (CER 12,58), muy por encima de sus 6,9 WER en Vaani, lo que sugiere alta sensibilidad al dominio del audio.
- No se documentan sesgos por acento, variante dialectal, género, ruido ambiental ni duración de audio; tampoco se informa de la ventana máxima de audio admitida.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios; no consta ninguna cláusula adicional en la información disponible.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el mismo día, por lo que debería tratarse como un checkpoint reciente y poco validado por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masaladose/cauveri
- Dataset de evaluación Vaani-Benchmark-V1.0: https://huggingface.co/datasets/ARTPARK-IISc/Vaani-Benchmark-V1.0
- Metodología de evaluación (`EVAL_METHODOLOGY.md`): referenciada en la model card dentro del repositorio del proyecto; no se enlaza URL directa en la información proporcionada.
