# fbaldassarri/tiiuae_Falcon3-7B-Instruct-auto_round-int8-gs64-asym

## Resumen

Este repositorio contiene una version cuantizada a INT8 del modelo Falcon3-7B-Instruct, desarrollado originalmente por el Technology Innovation Institute (TII) de Abu Dabi. La cuantizacion la ha realizado el usuario fbaldassarri mediante Intel AutoRound v0.16.1, aplicando cuantizacion de solo pesos (WoQ) con el algoritmo SignRound. El objetivo es reducir el peso del modelo para permitir inferencia eficiente en hardware Intel: CPU, iGPU Arc mediante intel-extension-for-pytorch y NPU (AI Boost) de la serie Core Ultra via OpenVINO.

Falcon3-7B-Instruct es un modelo causal de tipo transformer con arquitectura declarada como llama en la configuracion, disenado para generacion de texto conversacional. Esta version cuantizada emplea 8 bits con tamano de grupo 64 y cuantizacion asimetrica, calibrada sobre 128 muestras con 200 iteraciones de ajuste SignSGD. El resultado es un artefacto orientado a despliegue en produccion sobre infraestructura Intel, no a entrenamiento ni a fine-tuning.

La relevancia de esta ficha radica en que documenta una variante de cuantizacion concreta de un modelo abierto de 7B, con telemetria de calibracion publicada y una receta de replicacion reproducible. No obstante, conviene advertir que el autor del artefacto no es TII, que la licencia del modelo base impone condiciones adicionales y que no se han publicado evaluaciones de calidad post-cuantizacion mas alla de las perdidas de reconstruccion por bloque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (model_type declarado: llama) |
| Parametros totales | 2.597.882.880 (segun safetensors del repo cuantizado); el modelo base se denomina 7B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8, group size 64, asimetrica, WoQ (SignRound / AutoRound) |
| Idiomas soportados | en |
| Licencia | other (Falcon Terms and Conditions: https://falconllm.tii.ae/falcon-terms-and-conditions.html) |
| Formato de pesos | safetensors (formato auto_round), cargable con transformers |

## Arquitectura y entrenamiento

El modelo base Falcon3-7B-Instruct es un transformer causal de tipo decoder-only. La model card del artefacto cuantizado declara `model_type: llama`, lo que indica compatibilidad con la implementacion Llama de transformers, aunque no se detalla en la informacion disponible la composicion exacta de capas, dimensiones ocultas ni numero de cabezas de atencion. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original; esos datos corresponden a la model card de TII, no incluida aqui.

La innovacion tecnica de este artefacto reside en el proceso de cuantizacion. Se aplica AutoRound (Intel) en modo weights-only quantization: los pesos se redondean a INT8 con granularidad de grupo de 64 elementos y esquema asimetrico, mientras que las activaciones permanecen en bfloat16. El ajuste se realiza mediante SignSGD sobre 128 muestras de calibracion, con 200 iteraciones, longitud de secuencia 512 y batch 4, ejecutado en CPU durante aproximadamente 359,5 minutos. La telemetria publicada muestra perdidas de reconstruccion por bloque del orden de 1e-06 a 8e-06, con factores de mejora entre 1,36x y 2,94x respecto al redondeo directo (round-to-nearest), lo que sugiere que el ajuste aporta una mejora marginal pero medible en la reconstruccion de cada bloque.

## Capacidades

- Generacion de texto conversacional en ingles mediante plantilla de chat integrada (rol user/assistant).
- Razonamiento y respuesta a instrucciones heredados del modelo base Falcon3-7B-Instruct.
- Generacion de codigo y matematicas: capacidades propias del modelo base, no verificadas en esta variante cuantizada.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para esta variante.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en esta variante.
- Inferencia optimizada para CPU Intel, iGPU Arc (via intel-extension-for-pytorch) y NPU Core Ultra (via OpenVINO).

## Casos de uso

- Asistente conversacional en ingles sobre infraestructura Intel sin GPU dedicada: el modelo puede desplegarse en CPU con intel-extension-for-pytorch para atender consultas multi-turno en estaciones de trabajo o servidores sin acelerador NVIDIA.
- Inferencia en portatiles con NPU Intel Core Ultra: gracias al soporte OpenVINO, el modelo puede ejecutarse en el NPU AI Boost para asistentes locales con bajo consumo energetico.
- Generacion de texto en el borde (edge computing) sobre iGPU Arc: adecuado para aplicaciones de resumen o redaccion asistida en equipos compactos donde no cabe un modelo de 7B en bfloat16.
- Prototipado de chatbots internos en ingles: la plantilla de chat y la carga directa con transformers permiten integrar el modelo en demos y pruebas de concepto con pocos recursos.
- Evaluacion comparativa de tecnicas de cuantizacion: el artefacto incluye telemetria de calibracion y receta de replicacion, lo que lo hace util como referencia en estudios de WoQ INT8.
- Despliegue en entornos con requisitos de huella de memoria reducida: la cuantizacion INT8 con grupo 64 reduce el peso respecto a bfloat16, facilitando su ejecucion en maquinas con RAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta telemetria de reconstruccion por bloque durante la cuantizacion (perdidas entre 1e-06 y 8e-06, factor de mejora medio 1,48x), que no equivale a una evaluacion de calidad downstream en tareas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 10,2 GB en safetensors; en INT8 con grupo 64 el peso de los parametros ronda los 2,6 GB, aunque el tamano del repo incluye posibles artefactos adicionales. La inferencia requiere espacio adicional para activaciones y cache KV.
- GPU recomendadas: el artefacto esta orientado a CPU Intel, iGPU Arc y NPU Core Ultra; no se documenta soporte especifico para A100, H100 o RTX 4090 en esta variante.
- Cabe en GPU consumer: previsiblemente si, dado el reducido peso INT8, aunque la model card no lo confirma ni detalla GPUs concretas.
- Opciones de despliegue: transformers con device_map="auto"; intel-extension-for-pytorch para CPU/iGPU; OpenVINO para NPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/Falcon3-7B-Instruct INT8 (este) | 2.597.882.880 (safetensors) | no disponible | INT8 gs64 asim, WoQ | other (Falcon T&C) | Hugging Face, 25 descargas |
| tiiuae/Falcon3-7B-Instruct (base) | 7B (nominal) | no disponible | bfloat16 | other (Falcon T&C) | Hugging Face (oficial TII) |
| Otras variantes cuantizadas de Falcon3-7B-Instruct | no disponible | no disponible | no disponible | otras | no disponible |

La comparacion con alternativas de otros fabricantes (por ejemplo, Llama 3.1 8B Instruct o Mistral 7B Instruct) no puede completarse con rigor porque la informacion proporcionada no incluye sus especificaciones ni resultados de benchmarks de esta variante.

## Limitaciones y advertencias

- La cuantizacion INT8 puede degradar la calidad respecto al modelo base; la model card solo aporta perdidas de reconstruccion, no evaluaciones downstream.
- El modelo solo declara soporte de ingles (`language: en`); el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base Falcon3, no descritos aqui.
- Licencia "other" con enlace a Falcon Terms and Conditions: es imprescindible revisar dichos terminos antes de cualquier uso comercial, ya que pueden imponer restricciones adicionales.
- El autor del artefacto es un tercero (fbaldassarri), no TII; la responsabilidad sobre la calidad de la cuantizacion recae en el publicador del repo.
- El campo `inference: false` en la model card sugiere que el autor no garantiza la inferencia mediante el pipeline estandar de Hugging Face; conviene validar el despliegue en el hardware objetivo.
- No se especifica la longitud de contexto soportada, lo que limita la planificacion de casos de uso con ventanas largas.
- El repo tiene muy baja adopcion (25 descargas, 0 likes) y no ha pasado por una revision comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/tiiuae_Falcon3-7B-Instruct-auto_round-int8-gs64-asym
- Modelo base: https://huggingface.co/tiiuae/Falcon3-7B-Instruct
- Licencia Falcon: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- Auto-round-pipeline (receta de replicacion): https://git.epicdynamic.com/auto-round-pipeline
