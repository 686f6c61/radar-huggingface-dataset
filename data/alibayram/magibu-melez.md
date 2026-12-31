# alibayram/magibu-melez

## Resumen

Magibu Melez es un modelo multimodal de generacion de texto e imagen-texto a texto desarrollado por el usuario alibayram en Hugging Face. Se presenta como una arquitectura hibrida basada en Mamba-3, una familia de modelos de espacio de estados (SSM) con atencion hibrida, orientada a generacion de texto, conversacion y tool calling. El modelo esta etiquetado para los idiomas turco (tr) e ingles (en), y su nombre remite a un proyecto turco ("magibu melez", donde "melez" significa hibrido en turco).

Con 34.294.245.932 parametros totales y un tamano de repositorio de 68,6 GB, se trata de un modelo de gran escala que combina la eficiencia de los SSM con capacidades conversacionales y multimodales. Es relevante ahora porque Mamba-3 es una arquitectura reciente que compite con los transformers clasicos en eficiencia de inferencia y manejo de contextos largos, y porque el modelo incorpora tool calling y multimodalidad en un unico checkpoint bajo licencia Apache 2.0, aunque su acceso esta restringido (gated) y la documentacion publica disponible es escasa.

El modelo se distribuye en formato safetensors con codigo personalizado (`custom_code`) para transformers, lo que implica que requiere confianza en codigo remoto para su carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida basada en Mamba-3 (SSM + atencion), multimodal imagen-texto |
| Parametros totales | 34.294.245.932 (~34,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 68,6 GB) |
| Pipeline | image-text-to-text (multimodal) |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Libreria | transformers (custom_code) |

## Arquitectura y entrenamiento

Magibu Melez se describe mediante etiquetas como `mamba`, `mamba-3` y `hybrid`, lo que indica una arquitectura hibrida que combina capas de espacio de estados (Mamba-3) con mecanismos de atencion. Los modelos híbridos SSM-atencion buscan reducir el coste computacional de la atencion cuadratica clasica mientras mantienen capacidad de recuperacion de informacion en contextos largos. El modelo incluye componentes multimodales (pipeline image-text-to-text), por lo que integra un codificador de vision junto al tronco de lenguaje, aunque no se detalla el tipo de encoder visual ni la estrategia de fusion.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa. La presence de `custom_code` sugiere que la implementacion de Mamba-3 no esta integrada por defecto en transformers y se distribuye con el checkpoint. El soporte de tool calling y conversacion esta indicado en las etiquetas, pero no hay detalles sobre el formato de plantilla o el entrenamiento especifico para agentes.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Procesamiento multimodal imagen-texto a texto (pipeline image-text-to-text): el modelo acepta imagenes junto a texto como entrada.
- Soporte de tool calling / function calling (segun etiquetas del Hub).
- Capacidad de conversacion multi-turno (etiqueta `conversational`).
- Razonamiento y generacion de codigo: no hay evidencia explicita en la informacion disponible, por lo que no se puede confirmar.
- Capacidades multilingues limitadas a turco e ingles segun las etiquetas.
- Arquitectura hibrida Mamba-3 orientada a eficiencia en inferencia y contextos largos, aunque la longitud de contexto concreta no esta disponible.

## Casos de uso

- Asistente conversacional en turco: el modelo esta entrenado y etiquetado para turco e ingles, lo que permite desplegar chatbots en turco con conversaciones multi-turno, un idioma con menor cobertura en modelos open source de gran escala.
- Atencion al cliente con soporte multimodal: gracias al pipeline image-text-to-text, puede recibir capturas o fotos del cliente (por ejemplo, de un producto defectuoso) junto con texto para generar respuestas contextualizadas.
- Automatizacion con tool calling: la etiqueta de tool calling permite integrar el modelo en agentes que invocan funciones externas (consultas a bases de datos, APIs) en flujos de atencion o back-office.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, formularios o tickets escaneados combinando vision y lenguaje, en ingles o turco.
- Prototipado de agentes multi-paso: el modelo puede usarse como cerebro de agentes que planifican y ejecutan llamadas a herramientas en entornos de investigacion, sujeto a validacion empirica.
- Investigacion en arquitecturas SSM hibridas: al ser un checkpoint Mamba-3 de 34,3 mil millones de parametros, es util para estudiar el rendimiento de SSM hibridos frente a transformers en tareas de lenguaje e imagen-texto.
- Generacion de codigo y razonamiento matematico: no confirmado por la informacion disponible; solo recomendable tras evaluacion propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 34,3 mil millones de parametros en safetensors (probablemente bf16/fp16), se requieren del orden de 68 GB de VRAM solo para pesos en precision completa, mas memoria para el codificador visual y el KV cache/estado SSM. En cuantizacion int8 se estimarian ~34 GB y en int4 ~17-20 GB, aunque no se distribuyen cuantizaciones oficiales.
- GPU recomendadas: para precision completa, GPUs de 80 GB como A100 80GB o H100 80GB, o sharding multi-GPU. Para cuantizacion int4, una RTX 4090 (24 GB) podria ser insuficiente o muy justa segun el overhead del codificador visual y el contexto; GPUs de 48 GB (A6000, L40S) serian mas seguras.
- Cabe en consumer GPU: solo con cuantizacion agresiva (int4) y posiblemente con contexto reducido; no esta garantizado sin datos de cuantizacion oficiales.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por `custom_code`). No se confirma soporte en vLLM, llama.cpp, Ollama o TGI, dado que Mamba-3 hibrido con vision y codigo personalizado suele requerir integracion especifica.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Magibu Melez | ~34,3 B | no disponible | Hibrida Mamba-3 + vision | Apache 2.0 | Gated en HF |
| Modelos Mamba-3 hibridos de referencia | no disponible | no disponible | SSM hibrido | no disponible | no disponible |
| Alternativas multimodales open source de ~30-35 B | no disponible | no disponible | Transformer + vision | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa fiable con modelos concretos de la misma categoria.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Requiere `custom_code` y `trust_remote_code=True`: implica ejecutar codigo remoto no auditado por defecto en transformers, con el riesgo de seguridad asociado.
- Cobertura linguistica limitada a turco e ingles; el rendimiento en castellano no esta documentado.
- Longitud de contexto desconocida: no se puede planificar el uso en tareas de contexto largo sin medirla.
- Riesgo de alucinacion: como cualquier LLM generativo, no se han publicado evaluaciones de fiabilidad ni tasas de alucinacion.
- Sesgos conocidos: no disponibles; no hay documentacion sobre composicion del dataset ni evaluaciones de sesgo.
- Capacidades multimodales y de tool calling solo respaldadas por etiquetas del Hub, sin benchmarks ni ejemplos verificables.
- Sin cuantizaciones oficiales publicadas: el despliegue en hardware consumer requiere cuantizacion propia y validacion.
- Repositorio de 68,6 GB: coste significativo de almacenamiento y descarga.
- Uso comercial permitido por Apache 2.0, pero la ausencia de evaluaciones y documentacion tecnica desaconseja su uso en produccion sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/alibayram/magibu-melez
