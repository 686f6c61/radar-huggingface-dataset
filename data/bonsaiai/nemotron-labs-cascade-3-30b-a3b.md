# bonsaiai/Nemotron-Labs-Cascade-3-30B-A3B

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por NVIDIA, con 30.000 millones de parametros totales y 3.000 millones activos por token. Combina capas Mamba-2 con capas de atencion y ha sido sometido a post-entrenamiento orientado a programacion agentica. Su relevancia radica en que ofrece un equilibrio poco comun entre capacidad de razonamiento y coste computacional reducido gracias a la activacion dispersa de expertos.

Esta ficha documenta la conversion publicada por el usuario bonsaiai, que adapta los pesos originales de NVIDIA para su ejecucion en NPUs. En concreto, el repositorio contiene un export en formato IRON para las NPUs AMD XDNA2 (Ryzen AI, Strix Point y posteriores), con los expertos cuantizados a 4 bits y una longitud de contexto de 32.768 tokens. No se trata de un modelo nuevo ni de un reentrenamiento: es una redistribucion derivada de los pesos de `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, pensada para ejecutar inferencia local en hardware con NPU sin necesidad de convertir el modelo manualmente.

La relevancia practica de esta variante es acotada pero concreta: permite desplegar un MoE de 30B en equipos con 32 GB de memoria y NPU AMD Ryzen AI, un escenario hasta ahora reservado a modelos mucho mas pequenos en ese tipo de acelerador. La licencia es OpenMDW 1.1, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) hibrida con capas Mamba-2 y capas de atencion |
| Parametros totales | 30.000 millones (30B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Expertos en 4 bits (formato IRON para NPU AMD XDNA2) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | Export IRON para NPU AMD XDNA2 (`amd-xdna2/Nemotron-Labs-Cascade-3-30B-A3B.amd-npu2/v1`); no es safetensors, GGUF ni ONNX |
| Modelo base | nvidia/Nemotron-Labs-Cascade-3-30B-A3B (commit `382ac0c782af4bf77e1648df08cbfd219b99dcf1`) |
| Tamano del repositorio | 21,1 GB (descarga: 21,05 GB) |
| Runtime | bonsaiai (no compatible con transformers, llama.cpp ni ONNX) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida de mezcla de expertos en la que se alternan capas Mamba-2 (modelos de espacio de estados) con capas de atencion. Este diseno busca combinar la eficiencia de Mamba-2 en secuencias largas con la precision de la atencion clasica, reduciendo el coste de memoria y computo respecto a un transformer puro. De los 30B parametros totales, solo 3B se activan por token en cada paso de inferencia, lo que reduce drasticamente el coste de evaluacion frente a un modelo denso del mismo tamano.

Segun la ficha del repositorio, el modelo fue sometido a post-entrenamiento especificamente orientado a programacion agentica. El modelo razona antes de responder: la model card indica que el modo de razonamiento se activa al usar herramientas ("with tools, the thinking on") y que, sin ese modo, el modelo respondia sin que se le pidiera. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO, ya que la model card de esta variante no los incluye y remite a la ficha del modelo original de NVIDIA.

Esta variante de bonsaiai no modifica la arquitectura: es una conversion cuantizada de los pesos al formato de ejecucion IRON de AMD. Los expertos se almacenan en 4 bits, lo que permite reducir el peso del export a 21,05 GB (frente a los aproximadamente 60 GB que ocuparian los pesos en BF16). La conversión se realizo sobre el commit `382ac0c782af4bf77e1648df08cbfd219b99dcf1` del modelo original.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" (etiquetas think), activable en llamadas con herramientas.
- Programacion y tareas agenticas: la model card indica post-entrenamiento para programacion agentica.
- Soporte de uso de herramientas (tool calling): el razonamiento se activa al invocar herramientas; la variante de Snapdragon menciona el uso de grafos de ggml en CPU para las primeras capas.
- Capacidad de ejecucion local en NPU AMD Ryzen AI XDNA2 (Strix Point y posteriores) mediante el runtime bonsaiai.
- Capacidades multilingues: no disponibles en la informacion de esta variante.
- Vision y audio: no disponibles.

## Casos de uso

- Asistentes de programacion en local: el modelo esta post-entrenado para programacion agentica y soporta razonamiento con uso de herramientas, lo que permite integrarlo en un IDE o flujo de trabajo de desarrollo sobre un portatil con NPU Ryzen AI sin depender de la nube.
- Automatizacion de tareas agenticas multi-paso: con 32.768 tokens de contexto y modo de razonamiento activable mediante herramientas, puede ejecutar cadenas de acciones (busqueda, edicion de ficheros, ejecucion de comandos) manteniendo el estado de la conversacion.
- Atencion al cliente en dispositivos locales: la ventana de contexto de 32K tokens permite conversaciones multi-turno con historial extenso; el coste de 3B activos hace viable la inferencia en un equipo de 32 GB.
- Procesamiento y analisis de documentos extensos en local: la combinacion de capas Mamba-2 y atencion reduce el coste de secuencias largas, adecuado para resumir o consultar documentos de varios miles de tokens en un portatil.
- Prototipado de agentes de codigo en entornos aislados: util para equipos que necesitan ejecutar un modelo de 30B en maquinas sin GPU dedicada, pero con NPU AMD XDNA2 y el runtime bonsaiai.
- Investigacion sobre cuantizacion de MoE en NPU: el repositorio sirve como referencia de un export IRON cuantizado a 4 bits y de como se estructura el runtime bonsaiai para modelos de este tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta variante remite a la ficha del modelo original de NVIDIA (`nvidia/Nemotron-Labs-Cascade-3-30B-A3B`) para datos de rendimiento, que no se incluyen en el material proporcionado.

## Requisitos de hardware

- Memoria de maquina: minimo 32 GB (segun la tabla "Runs on" de la model card: `machine: 32 GB`).
- Memoria en ejecucion: 23,1 GB.
- Descarga y almacenamiento: 21,05 GB (tamano del export IRON).
- NPU compatible: AMD Ryzen AI XDNA2 (Strix Point y posteriores).
- SO: Linux (verificado); Windows a traves de XRT (no verificado todavia).
- GPU: no aplica; este export esta pensado para NPU AMD, no para CUDA ni ROCm.
- Opciones de despliegue: unicamente runtime `bonsaiai` (no es compatible con transformers, llama.cpp, ONNX, vLLM, TGI ni Ollama).
- Comando de arranque: `bonsaiai-chat -m Nemotron-Labs-Cascade-3-30B-A3B`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (bonsaiai) | 30B | 3B | 32.768 | OpenMDW 1.1 | IRON / bonsaiai (NPU AMD XDNA2) |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (original) | 30B | 3B | No disponible en esta variante | OpenMDW 1.1 | Pesos originales; runtime no disponible en esta ficha |
| Variante Snapdragon mencionada en la model card | 30B | 3B | 32.768 | OpenMDW 1.1 | ggml en NPU de Snapdragon con primeras capas en CPU |
| Alternativas MoE de ~30B (p. ej. Mixtral-8x7B) | 46,7B | ~12,9B | No disponible | Apache 2.0 | safetensors / GGUF |

La comparativa con Mixtral se incluye como referencia de categoria, pero no debe leerse como un benchmarking: no hay datos de rendimiento en el material proporcionado. El punto diferenciador de esta variante es su ejecucion en NPU AMD con solo 3B parametros activos y 4 bits por experto.

## Limitaciones y advertencias

- Compatibilidad: los ficheros solo funcionan con el runtime bonsaiai; no son un modelo de transformers, llama.cpp ni ONNX, y el `config.json` es la lista de contenidos de bonsaiai, no un config de transformers.
- Hardware restringido: la unica carpeta disponible es `amd-xdna2`; no hay export para CUDA, ROCm ni CPU.
- Verificacion de plataformas: Linux esta comprobado; Windows a traves de XRT esta marcado como no verificado.
- Idiomas: no se especifican los idiomas soportados; no se puede asumir cobertura multilingue.
- Alucinacion y sesgos: no hay datos en la informacion disponible; debe asumirse el comportamiento habitual de un modelo de lenguaje de 30B con 3B activos.
- Licencia: OpenMDW 1.1, heredada del modelo base. Cualquier uso comercial debe revisarse contra los terminos de esa licencia y contra la del modelo original de NVIDIA.
- Ausencia de benchmarks propios: esta variante no publica resultados; el rendimiento real en NPU no esta cuantificado.
- La model card indica que el modelo razona sin que se le pida en ausencia de herramientas; en produccion conviene controlar el modo de razonamiento para evitar respuestas mas largas de lo necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
