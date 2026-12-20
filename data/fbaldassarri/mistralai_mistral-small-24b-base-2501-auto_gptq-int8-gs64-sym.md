# fbaldassarri/mistralai_Mistral-Small-24B-Base-2501-auto_gptq-int8-gs64-sym

## Resumen

Esta ficha cubre una cuantizacion INT8 del modelo base Mistral Small 24B Base 2501, publicada por el usuario fbaldassarri. No es un modelo nuevo: es un artefacto derivado de `mistralai/Mistral-Small-24B-Base-2501`, cuantizado mediante Intel AutoRound v0.17.0 con el algoritmo GPTQ (AutoGPTQ) en modo weights-only quantization (WoQ), 8 bits, group size 64 y cuantizacion simetrica. El objetivo es reducir la huella de memoria del modelo base para facilitar su inferencia en hardware Intel (CPU, iGPU Arc y NPU AI Boost de Core Ultra) a traves de intel-extension-for-pytorch y OpenVINO.

El modelo base es un transformer causal de tipo Mistral, orientado a generacion de texto y completado (no es un modelo instruct/chat: no incluye plantilla de prompt ni ajuste por instrucciones). La cuantizacion se realizo cargando los pesos en `torch.bfloat16` sobre CPU, con 64 muestras de calibracion, 200 iteraciones de ajuste SignSGD, secuencia de 256 tokens y batch size 2, en una ejecucion que duro aproximadamente 993,8 minutos.

Su relevancia practica es acotada pero concreta: permite disponer de una version de 8 bits de un modelo de 24B con licencia Apache 2.0, util para despliegues en entornos con memoria limitada o en plataformas Intel, siempre que se acepte que se trata de un artefacto de terceros sin evaluacion publicada de calidad downstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Mistral (model_type: mistral) |
| Parametros totales | 24B (segun el nombre del modelo base; recuento no verificado en la informacion disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8, group size 64, simetrica, WoQ GPTQ (AutoGPTQ) |
| Idiomas soportados | Ingles (tag `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, configuracion auto_gptq) |

Datos adicionales de la cuantizacion: framework Intel AutoRound v0.17.0, `torch_dtype` de carga `torch.bfloat16`, dispositivo de calibracion CPU, 64 muestras, 200 iteraciones, `seqlen` 256, `batch_size` 2. Tamano del repositorio: 28,7 GB.

## Arquitectura y entrenamiento

El artefacto no introduce cambios arquitectonicos: hereda la arquitectura del modelo base `mistralai/Mistral-Small-24B-Base-2501`, un transformer causal de tipo Mistral. La unica transformacion aplicada es la cuantizacion de pesos a INT8 con group size 64 y simetria activada, usando el algoritmo GPTQ implementado en AutoGPTQ y orquestado por Intel AutoRound.

El proceso de cuantizacion es de optimizacion post-entrenamiento con ajuste por bloques: se cargan los pesos en bfloat16, se ejecutan 64 muestras de calibracion con secuencia de 256 tokens y se optimizan los parametros de cuantizacion durante 200 iteraciones mediante SignSGD. La telemetria reportada por AutoRound sobre 40 bloques indica una perdida de reconstruccion inicial media de 9e-06 y final media de 7e-06, con un factor de mejora medio de 1,81x frente al redondeo directo (round-to-nearest). El peor bloque es el 39, con una perdida final de 7,8e-05 y una mejora de solo 1,2x, aproximadamente 39 veces peor que la mediana; el autor lo considera aceptable para la mayoria de usos, pero es un punto a vigilar. No se proporciona informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de texto y completado autoregresivo a partir de texto crudo (modelo base, sin formato de chat).
- Razonamiento, codigo y matematicas: capacidades heredadas del modelo base, no verificadas con benchmarks en esta ficha.
- No se documenta soporte de tool calling o function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues: la model card solo declara ingles (`en`).
- No se documenta modo thinking, vision ni audio.
- Inferencia optimizada para Intel CPU, iGPU Arc (intel-extension-for-pytorch) y NPU AI Boost de Core Ultra (OpenVINO), segun la model card.

## Casos de uso

- Completado de texto en aplicaciones de autocompletado o generacion asistida: al ser un modelo base, se le pasa un prefijo de texto crudo y se obtiene la continuacion; encaja en herramientas de escritura o generacion de borradores donde no se requiere formato conversacional.
- Despliegue en servidores con CPU Intel sin GPU dedicada: la cuantizacion INT8 con group size 64 reduce el peso de memoria frente a bfloat16 y esta pensada para ejecutarse con intel-extension-for-pytorch, lo que permite servir el modelo en infraestructura solo-CPU.
- Inferencia en portatiles con Core Ultra y NPU AI Boost: la model card indica compatibilidad con OpenVINO para NPU, lo que habilita ejecucion local en equipos ligeros con aceleracion dedicada.
- Aceleracion en iGPU Intel Arc: la cuantizacion esta preparada para intel-extension-for-pytorch con soporte XPU, util en estaciones de trabajo con grafica integrada Arc.
- Base para fine-tuning o evaluacion comparativa de cuantizacion: al conservar la licencia Apache 2.0 y el formato transformers, sirve como punto de partida para medir el impacto de INT8 gs64 frente al modelo original en tareas propias.
- Generacion de datos sinteticos por lotes: el modelo base puede producir continuaciones masivas de texto en pipelines offline donde el coste de memoria es la restriccion principal y no se necesita alineacion conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica cuantitativa reportada es la telemetria de reconstruccion por bloques de AutoRound: perdida final media de 7e-06, mediana de 2e-06, maximo de 7,8e-05 en el bloque 39, y factor de mejora medio de 1,81x respecto al redondeo directo. No hay evaluaciones de MMLU, HumanEval, GSM8K ni similares para esta cuantizacion concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 28,7 GB en safetensors; el autor no indica requisitos de memoria de ejecucion.
- GPU recomendadas: no se documentan GPU NVIDIA o AMD especificas. La cuantizacion esta orientada a Intel CPU, iGPU Arc y NPU AI Boost (Core Ultra) mediante intel-extension-for-pytorch y OpenVINO.
- Cabe en GPU consumer: no disponible; no hay datos de compatibilidad con tarjetas consumer.
- Opciones de despliegue: transformers (libreria declarada), con soporte de text-generation-inference segun los tags. No se mencionan llama.cpp, Ollama, vLLM ni TGI con instrucciones concretas.
- Latencia y throughput estimados: no disponibles.

Nota: la model card incluye `inference: false` en los metadatos, aunque tambien muestra un ejemplo de uso con `AutoModelForCausalLM.from_pretrained` y `model.generate`; conviene verificar la ejecucion real antes de integrarlo en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/mistralai_Mistral-Small-24B-Base-2501-auto_gptq-int8-gs64-sym | 24B (no verificado) | No disponible | INT8 gs64 simetrica GPTQ | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| mistralai/Mistral-Small-24B-Base-2501 | 24B | No disponible en esta ficha | Original (sin cuantizar) | Apache 2.0 | Hugging Face (modelo base oficial) |
| Otras cuantizaciones INT8/INT4 de Mistral Small 24B | 24B | No disponible | Varias (GPTQ, AWQ, GGUF) | Apache 2.0 (heredada) | No verificado en la informacion disponible |

La comparativa se limita al modelo base oficial y a cuantizaciones alternativas no verificadas; no hay datos de rendimiento que permitan ordenar estas variantes.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no responde a instrucciones ni mantiene formato conversacional; requiere prompts de completado.
- La model card solo declara ingles; el rendimiento en castellano no esta verificado.
- La cuantizacion INT8 introduce perdida de reconstruccion, con el bloque 39 degradado aproximadamente 39 veces respecto a la mediana; puede afectar a tareas sensibles a precision.
- Artefacto de terceros con 0 descargas y 0 likes: no hay validacion comunitaria ni evaluacion downstream publicada.
- El metadato `inference: false` en la model card entra en conflicto con el ejemplo de uso incluido; hay que probar la inferencia antes de asumir que funciona en transformers estandar.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar tambien los terminos del modelo base oficial de Mistral.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la documentacion disponible; son los inherentes al modelo base.
- El proceso de cuantizacion duro unas 993,8 minutos en CPU; reproducirlo requiere recursos y tiempo considerables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fbaldassarri/mistralai_Mistral-Small-24B-Base-2501-auto_gptq-int8-gs64-sym
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Base-2501
- Intel AutoRound: https://github.com/intel/auto-round
- Pipeline de cuantizacion citado por el autor: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
