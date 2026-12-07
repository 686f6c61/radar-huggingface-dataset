# fbaldassarri/microsoft_phi-4-auto_gptq-int8-gs64-asym

## Resumen

Esta ficha describe `fbaldassarri/microsoft_phi-4-auto_gptq-int8-gs64-asym`, una cuantizacion de pesos en INT8 del modelo `microsoft/phi-4`, publicada por el usuario fbaldassarri. No se trata de un modelo entrenado desde cero, sino de un artefacto derivado que conserva la arquitectura y los pesos del Phi-4 original (tipo `phi3`, transformer causal decoder-only) reduciendo la precision numerica de los pesos a 8 bits con el algoritmo GPTQ implementado en Intel AutoRound v0.16.1.

El interes de esta version concreta esta en el objetivo de despliegue: el autor la ha cuantizado pensando en inferencia sobre hardware Intel, es decir, CPU Intel, iGPU Arc mediante intel-extension-for-pytorch y NPU (AI Boost de la serie Core Ultra) a traves de OpenVINO. Para un desarrollador que quiera ejecutar un modelo de ~4.700 millones de parametros en un portatil o en un servidor sin GPU dedicada, esta es una via practica de reducir el peso del modelo (el repo ocupa 18,4 GB) y el coste de memoria.

Conviene subrayar que el modelo base es propiedad de Microsoft y que esta publicacion es una conversión de un tercero con cero descargas y cero likes en el momento de redactar la ficha. La licencia declarada es MIT, heredada del Phi-4 original. Los datos de calidad que aporta el autor son exclusivamente telemetria interna de reconstruccion por bloque del proceso de cuantizacion, no resultados de benchmarks de capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only, tipo `phi3` (modelo base: microsoft/phi-4) |
| Parametros totales | 4.703.462.400 (4,7 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base; no se especifica en la model card) |
| Tipos de cuantizacion | INT8 (8 bits), group size 64, asimetrica, WoQ-GPTQ via Intel AutoRound v0.16.1 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors, formato de cuantizacion `auto_gptq`; libreria `transformers` |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion de solo pesos (weights-only quantization, WoQ) del `microsoft/phi-4` original. La arquitectura subyacente es la del Phi-4, un transformer causal decoder-only de tipo `phi3` con 4.703.462.400 parametros. Esta publicacion no entrena ni ajusta el modelo: parte de los pesos en `torch.bfloat16` y aplica el algoritmo GPTQ de AutoGPTQ a traves de Intel AutoRound 0.16.1, con 8 bits, tamano de grupo 64 y cuantizacion asimetrica (`sym: false`).

El proceso de calibracion se ejecuto en CPU con `torch 2.15.0+cpu` y `transformers 4.55.3`, usando 64 muestras de calibracion, 200 iteraciones de ajuste SignSGD, longitud de secuencia 256 y batch de 2. La duracion registrada del proceso fue de 42.366,7 segundos (unas 706 minutos). La telemetria de reconstruccion por bloque (40 bloques) indica una mejora media de 4,26x frente a round-to-nearest y una mejora mediana de 1,26x; el peor bloque identificado es el 39, con una mejora de solo 1,05x. Estos datos miden el error de reconstruccion de la cuantizacion, no la calidad del modelo en tareas. No se dispone de informacion sobre el dataset de entrenamiento del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat propia (`apply_chat_template`) para uso instruct/chat.
- Razonamiento y matematicas: heredadas del Phi-4 original, aunque no se aportan mediciones en esta publicacion.
- Generacion de codigo: capacidad del modelo base, no verificada en esta version cuantizada.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`.
- Capacidades especiales (vision, audio, modo thinking): no disponibles; la model card no las menciona.

## Casos de uso

- Inferencia en portatiles con CPU Intel: el modelo esta cuantizado explicitamente para ejecutarse en CPU Intel, lo que permite desplegar un modelo de 4,7 B sin GPU dedicada en equipos de desarrollo o estaciones de trabajo.
- Despliegue en iGPU Intel Arc: mediante intel-extension-for-pytorch, el modelo puede aprovechar la grafica integrada de equipos con Core Ultra, por ejemplo el Core Ultra 185H citado en la model card.
- Aceleracion en NPU Intel (AI Boost): a traves de OpenVINO, el modelo puede ejecutarse en la NPU de la serie Core Ultra, liberando CPU y GPU para otras tareas.
- Asistentes conversacionales en ingles de baja latencia: al ser un modelo instruct con plantilla de chat, encaja en prototipos de chatbot o asistente interno donde el coste de GPU dedicada no esta justificado.
- Prototipado y evaluacion de pipelines de cuantizacion: el autor documenta la receta de replicacion completa (auto-round-pipeline, `setup.sh`, `runner.py`), lo que lo hace util como referencia para equipos que quieran reproducir cuantizaciones INT8 GPTQ de otros modelos.
- Despliegue en entornos con restricciones de memoria: la version INT8 con group size 64 reduce el peso respecto a los pesos en bfloat16, lo que facilita servir el modelo en maquinas con RAM limitada.
- Integracion en `transformers` y TGI: al declarar `text-generation-inference` y `transformers` como librerias, puede cargarse con `AutoModelForCausalLM.from_pretrained` y servirse con las herramientas habituales del ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta telemetria de reconstruccion por bloque del proceso de cuantizacion (perdida inicial, perdida mejor y factor de mejora por bloque), que no constituye una evaluacion de capacidad del modelo.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 18,4 GB en safetensors; para inferencia INT8 conviene prever al menos ese orden de magnitud en memoria, aunque el consumo efectivo depende del backend y del runtime.
- GPU recomendadas: no se especifican GPU NVIDIA o AMD en la model card; el autor orienta el artefacto a CPU Intel, iGPU Arc y NPU Intel.
- Cabe en GPU de consumo: no confirmado para esta version; el modelo base Phi-4 de 4,7 B en otras cuantizaciones puede caber en GPU de consumo, pero esta publicacion no documenta ese escenario.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM`, intel-extension-for-pytorch (CPU y Arc), OpenVINO (NPU AI Boost), y teoricamente text-generation-inference segun los tags.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/microsoft_phi-4-auto_gptq-int8-gs64-asym | 4,7 B | no disponible | INT8 GPTQ, gs64, asimetrica | MIT | Hugging Face, 0 descargas |
| microsoft/phi-4 (base) | 4,7 B | no disponible en esta ficha | bfloat16 | MIT | Hugging Face, modelo oficial |
| Otras cuantizaciones de phi-4 (GGUF, AWQ, etc.) | 4,7 B | no disponible | variable | MIT | Hugging Face, comunidad |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de terceros: no es una publicacion oficial de Microsoft; el autor es fbaldassarri y el modelo tiene cero descargas y cero likes, por lo que no hay validacion comunitaria.
- Solo ingles: el campo `language` declara unicamente `en`; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Idiomas y contexto: no se documenta la longitud de contexto efectiva de esta version cuantizada; debe asumirse la del modelo base, no verificada aqui.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluacion especifica para esta cuantizacion.
- Perdida de calidad por cuantizacion: la telemetria muestra que el peor bloque (39) apenas mejora 1,05x respecto a round-to-nearest, lo que sugiere que algunas capas pueden degradarse mas que la media.
- Licencia MIT: permite uso comercial, pero conviene revisar la licencia del modelo base `microsoft/phi-4` enlazada en la model card para confirmar condiciones adicionales.
- Orientado a hardware Intel: el autor lo ha cuantizado para CPU, iGPU Arc y NPU Intel; el rendimiento en GPU NVIDIA/AMD no esta documentado.
- Sin benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni similares para esta version, por lo que no se puede afirmar su calidad relativa frente al modelo original.
- Fecha de creacion inusual (2026-12-06): verificar la procedencia y vigencia del artefacto antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fbaldassarri/microsoft_phi-4-auto_gptq-int8-gs64-asym
- Modelo base: https://huggingface.co/microsoft/phi-4
- Licencia del modelo base: https://huggingface.co/microsoft/phi-4/resolve/main/LICENSE
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- Pipeline de replicacion citado por el autor: https://git.epicdynamic.com/auto-round-pipeline
