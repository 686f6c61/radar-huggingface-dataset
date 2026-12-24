# kolai-he/KolAI-Nikud

## Resumen

KolAI-Nikud (nombre interno HebNikud v10c) es un modelo de grapheme-to-phoneme (G2P) para hebreo que asigna nikud (diacritics vocalicos) y acento lexico, empaquetado en formato ONNX de cuatro entradas (input_ids, attention_mask, speaker, target_speaker). Lo desarrolla kolai-he y se publica con pesos abiertos bajo licencia Apache-2.0 como reemplazo directo de notmax123/RenikudPlus y de showf/hebnikud-v9, a los que sustituye en el stack publico HebVoice y bajo el motor de voz hebrea de ICALL en produccion.

El modelo resuelve un paso previo critico en cualquier pipeline de texto a voz en hebreo: convertir texto consonantal sin vocales (sin nikud) en una transcripcion fonetica correcta. Sin nikud, los homografos del hebreo (por ejemplo, los distintos sentidos de una misma secuencia de letras) se pronuncian igual o se eligen de forma incorrecta, lo que degrada gravemente la calidad de la sintesis. KolAI-Nikud es un fine-tuning de RenikudPlus creado por Maxim Melichov (autor de BlueTTS), con un peso duplicado en la funcion de perdida sobre homografos durante parte del entrenamiento.

Es relevante ahora porque el modelo queda a 0.3 puntos del mejor modelo abierto anterior en MILIM-Bench (73,08 % frente a 73,38 %) y reduce de forma sustancial el WER en dominio telefonico y en homografos. El repositorio distribuye dos pesos ONNX (FP16 de ~619 MB e INT8 de ~312 MB) y un wrapper de inferencia de referencia, con un rendimiento de aproximadamente 9 ms por frase en GPU CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; modelo neuronal de G2P heredero de RenikudPlus (4 entradas: input_ids, attention_mask, speaker, target_speaker) |
| Parametros totales | No disponible (el autor indica 404 tensores en los pesos de partida de RenikudPlus) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (saverness de pesos) e INT8 dinamica; FP16 recomendado en GPU, INT8 para CPU |
| Idiomas soportados | Hebreo (he) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (kolai-nikud-v10c-fp16.onnx, ~619 MB; kolai-nikud-v10c-int8.onnx, ~312 MB) |
| Modelo base | notmax123/RenikudPlus |
| Tareas | G2P, nikud, acento lexico, fonemizacion para TTS |
| Libreria | onnx (renikud_onnx) |
| Tamano del repositorio | 0,9 GB |
| Execution providers | CUDAExecutionProvider (GPU, ~9 ms por frase); opcion CPU con INT8 |
| Hashing | SHA-256 FP16: 4fedaef64c5c41cc528da93858ae5940eb2c5bb089d29e8a44f93c57204a42e2; INT8: 55438b808b41f4105ed36e5f53b6923e7a95bbd09647f20faaa3e5e74e36923b |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la informacion proporcionada mas alla de que el modelo es un fine-tuning de notmax123/RenikudPlus, con exactamente el mismo formato ONNX de 4 entradas (input_ids, attention_mask, speaker, target_speaker), lo que lo hace intercambiable con el modelo base y con showf/hebnikud-v9. El repositorio contiene 404 tensores heredados de RenikudPlus, sin que el autor informe del numero de capas, dimensiones ocultas o cabezas de atencion.

El entrenamiento se realizo en varias etapas: primero con texto publico en hebreo (Sefaria, Wikipedia, corpus publicos de habla hebrea, texto web HeDC4 y frases originales construidas a mano con homografos), despues una fase corta con datos telefonicos privados de un sistema IVR (no liberados) y frases de homografos con perdida duplicada sobre los mismos, y una pasada final sobre frases publicas multi-palabra con homografos. Las etapas intermedias promediaron varios checkpoints (weight soups, incluida una mezcla con RenikudPlus), y el checkpoint final se selecciono con una regla fijada antes de medir. Todas las frases de benchmark se excluyeron del entrenamiento mediante un filtro de coincidencia exacta y de casi-duplicados Jaccard.

## Capacidades

- Prediccion de nikud (diacritics vocalicos hebreos) sobre texto sin texto vocalizado.
- Asignacion de acento lexico y transcripcion fonetica (fonemizacion) para pipelines de TTS en hebreo.
- Desambiguacion de homografos en contexto, con metricas dedicadas (conjunto "ear-trap" de 48 homografos ambiguos).
- Inferencia en formato ONNX estandar de 4 entradas, lo que permite sustitucion directa de RenikudPlus y hebnikud-v9.
- Ejecucion en GPU (CUDAExecutionProvider, FP16) con latencia de ~9 ms por frase, y en CPU con INT8.
- No es un modelo generativo de texto, ni de codigo, ni de vision, ni soporta tool calling o agentes: es un modelo especializado de G2P.
- Idiomas: unicamente hebreo.

## Casos de uso

- Sintesis de voz en hebreo (TTS): el modelo se usa como preprocesado para convertir texto sin nikud en transcripcion fonetica con acento lexico correcto; la calidad fonetica resultante determina la inteligibilidad de la voz generada, especialmente en homografos. Es el uso principal en el stack HebVoice y en ICALL.
- Sistemas de atencion telefonicos (IVR) en hebreo: el modelo tiene una fase especifica de entrenamiento con frases de telefonia, por lo que gestiona bien menus, numeros, instrucciones y frases halakhicas; logra un WER de 9,22 % en el holdout de telefonia, frente a 12,45 % de hebnikud-v9 y 18,16 % de RenikudPlus.
- Lectura asistida y accesibilidad: para aplicaciones que convierten articulos, libros o noticias en audio en hebreo, el modelo resuelve la vocalizacion antes de alimentar el sintetizador, algo critico para usuarios con discapacidad visual o con trastornos de lectura.
- Integracion en pipelines CI/CD de evaluacion de modelos hebreos: el wrapper renikud_onnx.py permite ejecutar pruebas de regresion automaticas sobre el repositorio de frases criticas y homografos, manteniendo paridad con los datos de MILIM-Bench.
- Investigacion en fonetica hebrea y corpora: al ser un modelo ONNX compacto y reproducible con hashes SHA-256, resulta util para etiquetar automaticamente corpora y entrenar modelos de mayor tamano en cadena.
- Demo de comparacion de modelos G2P: con la misma medida y el mismo scorer que el repositorio MILIM-Bench, sirve como referencia cuantificable frente a LLMs en la tarea de vocalizacion en hebreo (73,08 % de accuracy exacta).
- Educacion del hebreo como segunda lengua: aplicar nikud y fonetica a material didactico, con la advertencia del limite de frases con doble sentido.

## Benchmarks y rendimiento

Datos del repositorio (mismo runtime renikud_onnx.py, FP16 ONNX sobre CUDA), comparados con el modelo base y el modelo abierto anterior:

| Modelo | MILIM-Bench exact (1.653) ↑ | Held-out PER / WER (250 frases) ↓ | Telefonia + halakha holdout (200) WER ↓ | Ear-trap homografos (48) WER ↓ | Frases criticas (10) ↑ |
|---|---:|---:|---:|---:|---:|
| notmax123/RenikudPlus | 71,63 % | 2,14 / 10,20 | 18,16 % | 12,92 % | 3 / 10 |
| showf/hebnikud-v9 | 73,38 % | 2,09 / 9,97 | 12,45 % | 7,43 % | 10 / 10 |
| KolAI-Nikud (v10c) FP16 | 73,08 % | 2,19 / 10,51 | 9,22 % | 4,42 % | 9 / 10 |
| KolAI-Nikud (v10c) INT8 | 73,08 % | 2,25 / 10,63 | 9,10 % | 4,60 % | 9 / 10 |

En el ranking completo de MILIM-Bench (13 columnas publicas, rescorado con src/evaluate.py mas KolAI-Nikud), el modelo queda en el puesto 6 de 13: por debajo de gemini-4-neon (80,34 %), gemini-4-argon (77,31 %), claude-fable-5.2 (76,65 %), gemini-4-hydrogen (76,53 %) y conikud (preview) (73,93 %); y por encima de gemini-3.1-pro (72,05 %), gpt-6-astra-medium (71,20 %), claude-fable-5-medium (68,18 %), gemini-3.7-flash-high-thinking (66,42 %), claude-opus-5-medium (65,15 %), renikud (54,51 %) y phonikud (43,32 %). En CPU el modelo obtiene 73,14 % en MILIM-Bench y en CUDA 73,08 %.

## Requisitos de hardware

- VRAM para inferencia: no se publica una cifra exacta, pero con pesos FP16 de ~619 MB mas buffers de inferencia se puede ejecutar en GPU para consumidores. La versión INT8 (~312 MB) esta pensada para CPU.
- GPU recomendadas: el autor informa de mediciones en RTX 3090 (modelo base y v9) y RTX 4090 (v10c, ~9 ms por frase).
- Cabe en GPU consumer: si, con cualquier GPU NVIDIA con soporte CUDA, por la naturaleza ONNX y el tamano de 619 MB; tambien en CPU con INT8.
- Opciones de despliegue: ONNX Runtime (onnxruntime con CUDAExecutionProvider o CPUExecutionProvider) a traves del wrapper renikud_onnx.py; el modelo alimenta el servidor HebVoice TTS y el stack KolAI/HebSTT.
- Latencia y throughput: ~9 ms por frase en GPU con FP16; no se informa de throughput agregado en lotes ni latencia en CPU mas alla de la tasa de exactitud.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Parametros/arch | Contexto | MILIM-Bench exact | WER telefonico (holdout 200) | Disponibilidad |
|---|---|---|---|---:|---:|---:|---|
| KolAI-Nikud (v10c) | G2P/Nikud ONNX | Apache-2.0 | ~619 MB FP16 / ~312 MB INT8, 4 entradas ONNX | no disponible | 73,08 % | 9,22 % | Hugging Face (0,9 GB repo) |
| showf/hebnikud-v9 | G2P/Nikud ONNX | no disponible | mismo formato de 4 entradas | no disponible | 73,38 % | 12,45 % | Hugging Face |
| notmax123/RenikudPlus | G2P/Nikud (base) | no disponible | base del anterior, 404 tensores | no disponible | 71,63 % | 18,16 % | Hugging Face |
| phonikud | G2P/Nikud | no disponible | no disponible | no disponible | 43,32 % | no disponible | MILIM-Bench (referencia) |
| conikud (preview) | G2P/Nikud | no disponible | no disponible | no disponible | 73,93 % | no disponible | MILIM-Bench (referencia) |

KolAI-Nikud supera a su modelo base RenikudPlus en casi todas las metricas, iguala en la medida y el scorer a hebnikud-v9 en MILIM-Bench (le cede 0,3 puntos) pero le gana de forma clara en telefonia y en el conjunto de homografos. En cambio, el held-out general de frases es ligeramente peor que v9 (10,51 % frente a 9,97 % WER), una trade-off reconocida por el autor.

## Limitaciones y advertencias

- El held-out de frases generales empeora ligeramente respecto a hebnikud-v9 (10,51 % frente a 9,97 % WER). Es una contrapartida real del foco en telefonia y homografos.
- Frase critica fallida: una frase deliberadamente ambigua con la palabra "ספר" (barbero frente a libro) se sigue leyendo mal cuando ambos sentidos aparecen en la misma frase.
- Partes del entrenamiento se basan en frases telefonicas privadas no liberadas; el autor lo advierte, por lo que no todo el corpus de entrenamiento es reproducible.
- Los conjuntos de evaluacion de telefonia/halakha y el "ear-trap" de homografos son privados y no se publican.
- La FP16 y PyTorch presentan 2 frases distintas de 2.161 (ninguna entre las 10 frases criticas); la INT8 es ligeramente menos precisa que la FP16 y esta pensada solo para CPU.
- Modelo exclusivo de hebreo: no sirve para otros idiomas ni para tareas generativas.
- Riesgo de alucinacion inherente a la asignacion de vocalizacion en frases ambiguas; la frase critica fallida es prueba de ello.
- Licencia Apache-2.0 para pesos y wrapper, sin restricciones comerciales declaradas en la informacion proporcionada; el detalle exacto del uso comercial hay que revisarlo en el repositorio.
- No se informa del numero de parametros exacto, la longitud de contexto, ni como se comporta con entradas muy largas (varias frases unidas en un mismo lote).

## Enlaces

- Hugging Face: https://huggingface.co/kolai-he/KolAI-Nikud
- Modelo base: https://huggingface.co/notmax123/RenikudPlus
- Modelo anterior al que sustituye: https://huggingface.co/showf/hebnikud-v9
- Repositorio GitHub (codigo, evaluacion, integracion BlueTTS): https://github.com/kolai-he/KolAI-Nikud
- Solo modelo STT relacionado: https://huggingface.co/kolai-he/KolAI-STT
- Voz de produccion (BlueV3): https://huggingface.co/kolai-he/KolAI-Voice
- BlueTTS (de Maxim Melichov): https://github.com/maxmelichov/BlueTTS
- HebVoice (servidor TTS): https://github.com/showf68/hebvoice
- Portal del stack KolAI/HebVoice/HebSTT: https://showf68.github.io/
