# asahi-jp/MiniCPM5-15B-A2.5B-int8-ov

## Resumen

MiniCPM5-15B-A2.5B-int8-ov es una version cuantizada a INT8 en formato OpenVINO IR del modelo openbmb/MiniCPM5-15B-A2.5B, un transformer de tipo Mixture of Experts (MoE) con 15.000 millones de parametros totales y 2.500 millones de parametros activos por token. La conversion y cuantizacion la ha realizado el usuario asahi-jp mediante Optimum-Intel y NNCF, con el objetivo de facilitar el despliegue en hardware Intel (CPU, iGPU y NPU) sin necesidad de GPUs dedicadas.

El modelo base pertenece a la familia MiniCPM5 de OpenBMB, disenada para ofrecer un equilibrio entre capacidad y coste de inferencia gracias a su arquitectura MoE dispersa: solo se activa aproximadamente un 17 % de los parametros en cada paso, lo que reduce el coste computacional frente a un modelo denso del mismo tamano. Esta variante INT8 conserva esa ventaja y anade la portabilidad del runtime OpenVINO.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 15B en entornos de produccion con CPU y aceleradores Intel, un escenario habitual en despliegues on-premise y edge. La model card es muy escueta y no documenta datos de entrenamiento, benchmarks ni requisitos de hardware concretos, por lo que buena parte de las especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia MiniCPM5 |
| Parametros totales | 15 000 millones (15B) |
| Parametros activos | 2500 millones (2.5B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 weight-only, asimetrica, per-channel (INT8_ASYM, group_size=-1) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (no safetensors ni GGUF) |
| Tamano del repositorio | 15,07 GB |
| Libreria de despliegue | openvino (Optimum-Intel) |
| Modelo base | openbmb/MiniCPM5-15B-A2.5B |
| Version de herramientas probadas | transformers 5.25.1, optimum-intel 2.3.0, OpenVINO 2026.4.1, NNCF 3.4.0 |

## Arquitectura y entrenamiento

El modelo base es un transformer con capa MoE: de los 15B parametros totales, solo 2.5B se activan por token, lo que reduce el coste de inferencia manteniendo la capacidad de representacion de un modelo de mayor tamano. Esta variante no modifica la arquitectura, solo cuantiza los pesos a INT8 con un esquema asimetrico per-channel y group_size=-1 (es decir, un unico grupo por canal), lo que preserva la precision de cada tensor de pesos sin agrupar.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas del modelo base en la informacion proporcionada. La model card de esta variante se limita a describir el proceso de cuantizacion y un ejemplo de uso, sin detallar el entrenamiento original.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline text-generation y el ejemplo de chat template de la model card.
- Razonamiento y generacion de codigo: capacidades propias del modelo base MiniCPM5, no verificadas en esta variante cuantizada.
- Tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, vision, audio): no documentadas para esta variante.
- Inferencia en hardware Intel (CPU, iGPU, NPU) gracias al runtime OpenVINO.

## Casos de uso

- Despliegue on-premise en servidores Intel sin GPU: el modelo INT8 en OpenVINO IR permite ejecutar un MoE de 15B en CPU Xeon con aceleracion AVX-512 o AMX, util para entornos con requisitos de soberania de datos.
- Asistentes conversacionales en edge: al activar solo 2.5B parametros por token, el coste por inferencia es bajo, lo que lo hace adecuado para chatbots locales en equipos con iGPU Intel.
- Generacion de texto en portatiles con NPU Intel: el formato OpenVINO permite aprovechar la NPU integrada en procesadores Core Ultra para tareas de resumen y redaccion.
- Prototipado rapido con Optimum-Intel: la API de transformers se mantiene, por lo que se puede integrar en pipelines existentes cambiando solo la clase del modelo.
- Procesamiento por lotes de documentos en CPU: el tamano de 15 GB cabe en memoria RAM de servidores estandar, lo que permite ejecutar tareas de generacion sin GPU dedicada.
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir la perdida de calidad de INT8 frente al modelo base en FP16/BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones con el modelo base en FP16.

## Requisitos de hardware

- VRAM/RAM estimada: al menos 16 GB de memoria para cargar los 15,07 GB de pesos INT8, mas margen para el contexto y el estado de inferencia.
- GPU recomendadas: no documentadas; el runtime OpenVINO esta orientado a CPU, iGPU y NPU Intel. Para GPU discretas se usaria el modelo base en otro formato.
- Compatibilidad con GPU consumer: no confirmada para este formato; el modelo base podria caber en GPUs de 24 GB en cuantizaciones de 4 bits, pero esta variante INT8 de 15 GB requiere al menos 16 GB de memoria.
- Opciones de despliegue: Optimum-Intel con OpenVINO (OVModelForCausalLM); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-int8-ov | 15B | 2.5B | no disponible | Apache-2.0 | OpenVINO IR INT8 |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B | 2.5B | no disponible | Apache-2.0 | safetensors |
| Otros MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas. La comparacion mas directa es con el modelo base sin cuantizar, que ofrece mayor precision numerica a costa de mayor tamano y menor velocidad en CPU.

## Limitaciones y advertencias

- La cuantizacion INT8 puede introducir una perdida de calidad respecto al modelo base en FP16/BF16; no se documenta la magnitud de esa perdida.
- La model card no especifica la longitud de contexto, los idiomas soportados ni los sesgos conocidos del modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en esta variante.
- El formato OpenVINO IR limita el despliegue a entornos con runtime OpenVINO; no es compatible directamente con llama.cpp, vLLM u Ollama.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base por si anade restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion ni validacion externa de la cuantizacion.
- No se documentan requisitos minimos de hardware ni pruebas de latencia, lo que dificulta el dimensionamiento de infraestructura.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/asahi-jp/MiniCPM5-15B-A2.5B-int8-ov
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Optimum-Intel: https://github.com/huggingface/optimum-intel
- OpenVINO: https://github.com/openvinotoolkit/openvino
- NNCF: https://github.com/openvinotoolkit/nncf
