# blueandhack/Qwen4-35B-A3B-abliterated-hgn

## Resumen

Qwen4-35B-A3B-abliterated-hgn es una versión "abliterated" (sin la dirección de rechazo en los pesos) del modelo Qwen4-35B-A3B de Alibaba Qwen, reempaquetada en el formato propietario `.hgn` del motor de inferencia halogen, diseñado específicamente para hardware AMD Strix Halo (gfx1151) con ROCm. El modelo base es un transformer de arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos, y esta variante conserva la torre de visión y la cabeza de borrador para decodificación especulativa del build original de Peonist.

La relevancia de esta ficha es doble: por un lado documenta un caso de fine-tuning por abliteración (eliminación de la dirección de rechazo mediante una LoRA de rango 2 aplicada sobre los pesos BF16 oficiales), y por otro ilustra un ecosistema de inferencia alternativo al de transformers/vLLM/llama.cpp, atado a un formato y a un motor concretos. Los pesos `.hgn` no cargan en ninguna herramienta estándar, lo que limita enormemente su portabilidad.

El modelo fue creado el 10 de diciembre de 2026 por el usuario blueandhack, cuenta con 0 descargas y 0 likes en el momento de redactar esta ficha, y se distribuye bajo licencia Apache-2.0 heredada del modelo base. No es un build oficial ni está respaldado por Qwen, SC117 ni Peonist.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención lineal, torre de visión y cabeza de borrador para decodificación especulativa |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 1.048.576 tokens (1M, configurable vía `HALOGEN_CTX`) |
| Tipos de cuantizacion | 4 bits por peso (formato HT propietario de halogen); no se ofrecen otras cuantizaciones en este repo |
| Idiomas soportados | no disponible (la model card no los detalla) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.hgn` (checkpoint HT 4-bit), `.hgn` para tabla n-gram, cabeza de borrador y torre de visión; tokenizer de Qwen sin modificar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos por token, con atención lineal en parte de sus capas y una torre de visión que lo habilita para tareas image-text-to-text. Esta variante abliterated se construyó en tres pasos documentados por el autor: primero se fusionó la LoRA de rango 2 publicada por SC117 (78 tensores en las capas 8 a 33, incluyendo proyecciones de salida de atención y atención lineal, y proyecciones down de expertos compartidos y enrutados) sobre los pesos BF16 oficiales de Qwen en fp32 y redondeo posterior a BF16, con una verificación de que el 99% de los valores coinciden con los tensores de precisión completa de SC117; segundo, se codificaron los pesos fusionados con `halogen quant` 0.22.4, detectando 109 tensores cambiados (78 de la edición y 31 de actualizaciones posteriores de capas MTP de Qwen) y calibrando sobre 308.000 tokens de escritura técnica y transcripciones de chat, en 93 minutos sobre un Strix Halo; tercero, se pasó `halogen verify` con comprobaciones estáticas de contenedor, familia, vinculación al base y tarjeta.

La abliteración no es reentrenamiento: elimina la dirección de rechazo de los pesos, de modo que el modelo responde a peticiones que el original rechaza. La innovación técnica destacable no está en el modelo en sí sino en el runtime: halogen incorpora una tabla de búsqueda n-gram leída en la capa 1 (obligatoria), una cabeza de borrador para decodificación especulativa y una torre de visión, todo en formato `.hgn`. La calibración de cuantización se hizo sobre un corpus específico (escritura técnica y chat), lo que puede sesgar la fidelidad de la cuantización hacia ese tipo de texto.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (thinking) activable por petición mediante `"enable_thinking": true`, desactivado por defecto en este build.
- Generación y edición de código, incluyendo edición de ficheros completos (el autor reporta 243 tok/s con salida exacta en una tarea de edición de fichero entero, con la tabla de búsqueda n-gram en funcionamiento).
- Comprensión de imágenes (pipeline image-text-to-text) gracias a la torre de visión de Peonist, que la abliteración no modifica.
- Procesamiento de documentos largos: contexto de hasta 1M tokens configurable, con velocidades de lectura de prompt de 3.330 tok/s para 8k tokens y 3.750 tok/s para 17k tokens según las pruebas del autor.
- API compatible con OpenAI en el puerto 8731, lo que facilita la integración con clientes existentes.
- Decodificación especulativa mediante cabeza de borrador, que acelera la generación.
- No se documenta soporte explícito de tool calling o function calling en la información disponible; no disponible.
- Capacidades multilingües: no disponible (la model card no detalla idiomas).

## Casos de uso

- Edición de código sobre ficheros completos: el modelo puede reescribir un fichero entero manteniendo coherencia, con la tabla n-gram acelerando la salida (243 tok/s reportados) y contexto suficiente para incluir el fichero completo más instrucciones; adecuado para tareas de refactorización asistida en local sobre hardware Strix Halo.
- Análisis de documentos largos: con 1M tokens de contexto configurable y velocidades de prefill de 3.330-3.750 tok/s en prompts de 8k-17k tokens, permite resumir o extraer información de informes extensos, contratos o bases de código sin trocear.
- Procesamiento de imágenes con texto asociado: la torre de visión permite describir capturas, extraer texto de imágenes o responder preguntas sobre diagramas, integrándose en flujos de digitalización documental.
- Asistente de escritura técnica en local: el modelo fue calibrado sobre escritura técnica y transcripciones de chat, por lo que es adecuado para generar documentación, borradores de artículos o respuestas de chat en un entorno sin conexión.
- Despliegue en estación de trabajo AMD Strix Halo: al ejecutarse en un Ryzen AI Max+ 395 con 128 GB de memoria unificada a ~100 tok/s de decodificación, sirve para prototipado y uso personal de un modelo de 35B sin GPU dedicada.
- Investigación sobre abliteración: al conservar la estructura del base y documentar el proceso de fusión de la LoRA, sirve como caso de estudio reproducible para medir el efecto de la eliminación de la dirección de rechazo sobre calidad y velocidad (el quiz pasó de 157/240 a 168/240).
- Servicio compatible con OpenAI para pruebas de integración: el endpoint en el puerto 8731 permite conectar herramientas que esperan la API de OpenAI sin adaptadores, útil para validar pipelines antes de migrar a un backend estándar.

## Benchmarks y rendimiento

El autor publica mediciones propias sobre un Ryzen AI Max+ 395 (128 GB) con halogen 0.22.4, comparando con el checkpoint stock de Peonist. No hay resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | Qwen4 stock (Peonist) | Este build |
|---|---|---|
| Quiz interno (120 items x 2 semillas) | 157 / 240 | 168 / 240 |
| Decodificacion (prompts de velocidad de halogen) | 96,7 tok/s | 100,0 tok/s |
| Prefill | 1.443 tok/s | 1.445 tok/s |

Veredictos de halogen: quiz no inferior (+4,6 puntos, intervalo del 95% de −0,4 a +9,6), decodificación +3,4% (intervalo del 95% de 3,2 a 3,6%), prefill sin diferencia. La medición KL no se ejecutó porque la herramienta falla al cargar el propio checkpoint stock en la versión 0.22.4, por lo que la tarjeta indica STATIC-ONLY.

Pruebas propias del autor (thinking desactivado, 7-9 de diciembre de 2026, con prompts propios y a través de la API OpenAI):

| Metrica | Este build |
|---|---|
| Escritura, código / prosa | 156 / 93 tok/s |
| Edición de fichero completo (con tabla n-gram) | 243 tok/s, salida exacta |
| Lectura de prompt, 8k / 17k tokens | 3.330 / 3.750 tok/s |
| Contexto de 146k tokens | dato truncado en la model card, no disponible |

## Requisitos de hardware

- VRAM/memoria: el checkpoint `.hgn` ocupa 18,4 GB, la tabla n-gram 20,5 GB, la cabeza de borrador 55,7 MB y la torre de visión 893 MB; el repo completo son 39,8 GB. En Strix Halo se usa memoria unificada, no VRAM dedicada.
- Hardware objetivo: AMD Strix Halo (gfx1151), probado en un Ryzen AI Max+ 395 con 128 GB y ROCm configurado según la guía de host de halogen.
- GPU dedicadas: no hay soporte documentado para A100, H100 ni RTX 4090; los pesos `.hgn` no cargan en transformers, vLLM ni llama.cpp. Para esas herramientas hay que usar los GGUF de SC117.
- Cabe en GPU de consumo: no en el sentido habitual (no hay build para CUDA ni para GPUs de consumo con VRAM dedicada); el único camino es el motor halogen sobre Strix Halo.
- Despliegue: contenedor `ghcr.io/peonist-ai/halogen-flash-server:0.22.4` o superior, con `--device /dev/kfd --device /dev/dri`, grupos video/render (o `keep-groups` en Podman), `--ipc=host` y `--ulimit memlock=-1:-1`. Variables: `HALOGEN_CHECKPOINT`, `HALOGEN_VISION_TOWER=1`, `HALOGEN_CTX=1048576` opcional, `HALOGEN_ENABLE_THINKING=0` opcional.
- Latencia y throughput: decodificación de ~100 tok/s en el hardware de referencia; prefill de ~1.445 tok/s; lectura de prompts largos de 3.330-3.750 tok/s; edición de fichero completo a 243 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-hgn (este) | 35B totales / 3B activos | 1M | `.hgn` / halogen (Strix Halo) | Apache-2.0 | 0 descargas, solo AMD gfx1151 |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B totales / 3B activos | 1M | safetensors (transformers, vLLM) | Apache-2.0 | amplia, ecosistema estándar |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | 1M | GGUF (llama.cpp y derivados) | Apache-2.0 (heredada) | amplia en hardware variado |
| peonist-ai/halogen-qwen4-35b-a3b-ht4 (stock) | 35B totales / 3B activos | 1M | `.hgn` / halogen | Apache-2.0 | mismo nicho, sin abliterar |

La diferencia clave frente al base y al GGUF de SC117 es el formato: este build solo es utilizable en halogen sobre Strix Halo, mientras que el base y el GGUF funcionan en el ecosistema estándar. Frente al stock de Peonist, la diferencia es la abliteración y una mejora marginal de velocidad (+3,4% en decodificación) y de quiz interno (+4,6 puntos).

## Limitaciones y advertencias

- Portabilidad nula: los pesos `.hgn` no cargan en transformers, vLLM ni llama.cpp; requieren halogen 0.22.4 o superior y hardware AMD Strix Halo (gfx1151) con ROCm.
- La abliteración elimina la dirección de rechazo, por lo que el modelo responderá a peticiones que el original rechaza; el autor declara que la responsabilidad de uso recae en el usuario y no hay filtros de seguridad documentados.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual (el quiz interno mide 168/240, un 70%, lo que indica un margen de error considerable incluso en preguntas de control).
- La calibración de la cuantización 4-bit se hizo sobre 308.000 tokens de escritura técnica y transcripciones de chat, lo que puede degradar la fidelidad en otros dominios (código especializado, matemáticas, idiomas distintos del inglés).
- Idiomas soportados no documentados; no hay garantía de calidad multilingüe más allá del comportamiento del base.
- La medición KL no se pudo ejecutar (fallo de la herramienta sobre el checkpoint stock), por lo que la verificación es solo estática; no hay validación de divergencia respecto al modelo de referencia.
- Build independiente sin respaldo de Qwen, SC117 ni Peonist; 0 descargas y 0 likes, sin validación de la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y la LoRA de SC117 pueden arrastrar condiciones adicionales no detalladas; conviene verificar las licencias upstream antes de producción.
- El contexto de 1M tokens requiere configurar `HALOGEN_CTX=1048576`; con la configuración por defecto el contexto efectivo puede ser menor, y no hay datos sobre degradación de calidad a contextos muy largos.
- El modo thinking está desactivado por defecto; con él activado, halogen ignora `reasoning_effort`, lo que limita el control fino del razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/blueandhack/Qwen4-35B-A3B-abliterated-hgn
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF abliterated de SC117: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Build stock de Peonist para halogen: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Motor halogen: https://github.com/peonist-ai/halogen-flash-server
- Guía de configuración de host de halogen: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
- Script de fusión de LoRA: https://github.com/blueandhack/binarystar/blob/main/models/merge_lora.py
