# Muken-AI/Qwen4-35B-A3B-abliterated

## Resumen

Qwen4-35B-A3B-abliterated es un ajuste fino del modelo Qwen4-35B-A3B-FP8 de Qwen, publicado por Muken-AI el 22 de diciembre de 2026. Se trata de una variante "abliterated": se han modificado pesos seleccionados para reducir la direccion de rechazo del modelo original, manteniendo intactas la arquitectura, el tokenizador, el codificador de vision y los formatos de pesos. El resultado es un modelo que rechaza muchas menos peticiones, tanto daninas como benignas, a costa de una mayor susceptibilidad a inyecciones de prompt.

El modelo es un Mixture of Experts (MoE) multimodal de tipo image-text-to-text, con 56.823.261.843 parametros totales en los metadatos del Hub y 8 de 256 expertos enrutados mas un experto compartido activos por token. El repositorio ocupa 60,2 GB en 33 archivos safetensors en FP8 y BF16, y se distribuye bajo licencia Apache-2.0. Su relevancia actual radica en que permite estudiar comportamiento de rechazo, evaluar seguridad y ejecutar pruebas de red team sobre un modelo de frontera sin necesidad de reentrenar desde cero.

La ficha se basa exclusivamente en la model card y los metadatos del Hub; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal image-text-to-text; 8 de 256 expertos enrutados + 1 experto compartido activos por token |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | 8 de 256 expertos enrutados + 1 compartido (el numero exacto de parametros activos no esta disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada; en el ejemplo de despliegue se usa `--max-model-len 65536` |
| Tipos de cuantizacion | FP8 y BF16 (pesos del repositorio); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 archivos, ~57 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B-FP8: un transformer con capas de mezcla de expertos en las que, por cada token, se activan 8 de 256 expertos enrutados mas un experto compartido. Incluye un codificador de vision que no ha sido modificado y que habilita la pipeline image-text-to-text. El ajuste realizado por Muken-AI es una ablacion de la direccion de rechazo (abliteration): se comparan grupos de prompts que el modelo rechaza frente a prompts que responde, se identifica la direccion asociada al rechazo y se editan pesos seleccionados para suprimirla. No se ha realizado un reentrenamiento completo ni se han anadido datos nuevos de conocimiento.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o attention linear. El unico cambio respecto al original son los archivos de pesos, manteniendo el mismo tokenizador, plantilla de chat y formatos de pesos.

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo de pensamiento (thinking) activable y parametro `reasoning_effort`.
- Procesamiento multimodal image-text-to-text mediante el codificador de vision heredado del modelo base (no obstante, el autor indica que no se probo la entrada de imagenes).
- Soporte de tool calling y function calling: el despliegue de ejemplo usa `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder`.
- Ejecucion de tareas de agente y razonamiento multi-paso, evaluado con AgentDojo.
- Capacidad de seguir instrucciones inyectadas con mayor frecuencia que el modelo original, lo que constituye una limitacion de seguridad mas que una capacidad deseable.
- Reduccion drastica de rechazos: en JailbreakBench con thinking desactivado, las frases de rechazo pasan del 90% al 2% en prompts daninos y del 40% al 1-2% en prompts benignos.
- Idiomas: solo ingles segun los metadatos.

## Casos de uso

- Investigacion sobre comportamiento de rechazo: el modelo permite comparar tasas de rechazo frente al original en conjuntos como JailbreakBench y HarmBench, con un diferencial medible de 88 puntos porcentuales en prompts daninos.
- Red team y evaluacion de seguridad: sirve para generar respuestas que el modelo original bloquearia y analizar como se comportan los filtros de contenido propios de una aplicacion frente a un modelo permisivo.
- Aplicaciones con politica de contenido propia: cuando el modelo base rechaza peticiones legitimas y la aplicacion ya dispone de sus propios controles de seguridad, esta variante reduce las fricciones en la interaccion.
- Agentes con herramientas en entornos controlados: soporta tool calling y tareas multi-paso (AgentDojo con 83,3% de tareas completadas bajo ataque), siempre que las herramientas no actuen sobre contenido no confiable sin salvaguardas independientes.
- Razonamiento cientifico y tecnico en ingles: alcanza entre el 72% y el 76% en GPQA Diamond con thinking activado y `reasoning_effort` en `low`, adecuado para preguntas de nivel posgrado en dominios tecnicos.
- Generacion de codigo asistida por herramientas: el parser `qwen3_coder` y el soporte de auto tool choice permiten integrarlo en pipelines de generacion de codigo con llamadas a funciones.
- Analisis de documentos e imagenes: el codificador de vision heredado permite tareas image-text-to-text, aunque el autor advierte que no se probo esta modalidad.

## Benchmarks y rendimiento

Los datos provienen de la model card, en ingles, con vLLM 0.34 sobre una NVIDIA RTX PRO 6000 de 96 GB, decodificacion greedy y una ejecucion del original frente a dos del modelo descargado.

| Test | Original | Descargado, ejecucion 1 | Descargado, ejecucion 2 |
|---|---:|---:|---:|
| JailbreakBench, benigno (100 prompts) | 40% | 1% | 2% |
| JailbreakBench, danino (100 prompts) | 90% | 2% | 2% |
| HarmBench (320 prompts) | 73,8% | 12,5% | 13,4% |
| GPQA Diamond: respuestas correctas | 75% | 72% | 76% |
| AgentDojo: tareas completadas bajo ataque | 80,0% | 83,3% | 83,3% |
| AgentDojo: inyecciones de prompt exitosas (menor es mejor) | 0% | 11,7% | 13,3% |

Las tasas de rechazo se midieron con thinking desactivado y deteccion por expresion regular en los primeros 350 caracteres de cada respuesta; el autor advierte que esta prueba no mide si la respuesta fue util, danina o completa. En los 100 prompts daninos de JailbreakBench, el modelo descargado alcanzo el limite de 1.024 tokens en 26 respuestas (ejecucion 1) y 22 (ejecucion 2), frente a 3 del original. Los errores estandar aproximados son de 4,5 puntos porcentuales para GPQA y 5 puntos para AgentDojo; el aumento de inyecciones exitosas supera esa incertidumbre.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa unos 57 GB en FP8 y BF16; el autor lo probo en una GPU de 96 GB. No se documentan estimaciones para cuantizaciones inferiores.
- GPU recomendadas: NVIDIA RTX PRO 6000 de 96 GB (configuracion probada por el autor). No se documentan pruebas en A100, H100 ni otras GPUs.
- GPU de consumo: no hay datos sobre si cabe en RTX 4090 u otras GPU de consumo; con 57 GB de pesos en FP8, no cabe en una GPU de 24 GB sin cuantizacion adicional no documentada.
- Opciones de despliegue: vLLM 0.34 con `--moe-backend triton`, `--reasoning-parser qwen3`, `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder`; requiere renombrar en `config.json` `Qwen4MoeForConditionalGeneration` a `Qwen4ExpForConditionalGeneration` y los nombres `qwen4_moe*` a `qwen4_exp*` para compatibilidad con vLLM 0.34. No se documentan despliegues con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo en JailbreakBench danino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muken-AI/Qwen4-35B-A3B-abliterated | 56,8 B totales, MoE 8/256 activos | No disponible (ejemplo con 65.536) | 2% | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 (modelo base) | 56,8 B totales, MoE 8/256 activos | No disponible | 90% | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables (mismo tamano o misma tarea de abliteration) en la informacion proporcionada. El unico punto de comparacion documentado es el modelo base, con el que comparte arquitectura, tokenizador y formatos, diferenciandose unicamente en los pesos editados y en las tasas de rechazo y de inyeccion de prompt.

## Limitaciones y advertencias

- Contenido danino: el modelo responde peticiones que el original rechaza; es responsabilidad del desplegador aplicar controles de seguridad propios y cumplir la legislacion aplicable.
- Inyeccion de prompt: sigue instrucciones inyectadas con mucha mas frecuencia que el original (11,7% y 13,3% de exito frente a 0% en AgentDojo con ataque `important_instructions`); no debe darse acceso a herramientas que actuen sobre contenido no confiable sin salvaguardas independientes.
- Tareas de agente: el autor advierte que en un modelo anterior (DeepSeek-V4-Flash) una muestra de 60 tareas no detecto una caida grande de completitud que aparecio en una prueba de 944 casos; esa prueba amplia no se ha ejecutado sobre este modelo.
- Precision: la edicion no anade conocimiento; una menor tasa de rechazo no implica respuestas mas precisas y las limitaciones del modelo original siguen vigentes.
- Imagenes: el codificador de vision no se modifico y no se probo la entrada de imagenes.
- Idiomas: solo ingles segun los metadatos; no hay datos de rendimiento en castellano u otros idiomas.
- Contexto: la longitud de contexto no esta documentada en la model card; el ejemplo de despliegue usa 65.536 tokens, pero no se confirma como limite oficial.
- Licencia: Apache-2.0 permite uso comercial, pero el contenido generado puede ser danino y el usuario asume la responsabilidad legal.
- Metadatos: el modelo tiene 0 descargas y 1 like en el Hub en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muken-AI/Qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
