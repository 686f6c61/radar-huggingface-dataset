# espnet/marathi_lrec2020

## Resumen

`espnet/marathi_lrec2020` es un modelo de reconocimiento automático del habla (ASR) para marathi, entrenado con la receta `marathi_lrec2020/asr1` del kit ESPnet2 por Aniket Tathe. Se trata de un modelo acústico de tipo Character Conformer con decodificación híbrida CTC/atención, acompañado de un modelo de lenguaje LSTM a nivel de carácter que se carga junto con el modelo principal. El repositorio ocupa 0,3 GB e incluye tanto los pesos del ASR como los del LM.

El modelo resuelve la transcripción de voz leída en marathi procedente del corpus crowdsourced de Abraham et al. (LREC 2020), con 74.174 enunciados de entrenamiento y 9.108 de test. Su relevancia radica en que ofrece una línea base reproducible y abierta para una lengua con recursos limitados, con resultados de WER claramente documentados (26,3 % en test con LM, 30,3 % sin LM) y un pipeline de inferencia directo mediante `espnet2.bin.asr_inference.Speech2Text`.

La licencia es CC BY-NC 4.0, heredada del corpus de entrenamiento, por lo que el uso comercial está restringido. El modelo se actualizó en diciembre de 2026 con un nuevo split por transcripción que evita la fuga de datos presente en revisiones anteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Character Conformer (3 bloques de encoder, dimensión 256, decoder Transformer de 3 bloques) con decodificación híbrida CTC/atención |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrenamiento: enunciados de hasta 12 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | marathi (código `mr`) |
| Licencia | CC BY-NC 4.0 (solo uso no comercial) |
| Formato de pesos | checkpoints PyTorch de ESPnet2 (`.pth`); repo de 0,3 GB |

## Arquitectura y entrenamiento

El modelo ASR es un Character Conformer con 3 bloques de encoder de dimensión 256 y un decoder Transformer de 3 bloques, entrenado con pérdida híbrida CTC/atención (`ctc_weight: 0.3` en entrenamiento, 0.5 en decodificación), label smoothing de 0,1, optimizador Adam con `lr: 0.0005` y 5000 pasos de warmup. Se aplicaron SpecAugment, perturbación de velocidad (0,9/1,0/1,1) y se limitaron los enunciados de entrenamiento a 12 s. El checkpoint publicado es la media de las 10 mejores épocas por precisión de validación (épocas 21 a 30 de 30).

El modelo de lenguaje asociado es un LSTM a nivel de carácter de 4 capas y 650 unidades, con embeddings atados y dropout de 0,3, entrenado sobre las transcripciones de los 74.174 enunciados de entrenamiento. La decodificación usa beam 20, `ctc_weight: 0.5` y `lm_weight: 0.3`. Los datos provienen del corpus de voz leída en marathi de Abraham et al. (LREC 2020), con un split por transcripción (10 % dev, 10 % test, 80 % train) que garantiza que las transcripciones de dev y test no aparecen en entrenamiento, aunque los 31 hablantes sí están presentes en todos los conjuntos. Este split no es oficial, por lo que los resultados no son comparables con trabajos previos.

## Capacidades

- Reconocimiento automático del habla en marathi a partir de audio mono a 16 kHz (las grabaciones originales de 8 kHz se re-muestrean).
- Decodificación híbrida CTC/atención con beam search configurable (beam 20 por defecto).
- Integración de modelo de lenguaje a nivel de carácter para mejorar la precisión (reduce el WER de 30,3 % a 26,3 % en test).
- Inferencia directa mediante `Speech2Text.from_pretrained` de ESPnet2.
- No soporta tool calling, agentes, visión, audio generativo ni otras modalidades.
- Capacidad multilingüe: no; únicamente marathi.

## Casos de uso

- Transcripción de voz leída en marathi para corpus y archivos: el modelo convierte grabaciones de 16 kHz en texto con un WER del 26,3 %, adecuado para digitalizar material de lectura en marathi.
- Subtitulado y accesibilidad de contenido en marathi: integrable en pipelines de transcripción por lotes con ESPnet2, procesando enunciados de hasta 12 s.
- Investigación en ASR de lenguas con recursos limitados: línea base reproducible con receta y checkpoints públicos para comparar técnicas de aumento de datos o decodificación.
- Evaluación de modelos de lenguaje para marathi: las transcripciones generadas sirven para medir perplexity o entrenar LM de dominio.
- Sistemas de búsqueda sobre audio en marathi: indexación de grabaciones mediante transcripción previa fuera de línea.
- Análisis de corpus lingüísticos: extracción de estadísticas y anotaciones sobre voz leída en marathi con CER del 11,7 % en test.
- Prototipado de asistentes de voz en marathi: componente ASR en demos de investigación, siempre que el uso sea no comercial.

## Benchmarks y rendimiento

Resultados publicados en la model card (split por transcripción, test con 9.108 enunciados y 64.994 palabras):

| Dataset | Decodificación | WER (%) | CER (%) | S.Err (%) |
|---|---|---|---|---|
| marathi_test | Con LM (`lm_weight=0.3`) | 26,3 | 11,7 | 78,7 |
| marathi_test | Sin LM (`lm_weight=0.0`) | 30,3 | 12,5 | 84,4 |
| marathi_dev | Con LM | 24,8 | 10,3 | 73,7 |
| marathi_dev | Sin LM | 28,2 | 10,8 | 79,5 |

Desglose de errores en test con LM: sustitución 21,1 %, borrado 2,2 %, inserción 3,1 % (WER); sustitución 5,4 %, borrado 3,9 %, inserción 2,4 % (CER). No se han publicado resultados de benchmarks en la información disponible más allá de estos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el repo ocupa 0,3 GB y la arquitectura es pequeña (encoder de 256 dimensiones), por lo que cabe en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no se especifican modelos concretos.
- Cabe en consumer GPU: sí, por el tamaño reducido del checkpoint (0,3 GB en disco), aunque no se detallan modelos concretos.
- Opciones de despliegue: ESPnet2 (`espnet2.bin.asr_inference.Speech2Text`), con dependencias de PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La model card advierte que los resultados no son comparables con trabajos previos porque el split no es oficial, y que las revisiones anteriores del propio repositorio (`2469f97` y `c5268ee`) usaban splits distintos con resultados no equiparables (24,9 % y 27,3-28,5 % de WER).

| Modelo | Parametros | Contexto | WER test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| espnet/marathi_lrec2020 (rev. actual) | no disponible | no disponible | 26,3 % (con LM) | CC BY-NC 4.0 | Hugging Face |
| espnet/marathi_lrec2020 rev. `2469f97` | no disponible | no disponible | 24,9 % (con LM, split antiguo con fuga) | CC BY-NC 4.0 | Hugging Face |
| espnet/marathi_lrec2020 rev. `c5268ee` | no disponible | no disponible | 24,9 % (con LM, split antiguo) | CC BY-NC 4.0 | Hugging Face |

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial, heredado del corpus de entrenamiento (Abraham et al., LREC 2020).
- El split de datos no es oficial, por lo que los resultados no son comparables con la literatura previa.
- Todos los hablantes (31) aparecen en train, dev y test; solo las transcripciones son nuevas en dev y test.
- Tasa de error de frase (S.Err) alta: 78,7 % en test con LM, lo que indica que la mayoría de enunciados contienen al menos un error.
- Entrenado solo con voz leída y crowdsourced; el rendimiento en voz espontánea, ruido o acentos no está documentado.
- Audio de entrada limitado a 16 kHz mono; las grabaciones originales de 8 kHz se re-muestrean.
- Enunciados de entrenamiento de hasta 12 s; no se especifica comportamiento con audios más largos.
- Solo marathi; no hay soporte multilingüe ni de otras modalidades.
- Riesgo de alucinación y errores de sustitución elevados (21,1 % en test), especialmente en nombres propios y términos fuera del dominio del corpus.
- No se han publicado datos de parámetros totales, cuantización ni latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/espnet/marathi_lrec2020
- Repositorio ESPnet: https://github.com/espnet/espnet/
- Pull request de la receta: https://github.com/espnet/espnet/pull/6939
- Instrucciones de instalación de ESPnet: https://espnet.github.io/espnet/installation.html
- Corpus IndicCorpora (IIT Bombay): https://www.cse.iitb.ac.in/~pjyothi/indiccorpora/#marathi
- Paper de referencia (arXiv): https://arxiv.org/abs/1804.00015
- Revisión anterior `2469f97`: https://huggingface.co/espnet/marathi_lrec2020/tree/2469f97efcf4b4f38695d215fcd11573b8f81c1a
- Revisión anterior `c5268ee`: https://huggingface.co/espnet/marathi_lrec2020/tree/c5268ee31f668dfbd76bc2d3552efcf3159faee5
