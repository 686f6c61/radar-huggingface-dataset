# MRobino/wav2vec2-xlsr-53-espeak-british-contradictions

## Resumen

`MRobino/wav2vec2-xlsr-53-espeak-british-contradictions` es un reconocedor de fonemas CTC para inglés británico (sur de Inglaterra) afinado a partir de `facebook/wav2vec2-xlsr-53-espeak-cv-ft`, con el objetivo de puntuar la pronunciación de aprendices de inglés. El modelo conserva intacto el vocabulario de 392 símbolos IPA de espeak de su modelo base y se distribuye en precisión completa (safetensors y ONNX fp32) y en dos variantes cuantizadas de 4 bits pensadas para ejecución en navegador y GPU.

Su rasgo diferencial es el entrenamiento con "contradicciones": en la mitad del audio de entrenamiento se sustituyen sonidos por otros del mismo hablante que un francófono suele emplear como sustitutos, y las etiquetas siguen al audio. Así el reconocedor aprende a transcribir lo que se dijo y no lo que el diccionario espera, lo que mejora la detección de errores de pronunciación en el umbral operativo típico de una aplicación.

El modelo tiene 315.839.496 parámetros, un repositorio de 3,0 GB, licencia Apache 2.0 y solo soporta inglés (`en`). Es relevante porque combina una arquitectura wav2vec2 XLSR-53 estándar con un ajuste específico para evaluación de pronunciación y despliegues ligeros (ONNX int4), un nicho poco cubierto por los reconocedores fonéticos públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 XLSR-53 con cabeza CTC (`Wav2Vec2ForCTC`) |
| Parametros totales | 315.839.496 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana dependiente del preprocesador del modelo base) |
| Tipos de cuantizacion | fp32 (safetensors y ONNX), int4 ONNX (`model_q4`, MatMulNBits con bloques simétricos de 32), int4/8-bit mixto ONNX (`model_q4_mix8`, 22 matrices más sensibles en 8 bits) |
| Idiomas soportados | inglés (`en`), concretamente inglés británico del sur de Inglaterra |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32, int4, int4/8-bit mixto) |

## Arquitectura y entrenamiento

La arquitectura es un wav2vec2 XLSR-53 con cabeza de clasificación CTC sobre el vocabulario IPA de 392 símbolos de espeak, heredado sin cambios del modelo base `facebook/wav2vec2-xlsr-53-espeak-cv-ft`. El ajuste se realizó en dos fases: primero solo la capa de salida (816 pasos a 1e-4) y después la red completa (2.720 pasos a 5e-6, fp32, 100 s de audio por lote, semilla 0).

Los datos de habla nativa suman 10,9 horas de 53 hablantes del sur de Inglaterra procedentes de OpenSLR 83 (Crowdsourced high-quality UK and Ireland English dialect speech data set) y VCTK 0.92, etiquetados con pronunciaciones de diccionario británico (espeak-ng, `en-gb`). En la mitad del audio se introducen "contradicciones": sonidos sustituidos por otros del mismo hablante que un francófono suele emplear como sustitutos, con etiquetas alineadas al audio resultante. No se usaron voces sintéticas ni habla de aprendices durante el entrenamiento. La innovación técnica principal es precisamente ese diseño de datos contradictorios, orientado a que el modelo transcriba lo pronunciado en lugar de normalizar hacia la forma canónica.

## Capacidades

- Reconocimiento de fonemas en inglés británico con salida en notación IPA de espeak (392 símbolos).
- Detección de errores de pronunciación (mispronunciation detection) mediante comparación de la transcripción fonética con la esperada.
- Evaluación de pronunciación (pronunciation assessment) para aprendices de inglés.
- Decodificación CTC greedy; no se documenta decodificación por haz ni modelo de lenguaje externo.
- Ejecución en navegador con `onnxruntime-web` usando la variante int4 (`model_q4`), y en WebGPU/CUDA con la variante mixta (`model_q4_mix8`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio generativo.
- Capacidad multilingüe: no; el modelo está especializado en inglés británico.

## Casos de uso

- Evaluación de pronunciación para aprendices de inglés: el modelo transcribe el audio a fonemas IPA y la aplicación compara la secuencia con la pronunciación de diccionario (`en-gb`) para señalar sustituciones y omisiones, aprovechando su entrenamiento específico con errores inducidos.
- Detección de errores en un umbral operativo: en SynthAnglish, a un 5 % de falsos positivos sobre voces británicas, marca el 45 % de los errores solicitados frente al 19 % del modelo base; es adecuado para aplicaciones que necesitan una tasa de falsas alarmas controlada.
- Corrección de pronunciación en tiempo real en el navegador: la variante `onnx/model_q4.onnx` (MatMulNBits int4) está pensada para ejecutarse con `onnxruntime-web`, lo que permite integrar la evaluación en una web sin servidor de inferencia.
- Herramienta de apoyo a profesores de inglés: transcripción fonética automática de grabaciones de alumnos para revisión posterior, con la salvedad de que la AUC en corpus de aprendices humanos es ligeramente inferior a la del modelo base en L2-ARCTIC (0,767 frente a 0,787).
- Sistemas de puntuación combinados: el modelo puede usarse junto a su base promediando puntuaciones; según la model card, esta combinación mejora la detección en los 972 aprendices del Speech Accent Archive en +0,009 [+0,003, +0,015] sobre el base solo.
- Investigación en fonética y análisis dialectal: transcripción IPA de habla del sur de Inglaterra con un PER de 15,3 % en los 14 nativos nacidos en Inglaterra del Speech Accent Archive, el más bajo entre los reconocedores públicos probados en ese test.
- Evaluación de la calidad de pronunciación en pipelines de datos: filtrado o etiquetado fonético de corpus de audio en inglés británico antes de entrenar otros modelos.

## Benchmarks y rendimiento

Resultados publicados en la model card frente al modelo base `facebook/wav2vec2-xlsr-53-espeak-cv-ft` (precisión completa, intervalos bootstrap del 95 %):

| Test | Metrica | Base | Este reconocedor | Diferencia |
|---|---|---|---|---|
| Nativos britanicos (hablantes de validacion) | phone error rate, menor es mejor | 19,6 % | 6,6 % | no indicada |
| SynthAnglish, 660 errores solicitados | proporcion marcada al 5 % de falsas alarmas en voces britanicas | 0,19 [0,15, 0,23] | 0,45 [0,39, 0,52] | no indicada |
| SynthAnglish, solo voces con acento frances | misma metrica | 0,18 [0,12, 0,25] | 0,33 [0,24, 0,42] | no indicada |
| L2-ARCTIC (24 aprendices, 6 lenguas maternas) | AUC de deteccion de errores, consonantes | 0,787 | 0,767 | −0,019 [−0,031, −0,006] |
| Speech Accent Archive (972 aprendices, 178 lenguas maternas) | AUC de deteccion de errores | no disponible | no disponible | −0,005 [−0,017, +0,006] |

Comparativa de PER en los 14 nativos nacidos en Inglaterra del Speech Accent Archive (una lectura, nunca vista en entrenamiento, salida greedy frente a transcripciones IPA de fonetistas; intervalo bootstrap de hablante al 90 % de la diferencia con este reconocedor):

| Reconocedor | PER | Diferencia |
|---|---|---|
| Este reconocedor (fp32; la variante 4-bit da el mismo 15,3 %) | 15,3 % | — |
| mhuckvale/GBPhone | 16,8 % | +1,4 [+0,5, +2,3] |
| ZIPA-large CR-CTC | 20,0 % | +4,6 [+3,4, +5,8] |
| facebook/wav2vec2-xlsr-53-espeak-cv-ft (base) | 20,1 % | +4,8 [+4,0, +5,7] |
| KoelLabs/xlsr-english-01 | 21,3 % | +5,9 [+5,0, +6,9] |
| PhoneticXEUS | 22,5 % | +7,1 [+6,0, +8,2] |
| huper29/huper_recognizer | 26,0 % | +10,7 [+9,4, +11,9] |
| XLS-R 300M ajustado en TIMIT (vitouphy) | 26,4 % | +11,0 [+9,5, +12,5] |
| POWSM-CTC | 42,5 % | +27,2 [+22,9, +31,1] |

La model card advierte de que este test es estrecho (14 hablantes, un párrafo, las convenciones de notación afectan al PER) y no constituye una afirmación general de estado del arte. Sobre la cuantización, frente a fp32 en L2-ARCTIC y en los 972 aprendices del Speech Accent Archive, `model_q4` obtiene +0,004 [−0,000, +0,007] y −0,000, respectivamente, en AUC de detección.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 315,8 M de parámetros, en fp32 los pesos ocupan aproximadamente 1,2 GB; en int4, aproximadamente 0,16 GB más el coste de activaciones y del grafo ONNX.
- GPU recomendadas: no se especifican modelos concretos. La variante `model_q4_mix8` está indicada para WebGPU y CUDA; la variante `model_q4` funciona en CPU y navegador con `onnxruntime-web`.
- Cabe en GPU de consumo por tamaño de pesos (en int4, por debajo de 1 GB), aunque la model card no da requisitos mínimos ni GPUs concretas.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, WebGPU), `onnxruntime-web` en navegador, y `Wav2Vec2ForCTC` de 🤗 Transformers con los safetensors fp32. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (PER en 14 nativos del Speech Accent Archive) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este reconocedor | 315,8 M | no disponible | 15,3 % | Apache 2.0 | ONNX fp32/int4 y safetensors en Hugging Face |
| mhuckvale/GBPhone | no disponible | no disponible | 16,8 % | no disponible | Hugging Face |
| facebook/wav2vec2-xlsr-53-espeak-cv-ft | no disponible | no disponible | 20,1 % | no disponible | Hugging Face |
| KoelLabs/xlsr-english-01 | no disponible | no disponible | 21,3 % | no disponible | Hugging Face |
| huper29/huper_recognizer | no disponible | no disponible | 26,0 % | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo está especializado en inglés británico del sur de Inglaterra; no está pensado para otros dialectos ni para otros idiomas.
- Mejora en el umbral operativo, no en el ranking: en L2-ARCTIC su AUC de detección es 0,019 puntos inferior a la del modelo base (−0,019 [−0,031, −0,006]), y en el Speech Accent Archive la diferencia no es distinguible de cero.
- Los resultados en SynthAnglish proceden de voces sintéticas con errores solicitados; las afirmaciones sobre aprendices humanos deben apoyarse en los corpus humanos (L2-ARCTIC y Speech Accent Archive).
- El test de nativos es estrecho (14 hablantes, un párrafo) y sensible a las convenciones de notación; no debe interpretarse como un resultado general de estado del arte.
- No se entrenó con habla de aprendices ni con voces sintéticas, lo que puede limitar la generalización a acentos no representados en los 53 hablantes de entrenamiento.
- `model_q4_mix8` no funciona con el kernel CPU de ONNX Runtime, que rechaza MatMulNBits de 8 bits; requiere WebGPU o CUDA.
- La variante `model_q4` está diseñada para `onnxruntime-web` y CPU; no se documenta su uso en CUDA.
- La model card no detalla sesgos demográficos ni riesgos de alucinación en el sentido habitual de modelos generativos, pero la salida CTC puede producir transcripciones fonéticas incorrectas en audio ruidoso o con acentos fuera de dominio.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, según los términos estándar de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MRobino/wav2vec2-xlsr-53-espeak-british-contradictions
- Modelo base: https://huggingface.co/facebook/wav2vec2-xlsr-53-espeak-cv-ft
- Dataset SynthAnglish: https://huggingface.co/datasets/MRobino/SynthAnglish
- mhuckvale/GBPhone: https://huggingface.co/mhuckvale/GBPhone
- KoelLabs/xlsr-english-01: https://huggingface.co/KoelLabs/xlsr-english-01
- huper29/huper_recognizer: https://huggingface.co/huper29/huper_recognizer
- vitouphy/wav2vec2-xls-r-300m-timit-phoneme: https://huggingface.co/vitouphy/wav2vec2-xls-r-300m-timit-phoneme
- OpenSLR 83 (Crowdsourced high-quality UK and Ireland English dialect speech data set): https://www.openslr.org/83/
- VCTK 0.92: no disponible (enlace no incluido en la informacion proporcionada)
- Papers y blogs asociados: no disponibles en la informacion proporcionada
