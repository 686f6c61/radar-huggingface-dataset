# Flo976/w2v-bert-malagasy

## Resumen

w2v-bert-malagasy es un modelo de reconocimiento automático del habla (ASR) para malgache, publicado por el usuario Flo976 en Hugging Face. Se trata de un fine-tuning de w2v-BERT 2.0 (arquitectura wav2vec2-bert de Meta) sobre el checkpoint intermedio `badrex/w2v-bert-2.0-malagasy-asr`, orientado a transcripción de voz en malgache oficial y en diez variedades regionales de Madagascar.

El modelo resuelve un problema de baja disponibilidad de recursos: el malgache es una lengua de bajos recursos con escasa cobertura en sistemas ASR comerciales. La versión 4 (actualizada en diciembre de 2026) reduce el error de palabra (WER) en las diez variedades regionales del 53,75 % al 48,45 % y en habla leída de MAIDI del 9,15 % al 8,42 %, manteniéndose en torno al 10,2 % en frases cortas de malgache oficial con modelo de lenguaje KenLM. Su relevancia actual radica en que ofrece una base abierta (CC-BY-4.0) para pipelines de transcripción de audio malgache, con variantes para CPU (ONNX int8) y componentes auxiliares de puntuación y modelo de lenguaje.

Cuenta con 605.722.475 parámetros, salida CTC y soporte para once códigos de idioma/variedad (`mg`, `bhr`, `bmm`, `bzc`, `msh`, `skg`, `tdx`, `tkg`, `txy`, `xmv`, `xmw`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-bert (w2v-BERT 2.0) con cabeza CTC |
| Parametros totales | 605.722.475 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio; evaluado con clips de 2–8 s y clips completos) |
| Tipos de cuantizacion | no disponible en el repo principal; existe variante ONNX int8 para CPU (`Flo976/w2v-bert-malagasy-onnx-int8`) |
| Idiomas soportados | mg (malgache oficial) y diez variedades regionales: bhr, bmm, bzc, msh, skg, tdx, tkg, txy, xmv, xmw |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (librería transformers); variante ONNX int8 disponible por separado |

## Arquitectura y entrenamiento

El modelo parte de w2v-BERT 2.0, un encoder de tipo transformer con preentrenamiento auto-supervisado sobre audio (aprendizaje contrastivo y predicción enmascarada) que Meta publicó como checkpoint multilingüe de referencia. Sobre ese backbone se aplica un ajuste fino supervisado con salida CTC (Connectionist Temporal Classification), lo que permite transcripción sin alineamientos forzados y decodificación con modelo de lenguaje externo (KenLM 4-gram v3).

El fine-tuning se realizó sobre el checkpoint `badrex/w2v-bert-2.0-malagasy-asr` y los datos citados en la model card incluyen `badrex/malagasy-speech-full`, `facebook/omnilingual-asr-corpus` (diez variedades regionales de malgache con hablantes no vistos) y `assomaidi/ENGBENCHMARK_MLG_1_1993` (habla leída MAIDI). La model card no detalla el número exacto de horas de audio, la composición del dataset ni si se aplicaron técnicas de RLHF (no aplicables por ser ASR) o aumentación específica. Sí documenta una corrección de decodificación sobre `pyctcdecode` 0.5.0 (issue 120) que reduce el WER en frases cortas de 11,61 % a 10,20 % sin reentrenamiento.

## Capacidades

- Transcripción automática de voz (ASR) en malgache oficial y diez variedades regionales.
- Decodificación greedy (CTC) o con modelo de lenguaje externo KenLM 4-gram v3 (recomendado para reducir el WER).
- Combinable con modelo de puntuación separado (`Flo976/malagasy-punctuation`) para añadir signos.
- Pipeline `automatic-speech-recognition` de transformers, compatible con `pipeline("automatic-speech-recognition")`.
- Endpoints compatibles según los tags del Hub (`endpoints_compatible`).
- Soporte de habla de hablantes no vistos en entrenamiento (evaluación con `held-out speakers` en Omnilingual ASR Corpus).
- No realiza traducción, no genera texto a partir de texto ni incorpora visión: es exclusivamente un modelo de reconocimiento del habla.

## Casos de uso

- Transcripción de audios de malgache oficial en aplicaciones de dictado o grabación de reuniones: con 8,87 % de WER en clips completos y 10,2 % en frases cortas con KenLM, es adecuado para generar transcripciones revisables en entornos administrativos, educativos o informativos.
- Indexación y búsqueda de archivos sonoros en malgache: el modelo permite convertir horas de audio en texto indexable; en variedades regionales, con WER en torno al 48 %, sirve para búsqueda y ordenación aunque no para transcripción publicable.
- Pre-transcripción de grabaciones regionales para posterior revisión humana: las variedades `bhr`, `bmm`, `bzc`, `msh`, `skg`, `tdx`, `tkg`, `txy`, `xmv`, `xmw` se benefician de una primera pasada automática que un lingüista revisa.
- Digitalización de corpus lingüísticos: al estar entrenado sobre corpus como `facebook/omnilingual-asr-corpus` y MAIDI, encaja en proyectos de documentación de lenguas malgaches con hablantes no vistos.
- Integración en pipelines de subtitulado automático: la salida CTC se puede combinar con el modelo de puntuación (`malagasy-punctuation`) para obtener transcripciones con puntuación básica.
- Despliegue en entornos con recursos limitados: la variante ONNX int8 (`w2v-bert-malagasy-onnx-int8`) permite inferencia en CPU, útil para administraciones o radios locales sin GPU.
- Generación de datasets de voz etiquetados para entrenar o evaluar otros sistemas ASR en malgache.

## Benchmarks y rendimiento

Resultados declarados por el autor (`verified: false` en el model-index) sobre hablantes no vistos en entrenamiento:

| Conjunto / tarea | Métrica | Valor |
|---|---|---|
| Malagasy Speech Full — test, frases cortas (2–8 s) | WER (KenLM 4-gram v3 + regla de apóstrofo) | 10,20 % |
| Malagasy Speech Full — test, frases cortas (2–8 s) | WER (greedy) | 12,22 % |
| Malagasy Speech Full — test, frases cortas (2–8 s) | CER (greedy) | 3,19 % |
| Malagasy Speech Full — test, clips completos | WER (KenLM 4-gram v3 + regla de apóstrofo) | 8,87 % |
| Malagasy Speech Full — test, clips completos | WER (greedy) | 10,67 % |
| Malagasy Speech Full — test, clips completos | CER (greedy) | 2,55 % |
| Omnilingual ASR Corpus — diez variedades regionales, hablantes no vistos | WER (greedy) | 50,67 % |
| Omnilingual ASR Corpus — diez variedades regionales, hablantes no vistos | CER (greedy) | 15,68 % |
| MAIDI habla leída, recolector no visto | WER (KenLM 4-gram v3 + regla de apóstrofo) | 8,42 % |
| MAIDI habla leída, recolector no visto | WER (greedy) | 12,67 % |

Comparativa con la versión anterior (datos de la model card):

| Conjunto / tarea | Versión 3 | Versión 4 |
|---|---|---|
| Malgache oficial, frases cortas | 10,32 % | 10,20 % |
| Malgache oficial, clips completos | 8,96 % | 8,87 % |
| Habla leída MAIDI | 9,15 % | 8,42 % |
| Diez variedades regionales | 53,75 % | 48,45 % |

Los resultados del model-index constan como no verificados (`verified: false`) en los metadatos del Hub. La model card menciona además una comparación con 10 modelos públicos, pero no se ha incluido en la información disponible la tabla detallada de esa comparación.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa: en torno a 2,4 GB solo para pesos en fp32 y ~1,2 GB en fp16 (605 M de parámetros); a ello se suman el cómputo del encoder (clips de 2–8 s o clips completos) y, si se usa, el estado del decodificador KenLM.
- GPU recomendadas: A100, H100 o L40S para lotes grandes y throughput alto; RTX 4090, A10G o RTX 3090 para procesamiento por lotes de clips; T4 o L4 para cargas moderadas.
- GPU de consumo: cabe en cualquier GPU con 4 GB o más de VRAM, siempre que el clip se procese en fp16; funciona también en GPUs más pequeñas si se tratan los clips por separado.
- Opciones de despliegue: `transformers` con `pipeline("automatic-speech-recognition")`, endpoints de inferencia del Hub, ONNX Runtime con la variante int8 para CPU; vLLM, llama.cpp, Ollama o TGI no son aplicables directamente porque es un modelo de audio a texto, no un LLM.
- Latencia y throughput: no disponible (no publicados en la información proporcionada).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento (WER malgache oficial) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **w2v-bert-malagasy (Flo976, v4)** | 605,7 M | Clips de audio (evaluado en 2–8 s y completos) | 10,20 % frases cortas; 8,87 % clips completos (con KenLM) | CC-BY-4.0 | Hugging Face, ONNX int8, demo |
| badrex/w2v-bert-2.0-malagasy-asr | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Versión 3 de w2v-bert-malagasy (revisión `v3`) | no disponible | Clips de audio | 10,32 % frases cortas; 8,96 % clips completos | CC-BY-4.0 | Revisión `v3` del mismo repo |
| Otros modelos públicos comparados (10 según la model card) | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona que el autor comparó el modelo con diez modelos públicos, pero los detalles no están en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento insuficiente en variedades regionales: WER en torno al 50,67 % (48,45 % en la comparativa frente a la versión 3), es decir, aproximadamente una palabra de cada dos falla. La propia model card restringe su uso a búsqueda, ordenación o pre-transcripción con revisión humana.
- Evaluaciones no verificadas: los resultados del model-index constan como `verified: false` y corresponden a conjuntos de test propios del autor.
- Dependencia del decodificador: los WER con KenLM suponen el uso de `pyctcdecode` 0.5.0 con la corrección del issue 120 y la regla del apóstrofo; sin esa corrección, la model card reporta un caso de 11,61 % en frases cortas.
- Un solo idioma y sus variedades: únicamente malgache oficial y diez variedades; no cubre otras lenguas de Madagascar distintas de las variantes `bhr`, `bmm`, `bzc`, `msh`, `skg`, `tdx`, `tkg`, `txy`, `xmv`, `xmw`.
- Riesgo de alucinación en CTC: en clips con ruido, música o silencios largos los modelos CTC pueden generar secuencias repetidas o inserciones; la model card no documenta mitigaciones específicas.
- Licencia CC-BY-4.0: permite uso comercial y derivados con atribución, pero obliga a citar autor y licencia.
- Sesgos: no hay información publicada sobre sesgos por género, edad o acento dentro de las variedades regionales.
- Tamaño del repositorio: 9,7 GB, considerable para descarga y almacenamiento en comparación con la variante ONNX int8.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Flo976/w2v-bert-malagasy
- Demo en Spaces: https://huggingface.co/spaces/Flo976/malagasy-asr-demo
- Modelo de lenguaje KenLM 4-gram v3: https://huggingface.co/Flo976/malagasy-kenlm-4gram-v3
- Modelo de puntuación: https://huggingface.co/Flo976/malagasy-punctuation
- Versión ONNX int8 para CPU: https://huggingface.co/Flo976/w2v-bert-malagasy-onnx-int8
- Checkpoint base: https://huggingface.co/badrex/w2v-bert-2.0-malagasy-asr
- Dataset `badrex/malagasy-speech-full`: https://huggingface.co/datasets/badrex/malagasy-speech-full
- Dataset `facebook/omnilingual-asr-corpus`: https://huggingface.co/datasets/facebook/omnilingual-asr-corpus
- Dataset `assomaidi/ENGBENCHMARK_MLG_1_1993`: https://huggingface.co/datasets/assomaidi/ENGBENCHMARK_MLG_1_1993
- Issue de `pyctcdecode` 120: https://github.com/kensho-technologies/pyctcdecode/issues/120
