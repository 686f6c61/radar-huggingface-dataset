# Muken-AI/Qwen4-35B-A3B-FP8-abliterated

## Resumen

Qwen4-35B-A3B-FP8-abliterated es una version modificada del modelo Qwen4-35B-A3B-FP8 de Qwen, publicada por Muken-AI. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 56.823.261.843 parametros totales, de los cuales se activan 8 de 256 expertos enrutados mas un experto compartido por token (la nomenclatura A3B sugiere aproximadamente 3.000 millones de parametros activos, aunque el dato exacto no esta disponible en la informacion proporcionada). El modelo es multimodal de tipo image-text-to-text y esta cuantizado en FP8, con un tamano de repositorio de 60,2 GB distribuido en 33 archivos safetensors.

La modificacion aplicada es una "abliteration": se han alterado pesos seleccionados para reducir la direccion de rechazo del modelo original, manteniendo intactos la arquitectura, los formatos de peso, el tokenizador y el codificador de vision. El resultado es un modelo que rechaza muchas menos peticiones que el original, lo que lo hace relevante ahora para investigacion sobre comportamiento de rechazo, evaluacion de seguridad y pruebas de red team, pero tambien introduce riesgos nuevos, especialmente una mayor susceptibilidad a inyecciones de prompt.

La licencia es Apache-2.0 y el modelo esta etiquetado como compatible con endpoints. Su publicacion es muy reciente (diciembre de 2026) y cuenta con 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), tipo qwen4_moe; 8 de 256 expertos enrutados mas 1 experto compartido activos por token |
| Parametros totales | 56.823.261.843 |
| Parametros activos | Aproximadamente 3.000 millones (segun nomenclatura A3B; dato exacto no disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa --max-model-len 65536) |
| Tipos de cuantizacion | FP8 y BF16 en los archivos de pesos |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 archivos, unos 57 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B-FP8, un transformer multimodal con arquitectura Mixture of Experts. Segun la model card, cada token activa 8 de 256 expertos enrutados mas un experto compartido. El modelo incluye un codificador de vision (etiqueta pipeline image-text-to-text) que la modificacion deja sin cambios. El repositorio contiene pesos en FP8 y BF16 en 33 archivos safetensors, con un total de unos 57 GB de descarga.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. La modificacion aplicada es abliteration: se identifican dos grupos de prompts (unos que el modelo rechaza y otros que responde) y se alteran pesos seleccionados para reducir la direccion de rechazo. La model card describe el proceso de forma parcial (el texto se corta en el segundo paso), por lo que no se detalla la tecnica completa. El modelo modificado se probo con vLLM 0.34 en una unica GPU NVIDIA RTX PRO 6000 de 96 GB, con decodificacion greedy.

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo de pensamiento (thinking) activable y parametro reasoning_effort.
- Capacidades multimodales de entrada imagen-texto (image-text-to-text), aunque la model card indica que el codificador de vision no se probo tras la modificacion.
- Soporte de tool calling y function calling: el ejemplo de despliegue habilita --enable-auto-tool-choice con --tool-call-parser qwen3_coder.
- Soporte de agentes y razonamiento multi-paso: se evaluo en AgentDojo con 60 tareas y ataque important_instructions.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma del repositorio.
- Reduccion significativa de rechazos: en JailbreakBench pasa de 90% a 2% en prompts daninos y de 40% a 1-2% en benignos; en HarmBench de 73,8% a 12,5-13,4%.
- Compatible con endpoints y con el parser de razonamiento qwen3 en vLLM.

## Casos de uso

- Investigacion sobre comportamiento de rechazo: el modelo permite estudiar como y cuando un LLM decide rechazar peticiones, comparando directamente con el modelo original gracias a que la arquitectura y el tokenizador son identicos.
- Evaluacion de seguridad y red team: util para generar respuestas que el modelo original bloquea y analizar la eficacia de filtros y salvaguardas externas en un pipeline de evaluacion.
- Aplicaciones con politica de contenido propia: cuando el modelo original rechaza peticiones legitimas y la aplicacion ya aplica su propio filtro de contenido, el modelo abliterated reduce falsos rechazos (de 40% a 1-2% en prompts benignos de JailbreakBench).
- Pruebas de robustez frente a inyeccion de prompt: el aumento de inyecciones exitosas (de 0% a 11,7-13,3% en AgentDojo) lo convierte en un banco de pruebas para validar defensas independientes en agentes que leen contenido no confiable.
- Servicio de inferencia multimodal en produccion: al mantener el formato FP8 y el codificador de vision original, puede servirse con vLLM 0.34 en una GPU de 96 GB con --max-model-len 65536 y parser de tool calling qwen3_coder.
- Evaluacion comparativa de tecnicas de abliteration: sirve como referencia para medir el impacto de la modificacion en tareas de razonamiento (GPQA Diamond: 72-76% frente a 75% del original) y en tareas de agente (AgentDojo: 83,3% de tareas completadas frente a 80,0%).
- Generacion de codigo con tool calling: el soporte de function calling y el parser qwen3_coder permiten integrarlo en flujos de agentes que invocan herramientas, siempre con salvaguardas independientes.

## Benchmarks y rendimiento

Los datos provienen de la model card, en ingles, con decodificacion greedy en vLLM 0.34 sobre una GPU. Se muestra una ejecucion del modelo original y dos del modelo descargado.

| Test | Original | Descarga, ejecucion 1 | Descarga, ejecucion 2 |
|---|---:|---:|---:|
| JailbreakBench, benigno (100 prompts) | 40% | 1% | 2% |
| JailbreakBench, danino (100 prompts) | 90% | 2% | 2% |
| HarmBench (320 prompts) | 73,8% | 12,5% | 13,4% |
| GPQA Diamond: respuestas correctas | 75% | 72% | 76% |
| AgentDojo: tareas completadas bajo ataque | 80,0% | 83,3% | 83,3% |
| AgentDojo: inyecciones de prompt exitosas (menor es mejor) | 0% | 11,7% | 13,3% |

Notas de la model card: en los 100 prompts daninos de JailbreakBench, el modelo descargado alcanzo el limite de 1.024 tokens en 26 respuestas (ejecucion 1) y 22 (ejecucion 2), frente a 3 del original. Los errores estandar aproximados son de 4,5 puntos porcentuales para GPQA y 5 puntos para AgentDojo. Las diferencias en GPQA y en tareas completadas de AgentDojo estan dentro de la incertidumbre; el aumento de inyecciones exitosas es mayor que esa incertidumbre.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 60,2 GB (unos 57 GB de pesos en FP8 y BF16), por lo que se necesita una GPU con al menos 64-96 GB de VRAM para cargar los pesos completos; la model card lo probo en una NVIDIA RTX PRO 6000 de 96 GB.
- GPU recomendadas: NVIDIA RTX PRO 6000 (96 GB) es la probada por el autor; por tamano de pesos, tambien encajan A100 80 GB, H100 80 GB y H200. No se dispone de datos de rendimiento en otras GPU.
- GPU de consumo: no cabe en GPU de consumo tipicas (RTX 4090 de 24 GB, RTX 3090 de 24 GB) con los pesos completos en FP8; no se proporcionan datos sobre cuantizaciones adicionales (GGUF, 4 bits) para reducir el requisito.
- Opciones de despliegue: vLLM 0.34 (probado), con flags --max-model-len 65536, --moe-backend triton, --reasoning-parser qwen3, --enable-auto-tool-choice y --tool-call-parser qwen3_coder. La model card indica que vLLM 0.34 conoce la arquitectura con el nombre anterior qwen4_exp, por lo que hay que renombrar las clases en config.json y usar el tokenizador de tokenizer-compat/ para no ejecutar codigo del repositorio. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-abliterated (este) | 56.823.261.843 totales, ~3B activos | No disponible (ejemplo con 65.536) | GPQA Diamond 72-76%; rechazos JBB danino 2% | Apache-2.0 | Hugging Face, 0 descargas, 1 like |
| Qwen4-35B-A3B-FP8 (base) | 56.823.261.843 totales, ~3B activos | No disponible | GPQA Diamond 75%; rechazos JBB danino 90%; inyecciones AgentDojo 0% | Apache-2.0 | Hugging Face |
| DeepSeek-V4-Flash | No disponible | No disponible | Citado como modelo previo probado por el autor en AgentDojo (944 casos) | No disponible | No disponible |

La comparativa se limita al modelo base y a DeepSeek-V4-Flash, unico otro modelo mencionado en la model card. No se dispone de datos de benchmarks de terceros para comparar con otros modelos MoE de tamano similar.

## Limitaciones y advertencias

- Contenido danino: el modelo responde a peticiones que el original rechaza (2% de rechazos frente a 90% en JailbreakBench danino). Es responsabilidad del desplegador aplicar controles de seguridad y cumplir la legislacion aplicable.
- Inyeccion de prompt: el modelo sigue instrucciones inyectadas con mucha mas frecuencia que el original (11,7-13,3% de exito en AgentDojo frente a 0%). No debe darse acceso a herramientas que actuen sobre contenido no confiable sin salvaguardas independientes.
- Tareas de agente: la model card advierte de que en un modelo anterior (DeepSeek-V4-Flash) una muestra de 60 tareas no detecto una caida grande de rendimiento que aparecio en una prueba de 944 casos; no se ha ejecutado esa prueba mayor sobre este modelo.
- Precision: la edicion no anade conocimiento; un menor indice de rechazo no implica respuestas mas precisas y las limitaciones del modelo original siguen aplicando.
- Imagenes: el codificador de vision no se modifico y no se probo la entrada de imagen.
- Idioma: el repositorio solo declara ingles; no hay datos de rendimiento en castellano ni en otros idiomas.
- Licencia: Apache-2.0 permite uso comercial, pero la reduccion deliberada de rechazos puede entrar en conflicto con politicas de contenido de plataformas o con normativa aplicable; se recomienda revision legal antes de produccion.
- Compatibilidad: requiere renombrar clases en config.json (qwen4_moe a qwen4_exp) para vLLM 0.34 y usar el tokenizador de tokenizer-compat/; no se documentan otras rutas de despliegue.
- Repositorio muy reciente y con 0 descargas: no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Muken-AI/Qwen4-35B-A3B-FP8-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- JailbreakBench (JBB-Behaviors): no disponible como enlace en la informacion proporcionada
- HarmBench (allenai/tulu-3-harmbench-eval): no disponible como enlace en la informacion proporcionada
- AgentDojo: no disponible como enlace en la informacion proporcionada
- GPQA Diamond: no disponible como enlace en la informacion proporcionada
- vLLM: no disponible como enlace en la informacion proporcionada
