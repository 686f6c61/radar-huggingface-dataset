# dat-dev/scoreformer

## Resumen

Scoreformer es un modelo de transcripción simbólica de música para piano que convierte una interpretación (MIDI, típicamente obtenido mediante Transkun V2 a partir de una grabación de audio) en una partitura escrita en formato MusicXML. Lo desarrolla el autor dat-dev dentro del proyecto `dl-proj-2026`, y forma parte de un conjunto de cuatro modelos que trabajan en cadena: un tracker de pulsos (PM2S), un modelo de compás y métrica (`v2_meter`), un etiquetador de notas (`v2_labeller`) y el propio Scoreformer, un encoder-decoder secuencia-a-secuencia que escribe tokens de partitura ventana a ventana.

Scoreformer tiene 44,9 millones de parámetros y se entrenó en la ejecución `sf_c128_gq30`, donde el 30 % de las ventanas de entrenamiento provienen de Gangqinpu (interpretaciones web de pop, folk, jazz y arreglos clásicos) y el resto de datos clásicos (ASAP, PERiScoPe, transcripciones reales de Transkun V2). Es relevante porque la conversión de interpretaciones expresivas a notación escrita es un problema abierto en MIR (music information retrieval), y este modelo ofrece una alternativa de extremo a extremo con métricas publicadas (MUSTER) frente al trabajo de referencia de Beyer & Dai (ISMIR 2024).

El modelo se publica con pesos en formato PyTorch, vocabulario propio (`vocab.json`), manifiesto de checksums (`manifest.json`) y código de inferencia (demo web en Gradio y herramienta de línea de comandos). No se dispone de licencia declarada ni de idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (secuencia a secuencia sobre tokens de partitura, con los pulsos como entrada) |
| Parametros totales | 44,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas de partitura; el tamaño de ventana no se detalla) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo simbólico musical, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (solo pesos y configuración del modelo, sin estado del optimizador) |
| Libreria | pytorch |
| Tamano del repo | 0,9 GB |
| Pipeline | other |
| Ejecucion de entrenamiento | `sf_c128_gq30` (30 % de ventanas de Gangqinpu; anteriormente `sf_base_reg_cab_c128`, solo clásico) |

## Arquitectura y entrenamiento

Scoreformer es un encoder-decoder transformer que genera tokens de partitura ventana a ventana tomando como entrada los pulsos (beats) de la pieza. Forma parte de la cadena `v2`: Transkun V2 produce las notas de la grabación, PM2S calcula los pulsos a partir de esas notas (sin audio), `v2_meter` decodifica una rejilla de compases y tiempos coherente para toda la pieza mediante búsqueda de Viterbi, y `v2_labeller` coloca cada nota en esa rejilla. Scoreformer es la variante secuencia-a-secuencia que escribe la partitura directamente.

Los datos de entrenamiento incluyen ASAP (fork corregido de Beyer & Dai, con anotaciones de pulso y ruido de transcripción sintético ajustado a los errores reales de Transkun V2), transcripciones reales de Transkun V2 sobre audio de test y validación de MAESTRO, el subconjunto PERiScoPe de PianoCoRe (alineado nota a nota con partituras) y Gangqinpu (Wayne42/gangqinpu, CC BY-NC-SA 4.0), usando solo su split de entrenamiento. El split de test es el de Beyer & Dai: 14 piezas y 59 interpretaciones, 24 de ellas con grabación real. No se menciona RLHF, DPO ni decodificación especulativa en la información disponible.

## Capacidades

- Transcripción simbólica de piano: convierte interpretaciones MIDI en partituras MusicXML.
- Escritura de tokens de partitura ventana a ventana con los pulsos como entrada.
- Integración en una cadena completa de audio a partitura (Transkun V2 -> PM2S -> `v2_meter` -> `v2_labeller` o Scoreformer).
- Soporte de vocabulario propio versionado (`vocab.json`) con verificación de compatibilidad.
- Verificación de integridad de pesos mediante `manifest.json` con sha256.
- Demo web (Gradio, `demo/app.py`) y herramienta CLI (`scripts/audio_to_score.py`) para inferencia.
- No disponible: tool calling, agentes, capacidades multilingües, visión, audio directo o modo de razonamiento.

## Casos de uso

- Digitalización de grabaciones de piano: a partir de un archivo de audio, la cadena completa (Transkun V2 + PM2S + `v2_meter` + Scoreformer) genera una partitura MusicXML editable en programas de notación, útil para músicos que quieren recuperar la partitura de una interpretación propia.
- Archivado y preservación de repertorio: convertir interpretaciones históricas o de dominio público en notación simbólica indexable y buscable, aprovechando que el modelo se entrenó con datos clásicos alineados (ASAP, PERiScoPe).
- Investigación en MIR: usar Scoreformer como línea base reproducible con métricas MUSTER publicadas (10,18 real / 11,45 limpio) para comparar nuevos métodos de transcripción simbólica.
- Educación musical: generar partituras aproximadas de interpretaciones de estudiantes para análisis de digitación, ritmo y estructura, con la advertencia de que el modelo puede cometer errores de notación.
- Análisis de repertorio no clásico: gracias al 30 % de ventanas de Gangqinpu, el modelo cubre pop, folk y jazz además de clásico, lo que permite transcribir arreglos de piano de esos géneros.
- Integración en pipelines de producción musical: la CLI `audio_to_score.py` y la demo Gradio permiten incorporar la conversión audio-partitura en flujos de trabajo automatizados, con descarga de modelos verificada por manifiesto.

## Benchmarks y rendimiento

Métricas de Beyer & Dai (MUSTER y similitud de partitura) sobre piezas completas. Tasa de error en %, menor es mejor. MUSTER medio en audio real (24 interpretaciones transcritas por Transkun) / MIDI limpio (59):

| Sistema | MUSTER medio real / limpio |
|---|---|
| Beyer & Dai (ISMIR 2024, su checkpoint) | 11,14 / 11,05 |
| v2 (`nl_v6` + `meter_v4_gq_pmhs` sobre pulsos de `pm2s_hos`, release 2026-12-03) | 10,12 / 10,39 |
| seq2seq (`seq2seq/` = `sf_c128_gq30`, decodificación de métrica) | 10,18 / 11,45 |
| seq2seq anterior (`sf_base_reg_cab_c128`, solo clásico) | 10,65 / 11,74 |
| v2 anterior (`nl_gq_mc` + `meter_v4_gq` sobre pulsos de Beat This!, decodificación de beat) | 12,47 / 14,65 |
| v2 con modelo de métrica solo clásico (`meter_v3`, release v2-round4) | 12,31 / 14,53 |

Nota: el cambio a pulsos de PM2S redujo el error de v2 en 2,1 puntos (real) y 4,1 puntos (limpio) MUSTER en ASAP, y en 0,7 puntos sobre las notas alineadas de Gangqinpu.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 44,9 M de parámetros, el modelo es pequeño y debería caber holgadamente en GPU consumer, pero no se confirma.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no confirmado explícitamente; por tamaño de parámetros es previsible que sí, pero no hay datos.
- Opciones de despliegue: PyTorch con el código del proyecto (`demo/app.py` con Gradio, `scripts/audio_to_score.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MUSTER real / limpio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scoreformer (`seq2seq/`, `sf_c128_gq30`) | 44,9 M | no disponible | 10,18 / 11,45 | no disponible | Hugging Face (dat-dev/scoreformer) |
| Beyer & Dai (ISMIR 2024) | no disponible | no disponible | 11,14 / 11,05 | no disponible | checkpoint citado en el paper |
| v2 completo (`nl_v6` + `meter_v4_gq_pmhs` + `pm2s_hos`) | 25,6 M + 4,8 M + 27,5 M | no disponible | 10,12 / 10,39 | no disponible | mismo repo del proyecto |
| `v2_labeller` + `v2_meter` anteriores (`nl_gq_mc` + `meter_v4_gq`) | 25,6 M + 4,8 M | no disponible | 12,47 / 14,65 | no disponible | mismo repo del proyecto |

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- El modelo depende de la cadena completa (Transkun V2, PM2S, `v2_meter`); un error en los pulsos o en la transcripción de notas se propaga a la partitura.
- El vocabulario (`vocab.json`) está ligado a la build de datos con la que se entrenó; usar un vocabulario de otra build produce IDs de token distintos y el código lo rechaza.
- Los modelos de métrica y su tracker de pulsos van emparejados: un modelo de métrica para pulsos de PM2S solo se publica como default junto con los pesos de PM2S con los que se entrenó.
- El split de test de Gangqinpu contiene todas las partituras cercanas a una de las piezas de test, lo que mitiga fuga de datos pero limita la evaluación en ese género.
- Riesgo de alucinación en notación: el modelo puede generar notas, compases o marcas de expresión incorrectas; se recomienda revisión humana de las partituras generadas.
- No hay información sobre sesgos, idiomas ni cuantizaciones; el modelo es simbólico musical, no lingüístico.
- El repo ocupa 0,9 GB e incluye pesos de varios modelos y runs históricos; el despliegue requiere descargar y verificar contra `manifest.json`.

## Enlaces

- Hugging Face: https://huggingface.co/dat-dev/scoreformer
- Repositorio del proyecto `dl-proj-2026`: no disponible (la model card indica `<the project's repo>` sin URL)
- Paper de referencia Beyer & Dai (ISMIR 2024): no disponible como enlace directo
- PM2S (Liu et al., ISMIR 2022): no disponible como enlace directo
- Gangqinpu (Wayne42/gangqinpu): no disponible como enlace directo
- Demo web: `demo/app.py` en el repositorio del proyecto (http://127.0.0.1:7860 en local)
