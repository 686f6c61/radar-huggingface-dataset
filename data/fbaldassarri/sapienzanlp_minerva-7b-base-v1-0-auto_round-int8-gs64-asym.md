# fbaldassarri/sapienzanlp_Minerva-7B-base-v1.0-auto_round-int8-gs64-asym

## Resumen

Esta ficha describe `fbaldassarri/sapienzanlp_Minerva-7B-base-v1.0-auto_round-int8-gs64-asym`, una version cuantizada a INT8 del modelo base `sapienzanlp/Minerva-7B-base-v1.0`, desarrollado originalmente por el grupo SapienzaNLP de la Universidad de La Sapienza (Roma). La cuantizacion la ha realizado el usuario fbaldassarri mediante la herramienta Intel AutoRound v0.16.1, aplicando cuantizacion solo de pesos (weight-only quantization, WoQ) con el algoritmo SignRound.

El modelo base es un transformer causal de tipo Mistral, orientado a generacion de texto y especializado en italiano e ingles. La version cuantizada reduce el peso de los pesos a 8 bits con grupo de 64 y cuantizacion asimetrica, manteniendo la arquitectura y el tokenizador originales. El objetivo principal es permitir la inferencia en hardware Intel (CPU, iGPU Arc y NPU de la serie Core Ultra) mediante intel-extension-for-pytorch y OpenVINO, sin necesidad de GPUs dedicadas.

Es relevante ahora porque demuestra un flujo reproducible de cuantizacion INT8 para modelos de 7B en hardware de consumo y estaciones de trabajo sin GPU NVIDIA. No obstante, conviene senalar que los campos de telemetria de calidad de la model card muestran perdidas iniciales y finales a 0.0, lo que sugiere un fallo de registro en el pipeline de cuantizacion y no debe interpretarse como una reconstruccion perfecta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (model_type: mistral) |
| Parametros totales | 2.300.841.984 (segun safetensors; el modelo base se denomina 7B, discrepancia no aclarada en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8, weight-only quantization (WoQ), group size 64, asimetrica (sym=false), algoritmo SignRound de AutoRound |
| Idiomas soportados | Italiano (it), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato auto_round de Intel AutoRound) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de tipo Mistral, una arquitectura decoder-only con atencion por ventanas deslizantes (sliding window attention) y activaciones SwiGLU, aunque la informacion proporcionada no detalla la configuracion exacta de capas, cabezas ni dimension oculta. El modelo esta etiquetado como base/completion, es decir, no ha pasado por un ajuste de instrucciones (instruction tuning) segun la model card, que indica explicitamente "inference: false" y un template de prompt trivial.

La version cuantizada se ha generado con Intel AutoRound v0.16.1 sobre torch 2.15.0+cpu y transformers 4.55.3, cargando el modelo en bfloat16 y calibrando en CPU con 128 muestras, 200 iteraciones, longitud de secuencia 512 y batch de 4. La cuantizacion duro aproximadamente 24.164 segundos (unas 6,7 horas). El proceso aplica SignRound, una variante de optimizacion por bloques que ajusta los parametros de redondeo para minimizar la perdida de reconstruccion por bloque. La model card reporta una mejora media de 1,68x frente al redondeo simple (round-to-nearest), aunque los valores absolutos de perdida aparecen como 0.0 en la telemetria, lo que invalida su interpretacion cuantitativa. No se detallan los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de RLHF o DPO) en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en italiano e ingles, orientada a tareas de completion y continuacion de texto.
- Razonamiento y comprension lectora basicos, heredados del modelo base, sin ajuste especifico de instrucciones.
- Soporte de tool calling / function calling: no disponible segun la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; al ser un modelo base, no incorpora plantillas de agente.
- Capacidades multilingues limitadas a italiano e ingles.
- Capacidad especial de thinking mode, vision o audio: no disponible.
- Inferencia optimizada para CPU Intel, iGPU Arc (intel-extension-for-pytorch) y NPU Intel (OpenVINO).

## Casos de uso

- Generacion de texto en italiano para medios o editoriales: el modelo puede completar articulos y parrafos en italiano con un consumo de memoria reducido gracias a la cuantizacion INT8, adecuado para entornos sin GPU.
- Preprocesamiento y aumentacion de datos en italiano: util para generar variantes de frases o corpus sinteticos en pipelines de NLP donde se prioriza el throughput en CPU sobre la calidad maxima.
- Prototipado en estaciones de trabajo Intel sin GPU: permite probar un modelo de 7B en un portatil con Core Ultra usando la NPU o la iGPU Arc, sin depender de CUDA.
- Clasificacion y etiquetado asistido por lenguaje: al ser un modelo base, puede usarse para puntuar la probabilidad de continuaciones y construir clasificadores zero-shot ligeros en italiano.
- Educacion e investigacion: sirve como ejemplo reproducible de cuantizacion INT8 con AutoRound, ya que la model card incluye la receta completa de replicacion.
- Despliegue en edge o entornos aislados: el formato INT8 y la licencia Apache 2.0 facilitan su integracion en dispositivos con recursos limitados y en productos comerciales.
- Traduccion asistida italiano-ingles: aunque no esta entrenado especificamente para traduccion, puede emplearse como componente generativo en pipelines de traduccion con supervision posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye telemetria de perdida de reconstruccion por bloque durante la cuantizacion, con valores que aparecen a 0.0 y que no constituyen una evaluacion de calidad downstream.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de pesos INT8 de aproximadamente 2,3 mil millones de parametros, el peso ronda los 2,3 GB; con overhead de activaciones y cache KV, se estima un consumo de 3-5 GB, aunque la cifra exacta no esta disponible.
- GPU recomendadas: no se especifican; el modelo esta optimizado para CPU Intel, iGPU Arc y NPU Intel, no para GPU NVIDIA.
- Cabe en GPU de consumo: si, en GPUs con 6-8 GB de VRAM, aunque el soporte oficial prioriza hardware Intel.
- Opciones de despliegue: transformers con device_map, intel-extension-for-pytorch (CPU/iGPU Arc), OpenVINO (NPU Intel), y text-generation-inference segun los tags. No se menciona soporte de vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Minerva-7B-base-v1.0 (INT8, este) | 2,3B (segun safetensors) | no disponible | Apache 2.0 | Hugging Face | Cuantizado para hardware Intel |
| sapienzanlp/Minerva-7B-base-v1.0 | 7B (nominal) | no disponible | Apache 2.0 | Hugging Face | Modelo base original en bfloat16 |
| Mistral-7B-base-v0.1 | 7,2B | 8.192 tokens | Apache 2.0 | Hugging Face | Alternativa generica en ingles, sin especializacion en italiano |

La comparacion con otros modelos cuantizados INT8 de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no ajustado a instrucciones: no debe esperarse que siga ordenes ni mantenga formato conversacional sin tecnicas adicionales de prompting o fine-tuning.
- La telemetria de calidad de la cuantizacion muestra perdidas a 0.0, lo que indica un fallo de registro; no hay evidencia publicada de la degradacion real frente al modelo original.
- Discrepancia entre el nombre "7B" del modelo base y los 2.300.841.984 parametros reportados en safetensors; conviene verificar la configuracion antes de desplegar.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la falta de ajuste de instrucciones.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del corpus de entrenamiento del modelo base.
- Limitaciones de idioma: solo italiano e ingles; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribucion.
- El soporte esta orientado a hardware Intel; el rendimiento en GPU NVIDIA o AMD no esta validado.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay validacion de la comunidad sobre su calidad.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/fbaldassarri/sapienzanlp_Minerva-7B-base-v1.0-auto_round-int8-gs64-asym
- Modelo base: https://huggingface.co/sapienzanlp/Minerva-7B-base-v1.0
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- Pipeline de replicacion: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
