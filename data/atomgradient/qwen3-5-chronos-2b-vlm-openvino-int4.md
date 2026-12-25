# AtomGradient/Qwen3.5-Chronos-2B-VLM-OpenVINO-INT4

## Resumen

Qwen3.5-Chronos-2B-VLM-OpenVINO-INT4 es un paquete de modelo `llm_vlm` (lenguaje y vision) publicado por AtomGradient, derivado de la familia Qwen3.5 en su variante de 2B parametros y empaquetado en formato OpenVINO con cuantizacion INT4 para inferencia en dispositivo. El paquete se presenta como parte del ecosistema Chronos v0.7.0, que anade un puente continuo de "role-manifold" de 256 dimensiones y enrutado automatico entre backend (`APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN`, `CPU_SIMD`) con latencia declarada inferior a 2 ms, junto con arbitraje Tier-2 sin texto (`VSP1`) y relay Path B.

El modelo esta orientado a despliegue on-device y a aprendizaje continuo (continual learning), no a servir como modelo generalista de frontera. Su relevancia actual reside en la combinacion de cuantizacion INT4 con OpenVINO y enrutado multi-backend para ejecucion local en hardware heterogeneo, algo poco habitual en paquetes derivados de modelos Qwen.

La informacion publicada en la model card es escasa: no se detallan datos de entrenamiento, benchmarks ni especificaciones completas de contexto o idiomas, por lo que varias filas de la ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de Qwen3.5, familia transformer; multimodal VLM) |
| Parametros totales | 2B (segun el nombre del paquete) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (formato OpenVINO) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO (INT4); tamano del repo 2,5 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Qwen3.5-Chronos-2B-VLM ni detalla el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Por el nombre y las etiquetas (`qwen3_5`, `llm_vlm`, `chronos`) se infiere que es un modelo de lenguaje y vision derivado de Qwen3.5 de 2B parametros, adaptado y empaquetado dentro del ecosistema Chronos.

La innovacion tecnica destacable que si aparece documentada es el componente Chronos v0.7.0: un puente continuo de manifold de roles de 256 dimensiones con firma, enrutado automatico entre backends (`APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN`, `CPU_SIMD`) con latencia declarada `< 2 ms`, arbitraje Tier-2 sin texto (`VSP1`) y relay Path B. Se trata de infraestructura de inferencia y orquestacion, no de una innovacion en la arquitectura del transformer en si.

## Capacidades

- Generacion de texto y procesamiento multimodal (etiqueta `llm_vlm`), con soporte de vision por la designacion VLM.
- Inferencia on-device mediante OpenVINO con cuantizacion INT4.
- Enrutado automatico entre multiples backends de aceleracion (Metal, CUDA, OpenVINO, Vulkan, CPU SIMD) con latencia declarada inferior a 2 ms.
- Aprendizaje continuo (etiqueta `continual-learning`).
- Arbitraje Tier-2 sin texto (`VSP1`) y relay Path B como mecanismos de orquestacion.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo de pensamiento: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en portatiles y equipos de escritorio sin GPU dedicada: el paquete INT4 para OpenVINO permite ejecutar un VLM de 2B en CPU con aceleracion SIMD, adecuado para prototipos y aplicaciones de escritorio.
- Aplicaciones de vision en dispositivo: al ser un VLM, puede emplearse para descripcion de imagenes o extraccion de informacion visual en escenarios donde no se quiere enviar datos a la nube.
- Sistemas con hardware heterogeneo: el enrutado automatico de Chronos entre Metal, CUDA, OpenVINO, Vulkan y CPU simplifica el despliegue en flotas con GPUs y CPUs mezcladas.
- Experimentacion en aprendizaje continuo: la etiqueta `continual-learning` y el ecosistema Chronos apuntan a escenarios de investigacion sobre actualizacion incremental del modelo en dispositivo.
- Orquestacion de agentes con arbitraje sin texto: el mecanismo VSP1 Tier-2 y el relay Path B pueden usarse en pipelines donde se necesita enrutar peticiones entre modelos o roles sin pasar por texto intermedio.
- Entornos con requisitos de privacidad: la ejecucion local con OpenVINO evita el envio de datos a servicios externos, util en aplicaciones sensibles.
- Evaluacion comparativa de cuantizacion: util como referencia para medir el impacto de INT4 en un VLM de 2B frente a versiones en precision completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 2,5 GB en INT4; la inferencia requiere aproximadamente esa huella mas overhead de runtime OpenVINO, aunque no se especifica oficialmente.
- GPU recomendadas: no disponible; el paquete declara soporte de multiples backends (`APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN`, `CPU_SIMD`).
- Cabe en GPU de consumo: si, por el tamano de 2B en INT4 (2,5 GB), es compatible con GPUs de consumo tipicas, aunque no se confirma oficialmente.
- Opciones de despliegue: OpenVINO como runtime principal; el ecosistema Chronos v0.7.0 (`chronos-learn`, `chronos-infer`) como capa de orquestacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el enrutado `AUTO` declara `< 2 ms`; no se publican cifras de latencia de generacion ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen3.5-Chronos-2B-VLM-OpenVINO-INT4 | 2B | no disponible | Apache-2.0 | OpenVINO INT4 |
| Qwen2.5-VL-3B (referencia de la familia) | 3B | no disponible en esta ficha | Apache-2.0 | safetensors |
| Gemma 3 4B (referencia multimodal) | 4B | no disponible en esta ficha | Licencia Gemma | safetensors |

La comparativa se ofrece solo a nivel de categoria (VLM pequenos de 2-4B); no se dispone de datos de rendimiento del modelo evaluado para comparar numericamente.

## Limitaciones y advertencias

- La model card es muy escasa: no se documentan datos de entrenamiento, benchmarks, contexto ni idiomas, lo que dificulta evaluar su calidad.
- El paquete depende del ecosistema propietario Chronos (`chronos-learn==0.7.0`, `chronos-infer==0.7.0`); sin esas librerias no es directamente utilizable como modelo estandar.
- La cuantizacion INT4 puede degradar la calidad respecto a la version en precision completa, especialmente en tareas de vision y razonamiento; no se publican metricas de esa degradacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- El numero de descargas (40) y likes (0) sugiere un modelo poco validado por la comunidad.
- Licencia Apache-2.0 declarada, pero la model card remite a `NOTICE.md` y `LICENSE-weights.txt` para atribucion y licencia de pesos upstream; conviene revisarlos antes de uso comercial.
- No se especifica si el modelo soporta tool calling ni agentes, por lo que no debe asumirse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-2B-VLM-OpenVINO-INT4
- `NOTICE.md` y `LICENSE-weights.txt`: referenciados en la model card dentro del repositorio de Hugging Face.
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
