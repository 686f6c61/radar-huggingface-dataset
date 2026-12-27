# DALabCommunity/Haidass-Chat-2.0-146M

## Resumen

Haidass-Chat-2.0-146M es un modelo de lenguaje conversacional en inglés de 146M parámetros (~146.420.938 pesos según los metadatos del Hub) desarrollado por DALabCommunity. Se trata de un ajuste fino (post-training) del modelo base DALabCommunity/Haidass-2.0-146M-Base, entrenado originalmente con 264B tokens en inglés, y especializado en conversación cotidiana natural, directa y concisa, evitando respuestas genéricas con listas de viñetas o tono de asistente artificial.

El modelo se ha post-entrenado mediante diálogos sintéticos generados por un profesor (dataset DALabCommunity/Haidass-Chat-2.0-146M-Data, ~69,8K diálogos) y GRPO iterativo on-policy sobre hardware Huawei Atlas 800T A3, con una actualización el 26 de diciembre de 2026 que aplica un parche de task-vector puro de matemáticas para eliminar rechazos falsos en aritmética básica de 1 a 100.

Su relevancia actual radica en ser un modelo pequeño (SLM) orientado a despliegue on-device y entornos con recursos limitados, con licencia Apache 2.0, formato safetensors y un pipeline de generación de texto. No está diseñado para matemáticas de competición, programación, extracción estricta de JSON ni razonamiento STEM complejo, sino para conversación cotidiana concisa (~30 tokens de respuesta media, 0% de relleno en listas, 100% de parada limpia EOS) y aritmética básica sencilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura custom, tag `custom_code`; detalles internos no disponibles) |
| Parametros totales | 146.420.938 (~146M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16, ~282 MiB; exportación BF16 de 295,69 MB) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 0,6 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 146M parámetros con código personalizado (`custom_code`), del que no se detallan capas, dimensiones ni mecanismo de atención en la información disponible. El modelo base se preentrenó con 264B tokens exclusivamente en inglés. El post-entrenamiento combina SFT sobre ~69,8K diálogos sintéticos generados por un profesor (dataset DALabCommunity/Haidass-Chat-2.0-146M-Data) y GRPO iterativo on-policy ejecutado sobre Huawei Atlas 800T A3.

La actualización del 26 de diciembre de 2026 aplica una resta de task-vector pura de matemáticas: partiendo del checkpoint padre en FP32, se ejecutan dos pasadas emparejadas de 1 época con LR bajo (`peak_lr = 2e-5`, congelando la tabla N-gram de Layer-2 y los 4 buffers de lookup `int64`), una con replay más 4.500 diálogos deterministas de aritmética 1–100 y diálogos contrastivos de contexto ausente (5,09% de tokens de asistente, sin solapamiento con benchmarks), y otra de control solo con replay. Después se aplica el delta puro `θ_new = θ_parent + 1.0 · (θ_A − θ_B)` y se exporta en BF16 (295,69 MB, SHA256 `1937064c6fe388884029b71da58fdca7444164135b55224d2153589d3327db33`), manteniendo bit-exacta la tabla N-gram congelada y los buffers de lookup. Como innovación destacable, el modelo conserva una tabla N-gram de Layer-2 y buffers de lookup congelados durante el ajuste.

## Capacidades

- Generación de texto conversacional en inglés con respuestas concisas (~30 tokens de media) y parada limpia EOS (100% según la model card).
- Conversación cotidiana natural: humor seco, sarcasmo, empatía y subtexto.
- Aritmética básica de 1 a 100 y cálculos sencillos de facturas y cambio (tras el parche del 26 de diciembre de 2026).
- Gestión de contexto ausente: pide precios o datos faltantes en lugar de inventarlos (95,0% en el conjunto de rechazo genuino de 20 preguntas).
- Triage práctico de tareas cotidianas (por ejemplo, planificar en 20 minutos antes de recibir visitas).
- No soporta tool calling ni function calling según la información disponible.
- No se documentan capacidades de agentes, razonamiento multi-paso complejo, visión, audio ni modo de pensamiento.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Asistente conversacional on-device: el modelo cabe en dispositivos con recursos limitados (BF16 de ~282 MiB) y ofrece respuestas breves y naturales, adecuado para apps de chat integradas en móviles o edge.
- Atención al cliente en inglés de bajo coste: gestiona conversaciones cotidianas con respuestas concisas (~30 tokens), reduciendo latencia y coste de inferencia frente a modelos mayores.
- Triage y planificación rápida de tareas domésticas: responde a peticiones como organizar una habitación en 20 minutos con planes directos, sin listas innecesarias.
- Cálculos sencillos de facturas y cambio: resuelve operaciones aritméticas de 1 a 100 y sumas de precios cotidianos (5 manzanas a 3 dólares más un sándwich de 7 dólares) directamente, y pregunta por datos faltantes cuando corresponde.
- Generación de respuestas con humor y empatía en chatbots sociales: el ajuste GRPO favorece tono natural, humor seco y sarcasmo, útil en productos de entretenimiento o compañía conversacional.
- Evaluación y experimentación en investigación de SLM: sirve como referencia reproducible para estudiar SFT sintético, GRPO on-policy y task-vector arithmetic en modelos pequeños, con dataset y auditorías publicadas.
- Filtro de rechazos en pipelines de datos: su comportamiento de pedir contexto ausente (95,0% en el conjunto de rechazo) puede usarse como componente de validación en flujos que requieran no fabricar información.

## Benchmarks y rendimiento

Datos publicados en la model card (auditoría emparejada del parche del 26 de diciembre de 2026, con 3 semillas 101/202/303, T=0.3, top_p=0.95, jueces con posiciones intercambiadas frente a Qwen3-0.6B greedy):

| Metrica | Release previo (17 dic, FP32) | Parcheado (26 dic, delta puro) | Delta emparejado |
|---|---:|---:|---:|
| Sonda de aritmetica basica 1–100 (28 preguntas) | 78,6% (22/28, 5 rechazos falsos, 1 fallo) | 100,0% (28/28, 0 rechazos falsos, 0 fallos) | +21,4 pp |
| Aritmetica held-out sin fuga (100 preguntas) | 65,0% (65/100, 10 rechazos falsos, 3 fallos) | 92,0% (92/100, 0 rechazos falsos, 0 fallos) | +27,0 pp |
| Rechazo genuino por contexto ausente (20 preguntas) | 95,0% (19/20) | 95,0% (19/20) | 0,0 pp |
| Juez denso de chat cotidiano (media 3 semillas) | 79,33% ± 0,76% | 79,83% ± 1,04% | +0,50 pp |
| Juez MoE independiente de chat cotidiano (media 3 semillas) | 76,50% ± 1,32% | 79,00% ± 0,87% | +2,50 pp |

La model card menciona además resultados de MT-Bench de terceros, pero no se incluyen cifras concretas en la información disponible. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~282 MiB en BF16 según la model card (pesos de 146M parámetros); en cuantizaciones menores el requisito sería inferior, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: el modelo se entrenó en Huawei Atlas 800T A3; la demo en vivo corre en ZeroGPU A10G, por lo que una A10G es suficiente para inferencia interactiva.
- Cabe en GPU de consumo: por tamaño (~282 MiB en BF16), es compatible con cualquier GPU de consumo moderna con al menos ~1 GB de VRAM libre, aunque no se especifican modelos concretos en la información disponible.
- Opciones de despliegue: la model card enlaza un motor propio "Ascend C Engine" (Haidass2.0-Ascend); no se documenta soporte oficial de vLLM, llama.cpp, Ollama ni TGI. El tag `custom_code` implica que se necesita código personalizado del repositorio para cargar el modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haidass-Chat-2.0-146M | 146M | no disponible | Chat cotidiano conciso en inglés, aritmética 1–100 | Apache 2.0 | Hugging Face (226 descargas, 4 likes) |
| Qwen3-0.6B | ~600M | no disponible en la informacion | Asistente generalista multilingüe | no disponible en la informacion | Hugging Face (usado como juez greedy en la auditoría) |
| Haidass-2.0-146M-Base | 146M | no disponible | Modelo base preentrenado en inglés (264B tokens) | no disponible en la informacion | Hugging Face (modelo padre) |

El único comparable directo documentado es Qwen3-0.6B, empleado como juez en las evaluaciones; es ~4 veces mayor en parámetros y de propósito general, frente al enfoque especializado en conversación cotidiana de Haidass. No se dispone de comparativas con otros SLM de tamaño similar (por ejemplo, modelos de 100–200M) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse solo en inglés, el comportamiento fuera de ese idioma no está caracterizado.
- Riesgo de alucinación: el entrenamiento anti-fabricación sobre-disparaba rechazos en aritmética básica antes del parche; tras el parche, el rechazo genuino se mantiene en 95,0%, pero puede persistir algún fallo en casos límite.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está publicada, lo que dificulta planificar despliegues con conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el tag `custom_code` y la dependencia de un motor propio (Ascend C Engine) pueden complicar la integración en producción.
- Caveats para producción: no es apto para matemáticas de competición, programación, extracción estricta de JSON/formato ni razonamiento STEM multi-paso complejo, según la propia model card; no se documenta soporte de tool calling ni de ecosistemas de inferencia estándar (vLLM, llama.cpp, Ollama, TGI), y el número de descargas (226) y likes (4) indica una adopción muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DALabCommunity/Haidass-Chat-2.0-146M
- Modelo base: https://huggingface.co/DALabCommunity/Haidass-2.0-146M-Base
- Dataset SFT: https://huggingface.co/datasets/DALabCommunity/Haidass-Chat-2.0-146M-Data
- Demo en vivo (ZeroGPU): https://huggingface.co/spaces/umeiko/Haidass-Chat-2.0-146M-demo
- Motor Ascend C Engine: https://github.com/Haidass/Haidass2.0-Ascend
- Auditorías de reproducción: directorio `repro/math_patch_20261226/` dentro del repositorio del modelo
