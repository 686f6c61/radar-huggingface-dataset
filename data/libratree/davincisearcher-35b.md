# LibraTree/davinciSearcher-35B

## Resumen

daVinci-Searcher-35B es un agente de investigación profunda (deep research) desarrollado por LibraTree, obtenido mediante ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-35B-A3B. El modelo está diseñado para buscar en la web, leer páginas y ejecutar código Python con el objetivo de responder preguntas que requieren evidencia procedente de múltiples fuentes. La arquitectura subyacente es Qwen3.5-35B-A3B, un transformer de tipo MoE (mezcla de expertos) con 35B parámetros totales y aproximadamente 3B activos por token, según la nomenclatura del modelo base.

El entrenamiento se realizó sobre 2.000 trayectorias curadas, únicamente con aprendizaje supervisado, sin RLHF ni DPO. La innovación principal es la eficiencia de datos: con solo 2.000 trayectorias se consigue una mejora sustancial frente al modelo base en benchmarks de búsqueda agéntica, alcanzando un 66,4 % en BrowseComp y una media macro de 62,8 % en seis benchmarks, frente al 46,9 % del modelo base.

Es relevante ahora porque demuestra que el ajuste fino supervisado de bajo coste sobre un modelo MoE abierto puede competir con sistemas de deep research cerrados, y porque el checkpoint, el dataset de trayectorias y el código de inferencia se publican bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) |
| Parámetros totales | 35B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | ~3B (según la nomenclatura A3B del modelo base; no verificado) |
| Longitud de contexto | 262.144 tokens (longitud máxima de secuencia usada en entrenamiento) |
| Tipos de cuantización | BF16 (15 shards, ~72 GB); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas; los benchmarks incluyen evaluación en inglés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (15 shards en BF16) |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-35B-A3B |
| Tamaño del repositorio | 71,9 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura qwen3_5_moe del modelo base Qwen3.5-35B-A3B: un transformer de mezcla de expertos con 35B parámetros totales y aproximadamente 3B activos por token. El ajuste fino se realizó durante dos épocas con una longitud máxima de secuencia de 262.144 tokens, calculando la pérdida únicamente sobre los tokens del asistente (no sobre los tokens del usuario ni de las observaciones de herramientas).

Los datos de entrenamiento consisten en 2.000 trayectorias curadas. Las preguntas multi-salto se construyeron a partir de Wikidata ocultando nombres de entidades y enlazando pistas entre entidades. Para reducir el razonamiento repetitivo, se filtraron las trayectorias del profesor según la longitud de su turno de razonamiento más largo. Se conservaron ejemplos con respuestas finales tanto correctas como incorrectas. No se aplicó RLHF ni DPO: el entrenamiento es exclusivamente supervisado (SFT). El agente utiliza búsqueda web vía Serper, un modelo separado para resumir páginas (la configuración de referencia usa gpt-oss-120b) y SandboxFusion para la ejecución de Python.

## Capacidades

- Búsqueda web agéntica: formula consultas, recupera páginas y extrae evidencia de múltiples fuentes.
- Lectura de páginas y síntesis de evidencia procedente de varias fuentes.
- Ejecución de código Python mediante SandboxFusion para cálculos y verificación.
- Uso de herramientas (tool calling) y razonamiento multi-paso (multi-step reasoning).
- Investigación profunda (deep research) con trayectorias de herramienta completas y trazables.
- Capacidad multimodal de entrada image-text-to-text según el pipeline declarado, aunque la model card no detalla el uso de visión en el agente.
- Evaluación en inglés y chino (BrowseComp-zh), aunque no se declara lista oficial de idiomas.
- Modo conversacional.
- Etiquetas think: la model card no menciona explícitamente etiquetas de razonamiento, pero el modelo base Qwen3.5 las soporta; no confirmado para este ajuste.

## Casos de uso

- Investigación profunda automatizada: el agente descompone una pregunta compleja en consultas de búsqueda, lee páginas y ejecuta Python para verificar datos, devolviendo una respuesta con evidencia de múltiples fuentes. Es adecuado por su entrenamiento específico en trayectorias multi-salto (66,4 % en BrowseComp).
- Verificación de hechos con fuentes oficiales: preguntas del tipo "¿cuándo se publicó X?" con instrucción de verificar en una fuente oficial; el agente busca, lee y cita. La ventana de 262.144 tokens permite acumular muchas páginas en contexto.
- Asistentes de análisis competitivo o de mercado: recopilación de datos dispersos en la web y síntesis con ejecución de cálculos (porcentajes, comparativas) mediante el sandbox de Python.
- Automatización de informes técnicos: integración en pipelines que reciben una pregunta de investigación y devuelven un informe con la trayectoria completa de llamadas a herramientas, útil para auditoría.
- Evaluación y benchmarking de agentes: el checkpoint y el dataset de trayectorias (Trajectory-2K) sirven como referencia reproducible para investigar deep research con SFT de bajo coste.
- Asistente de búsqueda para dominios con datos públicos en Wikidata: las preguntas multi-salto construidas desde Wikidata son el dominio de entrenamiento, por lo que el modelo rinde especialmente bien en consultas encadenadas sobre entidades.
- Despliegue en entornos con GPUs NVIDIA mediante SGLang con tensor parallelism de 2 GPUs, integrándolo como servicio de agente en una API interna.

## Benchmarks y rendimiento

Resultados de pass@1 promediado sobre tres ejecuciones en los subconjuntos de evaluación de texto del paper. La media macro da el mismo peso a cada benchmark. En los tres benchmarks BrowseComp ambos modelos usan la estrategia discard-all (hasta cinco reintentos desde contexto limpio). El juez es gpt-oss-120b con cinco votos agregados por respuesta.

| Benchmark | Qwen3.5-35B-A3B | daVinci-Searcher-35B |
|---|---:|---:|
| BrowseComp | 34,6 % | 66,4 % |
| BrowseComp-zh | 43,8 % | 60,8 % |
| BrowseComp-Plus | 63,9 % | 73,6 % |
| HLE Verified | 36,4 % | 39,7 % |
| GAIA (text) | 66,7 % | 82,0 % |
| xbench-DeepSearch 2510 | 36,0 % | 54,0 % |
| Media macro | 46,9 % | 62,8 % |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los 15 shards suman ~72 GB de pesos, más KV cache y memoria de runtime; se recomienda al menos 2 GPUs con ~80 GB cada una (la configuración de referencia usa tensor parallelism de 2 GPUs con SGLang).
- GPUs recomendadas: 2× A100 80 GB o 2× H100 80 GB para BF16; no se documentan configuraciones de una sola GPU ni cuantizaciones GGUF/INT4.
- GPU de consumo (RTX 4090, 24 GB): no cabe en BF16; no se ha publicado una versión cuantizada que permita ejecutarlo en una sola GPU de consumo.
- Opciones de despliegue: SGLang (servidor de referencia, `inference/serve.sh --tp-size 2`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Servicios auxiliares necesarios: Serper (búsqueda web y extracción de páginas), un modelo de resumen de páginas (la referencia usa gpt-oss-120b) y SandboxFusion para ejecución de Python; requieren claves `SERPER_KEY_ID`, `SUMMARY_*` y `SANDBOX_FUSION_ENDPOINT`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BrowseComp | Media macro (6 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| daVinci-Searcher-35B | 35B totales / ~3B activos (no verificado) | 262.144 tokens | 66,4 % | 62,8 % | Apache 2.0 | Hugging Face |
| Qwen3.5-35B-A3B (base) | 35B totales / ~3B activos | 262.144 tokens (usado en el ajuste) | 34,6 % | 46,9 % | No disponible en la información | Hugging Face |
| Otros agentes de deep research | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada. La comparativa directa más relevante es con el modelo base, sobre el que daVinci-Searcher-35B mejora +31,8 puntos en BrowseComp y +15,9 puntos en la media macro.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al entrenarse sobre trayectorias generadas por un profesor y preguntas construidas desde Wikidata, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: aunque el agente está entrenado para citar evidencia, la evaluación usa un juez automático (gpt-oss-120b) con cinco votos, y el 39,7 % en HLE Verified indica que una parte sustancial de las preguntas difíciles sigue sin resolverse correctamente.
- Limitaciones de contexto e idioma: la model card no declara lista de idiomas; los benchmarks cubren inglés y chino, pero no hay evaluación multilingüe exhaustiva. El entrenamiento usa secuencias de hasta 262.144 tokens, pero no se documenta el comportamiento con contextos más largos.
- Dependencias externas en producción: el agente requiere Serper, un modelo de resumen separado y SandboxFusion; sin esos servicios no funciona como agente de búsqueda. La configuración de referencia depende de gpt-oss-120b, un modelo adicional de gran tamaño.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-35B-A3B tiene su propia licencia, que debe verificarse por separado.
- Caveats para producción: el repo pesa 71,9 GB en BF16 y requiere al menos 2 GPUs de 80 GB; no hay cuantizaciones publicadas. El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él. La evaluación se realizó con la estrategia discard-all y hasta cinco reintentos, lo que infla el coste de inferencia frente a una ejecución única.
- El modelo se publica con 63 descargas y 2 likes en el momento de la consulta, lo que indica una adopción aún muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/LibraTree/davinciSearcher-35B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Repositorio GitHub: https://github.com/GAIR-NLP/daVinci-Searcher
- Dataset de trayectorias: https://huggingface.co/datasets/LibraTree/davinciSearcher-Trajectory-2K
- Paper arXiv: https://arxiv.org/abs/2612.29038
- Guía de inferencia: https://github.com/GAIR-NLP/daVinci-Searcher/blob/main/docs/inference.md
- Protocolo de evaluación: https://github.com/GAIR-NLP/daVinci-Searcher/blob/main/docs/evaluation.md
- Licencia del checkpoint: https://huggingface.co/LibraTree/davinciSearcher-35B/blob/main/LICENSE
