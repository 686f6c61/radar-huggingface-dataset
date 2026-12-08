# AlisherAmirbek/Qwen3.6-35B-A3B-heretic-lora

## Resumen

Qwen3.6-35B-A3B-heretic-lora es un adaptador LoRA de tipo SFT (supervised fine-tuning) publicado por el usuario AlisherAmirbek sobre el modelo base llmfan46/Qwen3.6-35B-A3B-uncensored-heretic, que a su vez deriva de la familia Qwen3.6 con arquitectura MoE (35B parametros totales, 3B activos segun la nomenclatura del nombre). El adaptador no es un modelo generalista: es un componente especializado de enrutamiento y extraccion de senales para un asistente conversacional concreto (denominado "HOT LLM" en la model card), encargado de decidir rutas de herramientas, extraer filtros de busqueda, geolocalizacion y senales de perfil de usuario.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigacion interna de un pipeline propietario, no de un modelo listo para uso general. El adaptador se entrena desde cero sobre el modelo base (sin inicializar desde un adaptador de dialogo previo), con 22.091 muestras de entrenamiento y 5.010 de evaluacion, y se exporta ya convertido para vLLM como LoRA MoE 3D con 80 tensores de expertos y rango 16.

El punto de interes tecnico esta en el formato de exportacion: pesos ya convertidos por `scripts/training/convert_unsloth_moe_lora_for_vllm.py`, con 256 expertos y checksums documentados en `vllm_conversion.json`. Esto lo convierte en un ejemplo practico de como servir un adaptador LoRA sobre un MoE en vLLM 0.26.0 sin reconversion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer; adaptador LoRA (QLoRA) sobre modelo base Qwen3.6-35B-A3B |
| Parametros totales | 35B en el modelo base; el adaptador LoRA es de rango 16 (parametros del adaptador no disponibles) |
| Parametros activos | 3B en el modelo base (segun nomenclatura A3B) |
| Longitud de contexto | 20.480 tokens (longitud maxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | Base cargado en 4-bit para entrenamiento (QLoRA); pesos del adaptador en safetensors; cuantizaciones adicionales no disponibles |
| Idiomas soportados | 6 idiomas en los datos de entrenamiento de la nueva ruta (no se especifican cuales); idiomas del modelo base no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), exportado para vLLM como LoRA MoE 3D (`is_3d_lora_weight=true`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base MoE de la familia Qwen3.6 (35B totales, 3B activos), cargado en 4-bit durante el entrenamiento. El fine-tuning es QLoRA con rango 16, alpha 32, dropout 0 y longitud maxima de secuencia de 20.480 tokens. Se entrenaron dos epocas con 1.382 pasos de optimizador, batch efectivo de 32 (8 x 4) y una perdida de entrenamiento final de 0,0597. El adaptador se entrena desde cero, sin inicializar desde un adaptador de dialogo ni desde un adaptador especializado anterior.

Los datos provienen del merge request 229 del proyecto hot-llm (commit `3443265e`, rama `HCPT-2093-hotcom-results`). El conjunto consta de 22.091 muestras de entrenamiento y 5.010 de evaluacion held-out. La innovacion tecnica destacable no esta en el entrenamiento sino en el empaquetado: el export ya esta convertido para vLLM con 80 tensores LoRA-B de expertos sobre 256 expertos, con checksums en `vllm_conversion.json`, y debe cargarse como LoRA MoE 3D. La model card advierte explicitamente de no reconvertir el export.

## Capacidades

- Enrutamiento de herramientas (tool selection) a nivel de ruta raiz: decide entre rutas como `hotcom_results`, `hotcom_lookup`, `internal_memory`, `porn_search` o `none`.
- Seleccion, comparacion y consulta sobre tarjetas de resultados de una busqueda previa almacenada en el contexto del agente (ruta `hotcom_results`).
- Extraccion de filtros de busqueda: palabras de tipo en cualquier idioma y numeros de cinco digitos interpretados como numero de portal antes de un nombre de calle.
- Extraccion de geolocalizacion: fragmentos de telefono, multiples numeros, calles sin numero de portal y expresiones del tipo "cerca de una calle".
- Extraccion de senales de perfil de usuario con una unica escala de confianza; el campo `primary_intent` se elimina y `seeking` se emite desde el chat.
- Diferenciacion entre reacciones, numeros de telefono y definiciones para no enrutar erroneamente a `hotcom_results`.
- Capacidades generales de generacion de texto y conversacion heredadas del modelo base (no evaluadas en esta ficha).

## Casos de uso

- Enrutamiento de intenciones en un asistente de busqueda: el adaptador decide si una consulta debe ir a busqueda, a consulta de resultados previos, a memoria interna o a ninguna accion, usando el contexto del agente para saber si existe un pool de resultados almacenado.
- Extraccion estructurada de filtros: en un pipeline de busqueda, el adaptador normaliza lenguaje natural a campos `type` y numero de portal, lo que permite construir consultas indexadas sin postprocesado heuristico.
- Geocodificacion asistida: a partir de fragmentos como "calle Mayor sin numero" o "cerca de Gran Via", el adaptador emite la senal de geolocalizacion para que el backend resuelva la coordenada.
- Perfilado de usuario en conversacion: extraccion de senales de perfil con escala de confianza unica para personalizar respuestas o recomendaciones en un asistente conversacional.
- Serving de un MoE con LoRA en produccion: el export ya convertido para vLLM 0.26.0 sirve como referencia para desplegar adaptadores LoRA sobre modelos MoE sin reconversion, cargandolo con `is_3d_lora_weight=true`.
- Evaluacion de calidad de enrutamiento: el conjunto held-out de 5.010 muestras y las metricas por tarea permiten medir regresiones al cambiar prompts de sistema o el modelo de decision raiz.
- Investigacion sobre desbloqueo de modelos ("uncensored"/"heretic"): el modelo base y este adaptador sirven para estudiar como el fine-tuning especializado afecta a la alineacion de seguridad, aunque con las cautelas de la seccion de limitaciones.

## Benchmarks y rendimiento

Resultados de evaluacion offline sobre 5.010 muestras held-out, con vLLM 0.26.0 y el tokenizer y chat template proporcionados. Coincidencia estricta de objetivo: 4.449 / 5.010 (88,80%).

| Tarea | Resultado |
|---|---|
| Seleccion de herramienta raiz (estricta) | 1.834 / 2.332 |
| Filtros de busqueda | 782 / 818 |
| Geolocalizacion | 894 / 911 |
| Senales de perfil | 939 / 949 |
| `hotcom_results` (positivos held-out) | 39 / 39 |
| `hotcom_results` (falsos positivos en otras muestras raiz) | 2 |
| Objetivos `hotcom_lookup` | 53 / 62 |

Comparacion con la release anterior `02eea8e5`: 4.384 / 4.930 (88,92%) sobre su propio conjunto held-out, que no es directamente comparable porque los conjuntos difieren (nuevas filas y prompt de perfilado reescrito). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El modelo base es de 35B parametros totales con 3B activos; en 4-bit el base ronda los 18-20 GB, pero esta cifra es una estimacion, no un dato publicado.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del base, un despliegue en 4-bit requeriria al menos una GPU de 24 GB para el base mas overhead del adaptador y cache KV; para contexto completo de 20.480 tokens se recomienda A100 40/80 GB o H100.
- Cabe en GPU consumer: probablemente en RTX 3090/4090 (24 GB) con cuantizacion 4-bit y contexto reducido, pero no confirmado por el autor.
- Opciones de despliegue: vLLM 0.26.0 es el unico soportado oficialmente segun la model card, cargando el adaptador como LoRA MoE 3D (`is_3d_lora_weight=true`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-heretic-lora (este) | 35B totales / 3B activos + LoRA r16 | 20.480 | no disponible | Hugging Face, 102 descargas | Adaptador especializado de enrutamiento |
| llmfan46/Qwen3.6-35B-A3B-uncensored-heretic (base) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face | Modelo base sin adaptador |
| Release `02eea8e5` (mismo proyecto) | 35B totales / 3B activos + LoRA r16 | 20.480 | no disponible | interna | Version anterior, 88,92% en su held-out |

No se dispone de datos de benchmarks estandar ni de modelos comparables de proposito general en la informacion proporcionada.

## Limitaciones y advertencias

- Nombres desnudos: un nombre de modelo o local enviado solo, sin verbo como "find" o "who is", se enruta a `porn_search` o a busqueda de locales en las 3 muestras held-out probadas.
- Dependencia del enrutador raiz: el modelo de decision raiz que se use junto al adaptador no conoce la ruta `hotcom_results`, por lo que el codigo de serving debe alinearse con el merge request 229.
- Evaluacion solo offline: el comportamiento en aplicacion en vivo no se ha evaluado para esta release.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribucion; el modelo base es "uncensored"/"heretic", lo que anade riesgo legal y de reputacion en produccion.
- Riesgo de alucinacion y sesgos: no documentados por el autor; al ser un adaptador de extraccion y enrutamiento, los errores se manifiestan como rutas incorrectas o campos mal extraidos, no como texto libre.
- Idiomas: solo se indica que hay 6 idiomas en las nuevas filas de la ruta `hotcom_results`; el resto de cobertura linguistica no esta documentada.
- Naturaleza del artefacto: es un adaptador LoRA, no un modelo autonomo; requiere el base y, para vLLM, el export ya convertido. No debe reconvertirse.
- Sin garantias de mantenimiento: 0 likes y 102 descargas sugieren un artefacto de investigacion interna, no un proyecto con soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/AlisherAmirbek/Qwen3.6-35B-A3B-heretic-lora
- Modelo base: https://huggingface.co/llmfan46/Qwen3.6-35B-A3B-uncensored-heretic
- Repositorio del proyecto hot-llm (referenciado, URL no disponible)
- Merge request 229 del proyecto hot-llm (referenciado, URL no disponible)
- Script de conversion: `scripts/training/convert_unsloth_moe_lora_for_vllm.py` (ruta interna, URL no disponible)
