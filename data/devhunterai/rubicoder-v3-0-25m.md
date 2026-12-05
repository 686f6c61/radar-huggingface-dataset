# DevHunterAI/RubiCoder-v3-0.25M

## Resumen

RubiCoder-v3-0.25M es un modelo experimental de generación de código Python desarrollado por DevHunterAI. No se trata de un transformer convencional, sino de un sistema híbrido que combina una capa simbólica basada en reglas (AST, 18 reglas y un validador) con una red neuronal minúscula de 244.494 parámetros que actúa como orquestador y clasificador de intenciones. El modelo se presenta como la tercera iteración de la serie RubiCoder, tras RubiCoder-10K (9.900 parámetros) y RubiCoder-v2 (49.700 parámetros), y su principal novedad es la incorporación de memoria de diálogo de cinco turnos.

El modelo resuelve un problema muy acotado: la resolución de seguimientos conversacionales en un asistente de código en turco, como transformar una petición previa con instrucciones del tipo "hazlo async" o "conviértelo en clase". Para ello emplea una arquitectura de cuatro capas con un router de intenciones por expresiones regulares, un orquestador PME3, un estado de diálogo con GRU y cinco cabezas de tarea (intención, router de expertos, generación, explicación y parcheo). Es relevante como ejemplo de diseño extremadamente compacto y de sistema híbrido neuro-simbólico, no como modelo de propósito general.

Con 244.494 parámetros totales, un contexto efectivo de cinco turnos y licencia MIT, el modelo está pensado para entornos con recursos mínimos y para investigación sobre arquitecturas híbridas. Su generación de código se limita a seleccionar entre 245 plantillas verificadas por compilación, sin síntesis libre de código.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida neuro-simbólica: router regex (0 parámetros) + orquestador PME3 + estado de diálogo (embeddings + turn-GRU + dialogue-GRU + attention pool) + cinco cabezas de tarea |
| Parámetros totales | 244.494 |
| Parámetros activos | No aplica (no es MoE; el "router de 39 expertos" es una cabeza de clasificación, no un MoE) |
| Longitud de contexto | 5 turnos de conversación (memoria de diálogo); longitud en tokens no disponible |
| Tipos de cuantización | No disponible (modelo de 244K parámetros, la cuantización no es relevante en la práctica) |
| Idiomas soportados | Turco (principal) e inglés |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura se organiza en cuatro bloques con un presupuesto de parámetros declarado inferior a 250K. El bloque de memoria de diálogo (38.160 parámetros) codifica los últimos cinco turnos mediante un turn-GRU compartido y produce un estado de 48 dimensiones con un dialogue-GRU y attention pooling. El bloque de intención (29.192 parámetros) clasifica en 8 intenciones. El núcleo de generación (130.752 parámetros) es una MLP de 80→192→256→256. La capa de expertos (46.325 parámetros) agrupa las cabezas de router (39 expertos), explicación (8 grupos) y parcheo (7 tipos de corrección). La capa simbólica (AST, 18 reglas y validador) se mantiene como decisor principal y red de seguridad.

El entrenamiento se realizó sobre 133.600 ejemplos sintéticos en GPU, con un esquema multitarea. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si se emplearon RLHF o DPO. La innovación destacable es la fusión de un sistema experto simbólico con una red neuronal minúscula que solo interviene en la resolución de seguimientos anafóricos y en la selección de plantillas, de modo que el historial irrelevante no contamina la selección.

## Capacidades

- Clasificación de intención en 8 categorías y enrutado hacia 39 expertos simbólicos.
- Resolución de seguimientos conversacionales: fusiona el turno anterior con una palabra de transformación (async, thread, function, class, etc.).
- Memoria de diálogo de cinco turnos, activada solo para seguimientos cortos o anafóricos.
- Generación de código Python a partir de 245 plantillas verificadas por compilación.
- Explicación de código agrupada en 8 categorías.
- Parcheo automático con 7 tipos de corrección segura, integrado en un bucle generar → `compile()` → parchear.
- Validación simbólica mediante AST y 18 reglas.
- Soporte multilingüe limitado a turco e inglés, con respuestas priorizadas en turco.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Asistente de código embebido en turco: el modelo gestiona peticiones cortas y sus seguimientos ("hazlo async", "conviértelo en clase") dentro de un diálogo de hasta cinco turnos, adecuado para interfaces de chat ligeras.
- Enseñanza de patrones de Python: las 245 plantillas verificadas por compilación permiten mostrar ejemplos correctos de lectura de JSON, ficheros, bucles y estructuras similares sin riesgo de código inválido.
- Corrección automática de errores comunes: la cabeza de parcheo con 7 tipos de corrección y el validador AST permiten detectar y corregir patrones como `if x == None` en un pipeline de linting previo a la revisión humana.
- Prototipado de sistemas híbridos neuro-simbólicos: sirve como banco de pruebas para investigar cómo una red de 244K parámetros puede complementar reglas simbólicas sin sustituirlas.
- Despliegue en dispositivos con recursos mínimos: al ocupar menos de 1 MB de pesos en safetensors, puede ejecutarse en CPU, microcontroladores o entornos sin GPU.
- Filtrado y enrutado de consultas: la cabeza de intención (100% de precisión declarada en held-out) y el router de 39 expertos permiten clasificar peticiones de usuario antes de derivarlas a un modelo mayor.
- Generación de documentación breve en turco: la cabeza de explicación agrupa el código en 8 categorías y produce descripciones a partir de las plantillas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 133.600 ejemplos sintéticos held-out:

| Cabeza | Precisión |
|---|---|
| Intención | 100% |
| Generación (245 plantillas) | 91% (v2: 77%) |
| Router (39 expertos) | 88% |
| Explicación (8 grupos) | 88% |
| Parcheo (7 tipos) | 98% |

Benchmark fijo de 303 preguntas (extremo a extremo, simbólico + neuronal):

| Versión | Top-1 | Pool de experto correcto |
|---|---|---|
| v1 | 85,1% | No disponible |
| v2 | 85,8% | No disponible |
| v3 | 83,5% | 87,1% |

El autor señala que la caída extremo a extremo respecto a v2 se debe a ruido en el desempate por una distribución distinta de la cabeza de generación, mientras que la capa neuronal mejoró 14 puntos. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en FP32; el modelo cabe holgadamente en cualquier GPU, CPU o incluso en memoria de un microcontrolador.
- GPU recomendadas: ninguna en particular; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es sobredimensionada para este modelo.
- Cabe en GPU consumer: sí, en todas; también en entornos sin GPU.
- Opciones de despliegue: el autor proporciona un paquete Python propio (`pme3`) con las clases `PME3` y `TinyCoreV3`, además de scripts CLI (`rubicoder3.py`) y de entrenamiento (`train3.py`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no están pensados para esta arquitectura.
- Latencia y throughput: no disponibles; por el tamaño del modelo se espera latencia de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No hay modelos directamente comparables en el ecosistema abierto: los asistentes de código habituales (CodeLlama, StarCoder, Qwen2.5-Coder) son transformers de miles de millones de parámetros con generación libre, una categoría distinta. La comparación más pertinente es interna, con las versiones previas de la propia serie.

| Modelo | Parámetros | Memoria de diálogo | Generación | Licencia |
|---|---|---|---|---|
| RubiCoder-10K | 9.900 | No | Router únicamente | MIT |
| RubiCoder-v2 | 49.700 | No | Multitarea | MIT |
| RubiCoder-v3-0.25M | 244.494 | 5 turnos | 245 plantillas (91%) | MIT |

Frente a modelos de código de propósito general, la comparación no es significativa por diferencia de escala, arquitectura y alcance.

## Limitaciones y advertencias

- La generación se limita a seleccionar entre 245 plantillas verificadas; no hay síntesis libre de código. El autor sitúa la generación libre en un plan futuro (v4, cabeza decodificadora de 1-5M parámetros).
- Respuestas priorizadas en turco; las plantillas incluyen descripciones en turco, lo que limita su uso en castellano u otros idiomas.
- La capa simbólica es el decisor principal por diseño; la red neuronal solo arbitra casos acotados, por lo que el comportamiento fuera de ese dominio es impredecible.
- Riesgo de alucinación en la clasificación de intención y en la selección de experto cuando la consulta se aleja de las distribuciones sintéticas de entrenamiento.
- El benchmark extremo a extremo retrocedió de 85,8% (v2) a 83,5% (v3), según el propio autor.
- Los resultados declarados provienen de ejemplos sintéticos generados por el propio autor; no hay validación independiente.
- Licencia MIT: permite uso comercial y modificación, pero el modelo se distribuye sin garantías y con documentación técnica incompleta (no se detallan datos de entrenamiento ni composición del dataset).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DevHunterAI/RubiCoder-v3-0.25M
- Versión previa RubiCoder-v2: https://huggingface.co/DevHunterAI/RubiCoder-v2
- Primera versión RubiCoder-10K: https://huggingface.co/DevHunterAI/RubiCoder-10K
