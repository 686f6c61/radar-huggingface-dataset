# mradermacher/Dragan-4B-Qwen3.5-i1-GGUF

## Resumen
Dragan-4B-Qwen3.5-i1-GGUF es la recopilación de cuantizaciones GGUF generadas por mradermacher a partir del modelo xtools-at/Dragan-4B-Croatian-Qwen3.5, un modelo afiliado a la familia Qwen3.5 de aproximadamente 4.326 millones de parámetros orientado al croata (*hrvatski*) y con soporte multilingüe adicional (inglés, chino, español, ruso y japonés). El modelo base ha sido ajustado mediante instrucciones supervisadas (SFT) sobre datasets sintéticos de razonamiento, código, uso de herramientas y conversación, e incluye trazas de destilación de modelos propietarios (DeepSeek-V4, Claude Opus 4.6/4.7) y trazas de agentes.

La relevancia de esta publicación reside en ofrecer variantes con cuantización por imatrix (nomenclatura `i1`) que permiten ejecutar un modelo de 4.300 M de parámetros en GPU de consumo con tamaños desde 1,6 GB (IQ1_S) hasta 3,7 GB (Q6_K), manteniendo al menos en las cuantizaciones medias un equilibrio razonable entre calidad y velocidad. Es especialmente interesante para desarrolladores interesados en modelos de idiomas minoritarios europeos, ajustes desinhibidos (`uncensored`, `decensored`) y pipelines orientados a agentes con tool calling en contextos multilingües.

Además, según la model card, el modelo base es un modelo de visión, por lo que los archivos `mmproj` correspondientes se distribuyen en el repositorio estático `Dragan-4B-Qwen3.5-GGUF`.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (modelo base `xtools-at/Dragan-4B-Croatian-Qwen3.5`); detalles internos no disponibles |
| Parametros totales | 4.326.350.848 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | imatrix `i1`: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, Q4_0, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | hr, en, zh, es, ru, ja |
| Licencia | other (heredada del modelo base; no detallada) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Qwen3.5 del modelo base `xtools-at/Dragan-4B-Croatian-Qwen3.5`, un transformer de aproximadamente 4.300 M de parámetros con capacidades multimodales de visión según la model card. El ajuste se realizó mediante SFT (instrucciones supervisadas) integrando datos sintéticos en croata, trazas de razonamiento y destilación de modelos como DeepSeek-V4 y Claude Opus 4.6/4.7, así como trazas de agentes Hermes. Los datasets declarados incluyen `xtools-at/Dragan-HR-Croatian-Synthetic-Reasoning-Gemini4-Neon-2200x`, `croguana/hy4-croatian-synthetic-v1`, `croguana/hr-wiki-instruct`, `croguana/hr-ner-chat`, `croguana/hr-arithmetic`, `Jackrong/DeepSeek-V4-Distill-8000x`, `Jackrong/Claude-opus-4.6-TraceInversion-9000x`, `Jackrong/Claude-opus-4.7-TraceInversion-5000x` y `lambda/hermes-agent-reasoning-traces`.

Esta publicación no es un modelo entrenado desde cero, sino la cuantización GGUF del modelo base con `imatrix` (`quantize_version: 2`, `output_tensor_quantised: 1`, conversión desde formato Hugging Face). Las cuantizaciones `i1` de mradermacher emplean la matriz de importancia generada específicamente para este modelo, lo que suele mejorar la fidelidad frente a cuantizaciones estáticas de tamaño equivalente. No se dispone de detalles explícitos sobre composición exacta del dataset, número de tokens de entrenamiento ni uso de RLHF/DPO.

## Capacidades
- Generación de texto conversacional en croata, inglés, chino, español, ruso y japonés.
- Razonamiento multi-paso y destilación de trazas de modelos avanzados (DeepSeek-V4, Claude Opus).
- Generación de código y tareas de programación.
- Uso de herramientas y function calling, orientado a agentes.
- Capacidades multimodales de visión (el base es un modelo de visión; los `mmproj` están en el repositorio estático).
- Modo conversacional de múltiples turnos y estilo desinhibido (`uncensored`, `decensored`, etiquetado como `heretic`).
- Relleno de NER y aritmética en croata (según los datasets de entrenamiento declarados).
- Etiquetas `think` mencionadas implícitamente por los datasets de razonamiento (traza interna del modelo).

## Casos de uso
- Atención al cliente en croata: el modelo puede gestionar conversaciones multi-turno en el idioma local, algo poco frecuente entre modelos abiertos de 4.000 M.
- Asistente de código multilingüe: generación y revisión de fragmentos de código con soporte de tool calling en pipelines de CI/CD.
- Pipelines de agentes con function calling: al estar entrenado con trazas de agentes Hermes, resulta adecuado para orquestar herramientas en tareas cortas.
- Procesamiento de NER en croata: extracción de entidades nombradas en textos en croata, aprovechando el dataset `croguana/hr-ner-chat`.
- Educación y cálculo en croata: resolución de entrenamientos aritméticos y preguntas guiadas en contexto escolar.
- Prototipado en local con cuantizaciones pequeñas: variantes IQ1_S/IQ2_XXS permiten probar el modelo en equipos con muy poca VRAM (menos de 2 GB de pesos).
- Asistente multimodal ligero: si se añade el `mmproj` del repositorio estático, puede usarse para preguntas sobre imágenes en aplicaciones de escritorio.
- Análisis de conversaciones multilingües: el soporte de seis idiomas habilita tareas de clasificación o resumen en contextos europeos y no europeos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: entre ~2,1 GB (IQ1/IQ2) y ~4,3 GB (Q6_K o fp16 en el modelo base) solo para pesos; hay que añadir KV cache y overhead del runner.
- GPU recomendadas: RTX 3060/4060/4090 (cualquiera con ≥6 GB de VRAM ejecuta cómodamente las variantes Q4_K_M o superiores); GPU de datacenter como A100, H100 o L40S para servir en producción con batching.
- Cabe en GPU de consumo: sí, en tarjetas con 4-8 GB de VRAM usando cuantizaciones IQ2-IQ4; IQ1_S (1,6 GB) permite incluso GPUs integradas o CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF (llama-server, text-generation-webui) y endpoints `endpoints_compatible` según la etiqueta del Hub.
- Latencia y throughput: no se han publicado mediciones específicas en la información disponible; en una RTX 4090 con Q4_K_M se espera una generación de decenas de tokens por segundo, pero es una estimación general no confirmada por el autor.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dragan-4B-Qwen3.5-i1 (este) | ~4,33 B | no disponible | hr, en, zh, es, ru, ja | Other | GGUF en HF |
| xtools-at/Dragan-4B-Croatian-Qwen3.5 (base) | ~4,33 B | no disponible | hr, en, zh, es, ru, ja | Other | safetensors en HF |
| mradermacher/Dragan-4B-Qwen3.5-GGUF (estático) | ~4,33 B | no disponible | hr, en, zh, es, ru, ja | Other | GGUF estático |
| Qwen3/Qwen3.5 originales de 4B (referencia de familia) | ~4 B | no disponible en la información | multilingüe | Apache 2.0 (según Qwen, no confirmado) | HF |

La comparación directa con otros modelos abiertos de ~4.000 M orientados al croata no está disponible en la información proporcionada. La diferencia principal frente al base y al repositorio estático es el método de cuantización (imatrix `i1` frente a estático y ausencia del archivo `mmproj` que se distribuye aparte).

## Limitaciones y advertencias
- Licencia `other` sin condiciones detalladas: es imprescindible revisar la licencia del modelo base antes de un uso comercial.
- Modelo etiquetado como `uncensored`, `decensored` y `heretic`: la alineación de seguridad es más laxa que en modelos comerciales; debe usarse con filtros adicionales en producción.
- Riesgo de alucinación presente, como en cualquier modelo de 4.300 M; especialmente al cuantizar a IQ1 o IQ2, donde el autor advierte expresamente de calidad muy baja.
- Contexto máximo y comportamiento en ventanas largas no documentados en la información disponible.
- El soporte para español no está garantizado más allá de la etiqueta `es` en los metadatos; no hay evaluación publicada en castellano.
- El modelo base es de visión; si se usa solo este repositorio GGUF sin el `mmproj` correspondiente del repositorio estático, se pierde la capacidad multimodal.
- Repositorio de gran tamaño (55,8 GB por la suma de cuantizaciones); conviene descargar solo la variante elegida.
- No se han publicado benchmarks independientes que validen las afirmaciones de razonamiento/código destiladas.

## Enlaces
- Repositorio GGUF (imatrix): https://huggingface.co/mradermacher/Dragan-4B-Qwen3.5-i1-GGUF
- Repositorio GGUF estático y `mmproj`: https://huggingface.co/mradermacher/Dragan-4B-Qwen3.5-GGUF
- Modelo base: https://huggingface.co/xtools-at/Dragan-4B-Croatian-Qwen3.5
- Página de descarga agregada del autor: https://hf.tst.eu/model#Dragan-4B-Qwen3.5-i1-GGUF
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Datasets de entrenamiento: https://huggingface.co/datasets/xtools-at/Dragan-HR-Croatian-Synthetic-Reasoning-Gemini4-Neon-2200x, https://huggingface.co/datasets/croguana/hy4-croatian-synthetic-v1, https://huggingface.co/datasets/croguana/hr-wiki-instruct, https://huggingface.co/datasets/croguana/hr-ner-chat, https://huggingface.co/datasets/croguana/hr-arithmetic, https://huggingface.co/datasets/Jackrong/DeepSeek-V4-Distill-8000x, https://huggingface.co/datasets/Jackrong/Claude-opus-4.6-TraceInversion-9000x, https://huggingface.co/datasets/Jackrong/Claude-opus-4.7-TraceInversion-5000x, https://huggingface.co/datasets/lambda/hermes-agent-reasoning-traces
