# AXERA-TECH/paraformer-zh.AXERA

## Resumen

Paraformer-zh.AXERA es una adaptacion del modelo de reconocimiento automatico del habla (ASR) Paraformer-zh de FunASR, desarrollada por AXERA-TECH para ejecutarse sobre las NPU de los chips AX650N (NPU3, tres nucleos) y AX8860 (NPU4, cuatro nucleos). El modelo resuelve el problema de desplegar ASR de calidad en hardware de borde de bajo consumo, fuera de GPUs convencionales, mediante la conversion de los pesos originales de PyTorch a formato `axmodel` con la herramienta Pulsar2.

La propuesta cubre dos modos de inferencia: uno no estreaming (no streaming, por bloques de hasta 18 segundos) y otro en streaming con bloques de 600 ms. El modelo base es un Paraformer de aproximadamente 0,22B de parametros, especializado en chino y con soporte secundario de ingles, y se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia actual reside en su rendimiento medido: un CER del 2,34 % (AX650N) y 2,47 % (AX8860) en modo no streaming sobre el conjunto test50, y un RTF de 0,023 y 0,014 respectivamente, es decir, entre 40 y 70 veces mas rapido que tiempo real. En modo streaming el CER sube a 3,35 % y 3,58 %, con un tiempo hasta el primer caracter de 0,06 s. El repositorio incluye binarios C++, SDK Python, scripts de conversion y ejemplos de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paraformer (transformer no autorregresivo con predictor de duracion), adaptado a NPU |
| Parametros totales | 0,22B (aproximadamente 220 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; audio de entrada de hasta 18 s por inferencia en modo no streaming, ilimitado en streaming (bloques de 600 ms) |
| Tipos de cuantizacion | no disponible (pesos convertidos a `axmodel` para NPU; el repositorio no detalla el esquema de cuantizacion) |
| Idiomas soportados | chino (principal), ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | `axmodel` (formato propietario de AXERA); pesos auxiliares `tokens.json`, `am.mvn`, `predictor.npz` / `predictor.bin` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Paraformer de FunASR, un transformer no autorregresivo para ASR que incorpora un predictor de duracion para alinear las representaciones acusticas con los tokens de salida, evitando la decodificacion autoregresiva y reduciendo la latencia. La adaptacion de AXERA no reentrena el modelo: parte de los pesos de `funasr/paraformer-zh` (no streaming) y `funasr/paraformer-zh-streaming`, y los convierte a grafos `axmodel` mediante exportacion a ONNX y la herramienta Pulsar2, con calibracion sobre voz real.

La implementacion en NPU se organiza en grafos separados: tres grafos para el modo no streaming y cinco subgrafos de encoder mas un decoder para el modo streaming. El repositorio incluye scripts de conversion, configuracion de Pulsar2 y utilidades de evaluacion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esos datos corresponden al modelo upstream de FunASR y no se reproducen aqui.

## Capacidades

- Reconocimiento automatico del habla en chino e ingles.
- Modo no streaming: transcripcion de segmentos de audio de hasta 18 segundos por inferencia.
- Modo streaming: transcripcion incremental con bloques de 600 ms y latencia de primer caracter de 0,06 s (calculo).
- Ejecucion sobre NPU AX650N (tres nucleos) y AX8860 (cuatro nucleos).
- SDK en Python (`asr_ax`, `run_asr.py`, `run_stream.py`) y binarios C++ (`paraformer_ax650`, `paraformer_ax8860`).
- Integracion con modelo de puntuacion (seccion "标点模型" en la model card) para anadir puntuacion al texto transcrito.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Subtitulado en tiempo real en dispositivos de borde: el modo streaming con bloques de 600 ms y RTF de 0,054-0,066 permite generar subtitulos con retardo inferior a un segundo en hardware AX650N o AX8860 sin GPU.
- Transcripcion de reuniones y notas de voz en chino: el modo no streaming procesa segmentos de hasta 18 s con CER del 2,34 %, adecuado para volcar audio grabado a texto en un dispositivo empotrado.
- Asistentes de voz para electrodomesticos y equipos industriales: la NPU de bajo consumo permite ASR local sin enviar audio a la nube, reduciendo latencia y cumpliendo requisitos de privacidad.
- Atencion al cliente telefonica: el modo streaming posibilita transcripcion en vivo de llamadas para analitica y busqueda de palabras clave, con el modelo ejecutandose en un servidor de borde con acelerador AX8860.
- Indexacion y busqueda de archivos de audio: la transcripcion por lotes con el binario C++ y el SDK Python permite procesar grandes volumenes de grabaciones en chino para construir indices de texto.
- Sistemas de dictado en kioscos y terminales de autoservicio: el modelo se integra mediante el SDK Python en aplicaciones que capturan microfono y muestran texto transcrito en pantalla, con soporte de puntuacion.
- Investigacion en ASR de bajo consumo: los scripts de conversion y los grafos publicados sirven como referencia para portar otros modelos Paraformer a NPU AXERA.

## Benchmarks y rendimiento

| Metrica | AX650N NPU3 | AX8860 NPU4 |
|---|---:|---:|
| CER no streaming (test50) | 2,34 % | 2,47 % |
| Texto no streaming identico a FP32 | 48/50 | 47/50 |
| CER streaming C++ | 3,35 % | 3,58 % |
| CER streaming Python SDK | 3,50 % | 3,72 % |
| RTF no streaming | 0,023 | 0,014 |
| RTF streaming | 0,066 | 0,054 |
| Tiempo hasta primer caracter (streaming, calculo) | 0,06 s | 0,06 s |
| Coseno / SNR del encoder (9 muestras) | 0,9896 / 16,8-30,4 dB | 0,9892 / 16,6-30,7 dB |

Datos adicionales de la model card: en el conjunto interno de 9 muestras, ambos modelos coinciden con el texto FP32 en 9/9 casos; C++ y Python en modo no streaming coinciden caracter a caracter en test50 (50/50 en ambas plataformas). La comparacion con PyTorch FP32 en streaming da un CER de 3,39 % para la referencia FP32 frente a 3,35 % (AX650N) y 3,58 % (AX8860) en C++.

## Requisitos de hardware

- Hardware objetivo: NPU integrada en los SoC AX650N (tres nucleos NPU) y AX8860 (cuatro nucleos NPU). No se ejecuta sobre GPU convencional en el formato distribuido.
- Plataformas de referencia: M4N-Dock (爱芯派 Pro), AI Pyramid de M5Stack, tarjeta aceleradora M.2 y placa DEMO AX8860.
- VRAM: no aplica; el modelo usa la memoria del SoC. El repositorio ocupa 1,0 GB, lo que da una idea del espacio en almacenamiento necesario.
- GPU de consumo: no compatible con RTX 4090, A100 ni H100 en el formato `axmodel`; para esas GPUs habria que usar el modelo upstream de FunASR en PyTorch.
- Despliegue: binarios C++ (`bin/paraformer_ax650`, `bin/paraformer_ax8860`), SDK Python con `axengine` (rueda `axengine-x.x.x-py3-none-any.whl`), scripts `run_ax650.sh` y `run_ax8860.sh`.
- Latencia y throughput: RTF de 0,023 (no streaming, AX650N) y 0,014 (AX8860); RTF de 0,066 y 0,054 en streaming. El primer caracter en streaming tarda 0,06 s de calculo en C++ y 0,31 / 0,13 s en Python.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modo | CER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Paraformer-zh.AXERA (este) | 0,22B | hasta 18 s no streaming; 600 ms streaming | 2,34-2,47 % (no streaming); 3,35-3,58 % (streaming) | Apache 2.0 | Hugging Face, GitHub |
| funasr/paraformer-zh (upstream) | 0,22B | no streaming | no disponible en la informacion | Apache 2.0 (upstream FunASR) | Hugging Face |
| funasr/paraformer-zh-streaming (upstream) | 0,22B | streaming | no disponible en la informacion | Apache 2.0 (upstream FunASR) | Hugging Face |

No se dispone de datos de benchmarks de otros modelos ASR comparables en la informacion proporcionada; la comparacion directa con Whisper u otros sistemas queda como "no disponible".

## Limitaciones y advertencias

- El modelo esta optimizado exclusivamente para NPU AX650N y AX8860; no es ejecutable en GPU o CPU convencionales en el formato distribuido.
- El idioma principal es el chino; el soporte de ingles aparece en los metadatos pero no se documentan metricas de CER para ingles.
- La longitud de audio por inferencia en modo no streaming esta limitada a 18 segundos; para audios mas largos hay que segmentar o usar el modo streaming.
- El CER en streaming (3,35-3,58 %) es superior al de no streaming (2,34-2,47 %), por lo que el modo en tiempo real sacrifica precision.
- Los ejemplos de la model card muestran errores de transcripcion en caracteres homofonos (por ejemplo, "五步寻回" transcrito como "五步巡回" y "及时救治" como "救救治"), lo que indica riesgo de confusion en palabras similares.
- No se detallan en la informacion disponible los sesgos del modelo, el esquema exacto de cuantizacion ni el impacto de esta en dominios acusticos alejados del conjunto de calibracion.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo upstream de FunASR y de las herramientas de conversion Pulsar2.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Hugging Face (autor): https://huggingface.co/AXERA-TECH/paraformer-zh.AXERA
- Hugging Face (referenciado en la model card): https://huggingface.co/HY-2012/paraformer-zh.AXERA
- GitHub (codigo, scripts de conversion y C++): https://github.com/ZY-2012/paraformer-zh.AXERA
- Modelo upstream no streaming: https://huggingface.co/funasr/paraformer-zh
- Modelo upstream streaming: https://huggingface.co/funasr/paraformer-zh-streaming
- Documentacion de Pulsar2 (conversion ONNX a axmodel): https://pulsar2-docs.readthedocs.io/en/latest/pulsar2/introduction.html
- Repositorio de la plataforma AXERA: https://github.com/AXERA-TECH
- SDK axengine (Python): https://github.com/AXERA-TECH/pyaxengine/releases/latest
- Guia de M4N-Dock (爱芯派 Pro): https://wiki.sipeed.com/hardware/zh/maixIV/m4ndock/m4ndock.html
- AI Pyramid de M5Stack: https://docs.m5stack.com/zh_CN/ai_hardware/AI_Pyramid-Pro
- Tarjeta aceleradora M.2 de M5Stack: https://docs.m5stack.com/zh_CN/ai_hardware/LLM-8850_Card
