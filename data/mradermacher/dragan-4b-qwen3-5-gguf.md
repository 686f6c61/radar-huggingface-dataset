# mradermacher/Dragan-4B-Qwen3.5-GGUF

## Resumen

Dragan-4B-Qwen3.5-GGUF es la colección de cuantizaciones en formato GGUF del modelo base xtools-at/Dragan-4B-Croatian-Qwen3.5, publicada por el usuario mradermacher el 23 de diciembre de 2026. El modelo subyacente es un ajuste fino supervisado (SFT) sobre la arquitectura Qwen 3.5, con 4.326.350.848 parámetros, especializado en croata (hr) como idioma principal y con capacidades adicionales en inglés, chino, español, ruso y japonés.

El modelo está orientado a tareas de razonamiento, generación de código, uso de herramientas (tool calling) y conversación multi-turno, e incorpora rasgos de "uncensored" / "decensored" / "heretic" según las etiquetas del autor. Se distribuye como versiones estáticas de cuantización GGUF (de Q2_K a f16) para ejecución local con llama.cpp, Ollama u otros motores compatibles, lo que lo hace accesible en hardware de consumo. La publicación de mradermacher cumple la función de empaquetado y cuantización: el autor del modelo original es xtools-at, y la licencia del modelo es "other", lo que exige revisar los términos originales antes de cualquier uso comercial.

Su relevancia actual radica en la combinación de un modelo compacto de ~4B parámetros, especializado en croata, con etiquetas de razonamiento y tool-use, y una amplia matriz de cuantizaciones GGUF que reduce las barreras de despliegue en entornos de desarrollo e investigación sin GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen 3.5 (arquitectura transformer, ajustada con SFT; detalles internos no disponibles) |
| Parámetros totales | 4.326.350.848 (~4,3 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; también mmproj-Q8_0 y mmproj-f16 (suplemento multimodal); variantes imatrix/i1 en mradermacher/Dragan-4B-Qwen3.5-i1-GGUF |
| Idiomas soportados | croata (hr), inglés (en), chino (zh), español (es), ruso (ru), japonés (ja) |
| Licencia | other (etiqueta `license:other`; términos concretos no disponibles en la información proporcionada) |
| Formato de pesos | GGUF (cuantizaciones estáticas) y f16; el modelo base está en formato transformers |

## Arquitectura y entrenamiento

El modelo base Dragan-4B-Croatian-Qwen3.5 parte de la familia Qwen 3.5 y fue ajustado mediante SFT (supervised fine-tuning) según las etiquetas publicadas. No se proporciona información detallada sobre si hubo RLHF o DPO, ni sobre el número total de tokens de entrenamiento, la composición exacta del corpus o innovaciones técnicas específicas (por ejemplo, decodificación especulativa o mecanismos de atención lineal). Las etiquetas indican rasgos de "distilled", "uncensored", "decensored" y "heretic", lo que sugiere un proceso de alineación deliberadamente reducido o alterado en el ajuste.

Los datasets declarados en la model card son nueve: `xtools-at/Dragan-HR-Croatian-Synthetic-Reasoning-Gemini4-Neon-2200x`, `croguana/hy4-croatian-synthetic-v1`, `croguana/hr-wiki-instruct`, `croguana/hr-ner-chat`, `croguana/hr-arithmetic`, `Jackrong/DeepSeek-V4-Distill-8000x`, `Jackrong/Claude-opus-4.6-TraceInversion-9000x`, `Jackrong/Claude-opus-4.7-TraceInversion-5000x` y `lambda/hermes-agent-reasoning-traces`. La composición combina datos sintéticos de razonamiento en croata, instrucciones de Wikipedia en croata, NER, aritmética, trazas de razonamiento destiladas de modelos de mayor tamaño y trazas de agentes (Hermes). La model card no desglosa la mezcla proporcional ni revela la metodología de filtrado. mradermacher realizó la cuantización estática (marcada como `quantize_version: 2`, con `output_tensor_quantised: 1` y conversión desde formato HF).

## Capacidades

- Generación de texto conversacional multi-turno en croata e inglés, con soporte adicional en chino, español, ruso y japonés.
- Razonamiento (reasoning) mediante trazas destiladas de modelos superiores como DeepSeek V4 y Claude Opus 4.6 / 4.7.
- Generación y explicación de código (etiqueta `coding`).
- Uso de herramientas y function calling (etiqueta `tool-use`).
- Razonamiento multi-paso orientado a agentes, según la inclusión de `lambda/hermes-agent-reasoning-traces` en el entrenamiento.
- Tareas específicas del croata: procesamiento de NER, aritmética y consulta de instrucciones sobre contenido de Wikipedia en croata.
- Capacidades multimodales: el repositorio incluye ficheros `mmproj` (suplemento multimodal), lo que sugiere soporte de entrada multimodal (imagen) en el modelo base, aunque no se detalla el alcance.
- Ajuste con rasgos "uncensored"/"decensored"/"heretic", que suelen reducir las negativas del modelo ante peticiones sensibles.

## Casos de uso

- Atención al cliente en croata: el modelo puede gestionar conversaciones multi-turno en croata (su idioma principal) con razonamiento y tool calling para consultar APIs de pedidos o tickets, lo que lo hace adecuado para despliegues regionales.
- Generación de código asistida en producción: la etiqueta `coding` y el soporte de tool-use permiten integrarlo en pipelines de revisión o generación de fragmentos de código, aunque requiere validación en CI/CD por tratarse de un modelo de 4B.
- Agentes de automatización con múltiples pasos: las trazas de agente (Hermes) permiten construir flujos que encadenan varias llamadas a herramientas; la cuantización Q4_K_M (~2,9 GB) cabe en portátiles y servidores de bajo coste.
- Procesamiento de información en croata: NER, resumen de artículos de Wikipedia y respuestas sobre contenido enciclopédico, aprovechando los datasets `hr-wiki-instruct` y `hr-ner-chat`.
- Evaluación de modelos "uncensored" en investigación: útil para comparar comportamiento de alineación y tasas de rechazo frente a modelos alineados convencionalmente.
- Inferencia local en hardware de consumo: con las cuantizaciones Q2_K a Q4_K_M, es viable ejecutarlo en GPUs de gama media o incluso CPU con llama.cpp/Ollama para prototipado sin costes de API.
- Tareas multilingües de bajo recurso en Europa del Este: combina croata con inglés, ruso y español, útil para prototipos multilingües en mercados de pequeña escala donde los modelos generalistas tienen peor cobertura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el tamaño de fichero de cada cuantización marca un mínimo aproximado. Q2_K ~2,1 GB; Q4_K_M ~2,9 GB; Q5_K_M ~3,3 GB; Q6_K ~3,7 GB; Q8_0 ~4,7 GB; f16 ~8,8 GB. Sumar aproximadamente 10–20 % adicional para contexto y overhead del runtime.
- GPUs recomendadas: no hay recomendaciones específicas publicadas. Para f16 (8,8 GB) se requiere una GPU con más de ~10 GB de VRAM (RTX 3080/4080, RTX 4090, A100, H100). Para Q4_K_M (~2,9 GB) basta una GPU de 8 GB (RTX 3060, RTX 4060) o incluso una GTX 1660 6 GB en la mayoría de configuraciones.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones土层 Q2_K hasta Q8_0 en GPUs con 8 GB o más; f16 requiere 12 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Los ficheros `mmproj` habilitan el uso multimodal con llama.cpp (vision) si el runtime lo soporta. vLLM y TGI no son compatibles directamente con GGUF; para esos motores habría que usar el modelo base en formato transformers.
- Latencia y throughput: no disponible. Se desconoce si el autor ha publicado mediciones de tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Razonamiento / code | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dragan-4B-Qwen3.5-GGUF | ~4,3B | no disponible | Sí (etiquetas reasoning, coding) | other | Hugging Face (GGUF) |
| Qwen 2.5 3B Instruct | ~3B | 32K (según versión) | No específico | Apache 2.0 / Qwen license | Hugging Face, GGUF disponibles |
| Qwen 2.5 7B Instruct | ~7B | 32K–128K | No específico | Apache 2.0 / Qwen license | Hugging Face |
| Llama 3.2 3B Instruct | ~3B | 128K | Parcial | Llama 3.2 Community License | Hugging Face, GGUF |
| Gemma 2 2B | ~2B | 8K | No específico | Gemma Terms | Hugging Face, GGUF |

Nota: los modelos comparativos son referencias generales; no se dispone de resultados de benchmarks del modelo Dragan para comparar rendimiento numérico. La ventaja diferencial del modelo Dragan es su especialización en croata, el etiquetado de razonamiento/agentes y la disponibilidad inmediata de cuantizaciones GGUF de mradermacher.

## Limitaciones y advertencias

- Sesgos conocidos: es un modelo ajustado con datos sintéticos y de modelos propietarios; puede heredar sesgos de esos conjuntos. No se publica análisis de sesgo.
- Riesgo de alucinación: al ser un modelo de ~4B y con datos sintéticos, la probabilidad de inventar hechos es no trivial, especialmente fuera de croata e inglés.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; no debe asumirse ventanas largas sin verificación. Los idiomas secundarios (es, ru, ja, zh) tienen soporte valido pero sin datos de evaluación.
- Restricciones de licencia: la etiqueta `license:other` remite a los términos del modelo base y de Qwen 3.5; antes de uso comercial debe revisarse la licencia de xtools-at/Dragan-4B-Croatian-Qwen3.5 y la de Qwen 3.5.
- El calificativo "uncensored"/"heretic" implica que el modelo puede producir contenido que otros modelos rechazan; los responsables de producción deben añadir filtros y políticas de contenido propios.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) degradan rendimiento; para uso serio se recomienda Q4_K_M o superior.
- No hay pipeline definido en el Hub (`Pipeline: no disponible`), por lo que la integración con librerías de alto nivel (transformers pipeline) no está garantizada para estos GGUF.
- El modelo se publicó el 23-12-2026 y solo tiene 1 "like" y ~3.199 descargas, lo que indica poca validación comunitaria.
- El suplemento multimodal (`mmproj`) sugiere capacidades de visión, pero no hay documentación sobre su alcance ni calidad; no asumir soporte de imagen robusto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Dragan-4B-Qwen3.5-GGUF
- Modelo base original: https://huggingface.co/xtools-at/Dragan-4B-Croatian-Qwen3.5
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/Dragan-4B-Qwen3.5-i1-GGUF
- Página de descarga rápida del autor: https://hf.tst.eu/model#Dragan-4B-Qwen3.5-GGUF
- Guía de uso de GGUF de referencia (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ / peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Comparativa de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gracias del autor (nethype GmbH): https://www.nethype.de/
- Datasets de entrenamiento citados: https://huggingface.co/datasets/xtools-at/Dragan-HR-Croatian-Synthetic-Reasoning-Gemini4-Neon-2200x, https://huggingface.co/datasets/croguana/hy4-croatian-synthetic-v1, https://huggingface.co/datasets/croguana/hr-wiki-instruct, https://huggingface.co/datasets/croguana/hr-ner-chat, https://huggingface.co/datasets/croguana/hr-arithmetic, https://huggingface.co/datasets/Jackrong/DeepSeek-V4-Distill-8000x, https://huggingface.co/datasets/Jackrong/Claude-opus-4.6-TraceInversion-9000x, https://huggingface.co/datasets/Jackrong/Claude-opus-4.7-TraceInversion-5000x, https://huggingface.co/datasets/lambda/hermes-agent-reasoning-traces
