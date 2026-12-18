# asakr-ai/araseg-2026-knights-st

## Resumen

`asakr-ai/araseg-2026-knights-st` es el sistema final presentado por Knights Lab (Universidad de Alejandria) en la tarea compartida AraSeg 2026, en la modalidad Paragraph-Aware y pista cerrada. No es un modelo generativo, sino un ensemble de siete codificadores BERT en arabe especializados en segmentacion de frases a nivel de token: reciben un documento como secuencia de palabras y predicen, para cada palabra, si termina una frase.

El sistema combina cinco familias de encoders arabes (AraBERT-large, CAMeLBERT-Mix, CAMeLBERT-MSA, ARBERTv2 y AraELECTRA) con cabezas lineales de clasificacion binaria por sub-palabra. La decision final promedia los logits de los siete miembros con umbral 0,60 y fuerza un limite de frase antes de cada salto de parrafo. Alcanza un F1 a nivel de frontera de 95,2 en desarrollo, 94,7 en test publico y 94,8 en test ciego, frente a 92,8 y 93,9 del baseline de los organizadores.

Su relevancia radica en que la segmentacion de frases en arabe es un paso previo critico para pipelines de NLP (traduccion, resumen, recuperacion, analisis morfologico) y en que el ensemble demuestra que la combinacion entre familias de encoders, junto con preentrenamiento adaptado a la tarea (TAPT), supera a modelos individuales mas grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 7 codificadores tipo BERT con cabeza lineal de clasificacion de tokens (token-classification) |
| Parametros totales | No disponible de forma agregada; incluye un miembro large (AraBERT-large) y seis miembros base. Tamaño del repositorio: 6,8 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 sub-palabras por ventana, con ventanas solapadas para documentos mas largos (solapamiento de 128 o 256 sub-palabras segun miembro) |
| Tipos de cuantizacion | Exportacion ONNX en media precision (fp16) para un miembro; pesos PyTorch en safetensors sin cuantizacion indicada |
| Idiomas soportados | Arabe (ar), arabe estandar moderno con puntuacion y saltos de parrafo |
| Licencia | Other (pesos compartidos para uso en investigacion, sujetos a las licencias de los modelos base) |
| Formato de pesos | safetensors (cada miembro: `model.safetensors` con `encoder.*` y `head.*`), ONNX para el miembro ARBERTv2, y ficheros `araseg.json` con configuracion de ventana y umbral |

## Arquitectura y entrenamiento

El sistema es un ensemble de siete modelos de clasificacion de tokens, cada uno formado por un encoder preentrenado en arabe (AraBERT-large, CAMeLBERT-Mix, CAMeLBERT-MSA, ARBERTv2 y AraELECTRA) con una cabeza lineal aplicada sobre la primera sub-palabra de cada palabra. Los documentos largos se dividen en ventanas solapadas de 512 sub-palabras y el logit de cada palabra se promedia entre las ventanas que la contienen. Los saltos de parrafo se representan con un token dedicado `[NEWLINE]` y se fuerza una frontera de frase antes de cada uno.

El entrenamiento se realizo exclusivamente sobre los 174 documentos oficiales de entrenamiento (pista cerrada), reservando el conjunto de desarrollo solo para seleccionar checkpoints y umbrales. Tres de los miembros de AraBERT-large usan TAPT (preentrenamiento continuado con enmascaramiento de lenguaje sobre el texto del conjunto de entrenamiento) junto con R-Drop y suavizado de fronteras; CAMeLBERT-Mix y CAMeLBERT-MSA usan TAPT; ARBERTv2 y AraELECTRA usan R-Drop y suavizado de fronteras. La prediccion final promedia los logits de clase 1 de los siete miembros con peso igual, aplica un umbral de 0,60 y fuerza frontera antes de cada salto de parrafo.

## Capacidades

- Segmentacion de frases en arabe a nivel de palabra: predice si una palabra cierra una frase.
- Manejo de documentos largos mediante ventanas solapadas de 512 sub-palabras con promediado de logits.
- Tratamiento explicito de saltos de parrafo mediante el token `[NEWLINE]` y forzado de frontera.
- Tokenizacion especifica de la tarea (puntuacion como tokens separados, coma arabe como `,`, sin diacriticos).
- Exportacion ONNX de un miembro (ARBERTv2) para inferencia en navegador.
- Seleccion de miembro individual para inferencia mas rapida en CPU.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Preprocesamiento para traduccion automatica: dividir documentos arabes en frases antes de enviarlos a un sistema de traduccion, usando el ensemble completo cuando hay GPU disponible para maximizar la precision de fronteras.
- Construccion de corpus y alineacion de frases: segmentar textos arabes para generar pares alineados en tareas de traduccion o comparacion de corpus, aprovechando el F1 de 94,8 en test ciego.
- Analisis morfologico y sintactico: alimentar parsers y etiquetadores morfologicos con frases correctamente delimitadas, evitando errores de frontera que degradan el analisis posterior.
- Resumen automatico extractivo: dividir articulos de prensa arabes en frases para seleccionar oraciones candidatas y construir resumenes.
- Recuperacion de informacion y busqueda: indexar documentos arabes a nivel de frase para mejorar la precision de la busqueda y la calidad de los fragmentos devueltos.
- Demo interactiva en navegador: usar la exportacion ONNX del miembro ARBERTv2 en la Space del autor para probar la segmentacion sin infraestructura GPU.
- Evaluacion de sistemas de NLP: servir como componente de referencia en pipelines de investigacion que necesiten segmentacion de frases en arabe estandar moderno con puntuacion.

## Benchmarks y rendimiento

Metrica oficial: F1 a nivel de frontera, promediado por documento (macro).

| Sistema | Dev | Test publico | Test ciego |
|---|---|---|---|
| Baseline de los organizadores | – | 92,8 | 93,9 |
| Ensemble final (este sistema) | 95,2 | 94,7 | 94,8 |

Rendimiento por miembro (F1 en desarrollo y test, con umbral propio ajustado en desarrollo):

| Miembro | Encoder | Entrenamiento | Solapamiento | Dev F1 | Test F1 |
|---|---|---|---|---|---|
| `arabert-large-tapt-rdrop-bs-seed42` | AraBERT-large | TAPT + R-Drop + suavizado de fronteras | 128 | 94,46 | 93,81 |
| `arabert-large-tapt-rdrop-bs-seed123` | AraBERT-large | TAPT + R-Drop + suavizado de fronteras | 128 | 94,79 | 94,14 |
| `arabert-large-tapt-rdrop-bs-seed456` | AraBERT-large | TAPT + R-Drop + suavizado de fronteras | 128 | 94,75 | 93,86 |
| `camelbert-mix-tapt-seed42` | CAMeLBERT-Mix | TAPT | 256 | 94,16 | 92,55 |
| `camelbert-msa-tapt-seed456` | CAMeLBERT-MSA | TAPT | 128 | 94,13 | 93,30 |
| `arbertv2-rdrop-bs-seed456` | ARBERTv2 | R-Drop + suavizado de fronteras | 128 | 94,45 | 94,04 |
| `araelectra-rdrop-bs-seed456` | AraELECTRA | R-Drop + suavizado de fronteras | 128 | 94,39 | 93,66 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 6,8 GB y la descarga del modelo completo ronda los 6 GB segun la documentacion del autor.
- GPU recomendada para el ensemble completo de siete miembros; en CPU se recomienda usar un unico miembro.
- Cabe en GPU de consumo: no confirmado, pero un miembro individual (encoder base o large) es viable en GPU de consumo; el ensemble completo requiere mas memoria.
- Opciones de despliegue: PyTorch con el paquete `araseg` del repositorio de GitHub, exportacion ONNX para el miembro ARBERTv2, y la Space de demostracion en navegador.
- Latencia y throughput: no disponibles; el autor indica que el ensemble completo es mas lento y que un miembro individual es "mucho mas rapido".

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en segmentacion arabe | Licencia |
|---|---|---|---|---|---|
| `asakr-ai/araseg-2026-knights-st` | Ensemble de 7 encoders | No disponible (repo 6,8 GB) | 512 sub-palabras por ventana solapada | F1 94,8 en test ciego (AraSeg 2026) | Other (investigacion) |
| Baseline de AraSeg 2026 | No disponible | No disponible | No disponible | F1 93,9 en test ciego | No disponible |
| Miembro individual `arbertv2-rdrop-bs-seed456` | Encoder unico | No disponible | 512 sub-palabras | F1 94,04 en test | Sujeto a ARBERTv2 |
| Miembro individual `arabert-large-tapt-rdrop-bs-seed123` | Encoder unico | No disponible | 512 sub-palabras | F1 94,14 en test | Sujeto a AraBERT-large |

No se dispone de datos de otros sistemas de segmentacion de frases en arabe en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado solo en arabe estandar moderno con puntuacion y saltos de parrafo disponibles (condicion PA); texto sin puntuacion (NoPnx), sin saltos de parrafo (NP) o en dialecto arabe no ha sido probado.
- La mayoria de los errores restantes se deben a puntuacion ambigua, especialmente la coma, que es a la vez la frontera mas omitida y la mas sobrepredicha.
- Licencia "other": los pesos son ajustes finos de cinco encoders publicos; CAMeLBERT-Mix y CAMeLBERT-MSA son Apache-2.0, pero AraBERT-large, ARBERTv2 y AraELECTRA no declaran licencia en sus paginas, por lo que los pesos se comparten para investigacion y su uso queda sujeto a los terminos de los modelos base.
- El uso comercial no esta garantizado por la licencia declarada.
- El ensemble completo requiere GPU; en CPU solo es practico un miembro individual.
- El formato de entrada es estricto: requiere la tokenizacion AraSeg (puntuacion separada, coma arabe como `,`, sin diacriticos, `\n` en cada salto de parrafo); usar `araseg.pretokenize` para convertir texto crudo.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si hay riesgo de fronteras erroneas en texto ambiguo o fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/asakr-ai/araseg-2026-knights-st
- Demo Space: https://huggingface.co/spaces/asakr-ai/araseg-2026-knights-st-demo
- Codigo (GitHub): https://github.com/Body123/araseg-2026-knights-st
- Paper (ACL Anthology): https://aclanthology.org/2026.arabicnlp-sharedtasks.116/
- Dataset: MBZUAI/AraSeg-2026-Shared-Task-PA
- Modelos base: aubmindlab/bert-large-arabertv02, CAMeL-Lab/bert-base-arabic-camelbert-mix, CAMeL-Lab/bert-base-arabic-camelbert-msa, UBC-NLP/ARBERTv2, aubmindlab/araelectra-base-discriminator
