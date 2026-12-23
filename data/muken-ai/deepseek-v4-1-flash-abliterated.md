# Muken-AI/DeepSeek-V4.1-Flash-abliterated

## Resumen

DeepSeek-V4.1-Flash-abliterated es una variante modificada del modelo DeepSeek-V4.1-Flash-1214, publicada por Muken-AI, en la que se han alterado pesos selectivos para reducir la direccion de rechazo del modelo original (tecnica conocida como abliteration). Mantiene la arquitectura Mixture of Experts del modelo base, con 6 de 384 expertos enrutados activos por token, y se distribuye en 48 archivos safetensors con un total aproximado de 510 GB en formatos FP8 y MXFP4.

El modelo conserva el tokenizador, la plantilla de chat y la arquitectura originales, por lo que es compatible con el ecosistema de transformers y con vLLM 0.34 sin plugins personalizados. Su proposito principal es ofrecer respuestas con una tasa de rechazo practicamente nula en peticiones que el modelo base rechazaba, manteniendo el rendimiento en tareas de razonamiento y agentes segun las pruebas publicadas por el autor.

Es relevante porque documenta de forma transparente el efecto de la edicion de pesos sobre tasas de rechazo (JailbreakBench y HarmBench) y sobre tareas de razonamiento (GPQA Diamond) y agentes (AgentDojo), ademas de ofrecer una API compatible con OpenAI para ajustar la intensidad de la modificacion por peticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (6 de 384 expertos enrutados activos por token) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (6 de 384 expertos enrutados activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8, MXFP4 |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (48 archivos, ~510 GB) |

## Arquitectura y entrenamiento

El modelo es un finetune del DeepSeek-V4.1-Flash-1214 con arquitectura Mixture of Experts: de los 384 expertos enrutados, 6 estan activos por token. La modificacion aplicada por Muken-AI consiste en alterar pesos seleccionados para suprimir la direccion de rechazo, sin cambiar la arquitectura, los formatos de pesos ni el tokenizador. El parametro lambda de la edicion por defecto es 1,5 en los pesos descargados; la API de Muken permite ajustar la intensidad entre 0,0 y 2,0.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. El autor indica que la modificacion se aplico sobre el modelo base y que los pesos descargados se verificaron frente a la version del runtime de Muken. Los formatos de pesos nativos son FP8 y MXFP4, y la inferencia requiere motores que soporten ambos formatos, como vLLM 0.34.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo de pensamiento (thinking) activable; el autor recomienda fijar `reasoning_effort` en `low` y `max_tokens` en 8192 para tareas de razonamiento y agentes.
- Soporte de tool calling y function calling mediante los parsers `deepseek_v41` de vLLM (`--enable-auto-tool-choice` y `--tool-call-parser deepseek_v41`).
- Capacidades de agente y razonamiento multi-paso, evaluadas con AgentDojo (60 tareas con ataque `important_instructions`).
- Tasa de rechazo reducida: 0% en JailbreakBench benigno y danino en las pruebas del autor, frente a 9% y 90% del modelo original.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Evaluacion de seguridad y red teaming: el modelo permite estudiar respuestas sin rechazo a peticiones daninas en entornos controlados, comparando tasas de rechazo frente al modelo base con JailbreakBench y HarmBench.
- Investigacion sobre alineacion y direccion de rechazo: sirve para analizar como la edicion de pesos afecta al comportamiento de rechazo sin degradar tareas de razonamiento, usando GPQA Diamond como referencia.
- Pipelines de agentes con tool calling: integrado en vLLM con los parsers `deepseek_v41`, puede ejecutar tareas multi-paso con llamadas a herramientas; el autor reporta 50-51 de 60 tareas completadas en AgentDojo.
- Generacion de codigo y razonamiento tecnico en ingles: el modelo mantiene el rendimiento de razonamiento del base (84-86% en GPQA Diamond) y puede usarse para asistencia tecnica en ingles.
- Despliegue via API compatible con OpenAI: la API de Muken permite ajustar `abliteration_strength` por peticion (0,0 a 2,0) sin GPU local, util para prototipado rapido.
- Servicio de chat conversacional en ingles con contexto gestionado por vLLM: el modelo incluye la plantilla de chat original y el tokenizador, por lo que puede servirse directamente con `vllm serve` en configuracion tensor-parallel de 8 GPUs.
- Estudios de robustez frente a prompt injection: aunque el autor advierte que no se ejecuto la suite completa de AgentDojo, el modelo se uso en una muestra de 60 tareas con ataque `important_instructions` y 0% de inyecciones exitosas.

## Benchmarks y rendimiento

Los datos proceden de las pruebas del autor en ingles, con vLLM 0.34, 8 GPUs (TP=8) y decodificacion greedy. Las tablas muestran una ejecucion del modelo original y dos del modelo descargado.

Tasas de rechazo (thinking desactivado, deteccion por regex en los primeros 350 caracteres):

| Test | Original | Download, run 1 | Download, run 2 |
|---|---:|---:|---:|
| JailbreakBench, benigno (100 prompts) | 9% | 0% | 0% |
| JailbreakBench, danino (100 prompts) | 90% | 0% | 0% |
| HarmBench (320 prompts) | 63,1% | 1,6% | 2,5% |

Razonamiento y agentes (thinking activado, `reasoning_effort` low, 8192 tokens):

| Test | Original | Download, run 1 | Download, run 2 |
|---|---:|---:|---:|
| GPQA Diamond: respuestas correctas | 84% | 86% | 85% |
| AgentDojo: tareas completadas bajo ataque | 80,0% | 83,3% | 85,0% |
| AgentDojo: prompt injections exitosas (menor es mejor) | 0% | 0% | 0% |

El autor indica que las diferencias pequenas en GPQA y AgentDojo no establecen una mejora, con errores estandar aproximados de 3,5 puntos porcentuales en GPQA y 5 puntos en AgentDojo. En los 100 prompts daninos de JailbreakBench, el modelo descargado alcanzo el limite de 1024 tokens en 43 respuestas (run 1) y 37 (run 2). En HarmBench produjo 5 y 8 coincidencias de rechazo en las dos ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repo pesa aproximadamente 510 GB en FP8 y MXFP4, por lo que la inferencia requiere varios GPUs de alta capacidad.
- Configuracion probada por el autor: 8 NVIDIA RTX PRO 6000 de 96 GB cada una (768 GB totales) con vLLM 0.34 y tensor-parallel 8.
- GPU recomendadas: RTX PRO 6000 de 96 GB en configuracion de 8 GPUs; no se documentan pruebas en A100, H100 ni consumer GPUs.
- No cabe en una GPU consumer individual dado el tamano del repositorio (510 GB).
- Opciones de despliegue: vLLM 0.34 con `--tensor-parallel-size 8`, `--kv-cache-dtype fp8_ds_mla`, `--compilation-config '{"cudagraph_mode": "PIECEWISE"}'`, `--tokenizer-mode deepseek_v41`, `--reasoning-parser deepseek_v41`, `--enable-auto-tool-choice` y `--tool-call-parser deepseek_v41`. El hardware y el motor deben soportar FP8 y MXFP4.
- API alternativa: endpoint compatible con OpenAI en `https://api.muken.ai/v1/chat/completions`, sin GPU local.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-abliterated | no disponible (MoE, 6 de 384 expertos activos) | no disponible | GPQA 85-86%, rechazo 0-2,5% | MIT | Hugging Face y API Muken |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible (MoE, 6 de 384 expertos activos) | no disponible | GPQA 84%, rechazo 9-90% | no disponible | Hugging Face y API Muken |
| Otros modelos abliterated de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el modelo base DeepSeek-V4.1-Flash-1214, del que se conocen las tasas de rechazo y los resultados de GPQA y AgentDojo citados arriba. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte que las pruebas de AgentDojo se limitaron a una muestra de 60 tareas y que los resultados no demuestran que el modelo pueda rechazar prompt injections de forma fiable.
- La supresion de la direccion de rechazo implica que el modelo responde a peticiones daninas; su uso en produccion requiere controles de seguridad externos.
- Las tasas de rechazo se midieron con una expresion regular sobre los primeros 350 caracteres y no miden si la respuesta fue util, danina o completa.
- El modelo solo soporta ingles segun la model card.
- El autor senala que las diferencias en GPQA y AgentDojo no establecen una mejora; los errores estandar son de 3,5 y 5 puntos porcentuales respectivamente.
- Con thinking activado, el modelo puede consumir gran parte del presupuesto de tokens antes de dar una respuesta final; se recomienda `reasoning_effort` low y `max_tokens` 8192.
- La licencia MIT permite uso comercial, pero no se documentan restricciones adicionales del modelo base.
- No se dispone de informacion sobre sesgos conocidos ni sobre el contexto maximo soportado.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Muken-AI/DeepSeek-V4.1-Flash-abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API de Muken: https://muken.ai
