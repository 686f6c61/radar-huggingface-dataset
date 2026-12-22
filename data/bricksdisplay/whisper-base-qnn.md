# BricksDisplay/whisper-base-qnn

## Resumen
`BricksDisplay/whisper-base-qnn` es un paquete de modelos ONNX de Whisper Base compilados por Qualcomm AI Hub para ejecutarse en la NPU Hexagon (HTP) mediante el execution provider QNN de ONNX Runtime. El autor, BricksDisplay, ha reempaquetado los builds oficiales de `qualcomm/Whisper-Base` (release v0.70.0, precisión float) para que la librería `@fugood/bricks-transformers` pueda cargarlos desde JavaScript con ONNX Runtime.

El modelo resuelve la transcripción de voz a texto (ASR) en dispositivo (on-device), sin depender de la nube, aprovechando la NPU de SoC Qualcomm. Se incluyen builds específicos para diez familias de chips (Snapdragon 8 Gen 1, 8 Elite, X Elite, X2 Elite, QCS8550, QCS9075, QCS8275, entre otros), cada uno en su propia carpeta con el binario de contexto QNN.

Es relevante porque demuestra el flujo de despliegue de ASR en NPU desde un entorno web/JS (React Native, Node, Electron), aunque el propio autor advierte de que los builds aún no se han ejecutado en dispositivo y de que los bindings JS actuales de ONNX Runtime no soportan todavía tensores float16 en ambos sentidos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Base) con grafos estáticos ONNX y nodo EPContext QNN |
| Parametros totales | ~74 millones (Whisper Base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana fija de 30 s por ejecución del encoder; hasta 200 posiciones de decoder por ventana (6 capas) |
| Tipos de cuantizacion | float16 (grafos en fp16, I/O float16); sin cuantización w8a16 en este build |
| Idiomas soportados | no disponible (el modelo base Whisper soporta multilingüe, pero la model card no lo detalla) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con binarios de contexto QNN (`.onnx_data`); config y tokenizer en JSON |

## Arquitectura y entrenamiento
Se trata de Whisper Base de OpenAI, un transformer encoder-decoder con atención, adaptado por Qualcomm AI Hub a grafos estáticos ONNX con un nodo `EPContext` por grafo (encoder y decoder fusionado). Los grafos se compilan para un HTP concreto (v69, v73, v75, v79, v81, v85 según chip) y usan QAIRT 2.51.0.260929181845. La precisión es float: el cómputo es fp16 y todas las entradas y salidas son float16 (ids en int32). El decoder usa un protocolo de KV cache fijo de 200 posiciones y 6 capas.

No se especifican en la información disponible datos de entrenamiento propios (tokens, dataset, RLHF/DPO); el modelo hereda el entrenamiento del Whisper Base original de OpenAI. La única modificación respecto a los builds de AI Hub son los nombres de ficheros y las rutas del binario de contexto dentro de los wrappers ONNX.

## Capacidades
- Transcripción de voz a texto (ASR) en ventanas de 30 s, con chunking para audio más largo.
- Tareas de traducción y transcripción mediante los parámetros `language` y `task` del pipeline.
- Ejecución en NPU Hexagon (HTP) de SoC Qualcomm mediante el execution provider QNN de ONNX Runtime.
- Integración en JavaScript vía `@fugood/bricks-transformers` (pipeline `automatic-speech-recognition`).
- No soporta timestamps a nivel de palabra.
- Batch size fijo de 1.
- No dispone de tool calling, agentes ni modos de razonamiento (es un modelo de ASR).

## Casos de uso
- Transcripción offline en móviles Android con Snapdragon: usar el build correspondiente al SoC (por ejemplo `qualcomm-snapdragon-8-elite-for-galaxy/onnx`) para transcribir notas de voz sin enviar audio a la nube.
- Dictado en aplicaciones React Native: integrar el pipeline ASR en una app JS y ejecutar en la NPU para reducir consumo de CPU y batería.
- Subtitulado de reuniones o grabaciones cortas: dividir el audio en fragmentos de 30 s y encadenar las transcripciones generadas por cada ejecución del encoder.
- Procesamiento en portátiles con Snapdragon X Elite o X2 Elite: transcripción local en Electron usando el build `qualcomm-snapdragon-x-elite/onnx`.
- Dispositivos IoT o industriales con QCS8550/QCS9075/QCS8275: transcripción en edge para comandos de voz o registro de incidencias.
- Evaluación de pipelines ASR en NPU: banco de pruebas para comparar latencia y precisión frente a `onnx-community/whisper-base` en CPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor solo indica que la ruta float16 del runtime se comprobó en CPU con un export equivalente y que las transcripciones coinciden con las de `onnx-community/whisper-base`; no se aportan métricas (WER, latencia, throughput) ni cifras de rendimiento en NPU.

## Requisitos de hardware
- NPU Hexagon (HTP) de un SoC Qualcomm incluido en la tabla de chips (v69 a v85); un binario de contexto solo carga en un HTP compatible con su build.
- ONNX Runtime con execution provider QNN y QAIRT 2.51 o superior.
- Bindings JS de ONNX Runtime con soporte de tensores float16 (actualmente no disponibles: `onnxruntime-react-native` 1.24.3 falla con `Float16Array` en Hermes y `onnxruntime-node` 1.31.1 no acepta `Float16Array` como dato de tensor).
- Repo de 2,0 GB; el tamaño en VRAM/RAM depende del chip y del binario de contexto QNN, dato no disponible.
- No cabe en GPU consumer estándar (el modelo está compilado para NPU Qualcomm, no para CUDA/ROCm).
- Opciones de despliegue: `@fugood/bricks-transformers` con `executionProviders: [{ name: 'qnn', backendPath: 'libQnnHtp.so' }]`.
- Latencia y throughput: no disponibles (los builds no se han ejecutado aún en dispositivo).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `BricksDisplay/whisper-base-qnn` | ~74 M | 30 s por ventana, 200 posiciones decoder | ONNX + QNN (fp16) | Apache-2.0 | Hugging Face, requiere NPU Qualcomm |
| `openai/whisper-base` | ~74 M | 30 s por ventana | PyTorch/safetensors | Apache-2.0 | Hugging Face, CPU/GPU genéricos |
| `onnx-community/whisper-base` | ~74 M | 30 s por ventana | ONNX | Apache-2.0 | Hugging Face, CPU/GPU vía ONNX Runtime |
| `qualcomm/Whisper-Base` | ~74 M | 30 s por ventana | ONNX QNN (AI Hub) | Apache-2.0 | Qualcomm AI Hub, NPU Qualcomm |

La diferencia principal frente a las alternativas es el empaquetado para `@fugood/bricks-transformers` y la selección de build por chip; en precisión y arquitectura es equivalente a Whisper Base.

## Limitaciones y advertencias
- Los builds no se han ejecutado todavía en dispositivo; el autor solo verificó la ruta float16 en CPU con un export equivalente.
- Los bindings JS actuales de ONNX Runtime no permiten pasar tensores float16 en ambos sentidos, por lo que estos builds no funcionan en React Native (Hermes) ni en Node/Bun/Electron hasta que se corrijan.
- Cada binario de contexto QNN solo carga en un HTP compatible; es necesario elegir la carpeta del SoC correcto.
- Grafos estáticos con limitaciones: ventana de 30 s por ejecución del encoder, hasta 200 posiciones de decoder por ventana, batch size 1 y sin timestamps a nivel de palabra.
- No se detallan idiomas soportados en la model card; el soporte multilingüe depende del Whisper Base original.
- Riesgo de alucinación y errores propios de Whisper en audio ruidoso o con acentos; no hay métricas publicadas para este build.
- Licencia Apache-2.0 permite uso comercial, pero el despliegue requiere QAIRT 2.51 o superior y hardware Qualcomm compatible.

## Enlaces
- Hugging Face: https://huggingface.co/BricksDisplay/whisper-base-qnn
- Modelo base Qualcomm: https://huggingface.co/qualcomm/Whisper-Base
- Modelo base OpenAI: https://huggingface.co/openai/whisper-base
- Qualcomm AI Hub: https://aihub.qualcomm.com/
- Librería `@fugood/bricks-transformers`: https://github.com/mybigday
- Build hermano Whisper Small QNN: https://huggingface.co/BricksDisplay/whisper-small-qnn
