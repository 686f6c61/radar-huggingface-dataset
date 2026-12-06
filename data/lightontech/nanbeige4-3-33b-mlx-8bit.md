# lightontech/Nanbeige4.3-33B-MLX-8bit

## Resumen

Nanbeige4.3-33B-MLX-8bit es una conversión no oficial al formato MLX en cuantización de 8 bits del modelo Nanbeige/Nanbeige4.3-33B, publicada por Lighton Tech para su ejecución en Apple Silicon. El modelo original, desarrollado por el equipo Nanbeige, es un transformer denso de tipo Llama con 33.118.977.024 parámetros (~33B) y una ventana de contexto que, según los ajustes recomendados en la model card, admite hasta 262.144 tokens en generación. Esta conversión preserva el tokenizador y la plantilla de chat del modelo base, modificando únicamente los pesos.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 33B en hardware de Apple con un peso de 33 GB (frente a los 66 GB en bf16), manteniendo una calidad muy cercana al original: la perplejidad en inglés pasa de 3,637 a 3,663 y el 98,1% de los tokens top-1 coinciden con bf16. Está pensado para desarrolladores que trabajan en Mac con chip de la serie M y necesitan un modelo conversacional con modo de razonamiento y soporte de tool calling.

El modelo soporta inglés y chino (aunque la model card menciona pruebas en vietnamita), incluye un modo de pensamiento configurable mediante etiquetas think y un formato de llamada a herramientas XML compatible con los parsers de Qwen3-Coder. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Llama (según tags del repo: llama) |
| Parámetros totales | 33.118.977.024 (~33B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 262.144 tokens en generación (según ajustes recomendados); contexto de entrenamiento no disponible |
| Tipos de cuantización | 8-bit afín, group size 64 (8,5 bits por peso); el modelo base está en bf16 |
| Idiomas soportados | inglés (en), chino (zh); la model card incluye pruebas en vietnamita |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx); repo de 35,2 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original más allá de la etiqueta "llama" y de que se trata de un transformer denso de 33B parámetros. No se especifican el número de capas, la dimensión oculta, el número de cabezas de atención ni el tipo de atención (full, GQA, etc.). Tampoco se documentan en la información proporcionada los datos de entrenamiento: número de tokens, composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones.

La conversión realizada por Lighton Tech emplea mlx-lm 0.32.0 y mlx 0.32.4, con cuantización afín de 8 bits y grupo de 64, lo que resulta en 8,5 bits por peso. No se modifican ni el tokenizador ni la plantilla de chat. La model card documenta una innovación operativa relevante: la plantilla de chat comienza con el token BOS `<|im_start|>`, lo que provoca un doble BOS si se tokeniza con `add_special_tokens=True`; se incluye un script de servicio (`serve_nanbeige.py`) que corrige este comportamiento en mlx-vlm y además acepta `chat_template_kwargs` al estilo de vLLM.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Modo de razonamiento explícito mediante etiquetas think, activable con `enable_thinking` (por defecto activado).
- Modo de respuesta rápida sin razonamiento (`enable_thinking: false`).
- Soporte de tool calling / function calling con formato XML por defecto (`<tool_call><function=...><parameter=...>`), compatible con parsers `qwen3_coder`, o formato JSON alternativo.
- Soporte de flujos agénticos y razonamiento multi-paso, con la opción `preserve_thinking` para conservar el razonamiento de turnos anteriores.
- Generación de código (se documentan pruebas de perplejidad sobre código Python).
- Capacidad multilingüe limitada a los idiomas declarados (en, zh) y vietnamita según las pruebas de la model card.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Asistente conversacional en local para desarrolladores en Mac: el modelo puede mantener conversaciones multi-turno con contexto largo (hasta 262.144 tokens de generación) ejecutándose íntegramente en Apple Silicon gracias a la conversión MLX de 8 bits.
- Automatización de agentes con tool calling: el formato XML compatible con `qwen3_coder` permite integrar el modelo en orquestadores de agentes que ya soportan parsers de Qwen3, usando temperatura 1.0 y `preserve_thinking: true`.
- Generación y revisión de código en pipelines locales: la cuantización 8 bits mantiene una perplejidad en Python de 1,279 (frente a 1,282 en bf16) y el 100% de coincidencia top-1, lo que lo hace adecuado para autocompletado y revisión de código sin depender de la nube.
- Atención al cliente en inglés y chino: el modelo puede gestionar conversaciones multi-turno con contexto extenso y respuestas directas desactivando el modo de pensamiento para reducir latencia.
- Razonamiento asistido con trazas auditables: el modo think permite obtener cadenas de razonamiento explícitas útiles en tareas de análisis, verificación o depuración de respuestas.
- Prototipado e investigación en Mac: investigadores que necesitan evaluar un modelo de 33B sin GPU dedicada pueden usar esta conversión con mlx-lm, con una degradación de calidad mínima respecto a bf16 (KL media de 0,0016 en inglés).
- Servicio local vía API compatible con OpenAI: mediante `serve_nanbeige.py` se puede levantar un servidor mlx-vlm con las correcciones de tokenización y aceptar `chat_template_kwargs` como en vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente incluye métricas de fidelidad de la cuantización frente a bf16:

| Texto | Perplejidad bf16 → 8-bit | Coincidencia top-1 | Divergencia KL media |
|---|---|---|---|
| Vietnamita (349 tokens) | 3,326 → 3,351 | 98,0% | 0,0019 |
| Inglés (108 tokens) | 3,637 → 3,663 | 98,1% | 0,0016 |
| Código Python (159 tokens) | 1,282 → 1,279 | 100% | 0,0004 |

## Requisitos de hardware

- VRAM/unified memory estimada: 33 GB de pesos en 8 bits, más overhead de KV cache y activaciones; se recomienda al menos 48 GB de memoria unificada para contextos largos.
- Hardware objetivo: Apple Silicon (series M1/M2/M3/M4), dado que la conversión es específica para MLX.
- No cabe en GPUs de consumo con 24 GB (RTX 4090) en esta cuantización; requeriría cuantizaciones de 4 bits no incluidas en este repo.
- Opciones de despliegue: mlx-lm (recomendado), mlx-vlm con el script `serve_nanbeige.py` incluido, y vLLM (según la model card, no afectado por el problema del doble BOS).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo original en la información proporcionada, por lo que la comparación cuantitativa con alternativas no es posible. A continuación se indican alternativas de categoría similar con datos conocidos de sus respectivas fichas públicas, marcando como no disponible lo que no se puede verificar:

| Modelo | Parámetros | Contexto | Licencia | Formato MLX 8-bit |
|---|---|---|---|---|
| Nanbeige4.3-33B-MLX-8bit | 33B | hasta 262.144 (generación) | Apache 2.0 | sí (esta ficha) |
| Qwen3-32B | 32B | no disponible en esta ficha | Apache 2.0 | conversiones comunitarias |
| Llama 3.3 70B | 70B | no disponible en esta ficha | Llama Community License | conversiones comunitarias |

La comparación de rendimiento (MMLU, HumanEval, etc.) entre estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: Lighton Tech no está afiliado ni respaldado por el equipo Nanbeige; para uso en producción conviene validar contra el modelo base.
- Idiomas limitados: solo inglés y chino declarados; el rendimiento en castellano no está documentado y podría degradarse.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad ni tasas de alucinación.
- Problema de tokenización en mlx-vlm: usar el servidor estándar sin el script de corrección provoca un doble token BOS que degrada notablemente la calidad, especialmente en vietnamita.
- Configuración de muestreo obligatoria: el modelo no incluye valores por defecto en `generation_config.json`, por lo que hay que fijar temperatura y top-p en cada petición.
- La cuantización 8 bits introduce una degradación pequeña pero medible (KL media de hasta 0,0019 en vietnamita); para tareas sensibles a la precisión puede ser preferible bf16.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- El repo ocupa 35,2 GB, lo que requiere espacio en disco considerable y descarga completa antes de la inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lightontech/Nanbeige4.3-33B-MLX-8bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Revisión del modelo base usada en la conversión: https://huggingface.co/Nanbeige/Nanbeige4.3-33B/tree/df919e1e2cf077a22204c78b6c826bf3db18bc08
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Librería mlx: https://github.com/ml-explore/mlx
