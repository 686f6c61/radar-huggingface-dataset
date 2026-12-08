# HY-2012/FastWave.AXERA

## Resumen

FastWave.AXERA es un modelo de superresolucion de audio (audio super-resolution, ASR) y extension de ancho de banda (bandwidth extension, BWE) que transforma audio de entrada de entre 6 y 48 kHz a una salida fija de 48 kHz. Lo desarrolla el autor HY-2012 como un port del modelo FastWave de Nikait, optimizado para ejecutarse en la NPU del SoC AX650 mediante la libreria axera. No es un modelo de lenguaje: es un modelo de audio-audio de tipo diffusion que opera sobre formas de onda, con un unico grafo de inferencia (NFE) de 11,9 MB en formato axmodel.

El modelo resuelve el problema de reconstruir contenido de alta frecuencia en grabaciones de baja tasa de muestreo (tipicamente 8 kHz de telefonia o 16 kHz de voz), generando una salida a 48 kHz con extension de banda. Su relevancia practica radica en el despliegue en hardware empotrado: el paquete incluye SDK en C++ y Python, binarios aarch64 para AX650 y ejemplos de audio, lo que permite integrarlo en dispositivos de borde sin dependencias de GPU.

La arquitectura subyacente sigue un esquema de difusion sobre audio (el modelo base Nikait/FastWave, con licencia MIT), destilado o adaptado a un numero reducido de pasos de muestreo (8 o 4 pasos configurables). El repositorio ocupa 0,1 GB e incluye pesos de embedding de difusion calculados en el host, mientras que el grafo NFE se ejecuta en la NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para audio (audio-to-audio), grafo NFE unico optimizado para NPU AX650; basado en Nikait/FastWave |
| Parametros totales | no disponible (pesos del grafo NFE: 11,9 MB en axmodel; activaciones U16, pesos S8, salida U16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa chunks de 32768 puntos, equivalentes a 0,68 s a 48 kHz) |
| Tipos de cuantizacion | Pesos S8 (int8 con escala), activaciones U16, salida U16 (formato axmodel) |
| Idiomas soportados | en, zh (ingles y chino) |
| Licencia | Apache-2.0 (modelo base Nikait/FastWave: MIT) |
| Formato de pesos | axmodel (grafo para NPU AX650); embeddings de difusion en .npy para calculo en host |

## Arquitectura y entrenamiento

FastWave.AXERA es un modelo de difusion aplicado a formas de onda de audio, orientado a la tarea de superresolucion y extension de banda. El pipeline recibe audio de entrada entre 6 y 48 kHz y produce una salida fija a 48 kHz. La inferencia se estructura en un unico grafo NFE (number of function evaluations) que se ejecuta repetidamente segun el numero de pasos de muestreo configurado: 8 pasos por defecto o 4 pasos en modo rapido. Los pesos de embedding de difusion se calculan en el host (archivos .npy) y el grafo principal se ejecuta en la NPU del AX650.

El modelo deriva del FastWave de Nikait (licencia MIT), del que hereda el esquema de difusion y los datos de entrenamiento originales. La adaptacion a AXERA consiste en la conversion y optimizacion del grafo para la NPU AX650 (BSP V3.10.2), con cuantizacion de pesos a S8 y activaciones a U16. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de audio de este tipo). La innovacion tecnica destacable es la consecucion de un RTF (real-time factor) superior a 10 en C++ y Python SDK sobre hardware empotrado, con un unico grafo de 11,9 MB.

## Capacidades

- Superresolucion de audio: transforma entrada de 6 a 48 kHz en salida fija a 48 kHz.
- Extension de ancho de banda (bandwidth extension): reconstruye contenido de alta frecuencia ausente en grabaciones de baja tasa.
- Procesamiento de voz y audio general: los ejemplos incluyen locuciones en ingles (OSR_us) y chino (OSR_cn), asi como muestras de voz a 16 kHz.
- Modo de muestreo configurable: 8 pasos (calidad) o 4 pasos (velocidad).
- Post-procesado opcional de reduccion de ruido (flag `--denoise`).
- Procesamiento por chunks de 32768 puntos (0,68 s), con soporte de solapamiento (overlap) para continuidad entre bloques.
- Inferencia en NPU AX650 mediante SDK en C++ (binario aarch64) y Python (numpy + axengine).
- Idiomas: ingles y chino (segun metadatos y ejemplos).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de audio puro.

## Casos de uso

- Restauracion de grabaciones telefonicas: audio de 8 kHz procedente de centralitas o VoIP se eleva a 48 kHz, recuperando inteligibilidad y presencia en llamadas archivadas. El modelo esta entrenado y evaluado con el Open Speech Repository a 8 kHz, lo que lo hace adecuado para este escenario.
- Mejora de voz en dispositivos de borde: en un dispositivo con SoC AX650, el modelo se ejecuta en la NPU con RTF superior a 10, permitiendo procesar audio en tiempo real sin GPU ni nube.
- Preprocesado para pipelines de ASR: elevar audio de baja tasa a 48 kHz antes de un reconocedor de voz puede mejorar la calidad de las caracteristicas acusticas; el flag de reduccion de ruido ayuda en grabaciones degradadas.
- Produccion de contenido y podcasting: restaurar material historico o grabado a 8/16 kHz a 48 kHz para publicacion, usando el modo de 8 pasos para maxima calidad.
- Telefonia y comunicaciones unificadas: integracion en pasarelas de voz que reciben flujos de 8 kHz y necesitan entregar audio de banda ancha a 48 kHz a los terminales.
- Investigacion en modelos de difusion de audio: el paquete incluye informes de precision y rendimiento (`reports/`), util para reproducir y comparar el comportamiento del modelo en hardware empotrado.
- Prototipado rapido con Python SDK: el SDK en Python (numpy + axengine) permite validar el modelo en un script antes de pasar al binario C++ en produccion.

## Benchmarks y rendimiento

La model card no publica metricas de calidad objetiva (PESQ, STOI, LSD, MCD). Los unicos datos cuantitativos son de velocidad de inferencia (RTF) en AX650 (NPU3, BSP V3.10.2) con chunk de 32768 puntos (0,68 s):

| Cadena de inferencia | 8 pasos | 4 pasos | Sin solapamiento (8 pasos) |
|---|---:|---:|---:|
| C++ | 10,97 | 5,51 | 6,29 |
| Python SDK | 10,96 | 5,49 | no disponible |

No se han publicado resultados de benchmarks de calidad (PESQ, STOI, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU del SoC AX650 (BSP V3.10.2). El binario C++ es aarch64 para AX650.
- VRAM: no aplica; el modelo se ejecuta en la NPU del AX650, no en GPU. El grafo NFE ocupa 11,9 MB.
- GPU recomendadas: no aplica para este paquete (optimizado exclusivamente para AX650). No se documenta ejecucion en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no aplica; el despliegue previsto es en hardware empotrado con NPU AX650.
- Opciones de despliegue: binario C++ `bin/fastwave_ax650` y Python SDK (`python/`, numpy + axengine) mediante `run_ax650.sh`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de audio).
- Latencia y throughput: RTF 10,97 en C++ con 8 pasos y 5,51 con 4 pasos; RTF 10,96 y 5,49 respectivamente en Python SDK. Un RTF mayor que 1 indica procesamiento mas rapido que tiempo real.
- Compilacion desde fuente: `cpp/download_toolchains.sh` descarga Arm GNU 9.2 y el SDK BSP de AX650 (unos 1,1 GB); `cpp/build_ax650.sh` genera el binario.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| FastWave.AXERA (este) | Difusion audio, port a NPU | 6-48 kHz a 48 kHz | Apache-2.0 | AX650 NPU (C++/Python) | RTF 10,97 (8 pasos) en AX650 |
| Nikait/FastWave (base) | Difusion audio | no disponible | MIT | no disponible (upstream) | Modelo original del que deriva este port |
| Alternativas de superresolucion de audio | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

La informacion disponible no incluye comparaciones con otros modelos de superresolucion de audio (por ejemplo, basados en GAN o en difusion) con metricas de calidad; por tanto, la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Modelo de audio puro: no genera texto, codigo ni razonamiento; no soporta tool calling ni agentes.
- Idiomas limitados a ingles y chino segun metadatos; el comportamiento en otros idiomas no esta documentado.
- No se publican metricas objetivas de calidad (PESQ, STOI, MCD); la evaluacion cualitativa se limita a muestras de audio y espectrogramas del repositorio.
- Riesgo de artefactos o alucinacion espectral: como modelo generativo de difusion, puede inventar contenido de alta frecuencia no presente en la senal original, especialmente en entradas muy degradadas o con ruido.
- Dependencia de hardware: el paquete esta optimizado para la NPU AX650 (BSP V3.10.2); no se documenta su ejecucion en GPU o CPU de proposito general.
- Salida fija a 48 kHz: no permite otras tasas de salida.
- Procesamiento por chunks de 0,68 s con solapamiento: puede introducir discontinuidades si no se gestiona correctamente el overlap.
- Licencia Apache-2.0 para este port; el modelo base Nikait/FastWave es MIT, lo que permite uso comercial, pero conviene verificar las condiciones del dataset de entrenamiento original (no detalladas).
- Repositorio con 43 descargas y 0 likes: ecosistema muy pequeno, sin validacion independiente conocida.

## Enlaces

- Hugging Face: https://huggingface.co/HY-2012/FastWave.AXERA
- GitHub del port: https://github.com/ZY-2012/FastWave.AXERA
- Modelo base (upstream): https://github.com/Nikait/FastWave
- Modelo base en Hugging Face: https://huggingface.co/Nikait/FastWave
- Open Speech Repository (datos de ejemplo): http://voiptroubleshooter.com/open_speech/index.html
