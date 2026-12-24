# ExclusiveMoviesOfficial/GLM-4.5-Air

## Resumen

GLM-4.5-Air es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Zhipu AI (zai-org) dentro de la familia GLM-4.5, disenada especificamente para aplicaciones de agentes inteligentes. Cuenta con 106.000 millones de parametros totales y 12.000 millones de parametros activos por token, lo que le permite ofrecer un rendimiento competitivo con un coste de inferencia mucho menor que el GLM-4.5 completo (355.000 millones de parametros totales y 32.000 millones activos).

El modelo es de razonamiento hibrido: dispone de un modo "thinking" para razonamiento complejo y uso de herramientas, y un modo "non-thinking" para respuestas inmediatas. Segun la documentacion del autor original, obtuvo una puntuacion agregada de 59,8 en una evaluacion sobre 12 benchmarks estandar del sector, frente a los 63,2 del GLM-4.5 completo, manteniendo una eficiencia superior.

Esta ficha corresponde a la copia publicada por ExclusiveMoviesOfficial en el Hub, que segun su model card es una replica sin modificaciones de los pesos de `zai-org/GLM-4.5-Air` en la revision `a24ceef6ce4f3536971efe9b778bdaa1bab18daa`, con licencia MIT. Conviene senalar que el repositorio de origen no incluye un archivo LICENSE propio: la licencia MIT se declara en la model card y el archivo LICENSE de esta copia proviene de otro repositorio de Zhipu AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (glm4_moe) con razonamiento hibrido |
| Parametros totales | 106.000 millones (metadatos del Hub: 110.468.824.832) |
| Parametros activos | 12.000 millones |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos publicados son safetensors; el autor original menciona versiones FP8 de la familia GLM-4.5) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

GLM-4.5-Air emplea una arquitectura de transformer con capas Mixture-of-Experts, identificada en el Hub como `glm4_moe`. Con 106.000 millones de parametros totales y 12.000 millones activos por token, el modelo activa aproximadamente el 11 % de sus parametros en cada paso, lo que reduce drasticamente el coste computacional respecto a un modelo denso del mismo tamano. El modelo implementa un esquema de razonamiento hibrido con dos modos seleccionables: thinking mode (para tareas de razonamiento complejo y encadenamiento de herramientas) y non-thinking mode (para respuestas rapidas).

La model card original destaca que la serie GLM-4.5 fue disenada para agentes inteligentes y que unifica razonamiento, programacion y capacidades de agente. Sin embargo, esta ficha no dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de RLHF o DPO, ya que esa informacion no aparece en el material proporcionado. El repositorio redistribuido indica explicitamente que el backbone de entrenamiento no esta documentado en su model card y que no se ha ejecutado ninguna verificacion de descarga y carga del artefacto.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento en modo thinking, con etiquetas think en la salida cuando el modo esta activado.
- Modo non-thinking para respuestas inmediatas de baja latencia.
- Programacion y generacion de codigo, segun la documentacion de la serie GLM-4.5.
- Uso de herramientas (tool calling / function calling) mediante los parsers de herramientas y razonamiento disponibles en transformers, vLLM y SGLang.
- Soporte para flujos de agentes y razonamiento multi-paso.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos del modelo.
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Agentes autonomas de codigo: el modelo puede actuar como planificador y ejecutor en pipelines de desarrollo, usando tool calling para invocar shells, editores o APIs y aprovechando el modo thinking en tareas de depuracion compleja.
- Asistentes conversacionales bilingues en ingles y chino: el soporte nativo de ambos idiomas y el modo non-thinking lo hacen adecuado para atencion al cliente con requisitos de baja latencia.
- Generacion de codigo en produccion: los parsers de herramientas disponibles en vLLM y SGLang permiten integrarlo en sistemas de completado e integracion continua con llamadas a funciones externas.
- Automatizacion de tareas con razonamiento largo: el modo thinking permite descomponer tareas en pasos intermedios antes de emitir la respuesta final, utiles en analisis de documentos o planeamiento.
- Investigacion sobre modelos MoE: al ser de pesos abiertos y licencia MIT, sirve para estudio academico de arquitecturas MoE y tecnicas de razonamiento hibrido.
- Servicios de inferencia multi-tenant: los 12.000 millones de parametros activos reducen el coste por token frente a modelos densos equivalentes, permitiendo servir varias peticiones concurrentes en infraestructura de GPU moderada.

## Benchmarks y rendimiento

La model card original reporta una puntuacion agregada de 63,2 para GLM-4.5 y 59,8 para GLM-4.5-Air sobre 12 benchmarks estandar del sector, situando a GLM-4.5 en tercer lugar entre modelos propietarios y abiertos. No se han publicado en la informacion proporcionada los resultados desglosados por benchmark (MMLU, HumanEval, GSM8K, etc.).

| Modelo | Puntuacion agregada (12 benchmarks) |
|---|---|
| GLM-4.5 (355B, 32B activos) | 63,2 |
| GLM-4.5-Air (106B, 12B activos) | 59,8 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia orientativa basada en el tamano, los pesos en safetensors ocupan 221 GB en el repositorio; una inferencia en FP8 requeriria aproximadamente 110-120 GB de VRAM, y en cuantizaciones de 4 bits del orden de 55-60 GB. Estas cifras son estimaciones, no datos del autor.
- GPU recomendadas: hardware con 80 GB o mas por GPU, como A100 80GB, H100 80GB o MI300X, en configuracion multi-GPU para FP8 o BF16.
- GPU de consumo: no cabe en ninguna GPU de consumo actual en precision completa o FP8; con cuantizacion agresiva de 4 bits podria aproximarse a configuraciones con varias GPU de 24 GB, no verificado.
- Opciones de despliegue: transformers (modelo `glm4_moe`), vLLM (con soporte MTP), SGLang; el autor original menciona versiones FP8 para reducir requisitos de memoria.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Rendimiento agregado |
|---|---|---|---|---|---|
| GLM-4.5-Air | 106B | 12B | no disponible | MIT | 59,8 |
| GLM-4.5 | 355B | 32B | no disponible | MIT | 63,2 |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico punto de comparacion documentado en la informacion disponible es el GLM-4.5 completo de la misma familia, que ofrece mayor rendimiento agregado a cambio de triplicar aproximadamente el coste de inferencia por token activo.

## Limitaciones y advertencias

- Idiomas: el modelo se declara soportado en ingles y chino; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Sesgos: no se documentan sesgos especificos en la informacion disponible, pero al ser un modelo de pesos abiertos entrenado sobre datos web es esperable la presencia de sesgos convencionales.
- Alucinacion: como todos los modelos generativos, existe riesgo de alucinacion, especialmente en modo non-thinking con tareas facticas.
- Licencia: MIT segun la model card original, pero el repositorio de origen no incluye archivo LICENSE propio; la procedencia del archivo LICENSE en esta copia es otro repositorio de Zhipu AI, lo que conviene verificar antes de un uso comercial estricto.
- Repositorio redistribuido: no corresponde al autor original. El propio card indica que el backbone de entrenamiento, la procedencia del tokenizer y la verificacion de carga no estan documentados ni comprobados.
- Longitud de contexto: no documentada en la informacion proporcionada, por lo que no se debe asumir un valor concreto para casos de uso con contexto extenso.
- Para produccion se recomienda validar el artefacto (verificar hashes y ejecutar pruebas de carga) antes de desplegarlo.

## Enlaces

- Hugging Face (esta copia): https://huggingface.co/ExclusiveMoviesOfficial/GLM-4.5-Air
- Repositorio de origen: https://huggingface.co/zai-org/GLM-4.5-Air
- Informe tecnico (arXiv 2508.06471): https://arxiv.org/abs/2508.06471
- Blog tecnico de la serie GLM-4.5: https://z.ai/blog/glm-4.5
- Documentacion tecnica de Zhipu AI: https://zhipu-ai.feishu.cn/wiki/Gv3swM0Yci7w7Zke9E0crhU7n7D
- Repositorio GitHub: https://github.com/zai-org/GLM-4.5
- Implementacion en transformers: https://github.com/huggingface/transformers/tree/main/src/transformers/models/glm4_moe
- Implementacion en vLLM: https://github.com/vllm-project/vllm/blob/main/vllm/model_executor/models/glm4_moe_mtp.py
- Implementacion en SGLang: https://github.com/sgl-project/sglang/blob/main/python/sglang/srt/models/glm4_moe.py
- Plataforma API Z.ai: https://docs.z.ai/guides/llm/glm-4.5
- Plataforma Zhipu AI China: https://docs.bigmodel.cn/cn/guide/models/text/glm-4.5
- Demo de chat: https://chat.z.ai/
