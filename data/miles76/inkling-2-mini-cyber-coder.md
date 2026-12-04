# miles76/Inkling-2-Mini-Cyber-Coder

## Resumen

Inkling-2-Mini-Cyber-Coder es una cuantización GGUF fusionada con LoRAs creada por el usuario miles76 a partir de thinkingmachines/Inkling-2-Mini, el modelo de la startup Thinking Machines. El autor parte de una versión "abliterated" (sin censura, con el mecanismo de rechazo neutralizado) denominada Inkling-2-Mini-Unbound v3.1, publicada por nokeepai, a la que aplica dos adaptadores LoRA orientados a ciberseguridad y a generación de código, fusionados a fuerza reducida mediante `llama-export-lora` de llama.cpp.

El resultado es un modelo de aproximadamente 26.070 millones de parámetros en formato Q4_K_M, con soporte multimodal declarado (el ejemplo de uso carga un proyector `mmproj` en BF16), pensado para cargas de trabajo técnicas: programación, resolución de problemas y tareas ofensivas o defensivas de seguridad. La licencia declarada es Apache 2.0, heredada del modelo base.

La relevancia de esta ficha es doble: por un lado, documenta un caso típico de la cadena de derivados comunitarios (base → abliterated → LoRA merge → GGUF), y por otro advierte de que se trata de un artefacto sin descargas ni validación pública, con cero resultados de benchmarks y con implicaciones de seguridad y licencia que conviene evaluar antes de usarlo en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Inkling-2-Mini de Thinking Machines; no se detalla en la información proporcionada) |
| Parametros totales | 26.070.385.152 (~26,07 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (según el ejemplo de `llama-server` con `-c 32768`; no confirmado como máximo del modelo) |
| Tipos de cuantizacion | Q4_K_M (única publicada en el repo); el repo incluye además un proyector multimodal `mmproj-Inkling-2-Mini-BF16.gguf` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con imatrix según los tags); repo de 86,6 GB |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Inkling-2-Mini (tipo de transformer, atención, posible mezcla de expertos, número de tokens de entrenamiento o composición del dataset). Lo que sí documenta la model card es el proceso de derivación: se parte de Inkling-2-Mini-Unbound v3.1, una versión abliterated del modelo de Thinking Machines con una corrección de bucles ("loopfix") aplicada, y sobre ella se fusionan dos adaptadores LoRA, uno centrado en ciberseguridad y otro en código, a intensidad reducida para equilibrar rendimiento y estabilidad.

La fusión se realizó con la herramienta `llama-export-lora` de llama.cpp y el resultado se cuantizó a Q4_K_M usando una matriz de importancia (imatrix), un método que pondera los canales según su relevancia para reducir la pérdida de calidad en cuantizaciones de 4 bits. No hay información sobre RLHF, DPO ni sobre el volumen de datos de los adaptadores. Tampoco se detalla qué técnica de abliteration se empleó ni qué modificaciones introduce exactamente el loopfix.

## Capacidades

- Generación de texto conversacional en formato chat (tag `conversational`).
- Generación de código y resolución de problemas técnicos, reforzada por el adaptador de programación.
- Razonamiento y conocimiento orientado a ciberseguridad, reforzado por el adaptador específico.
- Procesamiento multimodal: el ejemplo de uso carga un proyector `mmproj`, lo que sugiere soporte de entrada de imágenes, aunque la model card no lo describe explícitamente.
- Reducción de rechazos: al partir de una base abliterated, el modelo evita las negativas por defecto del modelo original.
- Compatibilidad con runtimes GGUF estándar (llama.cpp, LM Studio, Ollama), lo que habilita su uso en endpoints compatibles con la API de OpenAI.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponibles en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Asistente de programación local: el modelo puede desplegarse con llama.cpp u Ollama en una estación de trabajo y usarse para autocompletar, explicar y refactorizar código, aprovechando el adaptador de coding y una ventana de 32.768 tokens para trabajar con archivos y contextos de repositorio medianos.
- Análisis de vulnerabilidades y revisión de código de seguridad: el adaptador de ciberseguridad permite revisar fragmentos en busca de patrones inseguros (inyección SQL, desbordamientos, gestión de secretos) y proponer mitigaciones, siempre con revisión humana dado el riesgo de alucinación.
- Formación y laboratorios de seguridad ofensiva: en entornos controlados (CTFs, labs de pentesting) el modelo puede explicar técnicas, interpretar salidas de herramientas y ayudar a construir exploits didácticos; su naturaleza sin censura lo hace adecuado para este contexto, pero exige aislamiento y políticas de uso claras.
- Generación de scripts de automatización y DevOps: creación de scripts de shell, Python o YAML para pipelines, tareas de administración y parseo de logs, con la ventaja de ejecutarse íntegramente en local sin enviar datos a terceros.
- Copiloto en IDE para entornos con requisitos de confidencialidad: al ser un GGUF ejecutable en hardware propio, encaja en organizaciones que no pueden enviar código a APIs en la nube; se integraría mediante un servidor local compatible con la API de OpenAI (por ejemplo, `llama-server`).
- Exploración de documentos técnicos con componente visual: si el soporte multimodal del proyector `mmproj` funciona, podría describir diagramas de red, capturas de pantalla de errores o esquemas de arquitectura junto al texto, aunque esta capacidad no está documentada ni validada.
- Base para ajuste fino posterior: al ser un merge de LoRA sobre una base Apache 2.0, sirve como punto de partida para experimentos de la comunidad que quieran añadir o revertir adaptadores sin partir del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de evaluaciones de ciberseguridad, y el repositorio registra cero descargas y cero valoraciones, por lo que no existe evidencia pública de calidad o de que la fusión de LoRAs no haya degradado las capacidades del modelo base.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: en torno a 16-18 GB para los pesos (26,07 mil millones de parámetros a ~4,5 bits efectivos), más 1-2 GB de overhead de contexto y caché KV con 32.768 tokens; presupuestar 20-24 GB en total para un uso cómodo.
- El proyector multimodal en BF16 añade aproximadamente 1-2 GB adicionales si se carga.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q4_K_M completo en una sola tarjeta; A100 40/80 GB, H100 o L40S para despliegues con mayor concurrencia o cuantizaciones superiores.
- GPU de consumo: cabe en tarjetas de 24 GB; en tarjetas de 16 GB (RTX 4080, 4070 Ti Super) requeriría cuantizaciones más agresivas (Q3_K_M o inferiores) u offloading parcial a CPU, con la consiguiente caída de velocidad.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama y cualquier runtime GGUF compatible con la API de OpenAI; el repo está etiquetado como `endpoints_compatible`.
- Latencia y throughput: no disponibles; dependerán del hardware, del número de capas descargadas a GPU (`-ngl`) y de la longitud de contexto efectiva.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-Cyber-Coder (este) | ~26,07 mil millones | 32.768 tokens (según ejemplo de uso) | GGUF Q4_K_M / Apache 2.0 | Merge de LoRA de código y ciberseguridad sobre base abliterated; sin benchmarks ni descargas |
| thinkingmachines/Inkling-2-Mini (base) | No disponible | No disponible | Pesos originales / licencia del autor base | Modelo de referencia sin modificaciones; comportamiento de rechazo estándar |
| nokeepai/Inkling-2-Mini-Unbound-v3.1 | No disponible | No disponible | Probablemente GGUF / licencia del autor | Versión abliterated con loopfix; punto de partida de este merge |
| Alternativas de ~24-32B en GGUF (por ejemplo, familias Qwen o Gemma de ese rango) | 24-32 mil millones | 32.000-128.000 tokens según modelo | GGUF / licencias variables | No se dispone de datos verificados en la información proporcionada para establecer una comparación numérica |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de validación: cero descargas, cero likes y ninguna evaluación publicada; no hay evidencia de que la fusión de LoRAs mejore el código o la ciberseguridad ni de que no degrade otras capacidades.
- Modelo abliterated: la neutralización del mecanismo de rechazo implica que el modelo puede generar contenido dañino, incluyendo instrucciones de ataque, malware o explotación; requiere políticas de uso, filtros externos y supervisión humana en cualquier despliegue.
- Riesgo de alucinación elevado en dominios técnicos: sin benchmarks, es probable que las respuestas de seguridad y código contengan errores plausibles; no debe usarse como única fuente en auditorías.
- Sesgos: no documentados, pero heredados del modelo base y de los datasets de los LoRA, que no se describen.
- Idiomas: no se especifica cobertura; el rendimiento fuera del inglés es desconocido.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de una versión abliterated de un tercero; conviene verificar que la cadena de licencias (Thinking Machines → nokeepai → miles76) sea compatible, especialmente si el modelo base impone términos adicionales.
- Contexto: los 32.768 tokens provienen de un ejemplo de comando, no de una especificación oficial; el máximo real y su calidad en contextos largos no están verificados.
- Cuantización única Q4_K_M: no hay versiones de mayor precisión (Q5, Q6, Q8) ni BF16 en el repo, lo que limita la evaluación de la pérdida por cuantización.
- Mantenimiento incierto: el repositorio fue creado y actualizado el mismo día (3 de diciembre de 2026) por un autor sin historial visible; no hay garantía de soporte o correcciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/miles76/Inkling-2-Mini-Cyber-Coder
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Base abliterated: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound-v3.1
- llama.cpp (runtime y herramienta `llama-export-lora`): https://github.com/ggml-org/llama.cpp
