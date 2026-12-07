# ExclusiveMoviesOfficial/GLM-4.5-Air

## Resumen

GLM-4.5-Air es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Zhipu AI (Z.ai), presentado como parte de la familia GLM-4.5. Con 106.000 millones de parametros totales y 12.000 millones de parametros activos por token, se posiciona como la variante compacta de GLM-4.5 (355.000 millones totales / 32.000 millones activos), pensada para aplicaciones de agentes inteligentes con un coste de inferencia mucho menor.

El modelo es un modelo de razonamiento hibrido: ofrece un modo "thinking" para razonamiento complejo y uso de herramientas, y un modo "non-thinking" para respuestas inmediatas. Unifica capacidades de razonamiento, generacion de codigo y comportamiento agentico, y se distribuye bajo licencia MIT, lo que permite uso comercial y desarrollo secundario sin restricciones.

Esta ficha corresponde a la republicacion del repositorio en el espacio `ExclusiveMoviesOfficial/GLM-4.5-Air`, que replica los pesos originales de Zhipu AI. El repositorio ocupa 221 GB e incluye pesos en safetensors compatibles con la arquitectura `glm4_moe` de transformers. El informe tecnico asociado es arXiv:2508.06471.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer, `glm4_moe` |
| Parametros totales | 110.468.824.832 (aprox. 106.000 millones segun model card) |
| Parametros activos | 12.000 millones |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (se mencionan versiones FP8 en la familia GLM-4.5, sin detalle para este repo) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

GLM-4.5-Air emplea una arquitectura transformer con capas de mezcla de expertos (MoE), implementada en transformers como `glm4_moe`. El modelo activa 12.000 millones de parametros de un total de aproximadamente 106.000 millones por token generado, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. La familia GLM-4.5 se disena explicitamente para cargas de trabajo de agentes inteligentes, con soporte nativo de modos de razonamiento hibridos.

La model card indica que Zhipu AI ha publicado los modelos base, los modelos de razonamiento hibrido y las versiones FP8 de estos ultimos para GLM-4.5 y GLM-4.5-Air. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El informe tecnico (arXiv:2508.06471) es la referencia para esos detalles. La evaluacion reportada por el autor agrega 12 benchmarks estandar de la industria y otorga a GLM-4.5-Air una puntuacion compuesta de 59,8.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento complejo en modo "thinking" y respuestas rapidas en modo "non-thinking".
- Generacion de codigo y tareas de programacion.
- Uso de herramientas (tool calling / function calling), con parser de herramientas disponible en vLLM y SGLang.
- Comportamiento agentico y razonamiento multi-paso, disenado para aplicaciones de agentes inteligentes.
- Razonamiento hibrido conmutable entre modos, con parser de razonamiento incluido en las implementaciones de referencia.
- Capacidades multilingues limitadas a los idiomas declarados (en, zh).
- No se declaran capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Agentes autonomos de multiple paso: el modelo puede encadenar llamadas a herramientas y razonamiento intermedio en modo thinking, adecuado para orquestacion de tareas con APIs externas.
- Asistencia de programacion en produccion: genera y revisa codigo, y su soporte de tool calling permite integrarlo en pipelines de CI/CD para revision automatica o generacion de parches.
- Atencion al cliente automatizada: conversaciones multi-turno en ingles y chino con capacidad de invocar funciones de backend (consultas de pedidos, gestion de cuentas) mediante function calling.
- Analisis y razonamiento documental: el modo thinking permite descomponer problemas complejos, util para resumenes analiticos y extraccion estructurada.
- Automatizacion de flujos RPA con LLM: al ser un MoE con 12.000 millones de parametros activos, ofrece un coste por token contenido para despliegues de alto volumen en agentes de back-office.
- Desarrollo secundario y fine-tuning: la licencia MIT y la disponibilidad de pesos en safetensors permiten ajuste fino y redistribucion comercial sin restricciones de licencia.
- Despliegue self-hosted en infraestructura propia: compatible con vLLM, SGLang y transformers, lo que facilita servir el modelo en clusters internos con control de datos.

## Benchmarks y rendimiento

La model card reporta una evaluacion agregada sobre 12 benchmarks estandar de la industria. Los resultados publicados son los siguientes:

| Modelo | Puntuacion compuesta (12 benchmarks) |
|---|---|
| GLM-4.5 | 63,2 |
| GLM-4.5-Air | 59,8 |

No se han publicado en la informacion disponible los resultados desglosados por benchmark (MMLU, HumanEval, GSM8K u otros) para GLM-4.5-Air. La model card remite a la imagen de benchmarks del repositorio oficial y al informe tecnico para el detalle.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 210-220 GB solo para pesos, lo que exige multiples GPU.
- Con cuantizacion a 8 bits (FP8): en torno a 110 GB de pesos, viable en 2 GPU de 80 GB (A100/H100) o en configuraciones de 4 GPU de 48 GB.
- Con cuantizacion a 4 bits (si esta disponible en el ecosistema): aproximadamente 55-60 GB, posible en una unica GPU de 80 GB (A100/H100) o en 2 GPU consumer de 48 GB (RTX 6000 Ada, RTX 4090 x2).
- No cabe en una GPU consumer de 24 GB (RTX 4090) en precision completa ni en FP8; requeriria cuantizacion agresiva y offloading.
- Opciones de despliegue: vLLM (soporte nativo de `glm4_moe_mtp`), SGLang (`glm4_moe`), transformers y, presumiblemente, llama.cpp/Ollama mediante conversion a GGUF (no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Puntuacion reportada |
|---|---|---|---|---|---|
| GLM-4.5-Air | ~106.000 M | 12.000 M | no disponible | MIT | 59,8 (compuesta, 12 benchmarks) |
| GLM-4.5 | 355.000 M | 32.000 M | no disponible | MIT | 63,2 (compuesta, 12 benchmarks) |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa publicada en la informacion disponible es con GLM-4.5, su hermano mayor de la misma familia. No se dispone de datos de benchmarks frente a otros modelos MoE de tamano comparable en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan tasas especificas de alucinacion.
- Sesgos conocidos: no se detallan en la informacion disponible; deben evaluarse empiricamente antes de desplegar en produccion.
- El modo thinking incrementa la latencia y el consumo de tokens; conviene desactivarlo para respuestas inmediatas.
- La longitud de contexto no esta especificada en la informacion disponible, lo que impide planificar cargas con documentos largos.
- Este repositorio concreto es una republicacion de terceros (`ExclusiveMoviesOfficial`) con 0 descargas y 0 likes; para produccion se recomienda verificar la integridad de los pesos frente al repositorio oficial de Zhipu AI.
- Aunque la licencia MIT permite uso comercial, conviene revisar las condiciones del informe tecnico y de los terminos de servicio de la API oficial si se combinan pesos y servicios.
- No se declaran capacidades multimodales; el modelo es exclusivamente de texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/GLM-4.5-Air
- Informe tecnico (arXiv): https://arxiv.org/abs/2508.06471
- Blog tecnico: https://z.ai/blog/glm-4.5
- Repositorio GitHub oficial: https://github.com/zai-org/GLM-4.5
- Documentacion tecnica de Zhipu AI: https://zhipu-ai.feishu.cn/wiki/Gv3swM0Yci7w7Zke9E0crhU7n7D
- API Z.ai (global): https://docs.z.ai/guides/llm/glm-4.5
- API Zhipu AI (China continental): https://docs.bigmodel.cn/cn/guide/models/text/glm-4.5
- Demo chat: https://chat.z.ai
- Implementacion en transformers: https://github.com/huggingface/transformers/tree/main/src/transformers/models/glm4_moe
- Implementacion en vLLM: https://github.com/vllm-project/vllm/blob/main/vllm/model_executor/models/glm4_moe_mtp.py
- Implementacion en SGLang: https://github.com/sgl-project/sglang/blob/main/python/sglang/srt/models/glm4_moe.py
- Discord de la comunidad: https://discord.gg/QR7SARHRxK
