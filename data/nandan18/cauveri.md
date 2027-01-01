# NANDAN18/cauveri

## Resumen

Cauveri es un modelo de reconocimiento automático del habla (ASR) multilingüe para lenguas de la India, publicado por el usuario NANDAN18 en Hugging Face bajo licencia Apache 2.0. Cubre siete idiomas: hindi, kannada, tamil, telugú, malayo, urdu e inglés, e incluye etiquetas de evaluación específicamente orientadas a lenguas indias (`indic`, `indian-languages`, `multilingual`) y a la métrica WER.

El modelo se distribuye en la librería `transformers` con el pipeline `automatic-speech-recognition` y es compatible con endpoints. La model card reúne resultados de evaluación en tres conjuntos de referencia: el Vaani-Benchmark-V1.0 (ARTPARK, IISc Bengaluru) con 11.126 segmentos, FLEURS en su partición de teste (100 clips por idioma) y evaluaciones zero-shot sobre IndicSUPERB/Kathbath y Voice of India/Monsoon Hindi. La carpeta del proyecto se actualizó el mismo día de su creación (1 de enero de 2027).

La relevancia del modelo reside en su cobertura de idiomas de la India, una familia que habitualmente recibe menos atención en el desarrollo de ASR y donde los modelos generalistas tienen tasas de error muy elevadas. Además, el autor documenta explícitamente un problema metodológico importante en la tokenización de escrituras índicas (la normalización que destruye los signos diacríticos combinados), lo que convierte la ficha en una referencia útil para quien necesite interpretar WER en estos idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (librería `transformers`, pipeline `automatic-speech-recognition`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo ASR; depende de la duración de las muestras de audio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hi (hindi), kn (kannada), ta (tamil), te (telugú), ml (malayo), ur (urdu), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no se especifica safetensors, GGUF ni otro) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Únicamente se declara la librería (`transformers`), el pipeline (`automatic-speech-recognition`) y que el checkpoint se apoya en una base denominada **SraVaani-1.5**, cuyo dato de entrenamiento original no está divulgado al autor. Tampoco se indican el número de parámetros, la composición del corpus de entrenamiento, el volumen de tokens o horas de audio, ni si se aplicaron técnicas de ajuste fino supervisado, RLHF o similares.

Las innovaciones técnicas documentadas son de naturaleza evaluativa, no arquitectónica. El autor evalúa con el toolkit oficial Vaani-Benchmark-V1.0 (ARTPARK, IISc Bengaluru), que alinea cada hipótesis contra tres transcripciones humanas independientes por segmento. Para FLEURS aplica bootstrap con B = 5000 réplicas y semilla `20261231` para obtener intervalos de confianza al 95 %. La principal aportación metodológica es un normalizador de palabras que **preserva los signos diacríticos combinados** de las escrituras índicas; el autor señala que la normalización naïve `re.sub(r"[^\w\s]", " ", text)` sustituye los signos vocálicos por espacios y fragmenta cada palabra (una frase de 6 palabras en kannada pasa a 21 tokens), lo que colapsa el WER hacia el CER. Sobre hipótesis idénticas, ambos normalizadores difieren en ±0.44 WER para urdu e inglés, pero hasta 11–17 puntos en escrituras índicas.

## Capacidades

- Reconocimiento automático del habla (ASR) en hindi, kannada, tamil, telugú, malayo, urdu e inglés.
- Evaluación multilingüe con el benchmark Vaani-Benchmark-V1.0 y con FLEURS (partición de teste).
- Rendimiento zero-shot verificado sobre IndicSUPERB/Kathbath, sin entrenamiento previo en ese conjunto.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Evaluación en dominios específicos de la India: Voice of India / Monsoon Hindi con el scorer oficial `voi_oiwer`.
- Etiquetas de evaluación y métricas de WER publicadas en la model card.
- Generación de transcripciones con normalización de palabras que preserva los signos diacríticos índicos.

No se documentan capacidades de cierre de turno, tool calling, razonamiento multi-paso, identificación de hablante, diarización, traducción ni procesamiento visual o de audio más allá de la transcripción.

## Casos de uso

- **Transcripción de audio en centros de atención al ciudadano**: el modelo cubre simultáneamente hindi, inglés y cinco lenguas regionales, lo que permite transcribir conversaciones de una administración pública plurilingüe con un único checkpoint en lugar de un modelo por idioma. Su WER de 11.8 en hindi y 6.9 en inglés lo hace especialmente fiable en esos dos idiomas.
- **Generación de subtítulos para vídeo de medios regionales**: el modelo se puede aplicar al pipeline de ASR de `transformers` para transcribir contenido en tamil, telugú, kannada o malayo. La model card advierte de que el WER sube a 16.3 en tamil o 24.7 en kannada en el benchmark Vaani, por lo que conviene revisión humana o un modelo lexicográfico adicional.
- **Digitalización de archivos de radio o televisión pública en lenguas índicas**: con `endpoints_compatible`, el modelo se puede desplegar como servicio en la infraestructura del organismo y procesar lotes de audio sin salir del entorno controlado.
- **Investigación comparativa en ASR índico**: el benchmark Vaani-Benchmark-V1.0 y el harness de evaluación documented en `EVAL_METHODOLOGY.md` permiten reproducir las cifras contra otros modelos con normalizador preservador de diacríticos, algo poco habitual y relevante para comparaciones justas.
- **Prototipos de asistentes de voz para dominios especializados**: la evaluación zero-shot de 7.35 WER en Kathbath (test-known, 15.435 clips) y 8.17 WER (test-unknown, 9.626 clips) sugiere que el modelo generaliza a corpus no vistos, útil para construir una base antes de un ajuste fino con datos propios.
- **Transcripción para aplicaciones de salud o atención telefónica en la India rural**: el modelo puede procesar llamadas en hindi, malayo o tamil y servir como primera pasada antes de revisión humana. El WER de 15.0 en malayo y 16.3 en tamil acota el esfuerzo de corrección.
- **Benchmarking de modelos ASR en lenguas índicas**: con los intervalos de confianza publicados y el método de bootstrap, el modelo puede incluirse como referencia en estudios comparativos.
- **Verificación en el dominio Monsoon Hindi**: el resultado de 9.51 OI-WER (scorer oficial `voi_oiwer`, 753 clips, partición pública) permite usarlo en el análisis de emisiones de radio de ese dominio con métrica representativa.

## Benchmarks y rendimiento

El autor publica tres conjuntos de resultados, todos sobre el mismo modelo base y scorer.

**Vaani-Benchmark-V1.0 (ARTPARK, IISc Bengaluru; 11.126 segmentos, tres transcripciones humanas por segmento):**

| Idioma | Segmentos | WER |
|---|---:|---:|
| Hindi | 5.050 | 11.8 |
| Inglés | 2.118 | 6.9 |
| Malayo | 611 | 15.0 |
| Tamil | 879 | 16.3 |
| Telugú | 1.356 | 18.6 |
| Urdu | 261 | 21.9 |
| Kannada | 851 | 24.7 |

**FLEURS (test, 100 clips por idioma; media WER 21.04, IC 95 % [19.92, 22.18], media CER 7.90, semilla 20261231, B = 5000):**

| Idioma | WER | CER |
|---|---:|---:|
| Hindi | 9.99 | 4.53 |
| Kannada | 17.38 | 4.96 |
| Tamil | 26.36 | 8.44 |
| Telugú | 20.03 | 6.28 |
| Malayo | 22.34 | 6.28 |
| Urdu | 27.88 | 12.26 |
| Inglés | 23.30 | 12.58 |

**Otros conjuntos:**

| Conjunto | Métrica | Valor |
|---|---|---:|
| IndicSUPERB / Kathbath, zero-shot, test-known (15.435 clips) | WER | 7.35 |
| IndicSUPERB / Kathbath, zero-shot, test-unknown (9.626 clips) | WER | 8.17 |
| Voice of India / Monsoon Hindi (scorer oficial, 753 clips, split público) | OI-WER | 9.51 |

No se publican comparaciones numéricas contra otros modelos; el autor indica que las comparaciones contra modelos de referencia solo se declaran cuando se ha utilizado el mismo scorer en ambos lados. No hay resultados de MMLU, HumanEval ni GSM8K por tratarse de un modelo ASR.

## Requisitos de hardware

- **VRAM estimada**: no disponible; la model card no indica número de parámetros ni huella de memoria.
- **GPU recomendadas**: no disponible; el autor no publica recomendaciones de hardware.
- **Compatibilidad con GPU de consumo**: no determinable sin conocer los parámetros del modelo y el formato de pesos.
- **Formatos y opciones de despliegue**: la model card cita `transformers` y el pipeline `automatic-speech-recognition`, además de la etiqueta `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama, TGI ni otras opciones de servicio.
- **Latencia y throughput**: no disponible; no se publican mediciones de tiempo real ni de factor de tiempo real (RTF).
- **Nota de impedimento práctico**: el principal obstáculo para planificar el despliegue no es la falta de hardware sino la ausencia total de datos de tamaño y formato de pesos en la documentación publicada.

## Comparativa con modelos similares

La model card no incluye comparaciones numéricas contra modelos de referencia, por lo que la tabla refleja únicamente atributos documentados del propio modelo frente a las alternativas habituales en ASR índico, sin resultados de WER comparables publicados por el autor.

| Modelo | Idiomas índicos | Benchmark publicado | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cauveri (NANDAN18) | hi, kn, ta, te, ml, ur, en | Vaani-Benchmark-V1.0, FLEURS, IndicSUPERB, Voice of India | Apache 2.0 | Hugging Face, `transformers`, endpoints |
| Alternativas Indic del ecosistema ASR open source | no disponible en la documentación | no disponible | variable | no disponible |
| Modelos ASR generalistas multilingües | no disponible en la documentación | no disponible | variable | no disponible |

No hay datos publicados que permitan afirmar que Cauveri supera o rinde peor que alternativas concretas en los mismos conjuntos; el autor es explícito en que las comparativas solo se reclaman cuando se usa el mismo scorer.

## Limitaciones y advertencias

- **Base de entrenamiento no divulgada**: el autor declara que los datos de entrenamiento del checkpoint base SraVaani-1.5 no le han sido revelados. Esto impide auditar sesgos de origen, cobertura dialectal y posibles filtraciones de los benchmarks.
- **FLEURS con muestra reducida**: las cifras de FLEURS se calculan con 100 clips por idioma, no con la partición de teste completa, lo que amplía los intervalos de confianza reales.
- **Normalización crítica para el WER**: la elección del normalizador de palabras cambia el WER en 11–17 puntos para escrituras índicas. Cualquier cifra publicada contra Cauveri con un normalizador naïve no es comparable; el autor documenta la definición exacta en `EVAL_METHODOLOGY.md`.
- **Rendimiento desigual entre idiomas**: el WER Vaani varía entre 6.9 en inglés y 24.7 en kannada; el indio peor cubierto es el urdu (21.9 WER con solo 261 segmentos, por lo que la estimación es ruidosa).
- **Segmentos de evaluación pequeños en varios idiomas**: urdu (261), malayo (611) y kannada (851) en Vaani; 100 clips por idioma en FLEURS. Los intervalos publicados solo cubren FLEURS y son de bootstrap, no para el resto de particiones.
- **Riesgo de alucinación en ASR**: no se documenta ni se mide; conviene aplicar detección de segmentos silenciosos o de baja confianza antes de usar el modelo en producción.
- **Licencia Apache 2.0**: permite uso comercial y modificación, pero el modelo se entrega sin garantías y la licencia no cubre los datos de entrenamiento del base SraVaani-1.5, de procedencia desconocida.
- **Sin información de sesgos**: no se publica análisis de sesgo por hablante, género, dialecto o región dentro de cada idioma.
- **Metadatos mínimos**: no hay documentación sobre parámetros, arquitectura, cuantización ni hardware recomendado, lo que complica el dimensionamiento de producción.
- **Señales de proyecto incipiente**: 0 descargas y 0 likes en el momento de redactar la ficha; la documentación existe, pero no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- [Repositorio del modelo en Hugging Face](https://huggingface.co/NANDAN18/cauveri)
- [Dataset Vaani-Benchmark-V1.0 (ARTPARK, IISc Bengaluru)](https://huggingface.co/datasets/ARTPARK-IISc/Vaani-Benchmark-V1.0)
- `EVAL_METHODOLOGY.md` — documento de metodología de evaluación citado en la model card; se encuentra en el repositorio del proyecto del autor, pero no se proporciona URL concreta en la información disponible.
