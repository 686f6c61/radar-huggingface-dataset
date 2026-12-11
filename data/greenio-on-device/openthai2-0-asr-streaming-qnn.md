# GreenIO-On-Device/openthai2.0-asr-streaming-qnn

## Resumen

OpenThai2.0-ASR-Streaming-QNN es una version compilada y cuantizada para los aceleradores Qualcomm Hexagon (QNN) del modelo de reconocimiento automatico del habla en streaming OpenThai2.0-ASR-Streaming, desarrollado por el equipo iapp y empaquetado por GreenIO-On-Device. El modelo original realiza transcripcion de voz a texto de forma incremental, emitiendo hipotesis parciales mientras el audio se captura, lo que lo hace apto para interfaces conversacionales y subtitulado en vivo. Esta variante concreta traslada el modelo a formato ONNX con backend QNN para ejecutarse sobre las NPU de las plataformas Qualcomm QCS6490, QCS8275 y QCS9075, orientadas a dispositivos empotrados (IoT, wearables, terminales industriales).

El interes de esta publicacion reside en que permite desplegar ASR en streaming completamente en el dispositivo, sin depender de la nube, sobre hardware de bajo consumo con aceleracion por NPU. El repositorio ocupa 1,9 GB y esta etiquetado con los idiomas tailandes (th) e ingles (en), lo que lo situa como una solucion bilingue para el sudeste asiatico en entornos de borde. La licencia declarada es OpenMDW-1.1, que debe revisarse antes de cualquier uso comercial.

No se dispone de informacion publica sobre el numero de parametros, la arquitectura interna ni los datos de entrenamiento en la informacion proporcionada; la model card del autor es practicamente vacia y se limita a metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de ASR en streaming; compilado a ONNX con backend QNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ASR en streaming por tramos de audio) |
| Tipos de cuantizacion | cuantizacion para QNN (precision exacta no disponible) |
| Idiomas soportados | tailandes (th) e ingles (en) |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | ONNX con backend QNN (Qualcomm Hexagon) |
| Tamano del repositorio | 1,9 GB |
| Plataformas objetivo | Qualcomm QCS6490, QCS8275, QCS9075 |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura del modelo base ni los detalles de entrenamiento. Por el nombre y la tarea, se trata de un sistema de reconocimiento automatico del habla con capacidad de streaming, es decir, que procesa el audio de forma incremental y emite transcripciones parciales. El modelo base declarado es iapp/OpenThai2.0-ASR-Streaming, y el repositorio actual es una conversion cuantizada y compilada para el runtime QNN de Qualcomm, de modo que la inferencia se ejecuta en la NPU Hexagon de los SoC indicados.

No hay informacion disponible sobre el volumen de datos de entrenamiento, la composicion del corpus, el uso de tecnicas de alineacion (RLHF/DPO) ni innovaciones tecnicas concretas mas alla de la propia conversion a QNN. Tampoco se especifica si el modelo emplea un encoder de audio tipo Conformer, Transformer o un esquema hibrido.

## Capacidades

- Reconocimiento automatico del habla en modo streaming, con emision de hipotesis parciales durante la captura de audio.
- Transcripcion bilingue tailandes-ingles.
- Ejecucion en dispositivo (on-device) sobre NPU Hexagon de Qualcomm, sin necesidad de conexion a la nube.
- Inferencia acelerada por el runtime QNN en las plataformas QCS6490, QCS8275 y QCS9075.
- Integracion en pipelines ONNX, lo que facilita su inclusion en aplicaciones nativas o embebidas.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Subtitulado en vivo en aplicaciones moviles o de escritorio: el modo streaming permite mostrar texto incremental mientras se reproduce o captura audio, sin esperar a que termine la locucion.
- Asistentes de voz para dispositivos IoT: al ejecutarse en la NPU de un QCS6490, puede integrarse en altavoces inteligentes o terminales industriales sin enviar audio a servidores externos, reduciendo latencia y preservando la privacidad.
- Transcripcion de reuniones en tailandes e ingles: util para entornos corporativos bilingues donde se requiere un registro textual inmediato y local.
- Atencion al cliente en kioscos o terminales de autoservicio: la transcripcion en el dispositivo permite capturar la peticion del usuario y activar flujos posteriores sin depender de conectividad.
- Accesibilidad para personas con discapacidad auditiva: generacion de subtitulos en tiempo real en gafas o pantallas portatiles basadas en SoC Qualcomm.
- Analitica de voz en el borde para entornos industriales o sanitarios: procesamiento local de comandos o dictado en zonas con requisitos de confidencialidad o conectividad limitada.
- Prototipado rapido en hardware QCS: al estar empaquetado para QNN, sirve para validar productos de voz sobre placas de desarrollo Qualcomm antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para ejecutarse en NPU Hexagon, no en GPU convencional.
- GPU recomendadas: no aplica; el backend es QNN sobre Qualcomm Hexagon (QCS6490, QCS8275, QCS9075).
- Compatibilidad con GPU de consumo: no documentada. Al ser un artefacto ONNX/QNN, no se garantiza su ejecucion en GPU NVIDIA o AMD sin reconversion.
- Opciones de despliegue: runtime QNN de Qualcomm y, potencialmente, ONNX Runtime con execution provider QNN; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de ASR de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamano del artefacto: 1,9 GB en el repositorio, lo que condiciona el almacenamiento en dispositivos empotrados.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones internas suficientes para establecer una comparativa rigurosa con otros modelos de ASR en streaming. Como referencia cualitativa, se podria comparar con:

| Modelo | Idiomas | Despliegue | Licencia | Contexto |
|---|---|---|---|---|
| OpenThai2.0-ASR-Streaming-QNN | th, en | NPU Qualcomm (QNN) | OpenMDW-1.1 | no disponible |
| Whisper (variantes) | multilingue | GPU/CPU | MIT | no disponible |
| Modelos ASR en streaming de otros fabricantes | variable | variable | variable | no disponible |

No se han publicado metricas comparativas en la informacion disponible; la tabla anterior solo indica diferencias de alcance y no de rendimiento.

## Limitaciones y advertencias

- La model card es practicamente vacia: no se documentan arquitectura, parametros, datos de entrenamiento ni evaluacion, lo que dificulta validar su calidad antes de usarlo en produccion.
- Solo cubre tailandes e ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Al ser una conversion cuantizada para QNN, puede existir una perdida de precision respecto al modelo base en formato completo; no se cuantifica esa degradacion.
- Dependencia de hardware Qualcomm especifico: no es portable a otras NPU o GPU sin reconversion.
- Riesgo de alucinacion y errores de transcripcion inherente a los sistemas ASR, especialmente en audio con ruido, acentos o vocabulario tecnico.
- La licencia OpenMDW-1.1 debe revisarse con atencion antes de un uso comercial; Hugging Face la etiqueta como "other".
- No se documentan sesgos conocidos, pero al estar entrenado principalmente en tailandes e ingles puede presentar sesgos linguisticos y culturales en esos dominios.
- Sin datos de latencia ni throughput, no es posible garantizar requisitos de tiempo real en las plataformas objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GreenIO-On-Device/openthai2.0-asr-streaming-qnn
- Modelo base: https://huggingface.co/iapp/OpenThai2.1-ASR-Streaming-20261202
- Modelo base alternativo declarado: iapp/OpenThai2.0-ASR-Streaming (sin URL verificada en la informacion disponible)
- Licencia OpenMDW-1.1: referenciada en el archivo LICENSE del repositorio
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
