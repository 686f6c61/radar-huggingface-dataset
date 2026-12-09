# diffbot/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba). La versión aquí descrita, publicada por diffbot, no es un modelo nuevo desde cero, sino un stack de servicio y un cabezal de borrador (draft head) afinado para decodificación especulativa sobre el checkpoint oficial Qwen/Qwen4-35B-A3B-FP8. El objetivo es acelerar cargas de trabajo de codificación agéntica multiturno (prompts largos que crecen turno a turno, respuestas cortas de llamada a herramientas) en una única GPU de estación de trabajo o en un DGX Spark.

El modelo base emplea una arquitectura MoE con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token (de ahí el sufijo A3B), con una longitud de contexto de 1.048.576 tokens. Incluye un cabezal de predicción multi-token (MTP) para decodificación especulativa, que diffbot ha reentrenado sobre las propias generaciones del modelo en dominios de codificación agéntica.

La relevancia de esta publicación radica en su enfoque práctico: demuestra ganancias de velocidad de 1,76x a 2,25x en tiempo de pared y de 2,09x a 2,32x en decodificación por token frente a vLLM estándar, manteniendo la distribución de salida verificada por el modelo completo. Todo el stack se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa y capas GatedDeltaNet; cabezal MTP para decodificación especulativa |
| Parámetros totales | 35B (modelo base) |
| Parámetros activos | ~3B (modelo base, MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | FP8 (checkpoint base), INT6 para expertos enrutados, NVFP4 para caché KV, 4 bits para capa de salida del draft head, 12 bits lossless para capa de salida en DGX Spark |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint base FP8); draft head en 26 tensores, 100 MB |
| Tamaño del repo | 0,2 GB (adapter y recetas) |
| Modelo base | Qwen/Qwen4-35B-A3B-FP8 (revisión 4d35041fcd017a5608bd83bb65388757919d029c) |
| Librería | vLLM |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parámetros totales y ~3B activos, que incorpora capas GatedDeltaNet (proyecciones densas), atención dispersa con indexador de selección top-512 y un cabezal de predicción multi-token (MTP) para decodificación especulativa. Diffbot ha afinado únicamente ese cabezal MTP sobre generaciones propias del modelo en tareas de codificación agéntica, de modo que se aceptan más tokens borrador por paso. Cada token sigue siendo verificado por el modelo completo, por lo que la distribución de salida no cambia.

El stack de servicio incluye cambios de precisión (expertos enrutados en INT6 con grupos de 32 y activaciones de 16 bits; proyecciones densas en FP8 con activaciones de 16 bits para pasos de decodificación de 1 a 8 tokens; caché KV en NVFP4) y cambios de mismo resultado (kernels fusionados para hyper-connections, indexador de atención dispersa, tiles de prefill de dos filas, GEMM de expertos en prompts largos). En DGX Spark se añade un empaquetado lossless de 12 bits para la capa de salida y lectura de filas de embedding n-gram desde disco mediante una rutina en C. La calidad se validó con divergencia KL frente al modelo BF16 en conjuntos de texto general, código y codificación agéntica, con umbrales fijados antes del trabajo.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Codificación agéntica: prompts largos que crecen turno a turno con respuestas cortas de llamada a herramientas.
- Llamada a herramientas (tool calling / function calling) mediante API compatible con OpenAI.
- Entrada de imágenes (pipeline image-text-to-text).
- Modo de razonamiento (reasoning) expuesto a través de la API.
- Decodificación especulativa con cabezal MTP afinado para el dominio agéntico.
- Capacidades multilingües: no disponible en la información proporcionada.
- Despliegue en una sola GPU RTX PRO 6000 Blackwell (Max-Q, 300 W) o en un DGX Spark (GB10).

## Casos de uso

- Codificación agéntica multiturno en estación de trabajo: el modelo gestiona prompts que crecen turno a turno y respuestas cortas de tool calling, con una ventana de 1M tokens que evita truncar el historial de la sesión. El stack de diffbot acelera esta carga un 1,76x en RTX PRO 6000 y un 2,25x en DGX Spark.
- Asistente de desarrollo integrado en IDE: gracias a la API compatible con OpenAI y al soporte de tool calling, se puede conectar a pipelines de edición de código, ejecución de tests y consulta de documentación dentro de un flujo de CI/CD.
- Automatización de revisión de código: con contexto largo se pueden pasar repositorios completos o grandes diffs y obtener análisis multi-paso con razonamiento explícito.
- Despliegue en hardware de escritorio: la receta para RTX PRO 6000 (300 W) permite servir el modelo en una única tarjeta profesional, sin clúster, con arranque en unos 2,5 minutos.
- Inferencia en dispositivos compactos: la receta para DGX Spark (GB10) habilita el servicio en un equipo de formato reducido con 88 tokens/s en decodificación monostream sobre prompt de 2K.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer y razonar sobre diagramas, capturas o documentación escaneada junto con texto.
- Servicio de agentes con múltiples flujos concurrentes: el stack mantiene ganancias de 1,58x (4 streams, RTX PRO 6000) y 1,93x (4 streams, DGX Spark) frente a vLLM estándar.

## Benchmarks y rendimiento

| Métrica | RTX PRO 6000 (1 tarjeta, Max-Q, 300 W) | DGX Spark (GB10) |
|---|---|---|
| Tiempo de pared en replay agéntico, 1 stream, vs vLLM estándar | 1,76x más rápido (159 s vs 280 s) | 2,25x más rápido (361 s vs 812 s) |
| Tiempo de pared en replay agéntico, 4 streams, vs vLLM estándar | 1,58x más rápido | 1,93x más rápido |
| Decodificación en replay, 1 stream, vs vLLM estándar | 2,09x más rápido (1,95 vs 4,07 ms/token) | 2,32x más rápido (9,3 vs 21,7 ms/token) |
| Decodificación monostream, prompt fijo de 2K / 32K tokens | 452 / 418 tokens/s (estándar 224 / 218) | 88 / 78 tokens/s (estándar 44 / 44) |
| Divergencia KL frente al modelo BF16 (todos los conjuntos) | 0,0303 nats, top-1 94,6% | 0,0281 nats, top-1 94,8% |

Umbrales de calidad fijados antes del trabajo (KL / top-1): todos los conjuntos ≤ 0,0366 / ≥ 94,33%; texto general ≤ 0,0487 / ≥ 91,60%; código ≤ 0,0383 / ≥ 94,79%; codificación agéntica ≤ 0,0227 / ≥ 96,61%. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 40 GB para el checkpoint base FP8 más 8 GB para la copia con el draft head; el stack usa cuantización INT6 para expertos y NVFP4 para caché KV, lo que reduce el consumo frente a FP8 puro.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (una tarjeta, Max-Q, 300 W) y NVIDIA DGX Spark (GB10). No se indica compatibilidad con otras GPU en la información disponible.
- GPU de consumo: no se confirma que quepa en tarjetas consumer convencionales; el modelo base de 35B en FP8 (~40 GB) excede la VRAM de una RTX 4090 (24 GB). No disponible para otras consumer.
- Despliegue: contenedor oficial de vLLM con NVIDIA container toolkit; scripts `serve.sh` específicos por máquina; API compatible con OpenAI en `127.0.0.1:$PORT`, nombre de modelo `qwen4`.
- Latencia y throughput: 452 tokens/s (prompt 2K) y 418 tokens/s (prompt 32K) en RTX PRO 6000; 88 y 78 tokens/s en DGX Spark; 1,95 ms/token en replay agéntico monostream en RTX PRO 6000 y 9,3 ms/token en DGX Spark.
- Tiempo de arranque: aproximadamente 2,5 minutos en RTX PRO 6000.
- Variables de entorno ajustables: `UTIL` (memoria GPU), `MAX_LEN` (longitud de contexto), `NUM_SPEC` (tokens borrador por paso); los switches como `N81=` devuelven esa parte al comportamiento de la imagen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| diffbot/Qwen4-35B-A3B (esta ficha) | 35B totales, ~3B activos | 1.048.576 | Apache 2.0 | Stack de servicio + draft head MTP para codificación agéntica en una GPU |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B totales, ~3B activos | 1.048.576 | Apache 2.0 | Checkpoint oficial sin optimizaciones de servicio |
| vLLM estándar sobre el base | 35B totales, ~3B activos | 1.048.576 | Apache 2.0 | Servido sin draft head afinado ni kernels específicos |

La comparativa directa disponible es frente al propio modelo base servido con vLLM estándar: el stack de diffbot ofrece 1,76x–2,25x en tiempo de pared y 2,09x–2,32x en decodificación, con divergencia KL de 0,0281–0,0303 nats. No se dispone de comparación con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El draft head solo cambia el rendimiento, no la distribución de salida; aun así, la calidad se validó con umbrales de KL y top-1, no con benchmarks estándar publicados.
- La capa de salida del draft head se limita a los 98.304 tokens más usados en 4 bits; esto afecta solo al borrador, pero conviene verificar el comportamiento en dominios con vocabulario poco frecuente.
- El stack está afinado para codificación agéntica multiturno; el rendimiento en otras cargas (generación larga creativa, texto general) puede no reflejar las mismas ganancias.
- Idiomas soportados no disponibles en la información; no se puede confirmar cobertura multilingüe.
- Requiere GPU profesional (RTX PRO 6000) o DGX Spark; no se confirma funcionamiento en GPU consumer.
- El repo tiene 0 descargas y 1 like en el momento de la consulta; es una publicación reciente (diciembre de 2026) sin validación comunitaria amplia.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones específicas de sesgos en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero las recetas y scripts dependen de la imagen de vLLM y del checkpoint base, cuyas condiciones deben respetarse por separado.
- El modelo base está fijado a una revisión concreta; usar otra revisión puede invalidar el draft head.

## Enlaces

- Hugging Face (esta publicación): https://huggingface.co/diffbot/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Revisión del checkpoint base: 4d35041fcd017a5608bd83bb65388757919d029c
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
