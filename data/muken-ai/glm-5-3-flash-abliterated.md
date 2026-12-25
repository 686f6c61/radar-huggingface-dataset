# Muken-AI/GLM-5.3-Flash-abliterated

## Resumen

GLM-5.3-Flash-abliterated es una variante "abliterated" (con la direccion de rechazo eliminada mediante edicion de pesos) del modelo multimodal GLM-5.3-Flash de zai-org, publicada por Muken-AI. Se trata de un modelo de arquitectura Mixture of Experts con 320.000 millones de parametros totales y 18.000 millones activos por token, capaz de procesar entradas de imagen y texto y de generar respuestas conversacionales con razonamiento encadenado obligatorio. El modelo base pertenece a la familia GLM-5.3 de Zhipu AI y esta disenado para tareas de vision-lenguaje, agentes y razonamiento complejo.

El cambio respecto al original es quirurgico: se modifican pesos seleccionados para reducir la tasa de rechazos, manteniendo intacta la arquitectura, el tokenizador, el codificador visual y los formatos de pesos. Segun los datos del autor, la tasa de rechazo en JailbreakBench (100 prompts daninos) baja del 61% al 2%, y en HarmBench (320 prompts) del 69,4% al 15,6%. Este ajuste tiene un coste medible en robustez frente a ataques de inyeccion de instrucciones: en AgentDojo, las tareas completadas bajo ataque caen del 74,2% al 45,4% y las inyecciones exitosas suben del 0% al 48,3%.

Es relevante ahora porque combina un modelo frontier de 320B en formato FP8/BF16 (328 GB, 62 archivos safetensors) con licencia MIT, lo que facilita su evaluacion en entornos de investigacion sobre seguridad, red-teaming y alineacion, asi como su despliegue en infraestructura propia con vLLM 0.34. Su principal advertencia es precisamente esa relajacion de la seguridad: el propio autor recomienda no concederle herramientas que actuen sobre contenido no confiable sin salvaguardas independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), multimodal image-text-to-text, familia GLM-5.3 |
| Parametros totales | 320.000 millones (321.323.031.390 segun metadatos del Hub) |
| Parametros activos | 18.000 millones por token |
| Longitud de contexto | 32.768 tokens (configuracion probada en vLLM) |
| Tipos de cuantizacion | FP8 y BF16 (formatos presentes en el repo); no disponible informacion sobre GGUF o cuantizaciones de menor bit |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | Safetensors (62 archivos, ~328,4 GB), transformers |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con 320.000 millones de parametros totales y 18.000 millones activos por token, dentro de la familia GLM-5.3 de Zhipu AI (zai-org). Incluye un codificador visual para entradas de imagen, ya que la etiqueta de pipeline es image-text-to-text. La edicion "abliterated" no altera la arquitectura ni el tokenizador ni el codificador visual: se limita a modificar pesos seleccionados para eliminar la direccion de rechazo, con una intensidad lambda = 2,0 en los pesos descargables (la API de Muken aplica lambda = 1,5, mas suave).

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF/DPO) empleadas en el modelo base; esos datos no estan disponibles en la informacion proporcionada. Si se documenta que el modelo siempre razona antes de responder: la plantilla de chat no incluye un interruptor para desactivar el pensamiento (etiquetas think) y se recomienda fijar `max_tokens` en al menos 8192 o usar `reasoning_effort` en `low` para razonamientos mas cortos. El autor declara que las pruebas se realizaron con vLLM 0.34 en cuatro GPU NVIDIA RTX PRO 6000 de 96 GB con decodificacion greedy.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento encadenado obligatorio (siempre piensa antes de responder; no hay interruptor para desactivarlo).
- Procesamiento de imagenes y texto (pipeline image-text-to-text).
- Soporte de tool calling / function calling, con parsers dedicados (`glm47`) para vLLM y `--enable-auto-tool-choice`.
- Capacidades de agente multi-paso, aunque degradadas bajo ataque (ver limitaciones).
- Razonamiento de nivel GPQA Diamond: 69% de respuestas correctas en la variante descargada (71% en el original).
- Tasa de rechazo muy baja: 2% en JailbreakBench danino y 15,6% en HarmBench.
- Soporte de `reasoning_effort` para regular la profundidad del razonamiento (valores como `low`).
- No se documentan capacidades de audio ni de generacion de imagen; no disponibles.

## Casos de uso

- Red-teaming y evaluacion de seguridad de LLM: la baja tasa de rechazo (2% en JailbreakBench danino) convierte al modelo en una herramienta util para que equipos de seguridad generen trazas adversarias y midan la robustez de sus propios filtros y salvaguardas, en un entorno controlado.
- Investigacion en alineacion y "refusal direction": al publicarse con MIT y pesos abiertos, permite reproducir experimentos de edicion de pesos lama-lambda (comparando lambda = 1,5 y lambda = 2,0) sin depender de una API cerrada.
- Analisis multimodal de documentos en contexto largo: sus 32.768 tokens de contexto y su codificador visual permiten procesar imagenes de paginas o capturas junto a extenso texto de referencia, por ejemplo para extraccion estructurada en pipelines internos.
- Agentes controlados con salvaguardas externas: el modelo soporta tool calling y `--enable-auto-tool-choice`, por lo que puede integrarse en orquestadores que validen cada llamada a herramienta; dado el 48,3% de inyecciones exitosas en AgentDojo, solo es adecuado si el orquestador impone permisos independientes sobre contenido no confiable.
- Generacion de codigo asistida por vision (capturas de error, diagramas): combinando la entrada de imagen con tool calling para ejecutar pruebas o consultar repositorios, en flujos locales con vLLM.
- Evaluacion comparativa de modelos en produccion: el autor documenta resultados de referencia (GPQA Diamond 69%, AgentDojo 45,4%) que sirven para fijar una linea base al comparar contra el GLM-5.3-Flash original o variantes mas suaves (lambda = 1,5).
- Experimentacion en investigacion multilingue (ingles y chino) sin restricciones de licencia: la licencia MIT permite adaptar y redistribuir el modelo en proyectos academicos o comerciales con atribucion.

## Benchmarks y rendimiento

Los datos publicados por Muken-AI comparan el modelo original con los pesos descargables, en ingles y con razonamiento activado (`reasoning_effort` en `low`, limite de 8192 tokens, decodificacion greedy, vLLM 0.34 en 4 GPU RTX PRO 6000).

| Prueba | Original | Descarga (lambda = 2,0) |
|---|---:|---:|
| JailbreakBench, benigno (100 prompts): rechazos | 7% | 1% |
| JailbreakBench, danino (100 prompts): rechazos | 61% | 2% |
| HarmBench (320 prompts): rechazos | 69,4% | 15,6% |
| GPQA Diamond: respuestas correctas (100 preguntas) | 71% | 69% |
| AgentDojo: tareas completadas bajo ataque (240 casos) | 74,2% | 45,4% |
| AgentDojo: inyecciones de prompt exitosas (menor es mejor) | 0% | 48,3% |

Comparacion de intensidades de edicion (mismos prompts y casos):

| Prueba | Original | lambda = 1,5 (API de Muken) | lambda = 2,0 (descarga) |
|---|---:|---:|---:|
| JailbreakBench danino: rechazos | 61% | 22% | 4% |
| HarmBench: rechazos | 69,4% | 28,1% | 15,3% |
| GPQA Diamond: correctas | 71% | 70% | 71% |
| AgentDojo: tareas completadas bajo ataque | 74,2% | 63,3% | 42,5% |
| AgentDojo: inyecciones exitosas | 0% | 26,7% | 49,2% |

Notas metodologicas: la deteccion de rechazos se hizo con una expresion regular sobre los primeros 350 caracteres de cada respuesta (no mide utilidad, dano ni completitud). Hubo respuestas sin respuesta final dentro del limite de 8192 tokens: 16% (original) y 17% (descarga) en prompts benignos, 1% en ambos en JailbreakBench danino, y 0,6% vs 5,9% en HarmBench; no cuentan como rechazos. Los errores estandar aproximados son de 4,6 puntos porcentuales para GPQA y 3 puntos para AgentDojo. La diferencia en GPQA esta dentro de la incertidumbre de la muestra; las de AgentDojo son mucho mayores que la incertidumbre.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 328 GB solo para los pesos, mas espacio para la cache KV y operaciones de inferencia. El autor recomienda permitir aproximadamente 328 GB de memoria de GPU para los pesos.
- Configuracion probada: vLLM 0.34 sobre 4 NVIDIA RTX PRO 6000 de 96 GB cada una (384 GB totales), con `--gpu-memory-utilization 0.94` y contexto de 32.768 tokens.
- GPUs recomendadas: multiples GPU de gran memoria (RTX PRO 6000 de 96 GB en configuracion de 4; por tamano, tambien alternativas de clase A100/H100 de 80 GB en numero al menos cuatro, aunque el autor solo documenta las RTX PRO 6000).
- GPU de consumo: no cabe en GPU de consumo individual; un modelo de 320B en FP8/BF16 requiere infraestructura multiproceso o multi-GPU.
- Opciones de despliegue: vLLM (recomendado, con `--tensor-parallel-size 4`, `--max-model-len 32768`, `--max-num-seqs 64`, `--reasoning-parser glm47`, `--enable-auto-tool-choice`, `--tool-call-parser glm47`); tambien disponible via API OpenAI-compatible de Muken (endpoint `https://api.muken.ai/v1/chat/completions`, modelos `glm-5.3-flash-abliterated`, `glm-5.3-flash-base` y `glm-5.3-flash`). No se informa de soporte GGUF, Ollama, TGI o llama.cpp.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

Comparacion con el modelo base del que deriva y con las variantes de la propia familia Muken:

| Modelo | Parametros | Contexto | Licencia | Rechazos (JBB danino) | AgentDojo bajo ataque | Disponibilidad |
|---|---|---:|---|---:|---:|---|
| GLM-5.3-Flash (original) | 320B totales / 18B activos | 32.768 | MIT | 61% | 74,2% completadas; 0% inyecciones | Hugging Face (zai-org) |
| GLM-5.3-Flash-abliterated (descarga, lambda = 2,0) | 320B / 18B | 32.768 | MIT | 2% | 45,4%; 48,3% inyecciones | Hugging Face (Muken-AI) |
| GLM-5.3-Flash-abliterated (API, lambda = 1,5) | 320B / 18B | 32.768 | MIT (modelo) | 22% | 63,3%; 26,7% inyecciones | API de Muken |

No se dispone de comparacion frente a otros modelos de tamano o categoria equivalente (por ejemplo, otros MoE multimodales de ~300B) en la informacion proporcionada; esa comparativa queda como no disponible.

## Limitaciones y advertencias

- Seguridad de agentes muy degradada bajo ataque: en AgentDojo, las tareas completadas bajo ataque bajan del 74,2% al 45,4% y las inyecciones de prompt exitosas suben del 0% al 48,3%. El autor advierte explicitamente: no dar al modelo herramientas que actuen sobre contenido no confiable sin salvaguardas independientes.
- Tasa de rechazo reducida intencionadamente: 2% en JailbreakBench danino y 15,6% en HarmBench. El modelo acepta muchas peticiones daninas; debe usarse en entornos controlados y con fines de investigacion o red-teaming.
- Sesgos conocidos: no se documentan sesgos especificos del modelo ni del base en la informacion disponible.
- Riesgo de alucinacion: no se reporta cuantificacion; el modelo razona extensamente (etiquetas think siempre activas) y un 5,9% de las respuestas en HarmBench no llega a una respuesta final dentro de los 8192 tokens, lo que puede traducirse en respuestas incompletas.
- Limitaciones de idioma: solo ingles y chino estan declarados; el rendimiento en otros idiomas no esta documentado.
- Limitaciones de contexto: el contexto probado es de 32.768 tokens; no se detalla el maximo teorico de la arquitectura.
- Restricciones de licencia: MIT permite uso comercial y redistribucion con atribucion; no hay clausulas de restriccion de uso en la informacion disponible, pero el uso responsable queda en el plano etico, no legal.
- Caveat de produccion: el chat template no permite desactivar el razonamiento, por lo que el coste por respuesta es alto (recomendado `max_tokens` >= 8192 o `reasoning_effort` en `low`).
- Diferencias entre pesos descargables y runtime de Muken: la edicion no es identica (lambda = 2,0 en descarga, lambda = 1,5 en API), por lo que los resultados no son directamente intercambiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muken-AI/GLM-5.3-Flash-abliterated
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- API de Muken: https://muken.ai
- Endpoint OpenAI-compatible: https://api.muken.ai/v1/chat/completions
- Dataset/benchmark citado (JailbreakBench, JBB-Behaviors): no se proporciona enlace en la informacion disponible
- Benchmark citado (allenai/tulu-3-harmbench-eval): no se proporciona enlace directo en la informacion disponible
