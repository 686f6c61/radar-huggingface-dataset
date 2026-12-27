# marcelolx/bemtevi

## Resumen

Bem-te-vi v2.0 (`marcelolx/bemtevi`) es un modelo de reconocimiento automático del habla (ASR) en portugués brasileño (`pt-BR`) disenado para inferencia en dispositivo (*on-device*), con 97,9 millones de parámetros. Lo desarrolla el usuario marcelolx y se construye desde cero sobre una arquitectura G6-Gated FastConformer acoplada a una cabeza RNN-T y CTC, con mayúsculas, puntuación (`. , ? !`) y dígitos generados de forma nativa, sin postprocesado externo.

Su relevancia radica en la combinación de tamano reducido, licencia Apache-2.0 y artefactos cuantizados listos para ONNX Runtime: el paquete campeón `mckp75` ocupa 43,35 MiB (48,48 MiB con el modelo de lenguaje de 4-gramas opcional) y el variante uniforme W4A8 ocupa 55,23 MiB (60,36 MiB con LM). El modelo fue entrenado con 8.236,88 horas limpias (4,87 millones de clips) de voz en portugués estrictamente compatible con uso comercial (`CC0`, `CC-BY`, `Apache-2.0`), lo que lo hace apto para despliegue en producción sin restricciones de datos.

La velocidad declarada en CPU x86-64 (Windows, 6 hilos, ONNX Runtime 1.32.0) es de 17,2–22,5× tiempo real con Beam4+LM y de 24,3–36,2× con decodificación greedy, lo que permite transcripción local en equipos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer G6-Gated (16 capas en v2.0) con cabeza RNN-T + CTC, STU plegado `k=63` |
| Parametros totales | 97,9 M (v2.0); 81,1 M en la version legacy v1.0 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX Runtime `MatMulNBits`: Exact DP MCKP `{2,4,8}`-bit (93/106/11 capas, sin 3-bit) y uniforme W4A8 con QAT |
| Idiomas soportados | Portugues (`pt`, `pt-BR`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder, decoder_step, joint_out), checkpoint PyTorch `.pt`, tokenizador SentencePiece Unigram, LM binario gzip |

## Arquitectura y entrenamiento

El modelo emplea un encoder FastConformer con *gating* G6 y 16 capas en la version v2.0 (13 capas en v1.0), con *strided subsampling* y unidades STU plegadas con kernel `k=63`. Sobre el encoder se anaden dos cabezas de decodificacion: una red de prediccion LSTM RNN-T de 384 dimensiones, desplegada como `decoder_step_w4a8.onnx` unrolled de un solo paso, y una proyeccion conjunta `384d → 1.536` (`joint_out_w4a8.onnx`). Ambas cabezas se cuantizan en W4A8 con embeddings FP16. El vocabulario es un tokenizador SentencePiece Unigram de 1.536 tokens con distincion de mayusculas, signos de puntuacion y digitos (`<blk>=0`), lo que elimina la necesidad de un paso separado de `true-casing` o restauracion de puntuacion.

El entrenamiento se realizo sobre 8.236,88 horas limpias (4,87M de clips) de fuentes con licencias permisivas (`google/fleurs`, `espnet/yodas-granary`, `nvidia/Granary`, `freds0/BRSpeech`, `fsicoli/common_voice_17_0`, `fsicoli/common_voice_22_0`, `facebook/multilingual_librispeech`, `ylacombe/cml-tts`). La cuantizacion se aplica mediante Quantization-Aware Training (QAT) en una fase Stage 2B con asignacion exacta por programacion dinamica MCKP (`{2: 93, 4: 106, 8: 11}` bits por capa). Se incluye un modelo de lenguaje de 4-gramas interpolado con Kneser-Ney (5,13 MiB, vocabulario 1.536, sin solapamiento con conjuntos de validacion) para decodificacion con haz, junto con un mecanismo ILM para combinacion con la salida de la cabeza RNN-T.

## Capacidades

- Transcripcion de voz a texto en portugues brasileno con mayusculas, puntuacion (`. , ? !`) y digitos de forma nativa.
- Decodificacion con haz (Beam4) combinada con modelo de lenguaje de 4-gramas e ILM, o decodificacion greedy sin LM en modo de minima latencia.
- Reconocimiento robusto a variacion de hablante (evaluaciones FLEURS-Spk y CV17-Spk con WER ligeramente superior al conjunto limpio).
- Inferencia puramente en CPU mediante ONNX Runtime, sin dependencias de PyTorch en despliegue.
- Ejecucion en dispositivo (*on-device*) con huella de memoria inferior a 61 MiB con LM.
- Compatibilidad hacia atras con los artefactos v1.0 (tokenizador en minusculas, LM de 3,23 MiB).
- No dispone de soporte de *tool calling*, agentes, vision, audio de entrada distinto al ASR ni razonamiento multi-paso.

## Casos de uso

- Asistentes de voz locales en dispositivos Android o Windows: el modelo transcribe en CPU a 17–36× tiempo real con menos de 61 MiB de memoria, lo que permite dictado en continuo sin GPU y sin enviar audio a la nube.
- Subtitulado y transcripcion de reuniones en portugues: la salida nativa con puntuacion y mayusculas evita un postprocesado; con Beam4+LM el WER normalizado en FLEURS `pt_br` es 8,83, util para actas y resumenes posteriores.
- *Edge AI* en cajas set-top o Raspberry Pi: los 43,35 MiB del paquete `mckp75` caben en memoria L3 y permiten transcripcion de comandos o notas en dispositivos con 512 MB de RAM.
- Integracion en aplicaciones web con demo de microfono: el repositorio GitHub del autor incluye una demo web con microfono y CLI para probar el pipeline de extremo a extremo en ONNX Runtime.
- Atencion al cliente en portugues brasileno: la licencia Apache-2.0 y el entrenamiento sobre datos comercialmente seguros (`CC0`/`CC-BY`/`Apache-2.0`) habilitan su uso en productos comerciales sin obligaciones de atribucion onerosas.
- Fine-tuning y exportacion personalizada: el checkpoint PyTorch completo (`bemtevi_v2_98m_qat_mckp75.pt`, 373,45 MiB) permite reentrenar sobre dominios especificos (medico, legal, call center) y reexportar a ONNX con el esquema de cuantizacion MCKP.
- Analisis de audio de baja latencia en tiempo real: con decodificacion greedy y sin LM, el modelo mantiene 9,32 de WER en FLEURS `pt_br` y 11,40 en CV17, suficiente para comandos, alarmas y transcripcion interactiva.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados externamente; WER y CER normalizados):

| Variante / sistema | Tamano (MiB) | Decodificacion | FLEURS `pt_br` test (909 clips) WER | FLEURS CER | Common Voice 17 `pt` test (300 clips) WER | CV17 CER |
|---|---:|---|---:|---:|---:|---:|
| `bemtevi-v2-mckp75` | 48,48 (con LM) | Beam4 + True-Case LM + ILM | 8,83 | 4,56 | 10,15 | 4,13 |
| `bemtevi-v2-mckp75` | 43,35 (sin LM) | Greedy, Zero LM | 9,32 | no disponible | 11,40 | no disponible |
| `bemtevi-v2-w4a8` | 60,36 (con LM) | Beam4 + True-Case LM + ILM | 8,77 | 4,48 | 10,83 | 4,23 |
| `bemtevi-v2-w4a8` | 55,23 (sin LM) | Greedy, Zero LM | 9,22 | no disponible | 11,71 | no disponible |

La model card menciona tambien una tabla de 2.418 clips con FLEURS Clean, FLEURS-Spk, CV17 Clean, CV17-Spk, WER normalizado medio, WER con `true-case`, F1 de puntuacion y precision de mayusculas, pero los valores de esas columnas no aparecen en la informacion disponible.

Velocidad declarada en CPU (Windows x86-64, 6 hilos, ONNX Runtime 1.32.0): 17,2–22,5× tiempo real en modo Beam4+LM y 24,3–36,2× en modo Greedy.

## Requisitos de hardware

- VRAM: el modelo no esta disenado para GPU. En CPU requiere aproximadamente 43–61 MiB de peso en memoria, mas el espacio de activaciones y el modelo de lenguaje de 4-gramas (5,13 MiB).
- GPU recomendadas: no disponibles; el despliegue documentado es ONNX Runtime en CPU.
- Cabe en hardware de consumo: si, en CPUs x86-64 convencionales (Windows de escritorio, portatiles, minipc) y en placas ARM siempre que se disponga de build de ONNX Runtime para esa arquitectura.
- Opciones de despliegue: ONNX Runtime (`onnxruntime`), con soporte de `MatMulNBits` para los formatos cuantizados MCKP y W4A8. No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo ASR ONNX.
- Latencia y throughput: 24,3–36,2× tiempo real en modo Greedy y 17,2–22,5× tiempo real en Beam4+LM sobre CPU Windows x86-64 con 6 hilos (ORT 1.32.0). No hay datos publicados para GPU ni para ARM.

## Comparativa con modelos similares

No se han facilitado datos comparativos con otros modelos ASR en la informacion disponible. A efectos de referencia interna, se comparan las dos variantes del propio modelo:

| Variante | Parametros | Tamano con LM (MiB) | Cuantizacion | WER FLEURS `pt_br` (Beam4+LM) | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| bemtevi v2.0 mckp75 | 97,9 M | 48,48 | Exact DP MCKP `{2,4,8}`-bit | 8,83 | Apache-2.0 | ONNX en HF |
| bemtevi v2.0 w4a8 | 97,9 M | 60,36 | W4A8 uniforme | 8,77 | Apache-2.0 | ONNX en HF |
| bemtevi v1.0 (legacy) | 81,1 M | 46,11 + 3,23 | W4A8 | no disponible | Apache-2.0 | ONNX + checkpoint |

Modelos de terceros comparables (por ejemplo, variantes de Whisper o Conformer ASR en portugues): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura linguistica reducida a portugues brasileno: no se espera buen rendimiento en portugues europeo, otros idiomas ni dialectos no representados en los datasets de entrenamiento.
- Riesgo de alucinacion: como todo modelo RNN-T, puede emitir texto plausible en segmentos de silencio o ruido fuerte, especialmente en modo Beam4 con LM.
- Los resultados de benchmarks estan declarados por el autor y marcados como `verified: false`; no existe verificacion independiente en la informacion disponible.
- El model-index del README cita una tabla comparativa de 2.418 clips (FLEURS-Spk, CV17-Spk, F1 de puntuacion, precision de mayusculas) cuyos valores no se incluyen en la informacion disponible; no se pueden usar como referencia de calidad.
- Despliegue ligado a ONNX Runtime con soporte de `MatMulNBits`; versiones antiguas de ORT o backends alternativos pueden no soportar los formatos MCKP/W4A8 y requerir reexportado.
- El repositorio ocupa 0,9 GB por la inclusion de los checkpoints PyTorch (373,45 MiB en v2.0 y 309,46 MiB en v1.0); el despliegue debe seleccionar solo los artefactos ONNX necesarios.
- No se documentan longitudes de contexto de audio, tasas de muestreo esperadas, ni el comportamiento con audio de mas de unos minutos; no disponible en la informacion proporcionada.
- Uso comercial permitido por Apache-2.0, pero los datasets empleados imponen condiciones propias (CC0, CC-BY, Apache-2.0); el autor declara que el entrenamiento es compatible con uso comercial, aunque no debe obviarse la revision de las licencias de los datos de origen.

## Enlaces

- Hugging Face: https://huggingface.co/marcelolx/bemtevi
- Codigo, CLI, demo web y reportes auditados: https://github.com/marcelolx/bemtevi
- Datasets citados:
  - https://huggingface.co/datasets/google/fleurs
  - https://huggingface.co/datasets/espnet/yodas-granary
  - https://huggingface.co/datasets/nvidia/Granary
  - https://huggingface.co/datasets/freds0/BRSpeech
  - https://huggingface.co/datasets/fsicoli/common_voice_17_0
  - https://huggingface.co/datasets/fsicoli/common_voice_22_0
  - https://huggingface.co/datasets/facebook/multilingual_librispeech
  - https://huggingface.co/datasets/ylacombe/cml-tts
