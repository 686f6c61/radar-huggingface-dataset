# Nekodeus/minicpm5-2b-openvino

## Resumen

MiniCPM5-2B OpenVINO (INT8) es una conversion a formato OpenVINO IR del modelo base `openbmb/MiniCPM5-2B`, un modelo de lenguaje causal de 2.500 millones de parametros desarrollado por OpenBMB. La conversion la ha realizado el usuario Nekodeus mediante `optimum-cli` con cuantizacion solo de pesos a INT8 (NNCF), pensada para ejecucion en CPU sin necesidad de GPU.

El paquete resultante contiene los ficheros IR (`openvino_model.xml` y `.bin`), tokenizer, detokenizer y configuraciones, con un tamano total de aproximadamente 2,5 GB. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia radica en que ofrece una via de despliegue en hardware Intel (CPU, iGPU, NPU) sin dependencias de CUDA, con un modelo de 2,5B parametros que cabe en equipos de consumo y permite inferencia local en entornos controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (LM), segun el modelo base MiniCPM5-2B |
| Parametros totales | 2,5B (2.500 millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 solo de pesos (weight-only, NNCF); activaciones segun el trazado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (`openvino_model.xml` / `.bin`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base `openbmb/MiniCPM5-2B`; solo se indica que es un modelo de lenguaje causal de 2,5B parametros. No se especifican datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es la propia conversion a OpenVINO IR con cuantizacion INT8 solo de pesos, realizada con `optimum-intel 2.4.0` y `openvino 2026.5.1` sobre un kernel de Kaggle solo con CPU (sin GPU). Esto permite ejecutar el modelo en CPU Intel con el runtime de OpenVINO y con OpenVINO GenAI.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Modelo conversacional, segun la etiqueta `conversational` del repositorio.
- Ejecucion en CPU mediante OpenVINO y OpenVINO GenAI (C++) o `optimum-intel` (Python).
- No se documentan capacidades de vision, audio, tool calling, agentes, razonamiento multi-paso ni modo de pensamiento en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local en CPU Intel: el modelo puede desplegarse en portatiles o servidores sin GPU usando OpenVINO, con un paquete de unos 2,5 GB en INT8; es adecuado para entornos donde no hay CUDA disponible.
- Prototipado de chatbots conversacionales: al ser un modelo causal con etiqueta `conversational`, sirve para construir asistentes de chat basicos en local con `OVModelForCausalLM` y el tokenizer incluido.
- Integracion en aplicaciones C++ con OpenVINO GenAI: el `LLMPipeline` permite incrustar generacion de texto en aplicaciones nativas sin dependencias de Python.
- Generacion de texto en edge computing: al ejecutarse en CPU y caber en 2,5 GB, es apto para dispositivos con memoria limitada donde no se puede cargar un modelo de mayor tamano.
- Evaluacion comparativa de cuantizacion: util para medir el impacto de la cuantizacion INT8 solo de pesos frente al modelo base en FP32/BF16 en tareas de generacion.
- Reproducibilidad de pipelines: el comando `optimum-cli export openvino` documentado permite replicar la conversion y adaptarla a otros modelos o precisiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 2,5 GB de peso en disco; en ejecucion en CPU se necesita espacio en RAM del orden del tamano del modelo mas los buffers de activacion (no se detalla la cifra exacta).
- GPU recomendadas: no aplica; la conversion se realizo en CPU y esta orientada a ejecucion en CPU Intel (tambien compatible con iGPU/NPU de Intel segun el runtime de OpenVINO, aunque no se documenta explicitamente).
- Cabe en consumer GPU: no disponible (el formato OpenVINO IR esta orientado a CPU/Intel; no se indica compatibilidad con GPU NVIDIA).
- Opciones de despliegue: OpenVINO GenAI (`ov::genai::LLMPipeline`), `optimum-intel` (`OVModelForCausalLM`), runtime de OpenVINO.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B OpenVINO (este) | 2,5B | no disponible | OpenVINO IR INT8 | Apache 2.0 | Hugging Face (0 descargas) |
| openbmb/MiniCPM5-2B (base) | 2,5B | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Otros modelos de ~2-3B en OpenVINO | no disponible | no disponible | OpenVINO IR | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT8 solo de pesos puede degradar la calidad de generacion respecto al modelo base en FP32/BF16; no se aportan metricas de dicha degradacion.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos.
- No se especifican idiomas soportados ni longitud de contexto, lo que limita la evaluacion para tareas multilingues o de contexto largo.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; no hay evidencia de validacion por la comunidad.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene verificar la licencia del modelo base `openbmb/MiniCPM5-2B` antes de produccion, ya que no se detalla en esta informacion.
- El formato OpenVINO IR esta orientado a hardware Intel; no es directamente desplegable en vLLM, llama.cpp, Ollama o TGI sin conversion adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nekodeus/minicpm5-2b-openvino
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
