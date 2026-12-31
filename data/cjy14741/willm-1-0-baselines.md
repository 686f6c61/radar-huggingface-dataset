# cjy14741/WiLLM-1.0-Baselines

## Resumen
WiLLM 1.0 · Single-task baselines es un conjunto de 50 clasificadores de series temporales para sensado inalambrico con Wi-Fi, publicado por cjy14741 (autores: Jiayi Chen, Weiting Ou y Guangxu Zhu) como material complementario de su articulo en IEEE Communications Magazine (preprint arXiv:2607.09727). El repositorio agrupa cinco arquitecturas clasicas (RNN, GRU, LSTM, BiLSTM y Transformer) entrenadas de forma independiente durante 40 epocas sobre cada una de diez tareas de reconocimiento de actividad, identidad, gestos y conteo de personas a partir de CSI (Channel State Information).

No es un modelo generativo ni un LLM pese al nombre "WiLLM": cada checkpoint es un clasificador especifico de tarea que recibe amplitudes CSI almacenadas en ficheros `.mat` y devuelve logits de clase. Su relevancia reside en servir como linea base reproducible y verificable (con hashes SHA-256 y protocolos de particion documentados) para investigacion en sensado inalambrico, no en aplicaciones de lenguaje. El repo ocupa 0.1 GB y se distribuye bajo licencia MIT con pesos en formato safetensors.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | RNN, GRU, LSTM, BiLSTM y Transformer (una por checkpoint); el codigo de entrenamiento soporta tambien MLP, ResNet50 y ResNet101 |
| Parametros totales | no disponible (no se documenta el numero por checkpoint) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (entrada de series temporales CSI; no hay ventana de contexto en tokens) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos safetensors en el tipo por defecto de PyTorch) |
| Idiomas soportados | no aplica / no disponible (clasificacion de series temporales, no texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`<tarea>/<metodo>/model.safetensors`) |

## Arquitectura y entrenamiento
Cada uno de los 50 checkpoints corresponde a una combinacion de tarea y arquitectura, entrenado de forma independiente durante 40 epocas segun el protocolo descrito en el repositorio. Las tareas cubiertas son diez: NTUHAR y NTUHumanID (actividad e identidad), RFNet y Xrf55 (actividad humana), WiCount (numero de personas), WiFallact y WiFallid (caida e identidad), WiGestureact y WiGestureid (gesto e identidad) y Widar3 (gesto). Las arquitecturas son RNN, GRU, LSTM, BiLSTM y Transformer.

Cada fichero de pesos incluye en sus metadatos la tarea, el metodo y las constantes de normalizacion del conjunto de entrenamiento; el cargador (`baselines/models.py`) aplica las transformaciones especificas de cada tarea. No se documenta numero de tokens (in aplicable, al tratarse de series temporales), composicion de dataset ni fases de RLHF/DPO, al no haber entrenamiento por preferencias. Se incluyen hashes SHA-256 en `SHA256SUMS` y en `baseline_protocol/training.csv` para verificar la integridad de cada checkpoint, junto con `baseline_protocol/protocol.json`, que describe recuentos de muestras, hashes de filas y normalizacion por tarea.

## Capacidades
- Clasificacion de actividad humana a partir de amplitud CSI en tareas NTUHAR, RFNet, Xrf55 y WiFallact.
- Identificacion de personas en tareas NTUHumanID, WiFallid y WiGestureid.
- Clasificacion de gestos en WiGestureact y Widar3.
- Conteo de personas presentes en escena (WiCount).
- Inferencia sobre grabaciones `.mat` (por ejemplo, `CSIamp` de `wifi_data/NTU-Fi_HAR/test_amp/box/box16.mat`) devolviendo logits y un `class_id` por argmax.
- Verificacion de integridad de los pesos mediante huella SHA-256.
- No soporta generacion de texto, tool calling, agentes, capacidades multilingues ni thinking mode: es un clasificador de series temporales.

## Casos de uso
- Reconocimiento de actividades domesticas (ocular, sentarse, caminar o caer): usar el checkpoint `NTUHAR/<metodo>/model.safetensors` sobre amplitudes CSI normalizadas con las constantes embebidas para obtener la clase de actividad en tiempo real.
- Deteccion de caidas en hogares o residencias: emplear los checkpoints WiFallact o WiFallid, que predicen accion o identidad respectivamente, como base de un sistema de alarma pasivo basado en senal Wi-Fi.
- Control por gestos sin camara: aplicar los clasificadores WiGestureact o Widar3 sobre el flujo CSI para mapear gestos a comandos de interfaz.
- Conteo de ocupantes en aulas o salas de reunion: usar WiCount para estimar el numero de personas a partir de la variacion de CSI sin necesidad de sensores de presencia.
- Verificacion de identidad en entornos sensibles a la privacidad: emplear NTUHumanID o WiFallid para autenticacion biometrica pasiva sin captura de imagen.
- Linea base reproducible para investigacion: comparar cualquier nuevo modelo de sensado inalambrico frente a los 50 checkpoints usando el mismo protocolo de particion (`protocol.json`) y hashes de entrenamiento.
- Evaluacion comparativa de arquitecturas: ejecutar RNN, GRU, LSTM, BiLSTM y Transformer sobre una misma tarea para medir el efecto de la arquitectura en accuracy de clasificacion CSI.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma especifica; el repo completo ocupa 0.1 GB, por lo que cada checkpoint individual es muy pequeno y cabe con holgura en GPU consumer.
- GPU recomendadas: no disponible; al tratarse de clasificadores ligeros de series temporales es suficiente con una GPU consumer (por ejemplo, RTX 3060 o superior) o incluso CPU para inferencia puntual.
- Cabe en GPU consumer: si, presumiblemente en cualquier GPU con al menos unos cientos de MB de VRAM, aunque el fabricante no aporta cifras.
- Opciones de despliegue: inferencia directa con PyTorch mediante la clase `Baseline` del repositorio (`baselines/models.py`); tambien es posible exportar a ONNX o TFLite, aunque no se documenta. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WiLLM 1.0 Baselines (este repo) | Clasificadores CSI (RNN/GRU/LSTM/BiLSTM/Transformer) | no disponible | no disponible | MIT | Hugging Face + GitHub |
| WiLLM (modelo principal, si existe publicacion adicional) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otras lineas base de CSI-Sense (literatura) | Clasificadores CSI | no disponible | no disponible | variable | no disponible |

No se identifican en la informacion proporcionada modelos comparables totalmente documentados; el propio repositorio se presenta como la referencia de lineas base frente a la que se compararan futuros modelos de WiLLM.

## Limitaciones y advertencias
- No es un LLM ni un modelo generativo: pese al nombre "WiLLM", solo clasifica series temporales CSI de tareas predefinidas.
- Cada checkpoint es especifico de una tarea y una arquitectura; no hay transferencia ni generalizacion entre tareas declarada.
- Las predicciones dependen de la normalizacion y preprocesado especificos de cada tarea (constantes embebidas); usar los datos sin aplicar las transformaciones del cargador puede degradar la precision.
- El numero de parametros, latencias y metricas de rendimiento no estan documentados en la model card.
- No se declaran sesgos conocidos ni riesgos de alucinacion, pero al operar sobre senal inalambrica puede verse afectado por cambios de entorno, dispositivos y personas solapadas entre particiones (el protocolo advierte sobre solapamiento de personas y entornos).
- Licencia MIT: permite uso comercial sin restricciones relevantes, siempre que se cite el articulo y los datasets utilizados (segun se indica en el README).
- Las tareas se entrenaron durante 40 epocas sin refinamiento por preferencias ni tecnicas de ajuste posteriores declaradas.
- Requiere Python 3.12 y las dependencias de `baselines/requirements.txt` para reproducir el ejemplo de inferencia.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/cjy14741/WiLLM-1.0-Baselines
- GitHub del proyecto: https://github.com/cjychenjiayi/WiLLM
- Guia de entrenamiento de baselines: https://github.com/cjychenjiayi/WiLLM/blob/main/docs/baselines.md
- Datasets y citas: https://github.com/cjychenjiayi/WiLLM/blob/main/DATASETS.md
- Articulo IEEE Communications Magazine: https://doi.org/10.1109/MCOM.001.2600216
- Preprint arXiv: https://arxiv.org/abs/2607.09727
- Cargador de modelos: https://github.com/cjychenjiayi/WiLLM/blob/main/baselines/models.py
- Codigo de entrenamiento: https://github.com/cjychenjiayi/WiLLM/blob/main/baselines/__main__.py
- Protocolo de particiones: https://github.com/cjychenjiayi/WiLLM/blob/main/baseline_protocol/protocol.json
- Guia NTU-Fi HAR: https://github.com/cjychenjiayi/WiLLM/blob/main/dataloaders/NTU_Datasets/HAR/README.md
- Visualizaciones: https://github.com/cjychenjiayi/WiLLM/blob/main/docs/visualizations.md
- Registro de entrenamiento: https://github.com/cjychenjiayi/WiLLM/blob/d92d5f5642a78c088905e01d3add627ed57e2d54/baseline_protocol/training.csv
