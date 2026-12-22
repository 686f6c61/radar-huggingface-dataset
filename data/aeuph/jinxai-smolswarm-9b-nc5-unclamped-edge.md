# AEUPH/jinxai-smolswarm-9b-nc5-unclamped-edge

## Resumen

`jinxai-smolswarm-9b-nc5-unclamped-edge` es un derivado cuantizado y reestructurado del modelo base `HuggingFaceSwarms/SmolSwarm-9B`, publicado por el usuario AEUPH bajo la arquitectura propietaria denominada JINXAI NC5-UE (Sparse Boundary Routing). El modelo aplica una representación dispersa de tipo "null-core" en la que aproximadamente el 92 % del interior de cada matriz de pesos se colapsa en operaciones de salto (skip-ops) que no se transmiten, mientras que el 8 % restante de los bordes por fila se preserva en FP16 sin recorte (unclamped) para retener pesos atípicos de atención.

El resultado declarado por el autor es una reducción del tamaño del repositorio de 17,53 GB a 6,0 GB (factor 2,92x) sobre 358 tensores lineales cuantizados con una media efectiva de 2,562 bits por peso. La propuesta encaja en el nicho de modelos de 9B orientados a despliegue en el borde (edge AI) y a enrutado de deltas dispersos mediante el protocolo MCP 2.0 del propio autor.

La relevancia actual es limitada y debe matizarse: se trata de un experimento de cuantización extrema con pérdida de fidelidad considerable (similitud coseno media de 0,64064), sin idiomas declarados, sin benchmarks publicados y con una model card centrada en métricas de compresión más que en capacidades del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del base `HuggingFaceSwarms/SmolSwarm-9B` reestructurado con manifold disperso NC5-UE (null-core + bordes sin recorte); tag `qwen3_5` |
| Parametros totales | No disponible de forma explícita; el nombre indica 9B y el tamaño original del base es 17,53 GB |
| Parametros activos | No disponible (no se declara que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantización NC5-UE propia: interior colapsado a skip-ops (92 %) y bordes FP16 sin recorte (8 % por fila); media efectiva de 2,562 bits/peso en 358 tensores lineales |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo no es un entrenamiento desde cero, sino una transformación de pesos del base `HuggingFaceSwarms/SmolSwarm-9B` (etiquetado con la arquitectura `qwen3_5`). La transformación NC5-UE divide cada matriz en un "null-core" interior de densidad cero (0/0/0/0/0) que se sustituye por skip-ops y no se transmite por la red, y unos bordes exteriores por fila (8 %) que se mantienen en FP16 sin recorte uniforme a `{-1, 0, +1}`. El autor declara dos guardarraíles: un gobernador de densidad de borde por fila (≤ 10 %, para evitar divergencia de warp) y un techo suave de outliers solo por encima de `|x| > 1e4`.

No se documenta el proceso de entrenamiento del base (número de tokens, composición del dataset, RLHF/DPO), ni si el derivado requirió ajuste posterior. Las métricas declaradas de la transformación son: retención de pesos atípicos del 100,00 %, similitud coseno media de 0,64064 y RMSE medio de 0,011413. La reconstrucción se realizó, según la model card, sobre una GPU NVIDIA A16 en Vultr.

## Capacidades

- Generación de texto y conversación en modo multi-turno (pipeline `text-generation`, tag `conversational`).
- Capacidad de razonamiento, código y matemáticas: no verificable; no hay benchmarks ni evaluación publicada.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no declaradas (campo de idiomas vacío).
- Capacidades especiales: enrutado de deltas dispersos mediante el portal MCP 2.0 del autor (72 herramientas vivas declaradas); no es una capacidad del modelo en inferencia estándar.
- Modo de pensamiento (etiquetas think): no documentado.

## Casos de uso

- Despliegue en dispositivos de borde con memoria limitada: el tamaño de 6,0 GB permite cargar el modelo en GPUs de consumo de 8 GB o en placas integradas con 8-16 GB de memoria unificada, a costa de una fidelidad reducida (coseno 0,64064).
- Experimentación en cuantización extrema: sirve como referencia reproducible para investigar técnicas de poda estructurada con preservación de outliers frente a cuantizaciones uniformes de 2-3 bits.
- Prototipado de enrutado MCP: el autor publica un portal MCP 2.0 y un estimador de offload para ComfyUI, de modo que el modelo puede usarse como cliente de prueba en flujos de herramientas distribuidas.
- Generación de texto conversacional de bajo coste en entornos de desarrollo: útil para pruebas de integración de pipelines de texto donde el requisito principal es el tamaño del artefacto y no la calidad final.
- Evaluación comparativa de derivados: permite medir el impacto de la compresión NC5-UE frente al base SmolSwarm-9B en tareas concretas antes de adoptar la técnica en producción.
- Investigación sobre robustez numérica: los guardarraíles declarados (densidad de borde y techo de outliers) son un caso de estudio para evitar explosiones de Inf/NaN en cuantizaciones agresivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las únicas métricas publicadas son de compresión y fidelidad de reconstrucción de pesos, no de calidad de tarea:

| Metrica | Valor |
|---|---|
| Tamano original del base | 17,53 GB |
| Tamano del manifold NC5-UE | 6,0 GB (2,92x menor) |
| Tensores lineales cuantizados | 358 |
| Bits efectivos por peso | 2,562 |
| Retencion de pesos atipicos | 100,00 % |
| Similitud coseno media | 0,64064 |
| RMSE medio | 0,011413 |
| SHA-256 | 01b623bfc35e9b8713de75218750b9778a0a03c47f9d753b529f1460c18b5816 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,0 GB para los pesos en el formato safetensors publicado, más overhead de activaciones y KV cache (no cuantificado en la información disponible).
- GPU recomendadas: el autor declara haber reconstruido el modelo en NVIDIA A16; para inferencia, cualquier GPU con ≥ 8 GB de VRAM debería poder cargar los pesos.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores (RTX 3060 Ti, RTX 4060 Ti, RTX 3070, RTX 4070, RTX 4090). No se especifica si el formato requiere kernels personalizados compatibles con GPUs consumer.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. La model card menciona un portal MCP 2.0 y un estimador de offload para ComfyUI, pero no un runtime de inferencia estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| jinxai-smolswarm-9b-nc5-unclamped-edge | ~9B (base) | No disponible | Apache 2.0 | Hugging Face (100 descargas) | Cuantizacion NC5-UE a 2,562 bits/peso, 6,0 GB |
| HuggingFaceSwarms/SmolSwarm-9B | 9B | No disponible | No disponible | Hugging Face | Modelo base sin cuantizar, 17,53 GB |
| Alternativas de 9B cuantizadas a 2-3 bits | 7-9B | Variable | Variable | Hugging Face | No disponible en la informacion proporcionada |

No se dispone de datos de benchmarks ni de otros derivados comparables en la información proporcionada, por lo que la comparativa se limita a parámetros de tamaño, licencia y disponibilidad.

## Limitaciones y advertencias

- Fidelidad reducida: la similitud coseno media de 0,64064 indica una divergencia notable respecto al base; la calidad de generación puede degradarse de forma significativa.
- Ausencia total de benchmarks: no hay evaluación de MMLU, HumanEval, GSM8K ni de ninguna tarea, lo que impide validar el rendimiento real.
- Idiomas no declarados: no se puede asumir soporte multilingüe ni siquiera un idioma principal.
- Dependencia de un formato propietario: la representación NC5-UE (null-core + bordes sin recorte) puede requerir kernels o runtimes específicos no documentados; la carga en vLLM, llama.cpp u Ollama no está garantizada.
- Sesgos: no documentados; al heredar del base, arrastra los sesgos del modelo original, desconocidos en esta ficha.
- Riesgo de alucinación: no evaluado; con una cuantización agresiva de 2,562 bits/peso es esperable un aumento de errores factuales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `HuggingFaceSwarms/SmolSwarm-9B`, no declarada en la información disponible.
- Model card orientada a marketing técnico: las métricas publicadas son de compresión, no de calidad; el modelo tiene 100 descargas y 0 likes, sin validación de la comunidad.
- Fecha de creación declarada: 2026-12-21, lo que debe tenerse en cuenta al evaluar la madurez del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AEUPH/jinxai-smolswarm-9b-nc5-unclamped-edge
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Portal MCP 2.0: https://mcp.dubwarz.live/
- Estimador de offload para ComfyUI: https://mcp.dubwarz.live/comfy-estimator
- Repositorio MCP: https://github.com/aeuphoraex/jinxai-nexus-mcp
- Wiki técnico: https://github.com/aeuphoraex/jinxai-nexus-mcp/wiki
- Comunidad: https://www.reddit.com/r/dubwarz/
