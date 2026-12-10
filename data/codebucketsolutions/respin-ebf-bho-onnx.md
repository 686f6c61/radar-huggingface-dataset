# codebucketsolutions/respin-ebf-bho-onnx

## Resumen

El modelo `codebucketsolutions/respin-ebf-bho-onnx` es una conversion a ONNX Runtime del reconocedor de voz en bhojpuri (código ISO `bho`) desarrollado por el IISc SPIRE Lab dentro del proyecto RESPIN. El modelo original, `SpireLab/spire_respin_baselines_espnet`, es un sistema ESPnet basado en E-Branchformer con cabecera CTC y decodificador de atencion, entrenado sobre el conjunto de entrenamiento pequeno de RESPIN-S1.0 para bhojpuri. Esta version empaqueta el front end log-mel, la normalizacion por enunciado, el encoder E-Branchformer y la cabecera CTC en un unico grafo ONNX int8 que se ejecuta sin PyTorch ni ESPnet.

La relevancia de esta conversion es practica: elimina la dependencia del stack de ESPnet y reduce el modelo a 32,3 MB en disco con un consumo de memoria de 243 MB en CPU, con un RTF de 0,021 sobre 2 hilos. El modelo original reporta un 15,2 % de WER con decodificacion conjunta CTC/atencion sobre el test completo de RESPIN; esta version, al usar decodificacion greedy CTC (sin decodificador de atencion), obtiene un 17,5 % de WER y un 4,8 % de CER sobre una muestra de 120 enunciados.

El modelo esta pensado para reconocimiento de voz de lectura en bhojpuri en entornos con recursos limitados, sin GPU, y se distribuye bajo licencia CC BY 4.0. No es un modelo multilingue ni un sistema general de ASR: su dominio esta acotado al habla de lectura de tematica agraria y financiera recogida por RESPIN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | E-Branchformer (8 bloques) con subsampling convolucional 2x y cabecera CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; atencion sobre la utterance completa, recomendado hasta ~30 s de audio |
| Tipos de cuantizacion | int8 dinamica (ONNX Runtime `quantize_dynamic`, QInt8 por tensor) sobre todos los MatMul y Gemm; existe grafo fp32 sin publicar |
| Idiomas soportados | bhojpuri (`bho`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`model.int8.onnx`), entrada `power` float32 `[1, frames, 257]`, salida `logprobs` float32 `[1, frames', 74]` |

## Arquitectura y entrenamiento

El modelo es un E-Branchformer de 8 bloques con atencion global sobre la utterance y subsampling convolucional que produce tramas de salida cada 20 ms. La entrada del grafo ONNX no es la forma de onda sino el espectro de potencia (`power`), calculado externamente con los parametros de `frontend.json`: 16 kHz, `n_fft` 512, `win_length` 400, `hop_length` 160, ventana Hann periodica centrada en 512 puntos con `center` true y relleno reflectante de 256 muestras por lado. El front end interno aplica 80 bandas mel Slaney con logaritmo natural y normalizacion de media por utterance (`utterance_mvn`).

El entrenamiento procede del proyecto RESPIN (IISc y ARTPARK), descrito en el paper *RESPIN-S1.0: A read speech corpus of 10000+ hours in dialects of nine Indian Languages* (NeurIPS 2025 Datasets and Benchmarks Track). El modelo base se entreno sobre el conjunto pequeno de bhojpuri (`exp_small/exp_bh/asr_bh_ebf_size256_mlp1024_lin1024_e8_mactrue_bs6M_gacc1`, revision `39a0707aaff9cfc39eea585dac443de0b4b50030`). La conversion aplica dos cambios: pone a cero 721 pesos subnormales (por debajo de 1,2e-38) para evitar aritmetica lenta en CPU, y cuantiza dinamicamente a int8 todos los MatMul y Gemm excepto la multiplicacion del banco de filtros mel. El decodificador de atencion no se incluye, de modo que la decodificacion es CTC greedy (arg-max por trama, fusion de repeticiones, eliminacion de blancos).

## Capacidades

- Reconocimiento de voz (ASR) de extremo a extremo en bhojpuri, con salida a nivel de caracter.
- Decodificacion CTC greedy: arg-max por trama, fusion de repeticiones, eliminacion de `<blank>`, union de caracteres, `<space>` como separador de palabra y descarte de `<unk>` y `<sos/eos>`.
- Ejecucion en ONNX Runtime sin PyTorch ni ESPnet, lo que simplifica el despliegue en entornos Python o C++.
- Inferencia en CPU: RTF de 0,021 con 2 hilos en una maquina x86_64 de 4 vCPU sin GPU.
- No incluye puntuacion, mayusculas ni marcas de tiempo por palabra.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo ASR.
- No tiene capacidades de vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripcion de encuestas agrarias y financieras en bhojpuri: el modelo esta entrenado sobre habla de lectura de tematica agraria y financiera recogida por RESPIN, por lo que es adecuado para digitalizar respuestas de cuestionarios en ese dominio.
- Despliegue en dispositivos sin GPU: con 243 MB de memoria pico y 32,3 MB de modelo, cabe en servidores modestos o en entornos embebidos x86_64 donde no hay acelerador disponible.
- Integracion en pipelines de ONNX Runtime: al no requerir PyTorch ni ESPnet, se puede incorporar en servicios C++, Rust o Python con `onnxruntime` como unica dependencia de inferencia.
- Procesamiento por lotes de audio de hasta ~30 s: la atencion global sobre la utterance permite transcribir fragmentos cortos de forma directa sin segmentacion compleja.
- Herramientas de accesibilidad y subtitulado para contenido en bhojpuri de tematica rural, asumiendo la ausencia de puntuacion y mayusculas en la salida.
- Evaluacion comparativa de ASR de bajo recursos: sirve como linea base reproducible (parity.json verifica la equivalencia con ESPnet a ~1e-4 en log-probabilidad) para experimentos con idiomas indios de bajos recursos.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre 120 enunciados del test de RESPIN bhojpuri (12 en cada uno de 10 offsets equiespaciados), tras normalizacion NFC, eliminacion de puntuacion y colapso de espacios; 2 hilos en maquina x86_64 de 4 vCPU sin GPU. RTF es tiempo de procesamiento sobre duracion del audio; memoria es el pico residente del proceso completo.

| Modelo | WER | CER | RTF | Memoria pico | Tamano |
|---|---|---|---|---|---|
| Este modelo, int8, CTC greedy | 17,5 % | 4,8 % | 0,021 | 243 MB | 32,3 MB |
| Mismo grafo antes de cuantizar (fp32, no publicado) | 17,5 % | 4,8 % | 0,021 | 325 MB | 85,0 MB |
| indicconformer-hi-community (sherpa-onnx, int8) | 35,2 % | 10,0 % | 0,057 | 400 MB | 197,7 MB |

Fuera de RESPIN, sobre `ai4bharat/Rural_Women_Bhojpuri` @ `b8058d0` (split benchmark, 120 enunciados, mujeres rurales de Uttar Pradesh leyendo consignas sobre pagos digitales, salud, planes gubernamentales y agricultura, con muchos numeros escritos como palabras):

| Modelo | WER | CER | RTF | Memoria pico |
|---|---|---|---|---|
| Este modelo, int8 | 42,6 % | 14,9 % | 0,026 | 360 MB |
| indicconformer-hi-community | 35,7 % | 11,9 % | 0,049 | 536 MB |

SPIRE Lab reporta 15,2 % WER y 4,4 % CER para el modelo original sobre el test completo con decodificacion conjunta CTC/atencion. Los hablantes de test de RESPIN no estan en entrenamiento (0 hablantes en comun con el conjunto limpio; como maximo una frase compartida), pero cerca del 80 % de los codigos postales del test tambien aparecen en entrenamiento, por lo que el test es cercano a las condiciones de entrenamiento.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para CPU. Memoria pico medida de 243 MB (RESPIN) y 360 MB (Rural_Women_Bhojpuri) en proceso completo.
- GPU recomendadas: no disponibles ni necesarias; el autor no reporta resultados en GPU.
- Cabe en cualquier CPU x86_64 moderna; el RTF de 0,021 con 2 hilos implica aproximadamente 48 veces mas rapido que tiempo real en esa configuracion.
- Opciones de despliegue: ONNX Runtime (`onnxruntime`), con el grafo `model.int8.onnx` y el calculo externo del STFT segun `frontend.json`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: RTF 0,021 (RESPIN) y 0,026 (Rural_Women_Bhojpuri) con 2 hilos en 4 vCPU x86_64 sin GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (RESPIN) | WER (Rural_Women_Bhojpuri) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (int8, CTC greedy) | no disponible | utterance completa (~30 s) | 17,5 % | 42,6 % | CC BY 4.0 | ONNX en HF |
| Modelo base ESPnet (CTC/atencion conjunto) | no disponible | utterance completa | 15,2 % (test completo) | no disponible | CC BY 4.0 | ESPnet en HF |
| indicconformer-hi-community (sherpa-onnx, int8) | no disponible | no disponible | 35,2 % | 35,7 % | no disponible | sherpa-onnx |

El modelo base ESPnet ofrece mejor WER en RESPIN (15,2 % frente a 17,5 %) gracias a la decodificacion conjunta CTC/atencion, pero requiere el stack de ESPnet y no esta cuantizado. `indicconformer-hi-community` es mas robusto fuera de dominio (35,7 % frente a 42,6 % en Rural_Women_Bhojpuri) pero mucho peor en el dominio RESPIN (35,2 % frente a 17,5 %) y con mayor coste computacional (RTF 0,057 y 197,7 MB de modelo).

## Limitaciones y advertencias

- Dominio acotado: entrenado sobre habla de lectura agraria y financiera de RESPIN; fuera de ese dominio el error aumenta notablemente (42,6 % WER en Rural_Women_Bhojpuri, peor que indicconformer).
- Sin decodificador de atencion: la decodificacion es CTC greedy, lo que penaliza el WER frente al modelo original (17,5 % frente a 15,2 %).
- Sin puntuacion, mayusculas ni marcas de tiempo por palabra en la salida.
- Audio obligatorio a 16 kHz mono; el STFT no esta en el grafo y debe calcularse externamente con los parametros de `frontend.json`.
- Atencion global sobre la utterance: se recomienda procesar fragmentos de hasta ~30 s.
- Un solo idioma (`bho`); no es multilingue.
- Riesgo de alucinacion y errores en numeros hablados como palabras, segun el benchmark de Rural_Women_Bhojpuri.
- No se reportan sesgos especificos mas alla de la composicion del corpus (hablantes de aldeas, tematica agraria y financiera); la distribucion de hablantes y acentos esta limitada a la recogida por RESPIN.
- Licencia CC BY 4.0: permite uso comercial con atribucion a IISc SPIRE Lab y al proyecto RESPIN.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta; es una conversion reciente (creada el 2026-12-10) sin validacion independiente conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/codebucketsolutions/respin-ebf-bho-onnx
- Modelo base: https://huggingface.co/SpireLab/spire_respin_baselines_espnet
- Paper RESPIN-S1.0 (NeurIPS 2025 Datasets and Benchmarks): https://papers.neurips.cc/paper_files/paper/2025/hash/d88714d4f2c1e826d33d6c1eb1497ec9-Abstract-Datasets_and_Benchmarks_Track.html
- Repositorio bolo-speech: https://github.com/cB-Sigma/bolo-speech
- Script de exportacion: https://github.com/cB-Sigma/bolo-speech/blob/main/server/tools/export_espnet_onnx.py
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Dataset de evaluacion externo: https://huggingface.co/datasets/ai4bharat/Rural_Women_Bhojpuri
- Mirror del test RESPIN: https://huggingface.co/datasets/rimrafadii/respin-iisc
