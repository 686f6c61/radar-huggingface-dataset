# codebucketsolutions/respin-ebf-mag-onnx

## Resumen

RESPIN E-Branchformer Magahi ONNX es un modelo de reconocimiento automatico del habla (ASR) para magahi, una lengua indoaria hablada principalmente en Bihar (India). Lo desarrolla el SPIRE Lab del Indian Institute of Science (IISc, Bengaluru) dentro del proyecto RESPIN, y esta version concreta es una conversion a ONNX publicada por codebucketsolutions para poder ejecutarse en ONNX Runtime sin PyTorch ni ESPnet. El modelo resuelve la transcripcion de voz a texto en una lengua de bajos recursos, un escenario donde la mayoria de sistemas comerciales no ofrecen cobertura.

La arquitectura es un E-Branchformer de 8 bloques con subsampling convolucional 2x, cabeza CTC y 256 dimensiones de modelo con MLP de 1024, entrenado sobre el conjunto RESPIN-S1.0 de magahi. Esta exportado como un unico grafo ONNX int8 que incluye el front end log-mel, la normalizacion por enunciado y el encoder con su cabeza CTC; el decoder de atencion no se incluye, por lo que la decodificacion es CTC codiciosa.

Es relevante ahora porque demuestra que un modelo ASR de investigacion para una lengua de bajos recursos puede empaquetarse en 32 MB, ejecutarse en CPU a RTF 0,023 y con 241 MB de memoria pico, lo que lo hace viable en entornos sin GPU y en aplicaciones de campo. La licencia CC BY 4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | E-Branchformer (8 bloques) con subsampling convolucional 2x y cabeza CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; se recomienda procesar fragmentos de hasta ~30 s por la atencion global del encoder |
| Tipos de cuantizacion | int8 dinamica (QInt8, por tensor) en todas las MatMul y Gemm salvo el filtro mel; existe grafo fp32 no publicado |
| Idiomas soportados | mag (magahi) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`model.int8.onnx`), con `tokens.txt`, `frontend.json`, `espnet_onnx.json` y `parity.json` |

## Arquitectura y entrenamiento

El modelo original es un E-Branchformer de ESPnet entrenado sobre el conjunto de entrenamiento pequeno de RESPIN-S1.0 para magahi, con configuracion `exp_small/exp_mg/asr_mg_ebf_size256_mlp1024_lin1024_e8_mactrue_bs6M_gacc1`: 8 bloques, dimension de modelo 256, MLP de 1024 y atencion lineal de 1024. El corpus RESPIN-S1.0, descrito en un articulo de NeurIPS 2025 (Datasets and Benchmarks Track), contiene mas de 10 000 horas de habla leida en dialectos de nueve lenguas indias, recogida mediante una aplicacion movil en entornos rurales.

La conversion a ONNX incluye el front end log-mel (80 bandas Slaney, logaritmo natural), la normalizacion de media por enunciado (`utterance_mvn`), el encoder E-Branchformer y la cabeza CTC con log-softmax. Los pesos float32 subnormales (86 946 valores por debajo de 1,2e-38) se pusieron a cero para evitar aritmetica lenta en CPU, y despues se aplico cuantizacion dinamica int8. El STFT no forma parte del grafo: debe calcularse externamente segun `frontend.json` (16 kHz, `n_fft` 512, `win_length` 400, `hop_length` 160, ventana Hann periodica centrada con relleno reflectivo). El script de exportacion esta publicado en el repositorio bolo-speech y `parity.json` documenta la comprobacion de paridad frente a ESPnet (concordancia de ~1e-4 en log-probabilidad en fp32 y misma mejor ruta en el 96-100 % de las tramas en int8).

## Capacidades

- Transcripcion de voz a texto en magahi sobre audio de 16 kHz mono.
- Decodificacion CTC codiciosa (arg-max por trama, fusion de repeticiones, eliminacion de blancos).
- Manejo de caracteres, separador de palabra (`<space>`), `<blank>`, `<unk>` y `<sos/eos>` mediante `tokens.txt`.
- Ejecucion en ONNX Runtime sin dependencias de PyTorch ni ESPnet.
- Inferencia en CPU sin GPU.
- No incluye decoder de atencion ni beam search conjunto CTC/atencion.
- No proporciona puntuacion, mayusculas ni marcas de tiempo por palabra.
- No soporta tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Transcripcion de encuestas de campo: el modelo esta entrenado sobre habla leida de agricultura y finanzas recogida con movil en zonas rurales, por lo que encaja en la digitalizacion de respuestas orales de cuestionarios en magahi con un coste de computo minimo (241 MB de memoria pico).
- Servicio de dictado sin conexion en dispositivos de bajos recursos: al ejecutarse en ONNX Runtime sobre CPU a RTF 0,023, puede integrarse en aplicaciones de escritorio o servidores modestos sin GPU.
- Subtitulado por lotes de archivos de audio en magahi: el bajo RTF permite procesar grandes volumenes de grabaciones en un servidor de 4 vCPU con dos hilos.
- Investigacion linguistica y preservacion de lenguas de bajos recursos: util como linea base reproducible para comparar sistemas ASR en magahi bajo licencia CC BY 4.0.
- Integracion en pipelines de accesibilidad: transcripcion de contenido oral en magahi para generar texto buscable o traducible en entornos con recursos limitados.
- Prototipado rapido en aplicaciones de voz: el formato ONNX y el tamano de 32,3 MB facilitan el despliegue embebido y las pruebas de concepto sin infraestructura de GPU.

## Benchmarks y rendimiento

Medido sobre 120 enunciados del conjunto de test de RESPIN Magahi (12 en cada uno de 10 offsets equiespaciados), tras normalizacion NFC, eliminacion de puntuacion y colapso de espacios; 2 hilos en una maquina x86_64 compartida de 4 vCPU sin GPU. RTF es tiempo de procesamiento sobre duracion del audio; memoria es el pico residente del proceso completo.

| Modelo | WER | CER | RTF | Memoria pico | Tamano |
|---|---|---|---|---|---|
| Este modelo, int8, CTC codiciosa | 25,3 % | 7,2 % | 0,023 | 241 MB | 32,3 MB |
| Mismo grafo antes de cuantizar (fp32, no publicado) | 25,3 % | 7,2 % | 0,022 | 323 MB | 85,0 MB |
| indicconformer-hi-community (sherpa-onnx, int8) | 39,1 % | 12,3 % | 0,045 | 400 MB | 197,7 MB |

SPIRE Lab reporta 20,4 % WER y 6,0 % CER para el modelo original sobre todo el conjunto de test con decodificacion conjunta CTC/atencion. Fuera de RESPIN no se ha medido: no se encontraron grabaciones de magahi descargables abiertamente con transcripciones coincidentes (el conjunto Karya de preguntas y respuestas orales empareja respuestas habladas con la pregunta escrita, por lo que no puede puntuarse).

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para CPU. Memoria pico medida de 241 MB en int8 y 323 MB en fp32.
- GPU recomendadas: no se especifican; el modelo funciona sin GPU. Cualquier GPU compatible con ONNX Runtime puede usarse, pero no hay datos de rendimiento en GPU.
- GPU de consumo: no requiere GPU; cabe en cualquier CPU x86_64 moderna con al menos ~250 MB de RAM libre.
- Despliegue: ONNX Runtime (libreria `onnxruntime`), integrable en aplicaciones Python u otras vinculaciones de ONNX Runtime.
- Latencia y throughput: RTF 0,023 con 2 hilos en 4 vCPU, es decir, aproximadamente 43 segundos de audio procesados por segundo de computo en esas condiciones.
- Requisitos de entrada: audio de 16 kHz mono; STFT calculado externamente segun `frontend.json`; fragmentos de hasta ~30 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (RESPIN Magahi) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (RESPIN E-Branchformer Magahi ONNX, int8) | no disponible | fragmentos de ~30 s | 25,3 % | CC BY 4.0 | ONNX en Hugging Face |
| Modelo original SpireLab (ESPnet, CTC/atencion) | no disponible | no disponible | 20,4 % (todo el test) | CC BY 4.0 | ESPnet en Hugging Face |
| indicconformer-hi-community (sherpa-onnx, int8) | no disponible | no disponible | 39,1 % | no disponible | ONNX en sherpa-onnx |

## Limitaciones y advertencias

- Entrenado sobre habla leida de agricultura y finanzas de hablantes de aldeas; fuera de ese dominio se esperan mas errores.
- No medido fuera de RESPIN; no hay datos de rendimiento en habla espontanea, otros dialectos o ruido ambiental.
- Sin puntuacion, mayusculas ni marcas de tiempo por palabra.
- Audio obligatoriamente a 16 kHz mono.
- El encoder atiende sobre todo el enunciado, por lo que conviene limitar los fragmentos a unos 30 s.
- La decodificacion es CTC codiciosa, no el beam search conjunto CTC/atencion con el que se evaluo el original; esto explica parte de la diferencia de WER (25,3 % frente a 20,4 %).
- El STFT debe calcularse fuera del grafo; una implementacion incorrecta degrada la transcripcion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo CTC sobre un corpus restringido, la salida queda limitada al vocabulario de `tokens.txt`.
- Licencia CC BY 4.0: permite uso comercial con atribucion a IISc SPIRE Lab y al proyecto RESPIN.
- El 80 % de los codigos postales del test aparecen en entrenamiento, por lo que las cifras de WER reflejan condiciones cercanas a las de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/codebucketsolutions/respin-ebf-mag-onnx
- Modelo base: https://huggingface.co/SpireLab/spire_respin_baselines_espnet
- Articulo RESPIN-S1.0 (NeurIPS 2025): https://papers.neurips.cc/paper_files/paper/2025/hash/d88714d4f2c1e826d33d6c1eb1497ec9-Abstract-Datasets_and_Benchmarks_Track.html
- Repositorio bolo-speech: https://github.com/cB-Sigma/bolo-speech
- Script de exportacion: https://github.com/cB-Sigma/bolo-speech/blob/main/server/tools/export_espnet_onnx.py
- Espejo del corpus RESPIN: https://huggingface.co/rimrafadii/respin-iisc
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
