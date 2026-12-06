# fbaldassarri/allenai_OLMo-2-1124-13B-Instruct-auto_gptq-int8-gs64-asym

## Resumen

Este repositorio contiene una cuantizacion INT8 del modelo OLMo 2 1124 13B Instruct, desarrollado originalmente por el Allen Institute for AI (AI2). La cuantizacion la ha realizado el usuario fbaldassarri utilizando Intel AutoRound v0.16.1 con el algoritmo GPTQ (AutoGPTQ), en modo weight-only (WoQ), con 8 bits, tamano de grupo 64 y cuantizacion asimetrica. El objetivo es reducir la huella de memoria del modelo original de 13B para facilitar su inferencia en hardware Intel: CPU, iGPU Arc mediante intel-extension-for-pytorch y NPU (AI Boost en la serie Core Ultra) mediante OpenVINO.

OLMo 2 es la segunda generacion de la familia de modelos abiertos de AI2, disenada para ser completamente reproducible: pesos, datos de entrenamiento y recetas estan publicados. El modelo base es un transformer causal de tipo `olmo2` con licencia Apache 2.0, orientado a generacion de texto e instrucciones en ingles. La relevancia de esta ficha radica en que es un artefacto de cuantizacion de un modelo abierto de referencia, no un modelo nuevo: su interes esta en el pipeline de cuantizacion y en el despliegue eficiente en hardware Intel.

Cabe senalar que los metadatos de safetensors del repositorio declaran 4.449.960.960 parametros, una cifra que no coincide con los aproximadamente 13.000 millones de parametros del modelo base declarado. Esta discrepancia debe tenerse en cuenta antes de usar el artefacto en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (tipo `olmo2`), segun el modelo base |
| Parametros totales | 4.449.960.960 segun safetensors del repo; el modelo base declarado es OLMo-2-1124-13B-Instruct (13B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8 weight-only (WoQ), GPTQ/AutoGPTQ, group size 64, asimetrica |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato auto_gptq), cargable con transformers |
| Modelo base | allenai/OLMo-2-1124-13B-Instruct |
| Framework de cuantizacion | Intel AutoRound v0.16.1 |
| dtype de carga | torch.bfloat16 |
| Tamano del repo | 17.4 GB |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer causal decoder-only de la familia OLMo 2, con tipo de modelo `olmo2` en transformers. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni composicion del dataset de entrenamiento del modelo original. Tampoco se documenta si hubo RLHF, DPO u otras fases de alineamiento en el modelo base.

La innovacion tecnica de este artefacto reside en el proceso de cuantizacion, no en el modelo. Se aplico Intel AutoRound con calibracion en CPU sobre 64 muestras, secuencia de 256 tokens, batch de 2 y 200 iteraciones de ajuste SignSGD, durante 38.691 segundos (unas 644,9 minutos). El resultado es una cuantizacion INT8 asimetrica con grupo de 64, generada con torch 2.15.0+cpu y transformers 4.55.3. La telemetria de perdida de reconstruccion por bloque registrada muestra valores de perdida inicial y final de 0.00000 en los bloques reportados, con factores de mejora medios de 1,42x y un peor bloque (indice 39) con mejora de 1,29x. Estos valores de perdida a cero deben interpretarse con cautela, ya que no permiten evaluar la degradacion real de calidad.

## Capacidades

- Generacion de texto conversacional en ingles mediante plantilla de chat (`apply_chat_template`), al ser un modelo instruct.
- Razonamiento y respuesta a instrucciones heredados del modelo base OLMo-2-1124-13B-Instruct.
- Generacion de codigo y matematicas: capacidades propias del modelo base, no verificadas en esta cuantizacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.
- Inferencia optimizada en CPU Intel, iGPU Arc (via intel-extension-for-pytorch) y NPU Intel (via OpenVINO).

## Casos de uso

- Despliegue en servidores sin GPU: al ser una cuantizacion INT8 pensada para CPU Intel, permite ejecutar un modelo de 13B en infraestructura exclusivamente de CPU, reduciendo costes frente a soluciones con acelerador dedicado.
- Inferencia en portatiles con Intel Core Ultra: el uso de la NPU AI Boost via OpenVINO permite ejecutar el modelo en equipos de consumo con bajo consumo energetico, adecuado para asistentes locales.
- Chatbot de atencion al cliente en ingles: el modelo instruct con plantilla de chat puede gestionar conversaciones multi-turno, aunque la longitud de contexto no esta documentada y debe validarse.
- Generacion asistida de texto tecnico en ingles: redaccion de documentacion, resumenes y borradores en pipelines por lotes ejecutados en CPU.
- Prototipado y evaluacion de modelos abiertos: al ser un artefacto reproducible con receta publicada, sirve para validar pipelines de cuantizacion AutoRound antes de escalar a otros modelos.
- Educacion e investigacion en cuantizacion: la receta de replicacion (setup.sh, runner.py, llamada directa a AutoRound) permite estudiar el impacto de INT8 asimetrico con grupo 64 en un modelo abierto de referencia.
- Inferencia en iGPU Arc: despliegue en estaciones de trabajo con graficos integrados Intel para tareas de generacion de texto sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye telemetria interna de perdida de reconstruccion por bloque durante la cuantizacion (factores de mejora de 1,29x a 1,42x), que no constituye una evaluacion de calidad downstream. No se dispone de datos de MMLU, HumanEval, GSM8K ni de latencia o throughput medidos.

## Requisitos de hardware

- VRAM/ memoria estimada: el repo ocupa 17,4 GB en safetensors; en INT8 el peso del modelo ronda los 13 GB, mas overhead de activaciones y cache KV. La cifra exacta de memoria en inferencia no esta disponible.
- GPU recomendadas: la model card no apunta a GPU dedicadas; el artefacto esta orientado a CPU Intel, iGPU Arc y NPU Intel.
- Cabe en GPU de consumo: no confirmado; por tamano, un modelo de 13B en INT8 requeriria al menos 16 GB de VRAM, lo que excluye la mayoria de GPU de consumo de gama media. No hay datos de pruebas en RTX 4090 u otras.
- Opciones de despliegue: transformers con auto_gptq; intel-extension-for-pytorch para CPU e iGPU Arc; OpenVINO para NPU Intel; Intel AutoRound para reproducir la cuantizacion.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (OLMo-2-13B Instruct INT8 GPTQ) | 13B (base); 4,45B declarados en safetensors | no disponible | INT8 WoQ, gs64, asimetrica | apache-2.0 | Hugging Face |
| allenai/OLMo-2-1124-13B-Instruct (original) | 13B | no disponible | bf16/fp16 | apache-2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GPTQ/AWQ/GGUF de terceros) | 13B | no disponible | 4/8 bits | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado en la informacion proporcionada; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Discrepancia de parametros: safetensors declara 4.449.960.960 parametros frente a los 13B del modelo base; verificar la integridad del artefacto antes de usarlo en produccion.
- Solo ingles: el campo `language` restringe el uso a texto en ingles.
- Calidad de cuantizacion no validada: la telemetria de perdida muestra valores a cero y no hay benchmarks downstream que confirmen la fidelidad respecto al modelo original.
- Riesgo de alucinacion: inherente al modelo base; no se documentan mitigaciones adicionales.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada; el modelo base puede heredar sesgos de sus datos de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero debe respetarse la atribucion y las condiciones de la licencia del modelo base.
- Repositorio de replicacion: la receta apunta a `git.epicdynamic.com`, un dominio no estandar; verificar su autenticidad y disponibilidad.
- Cero descargas y cero likes en el momento de la consulta: artefacto sin validacion por la comunidad.
- Contexto no documentado: no se puede garantizar el comportamiento en conversaciones largas sin conocer la ventana del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/allenai_OLMo-2-1124-13B-Instruct-auto_gptq-int8-gs64-asym
- Modelo base: https://huggingface.co/allenai/OLMo-2-1124-13B-Instruct
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- Pipeline de replicacion: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
