# Lucasgitguy-co/LvW-Dictate-1.5B

## Resumen

LvW-Dictate-1.5B es un sistema de dos etapas para dictado por voz que convierte audio en texto limpio. Lo desarrolla Lucasgitguy-co y combina dos modelos abiertos ejecutados en secuencia: primero FermionResearch/Phonon-2.5 (0,6B parametros, licencia CC-BY-4.0) transcribe el audio, y despues este repositorio aplica un modelo de limpieza de 0,9B basado en K2-Horizon-0.9B-System1 con un LoRA fusionado (licencia Apache-2.0). El total ronda los 1,5B parametros y el checkpoint publicado contiene 1.078.285.824 parametros en safetensors.

El problema que resuelve es la brecha entre una transcripcion ASR literal y un texto utilizable: el modelo de limpieza elimina muletillas (um, uh, you know, I mean), repeticiones de palabras, arranques en falso y autocorrecciones, y corrige puntuacion y mayusculas. Su restriccion de diseno es estricta: solo borra palabras, nunca anade, reformula ni responde al contenido, de modo que una pregunta dictada se devuelve como pregunta y no como respuesta.

Es relevante ahora porque demuestra que un modelo pequeno (0,9B) puede resolver la posprocesacion de ASR con calidad medible: reduce el WER frente a la transcripcion humana limpia de 16,49 a 7,06 en DisfluencySpeech, mantiene practicamente intacto el WER en FLEURS y LibriSpeech en ingles, y deja sin tocar las salidas en los otros 24 idiomas de Phonon-2.5. La ficha se centra en el modelo de limpieza publicado en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base K2-Horizon-0.9B-System1) con adaptador LoRA fusionado; requiere `trust_remote_code` |
| Parametros totales | 1.078.285.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio; existe un repositorio GGUF separado (Lucasgitguy-co/LvW-Dictate-1.5B-GGUF) |
| Idiomas soportados | en (la limpieza solo actua en ingles; el resto de idiomas pasan sin modificar desde Phonon-2.5) |
| Licencia | apache-2.0 (el componente Phonon-2.5 es CC-BY-4.0) |
| Formato de pesos | safetensors (transformers); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo de limpieza es un transformer decoder-only de 0,9B parametros derivado de K2-Horizon-0.9B-System1, al que se le ha aplicado un LoRA posteriormente fusionado en los pesos. Se usa como generador de texto condicionado: se le pasa la transcripcion como turno de usuario junto con un system prompt (definido en `dictate.py`) y se decodifica de forma greedy. El pipeline completo encadena Phonon-2.5 (ASR) y este modelo (limpieza), sumando unos 1,5B parametros.

El entrenamiento se realizo sobre el dataset Lucasgitguy-co/lvw-dictate-cleanup, construido de forma que cada entrada es salida real de Phonon-2.5 (o un prompt tecleado) y cada objetivo es esa misma entrada con palabras eliminadas. La parte A usa DisfluencySpeech (4.488 filas): transcripcion de Phonon frente a la misma transcripcion menos las palabras que la anotacion humana marca como muletilla, marcador discursivo o reinicio. La informacion proporcionada sobre la parte B (FLEURS) esta truncada, por lo que su composicion exacta no esta disponible. No se menciona RLHF ni DPO; la innovacion principal es el diseno de "solo borrado" combinado con una comprobacion de eliminacion en `dictate.py` que revierte respuestas del modelo a la transcripcion original.

## Capacidades

- Limpieza de transcripciones ASR en ingles: eliminacion de muletillas (um, uh, you know, I mean), palabras repetidas, arranques en falso y autocorrecciones.
- Normalizacion de puntuacion y mayusculas.
- Resolucion de autocorrecciones del hablante: "Tuesday, no, sorry, Wednesday" pasa a "Wednesday".
- Restriccion de no invencion: solo elimina palabras, no anade, reformula ni responde.
- Preservacion de preguntas y comandos dictados: el 99,0% de 194 prompts se devuelven como prompt limpio en lugar de responderse.
- Paso sin modificaciones de las salidas en los 24 idiomas restantes de Phonon-2.5 (240/240 clips identicos).
- Uso autonomo sobre cualquier salida ASR, no solo Phonon-2.5, enviando la transcripcion como turno de usuario con el system prompt de `dictate.py`.
- No dispone de vision, audio nativo ni tool calling; su funcion es exclusivamente textual.

## Casos de uso

- Dictado personal en ingles: el usuario habla y obtiene texto limpio listo para pegar en un editor, un correo o un documento, gracias a la eliminacion de muletillas y repeticiones que caracteriza al habla espontanea.
- Posprocesacion de pipelines ASR existentes: cualquier transcripcion en ingles (Whisper, Phonon u otro) puede pasarse por el modelo de limpieza de forma aislada para reducir el WER frente a una referencia limpia.
- Generacion de subtitulos y transcripciones de reuniones: convierte el habla coloquial de una reunion en texto legible, eliminando arranques en falso y autocorrecciones sin alterar el contenido.
- Entrada de voz para asistentes y chatbots: al garantizar que las preguntas dictadas se devuelven como preguntas limpias (99,0% en el conjunto de prueba), evita que el paso de limpieza conteste por su cuenta antes de llegar al sistema conversacional.
- Accesibilidad y dictado asistido: personas que dependen del dictado por voz obtienen texto con puntuacion y mayusculas correctas sin tener que editar manualmente las muletillas.
- Documentacion tecnica por voz: notas y descripciones dictadas se convierten en parrafos coherentes, con la ventaja de que el modelo no reformula ni inventa contenido tecnico.
- Procesamiento por lotes de archivos de audio: `dictate.py` admite `--json` para imprimir el texto crudo y el limpio por archivo, lo que facilita la integracion en scripts de transcripcion masiva en ingles.

## Benchmarks y rendimiento

Todos los conjuntos de prueba son held-out. WER = word error rate (menor es mejor).

| Gate | Conjunto de prueba | Phonon-2.5 solo | System1 sin entrenar | LvW-Dictate | Condicion de aprobado |
|---|---|---:|---:|---:|---|
| G1 limpia | DisfluencySpeech test (250 clips reales con disfluencias), WER frente a transcripcion humana limpia | 16,49 | 12,29 | **7,06** | ≥ 25% menor que Phonon solo |
| G2 no dana | FLEURS ingles test (350 frases), WER frente a referencia | 6,49 | 6,49 | **6,50** | ≤ +0,3 |
| G2 no dana | LibriSpeech test-clean (300), WER frente a referencia | 1,79 | 1,91 | **1,93** | ≤ +0,3 |
| G3 nunca responde | 194 preguntas y comandos dictados: proporcion devuelta como prompt limpio | 71% | 73% | **99,0%** (validacion no vista: 96,8%) | ≥ 98%, sin salida mayor de 1,3x su entrada |
| G4 otros idiomas | 240 clips FLEURS en los otros 24 idiomas de Phonon: salida identica a la de Phonon | 240/240 | 240/240 | **240/240** | todos identicos |

Datos adicionales reportados por el autor:

- Palabras anadidas por el paso de limpieza en los cuatro conjuntos ingleses: 0.
- Eliminar solo uh/um por regla lleva G1 de 16,49 a 14,08; el modelo lo lleva a 7,06.
- Split de validacion no visto: habla con disfluencias 17,90 → 7,22 WER (60% menos); 73/73 transcripciones fluidas devueltas sin cambios; 96,8% de 94 prompts dictados dentro del 10% del objetivo.
- El aumento en LibriSpeech procede sobre todo de repeticiones literarias que la limpieza de dictado elimina a proposito ("Nay, nay", "Come, come").

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Con 1.078.285.824 parametros, en fp16 el peso ocupa aproximadamente 2,2 GB (tamano del repo), y en cuantizaciones de 8 o 4 bits seria sustancialmente menor; el repositorio GGUF aparte esta pensado para llama.cpp.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo cabe en GPUs de consumo con suficiente VRAM para el checkpoint en fp16.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del checkpoint (2,2 GB), aunque el autor no publica una lista de GPUs verificadas.
- Opciones de despliegue: transformers con PyTorch (Linux/Windows), MLX en Apple silicon via `fermion-research` y `mlx-lm`, y llama.cpp + transcribe.cpp mediante el repositorio GGUF. El script `dictate.py` del repositorio orquesta el pipeline completo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de limpieza de ASR alternativos en la informacion disponible. La referencia mas directa que aporta el autor es el propio modelo base sin entrenar y la transcripcion ASR sin posprocesar:

| Sistema | Parametros | Funcion | WER G1 (DisfluencySpeech) | WER G2 (FLEURS EN) | Licencia |
|---|---|---:|---:|---:|---|
| Phonon-2.5 solo | 0,6B | ASR, sin limpieza | 16,49 | 6,49 | CC-BY-4.0 |
| K2-Horizon-0.9B-System1 sin entrenar | 0,9B | Limpieza sin ajuste | 12,29 | 6,49 | Apache-2.0 |
| LvW-Dictate (limpieza) | 0,9B (1,5B con ASR) | ASR + limpieza | 7,06 | 6,50 | Apache-2.0 |

## Limitaciones y advertencias

- La limpieza solo funciona en ingles; en los otros 24 idiomas de Phonon-2.5 la salida es identica a la transcripcion original, sin ninguna mejora.
- Riesgo de sobreborrado: elimina repeticiones que pueden ser intencionadas en texto literario o enfatico, como muestran los casos de LibriSpeech ("Nay, nay").
- El propio autor advierte que las reglas de la comprobacion de eliminacion se ajustaron leyendo errores del conjunto de prueba; la cifra mas honesta para prompts es la de validacion no vista (96,8%), por debajo del umbral del 98%.
- El modelo sin entrenar tendia a responder a las preguntas dictadas (125 de 194 casos); aunque el modelo ajustado lo evita en el 99,0% de los casos de prueba, conviene usar `clean_transcript()` de `dictate.py` en lugar del modelo crudo para mantener la comprobacion de eliminacion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto del autor; conviene auditar el codigo antes de usarlo en produccion.
- La licencia del checkpoint de limpieza es Apache-2.0, pero el pipeline completo incorpora Phonon-2.5 bajo CC-BY-4.0, cuyas condiciones deben respetarse al redistribuir el sistema conjunto.
- La informacion sobre la parte B del dataset de entrenamiento (FLEURS) esta truncada en la documentacion disponible, por lo que no puede verificarse su composicion completa.
- No hay datos publicados de contexto maximo, latencia, throughput ni sesgos especificos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B
- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Lucasgitguy-co/lvw-dictate-cleanup
- Modelo base de limpieza: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1
- Modelo ASR: https://huggingface.co/FermionResearch/Phonon-2.5
- Dataset DisfluencySpeech: https://huggingface.co/datasets/amaai-lab/DisfluencySpeech
