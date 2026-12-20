# mojoz/paraformer-zh-mix

## Resumen

`mojoz/paraformer-zh-mix` es una versión cuantizada en precisión mixta del modelo de reconocimiento automático del habla (ASR) `funasr/paraformer-zh`, un transformer no autorregresivo de 220 millones de parámetros desarrollado por FunASR (Alibaba) para transcripción de chino mandarín. El autor, mojoz, aplica cuantización post-entrenamiento (PTQ) guiada por error sobre los pesos originales en fp32, distribuyendo cada capa en cuatro niveles de precisión (int8, int6, int4 y ternario b1.58) según su sensibilidad.

El resultado principal es un paquete de pesos de 145,7 MiB (5,76× de compresión respecto a los 839,7 MiB originales, con una media de 5,54 bits por peso) que mantiene una tasa de error de caracteres (CER) prácticamente idéntica al modelo original: 1,53% frente a 1,38% en una muestra de 150 utterances de AISHELL-1 test. Existe además una variante "mini" de 3 bits con compensación de error tipo GPTQ que reduce el tamaño a 92,1 MB (9,6× de compresión) con un CER de 2,15%.

La relevancia de esta ficha radica en que demuestra que es posible desplegar ASR chino de calidad en entornos con recursos muy limitados (CPU, dispositivos embebidos) sin sacrificar de forma significativa la precisión, y ofrece scripts reproducibles para repetir el proceso de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paraformer (transformer no autorregresivo con CIF y FSMN) |
| Parametros totales | 220M (modelo base `funasr/paraformer-zh`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR, procesa audio por segmentos) |
| Tipos de cuantizacion | int8, int6, int4, ternario b1.58 (variante mix); int5, int4, int3 con GPTQ (variante mini); fp32 en LayerNorm/bias |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (PyTorch, fp16 en capas cuantizadas y fp32 en norm/bias), `quant_mix.npz` (paquete cuantizado con bit-packing) |

## Arquitectura y entrenamiento

El modelo base `funasr/paraformer-zh` es un sistema ASR no autorregresivo que emplea un predictor CIF (Continuous Integrate-and-Fire) para generar representaciones de tokens a partir de la señal de audio, junto con capas FSMN (Feedforward Sequential Memory Networks) para modelar dependencias locales. Esta arquitectura permite una decodificación en paralelo, más rápida que los modelos autorregresivos tipo Whisper.

El proceso de cuantización de `mojoz/paraformer-zh-mix` es una PTQ guiada por error: se muestrea el error de cuantización a 4 bits por capa como proxy de sensibilidad y se asignan cuotas de precisión (15% a int8, 20% a int6, 55% a int4, 10% a ternario). La cuantización es simétrica por grupos de 64 pesos con bit-packing compacto. Los tensores de LayerNorm y bias se mantienen en fp32 (0,53M parámetros) porque su redondeo acoplado con la cuantización degrada gravemente la salida. La variante mini emplea compensación de error tipo GPTQ con Hessian y Cholesky sobre 282 capas Linear, calibrada con 31 audios de distintas condiciones acústicas.

## Capacidades

- Reconocimiento automático del habla en chino mandarín (y en menor medida inglés, según los tags) con salida de texto.
- Decodificación no autorregresiva, lo que permite inferencia más rápida que modelos autoregresivos equivalentes.
- Manejo de audio con ruido, cambios de velocidad, variaciones de volumen y otras perturbaciones (validado en las pruebas del autor).
- Inferencia en CPU y en dispositivos con recursos limitados gracias a la compresión de pesos.
- Integración con la librería FunASR mediante `AutoModel` y línea de comandos.
- No dispone de tool calling, capacidades de agente, visión, audio generativo ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de audio en dispositivos embebidos: el paquete de 146 MiB (o 88 MiB en la variante mini) permite ejecutar ASR en Raspberry Pi o mini-PCs con CPU, sin GPU, manteniendo un CER cercano al modelo original.
- Subtitulado y actas de reuniones en chino: el modelo procesa audio por segmentos y genera transcripciones con una precisión de 1,53% CER en AISHELL-1, adecuada para actas automáticas y subtítulos.
- Atención al cliente por voz en chino: integrado en un pipeline de ASR + NLU, el modelo transcribe consultas telefónicas o de voz con latencia baja gracias a la decodificación no autorregresiva.
- Sistemas de dictado y notas de voz: en aplicaciones móviles o de escritorio, la versión mini de 88 MiB permite transcripción local sin conexión.
- Análisis de llamadas y compliance: transcripción masiva de grabaciones en servidores CPU para búsqueda de palabras clave y auditoría, con un coste de memoria muy reducido.
- Prototipado e investigación en ASR de bajo consumo: los scripts `quantize_mix.py`, `load_mix.py` y `eval_asr.py` permiten reproducir y adaptar la cuantización a otros modelos Paraformer o a dominios específicos.
- Pipeline de voz en entornos con restricciones de memoria: la versión mix (5,54 bits/peso) ofrece un equilibrio entre tamaño y precisión para despliegues en contenedores con límites de RAM.

## Benchmarks y rendimiento

Los datos disponibles provienen de las pruebas del autor en AISHELL-1 test (muestra de 150 utterances, 10 hablantes × 15 frases, con anotación humana) y de un conjunto externo de 24 audios de sherpa-onnx.

| Modelo | CER (AISHELL-1, 150 utts) | Coincidencia exacta con fp32 | Tamano de pesos |
|---|---|---|---|
| paraformer-zh fp32 (base) | 1,38% | — | 840 MiB |
| paraformer-zh-mix (5,54 bit) | 1,53% | 142/150 | 146 MiB |
| paraformer-zh-mini (3 bit GPTQ) | 2,15% | 133/150 | 88 MiB |
| SenseVoiceSmall fp32 | 2,30% | — | 936 MB |

En el conjunto externo de 24 audios difíciles (dialectos, mezcla chino-inglés, 8 kHz), la diferencia media de caracteres respecto a la transcripción del modelo fp32 fue de 2,8% para mix, 5,4% para mini y 8,5% para SenseVoiceSmall. En las 4 pruebas internas (audio original, ruido SNR 20 dB, velocidad 0,95× y volumen 0,5×), la versión mix obtuvo CER 0,0000, idéntico al baseline fp32.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base fp32 ocupa unos 840 MiB de pesos; la versión mix, unos 146 MiB; la versión mini, unos 88 MiB. En CPU, el consumo de RAM es similar al tamaño de los pesos más el overhead de FunASR.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM (GTX 1050, RTX 3050, etc.) puede ejecutar el modelo; para producción en GPU, una T4 o L4 es suficiente.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna, incluso integradas.
- Opciones de despliegue: FunASR (`AutoModel` y CLI), PyTorch; también es compatible con sherpa-onnx para despliegue en C++/móvil (los audios de prueba de sherpa-onnx se usaron en la evaluación).
- Latencia y throughput: no se han publicado cifras concretas de latencia o throughput en la información disponible; el autor indica que las pruebas se realizaron en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tipo | CER (AISHELL-1) | Licencia | Tamano de pesos |
|---|---|---|---|---|---|
| paraformer-zh-mix | 220M | ASR no autorregresivo | 1,53% | Apache 2.0 | 146 MiB |
| paraformer-zh fp32 | 220M | ASR no autorregresivo | 1,38% | Apache 2.0 | 840 MiB |
| paraformer-zh-mini (3 bit) | 220M | ASR no autorregresivo | 2,15% | Apache 2.0 | 88 MiB |
| SenseVoiceSmall | No disponible (936 MB fp32) | ASR multilingüe con emoción/eventos | 2,30% | No disponible en la información | 936 MB |

La comparativa muestra que para ASR de chino exclusivamente, la versión mix supera en precisión a SenseVoiceSmall con un sexto del tamaño, y la versión mini de 3 bits también supera a SenseVoiceSmall en precisión con una décima parte del tamaño. SenseVoiceSmall conserva ventajas en multilingüismo (chino, cantonés, japonés, inglés, coreano) y en detección de emociones y eventos.

## Limitaciones y advertencias

- La cuantización introduce pérdida de precisión: la versión mix pierde 0,15 puntos de CER (1,53% frente a 1,38%) y la mini 0,77 puntos (2,15%) en AISHELL-1; en escenarios con ruido, dialectos o mezcla de idiomas la degradación puede ser mayor (hasta 5,4% de diferencia media en mini).
- El modelo está orientado principalmente al chino mandarín; el inglés figura en los tags pero no se han publicado datos de rendimiento para ese idioma.
- El modelo base no es autorregresivo, por lo que no permite corrección de texto ni razonamiento lingüístico posterior; su salida es una transcripción directa.
- Los benchmarks se basan en una muestra de 150 utterances de AISHELL-1 y 24 audios externos, no en el conjunto completo; los resultados pueden variar en dominios distintos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los scripts de cuantización deben conservar los avisos de licencia correspondientes.
- En producción, es necesario asegurar que los archivos de configuración (`config.yaml`, `tokens.json`, `am.mvn`, `seg_dict`) se copien correctamente y que el peso se nombre `model.pt` para que FunASR lo cargue.
- La versión mini requiere calibración con audios representativos del dominio de despliegue; el autor advierte que una calibración con datos fuera de dominio empeora notablemente los resultados (hasta 0,44 de diferencia media).

## Enlaces

- Hugging Face: https://huggingface.co/mojoz/paraformer-zh-mix
- Modelo base: https://huggingface.co/funasr/paraformer-zh
- Librería FunASR: https://github.com/modelscope/FunASR
- sherpa-onnx (audios de evaluación externos): https://github.com/k2-fsa/sherpa-onnx
- Dataset AISHELL-1 en ModelScope: https://modelscope.cn/datasets/speech_asr_aishell1_testsets
