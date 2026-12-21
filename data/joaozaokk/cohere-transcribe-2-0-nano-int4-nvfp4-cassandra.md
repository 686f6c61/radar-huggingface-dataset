# JoaoZaokk/Cohere-Transcribe-2.0-Nano-INT4-NVFP4-Cassandra

## Resumen

Cohere-Transcribe-2.0-Nano-INT4-NVFP4-Cassandra es un conjunto de checkpoints cuantizados del modelo de reconocimiento automatico del habla (ASR) `CohereLabs/cohere-transcribe-2.0-nano`, publicado por el usuario JoaoZaokk en Hugging Face. El modelo base tiene 455,95 millones de parametros y una arquitectura de tipo Conformer (encoder convolucional mas atencion) con decoder autorregresivo, orientada a transcripcion de voz multilingue. La contribucion principal de este repositorio es ofrecer tres variantes empaquetadas con precisiones INT8, INT4 y NVFP4 que reducen el peso de 945,64 MB en BF16 a unos 307 MB, manteniendo una calidad de transcripcion practicamente identica a la del modelo original.

El repositorio incluye un loader autonomo (`cohere_nano_loader.py`) con descompresion bit-exacta, informes JSON con mediciones de benchmarks de cuantizacion y un estudio de ablacion factorial 2x2 sobre las tecnicas SIGReg y Cassandra. La licencia es Apache 2.0, lo que permite uso comercial y modificacion. El interes actual radica en que demuestra que es posible cuantizar un modelo ASR de ~456M de parametros a 4 bits sin degradacion apreciable de CER (3,79% en BF16 frente a 3,815% en INT4 y 3,873% en NVFP4), habilitando despliegue en GPUs de consumo con latencias muy bajas (mas de 400x tiempo real en una RTX 3090).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder convolucional + atencion) con decoder autorregresivo |
| Parametros totales | 455,95 M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (referencia upstream), INT8 per-channel, INT4 simetrico g=32, NVFP4 E2M1 g=16, con rotacion Hadamard H_128 |
| Idiomas soportados | pt-BR, en-US, de, ko, ja, zh-CN (evaluados); lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados (`packed_int8.safetensors`, `packed_int4_qat.safetensors`, `packed_nvfp4_qat.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR de arquitectura Conformer con encoder convolucional y decoder autorregresivo. La cuantizacion respeta un suelo estricto de `{16, 8, 4}` bits: las convoluciones del frontend acustico, las convoluciones depthwise del Conformer y las normalizaciones permanecen en BF16; `embed_tokens` y `proj_out` se mantienen en INT8 per-channel; y las 284 capas lineales principales del Conformer y del decoder, junto con 48 convoluciones 1x1 pointwise, se cuantizan a INT8, INT4 (grupo g=32) o NVFP4 (formato E2M1, grupo g=16) con rotacion Hadamard de bloque H_128.

El proceso de cuantizacion combina Post-Training Quantization (PTQ) con Quantization-Aware Training (QAT) de 48 pasos con `grad_accum=4`, `lr_w=3e-06`, `lr_s=0.00015`, `lambda_cassandra=0.05` y `lambda_sigreg=0.001`. Se aplican dos tecnicas auxiliares: Pure-KL (destilacion de la distribucion del decoder) y las regularizaciones SIGReg y Cassandra. El estudio de ablacion 2x2 muestra que Cassandra explica el 92,64% de la varianza en la fidelidad coseno del encoder (+0,000443), mientras que SIGReg explica el 93,35% de la varianza en el WER espaciado. Todos los brazos de cuantizacion alcanzan un error maximo de ida y vuelta de 0,0, lo que garantiza descompresion bit-exacta.

## Capacidades

- Reconocimiento automatico del habla multilingue en pt-BR, en-US, de, ko, ja y zh-CN (segun el conjunto de evaluacion).
- Transcripcion con marcas de tiempo y puntuacion (soportado por el modelo base Cohere Transcribe 2.0 Nano).
- Manejo de audio de 2,5 a 16,0 segundos por clip en la evaluacion; duraciones mayores no estan documentadas.
- Inferencia con tres niveles de precision: INT8 (492 MB empaquetado), INT4 (307 MB) y NVFP4 (307 MB).
- Descompresion bit-exacta mediante el loader incluido (`cohere_nano_loader.py`).
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion de reuniones y llamadas en tiempo real: con 455M de parametros y velocidad de 410-474x tiempo real en una RTX 3090, el modelo puede procesar flujos de audio en directo con latencia inferior a 100 ms por clip, adecuado para subtitulado y actas automaticas.
- Servicio de transcripcion multilingue en produccion: el checkpoint INT8 mantiene un CER de 3,818% (frente a 3,790% en BF16) y ocupa 492 MB, lo que permite desplegar en GPUs modestas o incluso CPU con llama.cpp/ONNX.
- Despliegue en dispositivos de borde con NVFP4: el checkpoint NVFP4 (307 MB) esta disenado para GPUs con soporte de FP4 (Blackwell, RTX 50xx), reduciendo el consumo de memoria a la mitad respecto a BF16 sin perdida apreciable de calidad (CER 3,873%).
- Pipelines de analitica de voz a gran escala: la velocidad de 446x tiempo real en INT4 permite transcribir horas de audio por minuto en una sola GPU, util para archivado y busqueda de contenido.
- Integracion en aplicaciones de accesibilidad: transcripcion de voz a texto para personas con discapacidad auditiva, con soporte de seis idiomas y baja huella de memoria.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye informes JSON y un loader reutilizable, lo que lo convierte en una referencia practica para investigadores que estudian QAT con rotacion Hadamard y regularizaciones SIGReg/Cassandra.
- Fine-tuning posterior sobre dominios especificos: al estar bajo Apache 2.0 y con pesos descomprimibles, se puede adaptar a vocabulario medico, legal o tecnico partiendo de los checkpoints cuantizados.

## Benchmarks y rendimiento

Resultados del benchmark de cuantizacion de 4 brazos (RTX 3090, 300 clips, 50 por idioma, calibracion de 96 clips):

| Brazo | Precision | MB empaquetado | Error max RT | KLD decoder | Top-1 agree | Coseno encoder | CER medio | WER espaciado | Velocidad (xRT) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `bf16` | BF16 | 945,64 | 0,0 | 0,000000 | 100,000% | 1,000000 | 3,790% | 7,840% | 457,3x |
| `int8` | INT8 + frontend BF16 | 492,08 | 0,0 | 0,000100 | 99,944% | 0,999492 | 3,818% | 7,674% | 410,4x |
| `int4_qat` | INT4 g=32 + emb/head INT8 | 307,00 | 0,0 | 0,002984 | 99,276% | 0,983705 | 3,815% | 7,793% | 446,3x |
| `nvfp4_qat` | NVFP4 E2M1 g=16 + emb/head INT8 | 307,04 | 0,0 | 0,003496 | 99,276% | 0,983541 | 3,873% | 8,111% | 474,4x |

Resultados por idioma (CER % / WER %):

| Idioma | `bf16` | `int8` | `int4_qat` | `nvfp4_qat` |
|---|---:|---:|---:|---:|
| `pt-BR` | 3,111 / 5,763 | 3,111 / 5,763 | 3,129 / 5,801 | 3,167 / 5,774 |
| `en-US` | 1,709 / 4,621 | 1,709 / 4,621 | 1,709 / 4,621 | 1,738 / 4,621 |
| `de` | 1,677 / 4,510 | 1,677 / 4,510 | 1,471 / 4,577 | 1,720 / 4,726 |
| `ko` | 4,242 / 16,466 | 4,117 / 15,800 | 4,170 / 16,173 | 4,379 / 17,324 |
| `ja` | 4,723 / 62,033 | 4,653 / 62,700 | 4,727 / 62,700 | 4,639 / 67,033 |
| `zh-CN` | 7,281 / 63,784 | 7,640 / 66,450 | 7,686 / 70,172 | 7,592 / 63,373 |

Ablacion 2x2 (INT4 g=32 + H_128, SIGReg x Cassandra, 48 pasos):

| Celda | SIGReg | Cassandra | KLD | Top-1 | Cos encoder | CER medio | WER espaciado | pt-BR CER |
|---|:-:|:-:|---:|---:|---:|---:|---:|---:|
| Pure-KL | No | No | 0,002959 | 99,332% | 0,983414 | 3,796% | 7,759% | 3,066% |
| Pure-KL + SIGReg | Si | No | 0,002983 | 99,276% | 0,983240 | 3,819% | 7,822% | 3,066% |
| Pure-KL + Cassandra | No | Si | 0,002931 | 99,220% | 0,983784 | 3,823% | 7,779% | 3,117% |
| Pure-KL + SIGReg + Cassandra | Si | Si | 0,002974 | 99,276% | 0,983755 | 3,790% | 7,822% | 3,066% |

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 307 MB para los checkpoints INT4 y NVFP4, unos 492 MB para INT8 y unos 946 MB para BF16 (solo pesos, sin contar activaciones ni buffers de audio).
- GPUs recomendadas: RTX 3090 (usada en los benchmarks, 474,4x tiempo real en NVFP4), cualquier GPU Ampere o superior. Las variantes NVFP4 requieren soporte de FP4 nativo (Blackwell, RTX 50xx) para aprovechar el formato; en GPUs sin FP4 se descomprime a BF16.
- Cabe en GPUs de consumo: si, en cualquier GPU con al menos 1-2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.), incluso en CPU con llama.cpp o ONNX Runtime.
- Opciones de despliegue: el repositorio incluye `cohere_nano_loader.py` para carga directa en PyTorch; no se documentan integraciones con vLLM, TGI, Ollama ni llama.cpp, aunque al ser safetensors con loader propio se puede integrar en pipelines personalizados.
- Latencia y throughput: 410-474x tiempo real en una RTX 3090 segun el brazo de cuantizacion, lo que equivale a procesar un clip de 10 segundos en aproximadamente 20-25 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER medio (evaluacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere-Transcribe-2.0-Nano-INT4-NVFP4-Cassandra | 455,95 M | no disponible | 3,790-3,873% | Apache 2.0 | Hugging Face (repo de terceros) |
| CohereLabs/cohere-transcribe-2.0-nano (BF16) | 455,95 M | no disponible | 3,790% | Apache 2.0 | Hugging Face (oficial) |
| Whisper large-v3 | 1.550 M | 30 s (ventana fija) | no disponible en esta informacion | MIT | Hugging Face / OpenAI |
| Whisper small | 244 M | 30 s | no disponible en esta informacion | MIT | Hugging Face / OpenAI |

La comparativa con Whisper se ofrece como referencia de categoria (ASR multilingue), pero no se dispone de datos de CER comparables en la informacion proporcionada para hacer una comparacion numerica directa.

## Limitaciones y advertencias

- El repositorio es una publicacion de terceros (JoaoZaokk), no oficial de CohereLabs; la reproducibilidad y el mantenimiento no estan garantizados.
- Los benchmarks se limitan a 300 clips (50 por idioma) y seis idiomas; el rendimiento en otros idiomas o dominios no esta documentado.
- El WER espaciado en japones (62-67%) y chino (63-70%) es muy alto, aunque el CER es la metrica principal para escrituras sin espacios; hay que interpretar estos numeros con cautela.
- La variante NVFP4 muestra un CER ligeramente superior en chino (7,592% frente a 7,281% en BF16) y un WER espaciado peor en japones (67,033% frente a 62,033%), lo que indica que la cuantizacion a 4 bits afecta mas a idiomas con escritura no latina.
- El checkpoint BF16 no esta incluido en el repositorio; para la referencia hay que acudir al modelo upstream `CohereLabs/cohere-transcribe-2.0-nano`.
- La longitud de contexto del modelo no esta documentada; la evaluacion solo cubre clips de 2,5 a 16 segundos.
- No se documentan sesgos conocidos ni riesgos especificos de alucinacion, pero al ser un modelo ASR puede producir transcripciones erroneas en audio con ruido, acentos no representados o vocabulario tecnico.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento originales pueden tener sus propias condiciones que conviene revisar en el repositorio upstream.
- El uso de NVFP4 requiere hardware con soporte nativo de FP4 para obtener las ventajas de memoria y velocidad; en GPUs anteriores se descomprime a BF16 con la sobrecarga correspondiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JoaoZaokk/Cohere-Transcribe-2.0-Nano-INT4-NVFP4-Cassandra
- Modelo base upstream: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
