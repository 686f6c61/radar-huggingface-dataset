# fbaldassarri/mistralai_Mistral-Small-24B-Instruct-2501-auto_awq-int4-gs64-sym

## Resumen

Este repositorio contiene una versión cuantizada a 4 bits del modelo Mistral Small 24B Instruct 2501, publicado originalmente por Mistral AI. La cuantización la ha realizado el usuario fbaldassarri utilizando Intel AutoRound v0.17.0 con el algoritmo AWQ (Activation-aware Weight Quantization) en modo weights-only (WoQ), con 4 bits, tamaño de grupo 64 y cuantización simétrica. El resultado es un artefacto de 17,4 GB que reduce el peso del modelo original manteniendo el formato de pesos safetensors y la compatibilidad con la librería transformers.

El modelo base, Mistral Small 24B Instruct 2501, es un transformer causal de tipo Mistral orientado a generación de texto conversacional, con licencia Apache 2.0. Esta versión cuantizada está pensada específicamente para inferencia en hardware Intel: CPU, iGPU Arc mediante intel-extension-for-pytorch y NPU (AI Boost en la serie Core Ultra) mediante OpenVINO. El autor declara una aceleración de 2-3 veces con una ligera pérdida de precisión en la configuración W4G64.

La relevancia de esta ficha es doble: por un lado, documenta un artefacto de cuantización de un modelo de 24B que permite desplegar un LLM de tamaño medio en hardware sin GPU dedicada de gran VRAM; por otro lado, sirve como ejemplo reproducible de un pipeline de cuantización con AutoRound, ya que la model card incluye la receta completa de replicación y las condiciones exactas de la ejecución. No obstante, el repositorio no incluye benchmarks de rendimiento downstream ni datos de evaluación de calidad más allá de la telemetría de pérdida de reconstrucción por bloque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de tipo Mistral (model_type: mistral) |
| Parametros totales | no disponible (el modelo base se denomina Mistral Small 24B, pero el recuento no está verificado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4, group size 64, simétrica (W4G64), método AWQ / WoQ |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato auto_awq, compatible con transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de tipo Mistral, según el campo `model_type: mistral` de la model card. No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo original. Esta ficha describe el artefacto cuantizado, no el proceso de entrenamiento del modelo base.

La innovación técnica de este repositorio es el proceso de cuantización. Se aplicó Intel AutoRound v0.17.0 con el algoritmo AWQ en modo weights-only, con los siguientes parámetros: 4 bits, group size 64, simetría activada, calibración con 64 muestras, 200 iteraciones de ajuste SignSGD, longitud de secuencia 256 y batch size 2. La calibración se ejecutó en CPU con `torch.bfloat16` y la duración total fue de 58.520,8 segundos (unas 975 minutos). La telemetría de pérdida de reconstrucción por bloque (40 bloques) muestra una pérdida final media de 0,00049 y máxima de 0,00568 en el bloque 39, con un factor de mejora medio de 6,8 respecto a la cuantización round-to-nearest inicial. El bloque 39 es el más degradado, con una pérdida unas 42 veces superior a la mediana.

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como instruct/chat y debe usarse con su plantilla de chat integrada (`apply_chat_template`), no con prompts de texto plano.
- Razonamiento y respuesta multi-turno: al ser un modelo instruct, está diseñado para seguir instrucciones y mantener conversaciones.
- Generación de código y matemáticas: capacidades heredadas del modelo base Mistral Small 24B Instruct 2501; no se detallan en la model card de esta cuantización.
- Tool calling / function calling: no disponible en la información proporcionada para esta versión cuantizada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: la model card declara únicamente inglés (`language: en`).
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información proporcionada.
- Inferencia en hardware Intel: soporte declarado para CPU Intel, iGPU Arc (intel-extension-for-pytorch) y NPU AI Boost (OpenVINO).

## Casos de uso

- Despliegue en estaciones de trabajo sin GPU dedicada: al ser una cuantización INT4 de 17,4 GB, puede ejecutarse en CPU Intel con suficiente RAM, lo que permite usar un modelo de 24B en equipos que no disponen de VRAM de GPU amplia. Es adecuado para prototipado y pruebas internas.
- Inferencia en portátiles con Intel Core Ultra: el soporte declarado para NPU AI Boost mediante OpenVINO permite ejecutar el modelo en equipos portátiles de la serie Core Ultra, con consumo energético contenido y sin GPU discreta.
- Aceleración en iGPU Arc: en equipos con gráfica integrada Intel Arc (por ejemplo, Core Ultra 185H), el modelo puede desplegarse mediante intel-extension-for-pytorch, aprovechando la iGPU como acelerador para generación de texto interactiva.
- Asistentes conversacionales de ámbito local: al ser un modelo instruct con plantilla de chat, puede integrarse en aplicaciones de asistente personal o atención al cliente en entornos con requisitos de privacidad, donde los datos no deben salir del equipo.
- Generación de texto en pipelines de CI/CD o procesamiento por lotes: la reducción de memoria y la aceleración de 2-3 veces declarada lo hacen viable para tareas de generación de documentación, resúmenes o clasificación de texto a escala moderada en infraestructura Intel.
- Reproducción y auditoría de cuantizaciones: la model card incluye la receta completa (setup.sh, runner.py y llamada directa a AutoRound), lo que permite reproducir el artefacto byte a byte y auditar el proceso, útil para equipos que necesitan validar sus propios pipelines de cuantización.
- Evaluación comparativa de precisión tras cuantización: la telemetría de pérdida por bloque permite estudiar el impacto de W4G64 en un modelo de 24B, como caso de estudio en investigación sobre cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye telemetría de pérdida de reconstrucción por bloque del proceso de cuantización (pérdida final media 0,00049, máxima 0,00568 en el bloque 39, factor de mejora medio 6,8), que no equivale a métricas downstream como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamaño del repositorio es de 17,4 GB, lo que da una referencia del espacio en disco de los pesos cuantizados, pero la VRAM necesaria depende del runtime y del contexto.
- GPU recomendadas: no se especifican GPU NVIDIA o AMD en la model card; el artefacto está orientado a CPU Intel, iGPU Arc y NPU AI Boost.
- ¿Cabe en GPU consumer? No disponible en la información proporcionada; el foco declarado es hardware Intel integrado.
- Opciones de despliegue: transformers (con `device_map="auto"`), intel-extension-for-pytorch para CPU e iGPU Arc, OpenVINO para NPU AI Boost. También se menciona text-generation-inference en los tags, pero sin instrucciones específicas.
- Latencia y throughput estimados: el autor declara una aceleración de 2-3 veces respecto al modelo sin cuantizar, sin cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/mistralai_Mistral-Small-24B-Instruct-2501-auto_awq-int4-gs64-sym | no disponible (base 24B) | no disponible | INT4 W4G64 AWQ | apache-2.0 | Hugging Face |
| mistralai/Mistral-Small-24B-Instruct-2501 (base) | 24B (denominación) | no disponible | sin cuantizar | apache-2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, GPTQ, etc.) | 24B (denominación) | no disponible | variable | apache-2.0 (heredada) | Hugging Face |

No se dispone en la información proporcionada de datos de rendimiento comparado entre estas variantes, por lo que la comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Pérdida de precisión por cuantización: el propio autor advierte de una "ligera caída de precisión" en W4G64; la telemetría muestra que el bloque 39 tiene una pérdida de reconstrucción unas 42 veces superior a la mediana, lo que puede afectar a la calidad en algunas capas.
- Idiomas: la model card declara únicamente inglés; el rendimiento en castellano u otros idiomas no está verificado y podría degradarse respecto al modelo base.
- Sesgos y alucinaciones: no se documentan en la información disponible; al ser un modelo de lenguaje generativo, existe riesgo de alucinación y de reproducir sesgos del corpus de entrenamiento del modelo base.
- Licencia: Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base Mistral Small 24B Instruct 2501 y de las dependencias (AutoRound, intel-extension-for-pytorch, OpenVINO).
- Campo `inference: false` en los metadatos: la model card incluye esta etiqueta, lo que puede indicar que el artefacto no está pensado para inferencia directa en el Hub o que la configuración no está completa; conviene validar el despliegue antes de usarlo en producción.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin benchmarks downstream publicados; no hay evidencia externa de calidad más allá de la telemetría del autor.
- Dependencia de hardware Intel: el soporte declarado se centra en CPU, iGPU Arc y NPU de Intel; en otros aceleradores el rendimiento puede no ser el esperado.
- Fecha de creación futura en los metadatos (2026-12-14): conviene tratar las fechas con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/mistralai_Mistral-Small-24B-Instruct-2501-auto_awq-int4-gs64-sym
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- Pipeline de replicación: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
