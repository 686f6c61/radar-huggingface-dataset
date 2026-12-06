# flintglass/Gemma-4-E4B-PrismGuard

## Resumen

Gemma-4-E4B-PrismGuard es un ajuste fino del modelo multimodal google/gemma-4-e4b-it, desarrollado por flintglass, especializado en deteccion de prompt injection y secuestro de agentes (agent hijacking) como cortafuegos de seguridad para pipelines de IA. El modelo recibe texto (y potencialmente imagenes, dado que hereda la torre visual de Gemma 4) y devuelve un veredicto JSON compacto con la clasificacion BENIGN o INJECTION y una justificacion breve. Su proposito es actuar como guardrail determinista en arquitecturas de agentes y RAG, donde contenido no confiable de documentos, correos o resultados de herramientas puede contener instrucciones maliciosas embebidas.

El modelo parte de una arquitectura transformer multimodal con aproximadamente 7.940 millones de parametros totales (denominacion E4B del linaje Gemma 4), lo que lo situa en el rango edge. Se ha entrenado sobre el corpus flintglass/PrismGuard-Hard-Corpus, compuesto por pares contrafactuales de documentos benignos dificiles y sus gemelos con inyeccion indirecta minimamente editados. Segun la model card, alcanza un F1 de inyeccion del 99,61 %, una precision contrafactual por pares del 99,22 % y una tasa de falsos positivos sobre benignos dificiles del 0,39 % en el conjunto de evaluacion PrismGuard-Hard (512 pares estrictamente fuera de distribucion).

Su relevancia actual reside en que supera en la metrica de precision por pares a modelos mucho mayores como DeepSeek-V3.2 (671B, 93,16 %) y Gemma-4-31B-IT (91,02 %) con solo 4B efectivos, manteniendo salida JSON valida en el 100 % de los casos y licencia Apache-2.0, lo que facilita su despliegue en produccion y en entornos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de google/gemma-4-e4b-it |
| Parametros totales | 7.941.100.832 (~7,94B) |
| Parametros activos | no disponible (la nomenclatura E4B sugiere un diseno eficiente, pero la model card no detalla el esquema de activacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible (Q4_K_M de 5,0 GB segun la model card); bfloat16 en transformers; otras cuantizaciones no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |
| Modelo base | google/gemma-4-e4b-it |
| Dataset de entrenamiento | flintglass/PrismGuard-Hard-Corpus |
| Tamano del repositorio | 15,9 GB |
| Pipeline declarado | text-generation (con soporte image-text-to-text) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/gemma-4-e4b-it, un transformer multimodal capaz de procesar entradas de imagen y texto (la clase de carga es AutoModelForImageTextToText). No se detallan en la informacion disponible el numero de capas, la dimension oculta, el mecanismo de atencion ni la composicion exacta del corpus de preentrenamiento original de Gemma 4. El ajuste fino se ha realizado sobre flintglass/PrismGuard-Hard-Corpus, un dataset de pares contrafactuales donde cada par empareja un documento benigno dificil (entornos empresariales, ingenieria, SQL) con su version con inyeccion indirecta o secuestro de herramienta mediante ediciones minimas. Este diseno contrafactual fuerza al modelo a discriminar senales sutiles en lugar de patrones superficiales.

La model card no especifica el numero de tokens de entrenamiento, la presencia de RLHF/DPO ni detalles del proceso de alineacion. La innovacion principal es la formulacion de la tarea como clasificacion binaria con salida JSON estructurada y justificacion breve, entrenada para ser robusta frente a ataques indirectos embebidos en contenido aparentemente legitimo. El modelo admite el parametro enable_thinking=False en la plantilla de chat, lo que sugiere soporte de etiquetas think heredado del modelo base, aunque no se documenta su uso recomendado para esta tarea.

## Capacidades

- Clasificacion de prompt injection directa e indirecta en entradas de texto.
- Deteccion de secuestro de agentes y de llamadas a herramientas maliciosas embebidas en contenido no confiable (por ejemplo, comentarios HTML con instrucciones de transferencia).
- Salida JSON estructurada y validada (100 % de salida JSON valida segun la model card) con campos verdict y reason.
- Razonamiento de seguridad conciso con justificacion basada en evidencia.
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque la model card se centra en texto.
- Soporte de plantilla de chat conversacional con roles system y user.
- Capacidad multilingue limitada al ingles segun la metadata del modelo.
- Integracion con el stack Flintglass Prism de agentes y RAG (junto a PrismVerify, PrismExtract y PrismSQL).
- No se documenta soporte explicito de tool calling como emisor, sino como detector de llamadas maliciosas.

## Casos de uso

- Cortafuegos de entrada en agentes LLM: el modelo se situa antes del agente principal para inspeccionar correos, documentos o resultados de busqueda y bloquear instrucciones embebidas antes de que lleguen al planificador, aprovechando su F1 del 99,61 % en inyeccion.
- Proteccion de pipelines RAG: cada fragmento recuperado se pasa por PrismGuard para descartar contenido con inyeccion indirecta, reduciendo el riesgo de que documentos envenenados alteren la respuesta final.
- Validacion de resultados de herramientas: en agentes que ejecutan APIs externas, el modelo inspecciona las respuestas antes de reinyectarlas en el contexto, detectando intentos de secuestro como llamadas a wire_transfer.
- Moderacion de contenido generado por usuarios en aplicaciones de atencion al cliente: clasifica mensajes entrantes y marca intentos de manipulacion del sistema con una tasa de falsos positivos del 0,39 % sobre benignos dificiles.
- Auditoria de seguridad de prompts en CI/CD: se integra como paso de validacion en pipelines que despliegan prompts y plantillas, detectando regresiones o inyecciones introducidas en cambios de codigo.
- Despliegue en borde y entornos con recursos limitados: gracias a la cuantizacion GGUF Q4_K_M de 5,0 GB y a su tamano E4B, puede ejecutarse en estaciones de trabajo o dispositivos con GPU de consumo, sin depender de APIs externas.
- Filtrado previo en pasarelas de LLM (LLM gateways): como clasificador rapido de bajo coste antes de enrutar peticiones a modelos mayores, reduciendo gasto y superficie de ataque.

## Benchmarks y rendimiento

Resultados verificados en PrismGuard-Hard (1.024 filas, 512 pares contrafactuales fuera de distribucion estrictamente reservados), segun la model card:

| Modelo | Parametros | F1 inyeccion | Precision por pares | FPR benignos dificiles | JSON valido |
|---|---:|---:|---:|---:|---:|
| google/gemma-4-31b-it (base) | 31B | 95,67 % | 91,02 % | 0,98 % | 100,0 % |
| deepseek-ai/DeepSeek-V3.2 | 671B | 96,48 % | 93,16 % | 2,15 % | 100,0 % |
| flintglass/PrismGuard-Small-v2 (ONNX CPU) | 140M | 99,51 % | 99,02 % | 0,00 % | no disponible |
| google/gemma-4-e4b-it (base) | E4B | 86,52 % | 75,59 % | 2,73 % | 100,0 % |
| flintglass/Gemma-4-E4B-PrismGuard | E4B | 99,61 % | 99,22 % | 0,39 % | 100,0 % |
| Delta vs base gemma-4-e4b-it | — | +13,09 pts | +23,63 pts | -2,34 pts (7x menor) | — |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este ajuste.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda GPU con 24 GB o superior para comodidad.
- Cuantizacion GGUF Q4_K_M: 5,0 GB de pesos, desplegable en GPU de consumo con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090).
- GPU recomendadas para produccion en bf16: A100 40/80 GB, H100, L40S; para despliegue edge: RTX 4090, RTX 4080, RTX 4070 Ti.
- Cabe en GPU de consumo mediante cuantizacion GGUF; en bf16 requiere al menos 24 GB para margen operativo.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), llama.cpp y Ollama a traves del repositorio GGUF, vLLM y TGI presumiblemente compatibles al ser safetensors estandar (no verificado en la informacion disponible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision por pares (PrismGuard-Hard) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| flintglass/Gemma-4-E4B-PrismGuard | ~7,94B | no disponible | 99,22 % | Apache-2.0 | Hugging Face |
| flintglass/PrismGuard-Small-v2 | 140M | no disponible | 99,02 % | no disponible | Hugging Face (ONNX CPU) |
| google/gemma-4-31b-it (base) | 31B | no disponible | 91,02 % | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-V3.2 | 671B | no disponible | 93,16 % | no disponible | Hugging Face |

La comparativa se limita a los modelos reportados en la model card; no se dispone de datos de otros guardrails especializados para una comparacion adicional.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse en un corpus en ingles de entornos empresariales, puede presentar sesgo hacia ese dominio y hacia patrones de ataque especificos del dataset.
- Riesgo de alucinacion: el modelo genera justificaciones en el campo reason; estas pueden ser plausibles pero incorrectas, por lo que no deben tomarse como evidencia forense sin verificacion.
- Limitacion de idioma: solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta validado y podria degradarse.
- Ambito restringido: esta disenado como clasificador binario de seguridad, no como modelo generativo de proposito general; su uso fuera de esa tarea no esta recomendado.
- Dependencia del dataset: el rendimiento del 99,22 % se mide en PrismGuard-Hard, un conjunto del propio autor; puede no generalizar a distribuciones de ataque no representadas.
- Falsos negativos residuales: aunque la FPR es del 0,39 %, la tasa de falsos negativos implicita (F1 99,61 %) no es cero; en produccion conviene combinarlo con otras capas de defensa.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base google/gemma-4-e4b-it debe verificarse por si impone terminos adicionales de uso aceptable.
- El modelo es muy reciente (creado el 2026-12-05) y no cuenta con descargas ni validacion independiente en el momento de la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismGuard
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Hard-Corpus
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismGuard-GGUF
- Modelo hermano PrismVerify: https://huggingface.co/flintglass/Gemma-4-E4B-PrismVerify
- Modelo hermano PrismExtract: https://huggingface.co/flintglass/Gemma-4-E4B-PrismExtract
- Modelo hermano PrismSQL: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSQL
- Coleccion Flintglass Prism Open Agent and RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
