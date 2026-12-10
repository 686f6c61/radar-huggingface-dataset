# codebucketsolutions/respin-ebf-mai-onnx

## Resumen

El modelo `respin-ebf-mai-onnx` es un reconocedor de voz (ASR) para maithili (`mai`), una lengua indoaria hablada en el norte de Bihar (India) y en el este de Nepal. Lo desarrolla el SPIRE Lab del Indian Institute of Science (IISc, Bengaluru) dentro del proyecto RESPIN, y esta version concreta es una conversion a ONNX publicada por el usuario `codebucketsolutions` para el proyecto `bolo-speech`. El modelo base es `SpireLab/spire_respin_baselines_espnet`, un E-Branchformer de ESPnet entrenado sobre el subconjunto pequeno de entrenamiento de RESPIN-S1.0 para maithili.

La aportacion de este repositorio no es el entrenamiento, sino el empaquetado: se exporta el front end log-mel, la normalizacion por enunciado, el encoder E-Branchformer de 12 bloques y la cabeza CTC con log-softmax a un unico grafo ONNX, con cuantizacion dinamica int8. El decoder de atencion no se incluye, de modo que la decodificacion es CTC voraz (greedy), no la busqueda conjunta CTC/atencion con la que se evaluo el modelo original.

Es relevante para quien necesite ASR de maithili en produccion sin dependencias de PyTorch ni ESPnet: el grafo corre en ONNX Runtime, ocupa 39,7 MB en int8 y alcanza un RTF de 0,013 con 227 MB de memoria pico en CPU de 4 vCPU. El coste es un WER de 22,6 % en el test de RESPIN (frente al 17,9 % del original con decodificacion conjunta) y un rendimiento claramente peor fuera del dominio de RESPIN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | E-Branchformer (ESPnet) con encoder de 12 bloques, submuestreo convolucional 4x y cabeza CTC |
| Parametros totales | no disponible (el modelo base usa `ebf_size256_mlp1024_lin1024_e8_mactrue_bs6M`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; el encoder atiende a la utterance completa, se recomiendan fragmentos de hasta ~30 s |
| Tipos de cuantizacion | int8 dinamica (QInt8, per tensor) en todas las MatMul y Gemm excepto el filtro mel; existe grafo fp32 sin publicar |
| Idiomas soportados | maithili (`mai`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`model.int8.onnx`, 39,7 MB); tokenizador en `tokens.txt`; configuracion en `frontend.json` y `espnet_onnx.json` |

## Arquitectura y entrenamiento

El modelo base es un E-Branchformer de ESPnet con 12 bloques, atencion sobre la utterance completa, submuestreo convolucional 4x (frames de salida de 40 ms) y dimensiones internas de 256 con MLP de 1024 y proyecciones lineales de 1024. Se entreno sobre el conjunto de entrenamiento pequeno de RESPIN-S1.0 para maithili, un corpus de habla leida de mas de 10 000 horas en dialectos de nueve lenguas indias, recogido mediante una aplicacion movil por hablantes de zonas rurales y centrado en dominios de agricultura y finanzas. La cabeza es CTC con 75 tokens (caracteres, `<blank>` en el id 0, `<unk>`, `<space>` y `<sos/eos>`).

La conversion a ONNX incluye el filtro log-mel (80 bandas Slaney, logaritmo natural), la normalizacion de media por utterance, el encoder y la cabeza CTC con log-softmax. Los pesos float32 subnormales (por debajo de 1,2e-38, ninguno presente) se ponen a cero para evitar aritmetica lenta en CPU, y despues se aplica cuantizacion dinamica int8. El STFT no forma parte del grafo: debe calcularse segun `frontend.json` (16 kHz, `n_fft` 512, `win_length` 400, `hop_length` 160, ventana Hann periodica centrada en 512 puntos, `center` con padding reflect). El fichero `parity.json` documenta la comprobacion de paridad frente a ESPnet: el grafo fp32 coincide en torno a 1e-4 en log-probabilidad y produce el mismo texto; el int8 mantiene la misma ruta optima en el 96-100 % de los frames.

## Capacidades

- Reconocimiento de voz en maithili a partir de audio de 16 kHz mono, con salida de texto sin puntuacion ni mayusculas.
- Decodificacion CTC voraz: arg-max por frame, fusion de repeticiones, eliminacion de blancos y union de caracteres.
- Ejecucion sin PyTorch ni ESPnet, unicamente con ONNX Runtime.
- Inferencia en CPU con requisitos de memoria muy bajos (227 MB pico en int8).
- No incluye decoder de atencion, por lo que no dispone de rescoring ni de busqueda conjunta CTC/atencion.
- No ofrece marcas de tiempo por palabra ni segmentacion.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente acustico-CTC.
- No es multilingue: solo maithili.

## Casos de uso

- Transcripcion de encuestas y entrevistas de campo: el modelo esta entrenado sobre habla leida de agricultura y finanzas recogida por movil, por lo que encaja en la digitalizacion de cuestionarios rurales en maithili con bajo coste de infraestructura.
- Subtitulado por lotes en servidores sin GPU: con RTF de 0,013 y 227 MB de memoria pico, un unico proceso puede procesar horas de audio en CPU compartida.
- Integracion en aplicaciones moviles o de escritorio mediante ONNX Runtime: el grafo de 39,7 MB y la ausencia de dependencias de PyTorch facilitan el despliegue en entornos ligeros.
- Pipeline de ASR para el proyecto `bolo-speech`: el modelo se usa como `respin-ebf-mai-onnx` dentro de esa herramienta, que puede servir de referencia de integracion.
- Prototipado de interfaces de voz para servicios publicos en Bihar: dictado de formularios o consultas de informacion en maithili con audio de hasta ~30 s por fragmento.
- Evaluacion comparativa de ASR de bajos recursos: util como linea base reproducible en ONNX para comparar con alternativas como `indicconformer-mai-community` en condiciones controladas.
- Investigacion en ASR de lenguas indoarias: el par `parity.json` y los scripts de exportacion permiten reproducir la conversion y estudiar el impacto de la cuantizacion int8 en CTC.

## Benchmarks y rendimiento

Resultados medidos sobre 120 utterances del test de RESPIN maithili (12 en cada uno de 10 offsets equiespaciados), tras normalizacion NFC, eliminacion de puntuacion y colapso de espacios; 2 hilos en una maquina x86_64 de 4 vCPU sin GPU:

| Modelo | WER | CER | RTF | Memoria pico | Tamano |
|---|---|---|---|---|---|
| Este modelo, int8, CTC voraz | 22,6 % | 6,4 % | 0,013 | 227 MB | 39,7 MB |
| Mismo grafo fp32 (no publicado) | 22,1 % | 6,3 % | 0,013 | 345 MB | 111,5 MB |
| `indicconformer-mai-community` (sherpa-onnx, int8) | 50,6 % | 13,6 % | 0,055 | 396 MB | 197,7 MB |

El modelo original de SPIRE Lab reporta 17,9 % WER y 5,0 % CER en el test completo con decodificacion conjunta CTC/atencion.

Fuera de RESPIN, sobre 120 utterances de grabaciones TTS de IISc SYSPIN maithili (una hablante, estudio, dominios distintos de agricultura y finanzas, remuestreadas a 16 kHz):

| Modelo | WER | CER | RTF | Memoria pico |
|---|---|---|---|---|
| Este modelo, int8 | 56,3 % | 17,0 % | 0,013 | 234 MB |
| `indicconformer-mai-community` | 46,5 % | 11,9 % | 0,048 | 405 MB |

En este segundo conjunto el modelo es peor que la alternativa, lo que confirma su especializacion al dominio de RESPIN.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta pensado para CPU y no requiere GPU.
- Memoria RAM: 227 MB de pico en int8 (345 MB en fp32) para el proceso completo.
- GPU recomendadas: no disponibles ni necesarias; cualquier GPU compatible con ONNX Runtime serviria, pero no hay datos de rendimiento en GPU.
- Cabe en cualquier equipo consumer: el grafo de 39,7 MB y los 227 MB de pico permiten ejecutarlo en portatiles y dispositivos de bajos recursos.
- Opciones de despliegue: ONNX Runtime (libreria `onnxruntime`); tambien podria ejecutarse con herramientas compatibles con ONNX, aunque la model card solo documenta ONNX Runtime.
- Latencia y throughput: RTF de 0,013 con 2 hilos en 4 vCPU x86_64, es decir, unas 77 veces mas rapido que tiempo real en esas condiciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER RESPIN | WER SYSPIN | Licencia | Formato |
|---|---|---|---|---|---|---|
| `respin-ebf-mai-onnx` (este) | no disponible (E-Branchformer 256/1024, 12 bloques) | utterance completa, ~30 s recomendados | 22,6 % | 56,3 % | CC BY 4.0 | ONNX int8 |
| `SpireLab/spire_respin_baselines_espnet` (base) | no disponible | utterance completa | 17,9 % (decodificacion conjunta) | no disponible | CC BY 4.0 | ESPnet / PyTorch |
| `indicconformer-mai-community` (sherpa-onnx) | no disponible | no disponible | 50,6 % | 46,5 % | no disponible | ONNX int8 |

El modelo base ofrece mejor WER que esta conversion gracias al decoder de atencion, a cambio de requerir PyTorch y ESPnet. `indicconformer-mai-community` es mas robusto fuera del dominio de RESPIN, pero mucho peor dentro de el y con mayor coste computacional (RTF 0,055 frente a 0,013).

## Limitaciones y advertencias

- Dominio muy restringido: entrenado sobre habla leida de agricultura y finanzas de hablantes rurales; fuera de ese dominio el WER sube al 56,3 % en el conjunto SYSPIN, peor que la alternativa.
- Sin decoder de atencion: la decodificacion es CTC voraz, lo que penaliza aproximadamente 4,7 puntos de WER frente al modelo original con decodificacion conjunta (22,6 % frente a 17,9 %).
- Sin puntuacion, sin mayusculas y sin marcas de tiempo por palabra.
- Audio obligatoriamente a 16 kHz mono; el STFT debe calcularse fuera del grafo segun `frontend.json`.
- El encoder atiende a la utterance completa, por lo que conviene limitar los fragmentos a unos 30 s.
- Solo cubre maithili; no es multilingue.
- El conjunto de test comparte aproximadamente el 80 % de codigos postales con el entrenamiento, por lo que las cifras de RESPIN son cercanas a las condiciones de entrenamiento y probablemente optimistas para uso real.
- Riesgo de alucinacion y de sustituciones en palabras fuera del vocabulario o en ruido de fondo; no se documentan sesgos especificos mas alla del sesgo de dominio y de los hablantes del corpus.
- Licencia CC BY 4.0: permite uso comercial con atribucion a IISc SPIRE Lab y al proyecto RESPIN; es obligatorio acreditar en cualquier redistribucion.
- La cuantizacion int8 mantiene la misma ruta optima en el 96-100 % de los frames, pero puede introducir diferencias puntuales frente al grafo fp32.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/codebucketsolutions/respin-ebf-mai-onnx
- Modelo base: https://huggingface.co/SpireLab/spire_respin_baselines_espnet
- Proyecto `bolo-speech`: https://github.com/cB-Sigma/bolo-speech
- Script de exportacion: https://github.com/cB-Sigma/bolo-speech/blob/main/server/tools/export_espnet_onnx.py
- Paper RESPIN-S1.0 (NeurIPS 2025 Datasets and Benchmarks): https://papers.neurips.cc/paper_files/paper/2025/hash/d88714d4f2c1e826d33d6c1eb1497ec9-Abstract-Datasets_and_Benchmarks_Track.html
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Dataset SYSPIN usado en la evaluacion externa: https://huggingface.co/datasets/Firoj112/maithili_syspin_female_tts_22050
- Espejo del test RESPIN: https://huggingface.co/datasets/rimrafadii/respin-iisc
