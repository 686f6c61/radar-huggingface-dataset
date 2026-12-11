# GreenIO-On-Device/pathumma-asr-rnnt-0.6b-qnn

## Resumen

Pathumma-asr-rnnt-0.6b-qnn es una version cuantizada y compilada para el backend QNN (Qualcomm Neural Network) del modelo de reconocimiento automatico del habla nectec/Pathumma-asr-rnnt-0.6b, desarrollado originalmente por NECTEC (Centro Nacional de Electronica y Tecnologia Informatica de Tailandia). El paquete lo publica GreenIO-On-Device, un perfil orientado a despliegue en dispositivo, y su proposito es ejecutar ASR en la NPU Hexagon (HTP) de los SoC Qualcomm sin necesidad de GPU dedicada ni de conexion a la nube. Se trata, por tanto, de un artefacto de despliegue mas que de un modelo entrenado desde cero: hereda pesos y capacidades del modelo base y anade la capa de compilacion y cuantizacion para el acelerador.

El modelo base es un RNNT (Recurrent Neural Network Transducer) construido sobre una arquitectura FastConformer de aproximadamente 0,6 mil millones de parametros, pensada para transcripcion de voz en tailandes e ingles. La variante publicada aqui esta en formato ONNX con artefactos QNN para el HTP, lo que permite inferencia de baja latencia y bajo consumo en moviles, wearables y dispositivos embebidos con Snapdragon.

Su relevancia actual radica en que cubre un hueco poco atendido: ASR tailandes de calidad en hardware movil sin dependencia de la nube. Al estar bajo licencia CC-BY-4.0 y derivar de un modelo abierto, resulta util para integradores que necesitan privacidad on-device y funcionamiento offline en el sudeste asiatico. El repositorio ocupa 7,7 GB, coherente con un paquete que incluye multiples grafos ONNX/QNN y sus pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNNT sobre encoder FastConformer (transducer: encoder + predictor + joint network) |
| Parametros totales | aproximadamente 0,6 mil millones (heredados del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente del encoder, no especificada en la informacion proporcionada) |
| Tipos de cuantizacion | cuantizacion para QNN/HTP; precisiones exactas (int8, int16, mixta) no disponibles |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX con artefactos QNN para HTP (Qualcomm Hexagon NPU) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura FastConformer, una variante del encoder Conformer con atencion por bloques que reduce el coste computacional del mecanismo de self-attention y acelera el procesamiento de secuencias de audio largas. Sobre ese encoder se monta un decodificador RNNT, que combina un predictor (red recurrente sobre tokens previos) y una joint network que fusiona las representaciones acusticas y linguisticas. Los RNNT son atencion-streaming-friendly: permiten transcripcion incremental sin requerir el audio completo, lo que encaja con escenarios on-device.

La variante qnn no documenta en la informacion disponible ni el volumen de datos de entrenamiento ni el proceso de ajuste del modelo base (tokens, composicion del corpus, uso de RLHF o DPO, tecnicas de aumentacion). Lo que si es especifico de esta publicacion es el pipeline de conversion: exportacion a ONNX, cuantizacion y compilacion para el backend QNN de Qualcomm, con el objetivo de ejecutar las capas del encoder y del decodificador en la NPU Hexagon (HTP) en lugar de la CPU. No se detallan en la model card las tecnicas de calibracion de cuantizacion ni los niveles de precision por capa.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en tailandes e ingles.
- Decodificacion streaming gracias a la naturaleza transducer (RNNT), apta para audio incremental.
- Ejecucion on-device en la NPU Hexagon de SoC Qualcomm mediante el backend QNN/HTP.
- Inferencia offline, sin dependencia de servicios en la nube.
- Formato ONNX, lo que facilita su integracion en runtimes compatibles con ONNX Runtime y con el execution provider de QNN.
- No se documentan en la informacion disponible capacidades de traduccion, diarizacion, deteccion de idioma explicita, tool calling ni modo de razonamiento extendido; es un modelo puramente ASR.

## Casos de uso

- Transcripcion de voz en moviles Snapdragon: el paquete QNN permite ejecutar el encoder y el decodificador en la NPU Hexagon, reduciendo consumo y latencia frente a una ejecucion en CPU, lo que habilita dictado continuo con la pantalla apagada.
- Subtitulado en directo de reuniones y clases en tailandes: la naturaleza streaming del RNNT permite emitir hipotesis parciales mientras llega el audio, sin esperar a la frase completa.
- Asistentes de voz embebidos en vehiculos: al funcionar offline y en la NPU, el reconocimiento no depende de cobertura movil y mantiene la privacidad del audio dentro del vehiculo.
- Wearables y dispositivos IoT con Snapdragon: el tamano de 0,6 B y la cuantizacion permiten desplegar ASR en dispositivos con memoria y presupuesto energetico limitados.
- Aplicaciones de accesibilidad: dictado por voz para personas con movilidad reducida en entornos sin conectividad, con el modelo cargado localmente.
- Procesamiento por lotes en el borde (edge): transcripcion de grabaciones de call center o de campo en un servidor de borde con acelerador Qualcomm, evitando enviar audio sensible a terceros.
- Integracion en pipelines ONNX: uso del grafo ONNX con el execution provider de QNN dentro de aplicaciones C++/Python existentes que ya usan ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye WER, CER ni comparaciones con otros modelos, y tampoco se aportan metricas de latencia o throughput para la variante QNN.

## Requisitos de hardware

- VRAM: no aplica en el sentido de GPU; el modelo esta pensado para ejecutarse en la NPU Hexagon (HTP) de SoC Qualcomm. El consumo de memoria del sistema depende de la precision de cuantizacion, no especificada en la informacion disponible.
- GPU: no es el objetivo de esta variante; el modelo base podria ejecutarse en GPU, pero el paquete qnn esta compilado para HTP.
- Hardware objetivo: SoC Qualcomm Snapdragon con NPU Hexagon compatible con el backend QNN; la version concreta de QNN y de HTP requerida no se detalla en la informacion disponible.
- Despliegue: ONNX Runtime con execution provider de QNN, o el runtime de Qualcomm AI Engine Direct; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a ASR).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Pathumma-asr-rnnt-0.6b-qnn (este) | ~0,6 B | no disponible | th, en | CC-BY-4.0 | ONNX + QNN | Optimizado para NPU Qualcomm |
| nectec/Pathumma-asr-rnnt-0.6b (base) | ~0,6 B | no disponible | th, en | CC-BY-4.0 | safetensors/PyTorch (segun modelo base) | Referencia de precision; sin optimizacion on-device |
| Whisper (variantes pequenas) | 39 M - 244 M | 30 s de audio | multilingue | MIT | safetensors, GGUF, ONNX | Cobertura multilingue amplia, no especifico de tailandes |
| Wav2Vec2 / XLS-R ajustados a tailandes | variable | no disponible | th | variable | safetensors, ONNX | Requieren ajuste especifico por idioma |

La comparativa se limita a lo que puede inferirse de la informacion disponible; no se aportan cifras de WER que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Solo cubre tailandes e ingles; no es un modelo multilingue general.
- Al ser una variante cuantizada para QNN, puede presentar una degradacion de precision (WER) respecto al modelo base en PyTorch; no se documenta la magnitud de esa perdida.
- Dependencia de hardware Qualcomm: el paquete QNN no es portable a GPU NVIDIA, CPU generica ni otros aceleradores sin reconversion.
- No se especifican en la informacion disponible las versiones minimas de QNN, HTP ni del SDK de Qualcomm, lo que puede complicar la integracion en produccion.
- Riesgo de alucinacion y de errores en nombres propios, numeros y jerga tecnica, comun en modelos ASR; no se aportan tasas de error.
- Sesgos: no se documenta la composicion del corpus de entrenamiento del modelo base, por lo que no puede evaluarse el sesgo por dialecto, genero o edad.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; conviene revisar los terminos del modelo base y de las dependencias de Qualcomm (QNN SDK) antes de distribuir.
- Repositorio de 7,7 GB: el almacenamiento y la carga en dispositivo deben planificarse, especialmente en hardware con memoria limitada.
- Sin descargas ni likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria sobre su funcionamiento real.

## Enlaces

- Hugging Face: https://huggingface.co/GreenIO-On-Device/pathumma-asr-rnnt-0.6b-qnn
- Modelo base: https://huggingface.co/nectec/Pathumma-asr-rnnt-0.6b
- Qualcomm AI Engine Direct (QNN): no disponible en la informacion proporcionada
- Paper del modelo base o de FastConformer: no disponible en la informacion proporcionada
- Repositorio o demo: no disponible en la informacion proporcionada
