# ltg/norbert-doc-score-1b

## Resumen

`ltg/norbert-doc-score-1b` es un clasificador de calidad documental para noruego desarrollado por LTG (Language Technology Group). Se trata de un fine-tuning de `ltg/norbert4-xlarge`, un modelo de arquitectura GPT-BERT (encoder bidireccional con atención completa), que cuenta con 987.459.843 parámetros y una ventana de contexto de 10.240 tokens.

El modelo resuelve un problema concreto de curación de corpus: puntuar en una sola pasada forward la utilidad de un documento para preentrenamiento, junto con cuatro subpuntuaciones diagnósticas (sustancia, estructura de razonamiento, calidad lingüística y limpieza) y diez flags independientes de defectos y seguridad (incluyendo detección de idioma incorrecto, spam, traducción automática severa, corrupción de codificación y contenido NSFW o tóxico). Fue destilado a partir de 200.000 documentos anotados por DeepSeek-V4-Flash con una rúbrica específica de utilidad para preentrenamiento en noruego, y se empleó para curar el corpus `ltg/norwegian-hq-corpus`.

Su relevancia actual radica en que cubre paridad entre bokmål, nynorsk y riksmål, soporta documentos largos mediante una ventana `head_mid_tail`, y se distribuye con licencia Apache 2.0, lo que lo hace directamente utilizable en pipelines de filtrado de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-BERT (encoder bidireccional, familia NorBERT4) |
| Parametros totales | 987.459.843 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 10.240 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite bfloat16 y float32 en inferencia) |
| Idiomas soportados | noruego (bokmål, nynorsk, riksmål); detecta danés moderno y sueco como `wrong_language` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 3,9 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional de la familia NorBERT4 (arquitectura GPT-BERT) con 987 millones de parámetros, derivado de `ltg/norbert4-xlarge`. La inferencia se realiza en una única pasada forward bidireccional que produce simultáneamente una puntuación holística continua en escala 0,0-5,0, probabilidades ordinales calibradas para los niveles 0 a 5, cuatro subpuntuaciones en la misma escala y diez probabilidades independientes de defectos.

El entrenamiento consistió en destilación supervisada a partir de 200.000 documentos diversos anotados por DeepSeek-V4-Flash bajo una rúbrica dedicada de utilidad para preentrenamiento en noruego. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Como innovaciones técnicas destacables, el modelo incorpora un helper de ventana `head_mid_tail` (50% inicio + `</s>` + 25% centro + `</s>` + 25% final) para documentos que superan los 10.240 tokens, y usa automáticamente FlashAttention-2 sin padding en GPUs CUDA SM ≥ 8.0 cuando `flash-attn` está instalado, con fallback a PyTorch SDPA o atención eager en GPUs más antiguas, ROCm, MPS y CPU.

## Capacidades

- Clasificación de calidad documental en escala continua 0,0-5,0 con probabilidades ordinales calibradas para niveles 0 a 5.
- Cuatro subpuntuaciones diagnósticas: `substance`, `reasoning_structure`, `language_quality` y `cleanliness`.
- Diez flags independientes de defectos y seguridad: `spam_injection`, `snippet_aggregator`, `wrong_language`, `mt_severe`, `encoding_corruption`, `listing_or_template`, `paywall_or_truncated`, `commercial_pitch`, `seo_filler` y `nsfw_or_toxic`.
- Detección de idioma incorrecto: separa danés moderno, sueco y otros idiomas del noruego.
- Paridad entre bokmål (incluidas formas radicales), nynorsk y riksmål conservador.
- Manejo de documentos largos hasta 10.240 tokens mediante ventana `head_mid_tail`.
- Inferencia portable en CUDA, ROCm, MPS y CPU.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de corpus de preentrenamiento: el modelo puntúa cada documento en una pasada y permite descartar aquellos con `score` bajo o con flags de defecto activos, tal como se hizo para construir `ltg/norwegian-hq-corpus`.
- Deduplicación y control de calidad en pipelines de datos web: los flags `snippet_aggregator`, `seo_filler` y `listing_or_template` permiten eliminar páginas de agregadores y contenido generado para posicionamiento SEO antes de indexar.
- Detección de contenido no noruego en corpus etiquetados como noruegos: el flag `wrong_language` separa danés moderno y sueco, evitando contaminación del corpus con idiomas vecinos.
- Control de calidad de traducciones automáticas: el flag `mt_severe` identifica documentos con traducción automática de baja calidad, útil en pipelines de datos multilingües.
- Moderación previa de contenido: el flag `nsfw_or_toxic` actúa como filtro ortogonal de seguridad antes de incorporar documentos a un corpus o a un índice de búsqueda.
- Evaluación de calidad en repositorios documentales: las subpuntuaciones `substance`, `reasoning_structure`, `language_quality` y `cleanliness` permiten priorizar documentos en un archivo o biblioteca digital según su utilidad.
- Detección de documentos truncados o con paywall: el flag `paywall_or_truncated` identifica artículos incompletos que no aportan información completa al corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en bfloat16 (987 millones de parámetros) más el overhead de activaciones; en float32, en torno a 4 GB.
- GPU recomendadas: cualquier GPU CUDA con SM ≥ 8.0 (A100, H100, RTX 3090, RTX 4090) aprovecha FlashAttention-2; en GPUs anteriores, ROCm, MPS o CPU se usa el fallback a SDPA o atención eager.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; también en GPUs con 4-6 GB en bfloat16.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (código personalizado en `modeling_gptbert.py`, clase `GptBertForDocumentScoring`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El modelo incluye `model.prepare_for_inference()` para plegar pesos de LayerNorm y acelerar la inferencia en PyTorch puro, y `score_texts(...)` con mini-batching ordenado por longitud.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas con modelos alternativos en la información proporcionada. Como referencia estructural, el modelo base `ltg/norbert4-xlarge` comparte arquitectura y tamaño, pero no es un clasificador de calidad documental. No se identifican en la información disponible otros clasificadores de calidad documental para noruego con los que comparar parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado con anotaciones de un modelo (DeepSeek-V4-Flash), puede heredar los sesgos de ese anotador.
- Riesgo de alucinación: no aplica en sentido generativo, pero las puntuaciones y probabilidades son predicciones calibradas y pueden ser incorrectas en documentos atípicos o de dominio muy especializado.
- Limitación de contexto: documentos de más de 10.240 tokens se truncan mediante la ventana `head_mid_tail`, por lo que parte del contenido intermedio puede no evaluarse.
- Limitación de idioma: el modelo está diseñado para noruego (bokmål, nynorsk, riksmål); no se ha validado su comportamiento en otros idiomas más allá de la detección `wrong_language`.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios.
- Caveat para producción: requiere `trust_remote_code=True` por el código personalizado en `modeling_gptbert.py`, lo que implica ejecutar código del autor; conviene auditar ese archivo antes de desplegarlo en entornos sensibles.
- El modelo no genera texto ni soporta tool calling; debe integrarse como componente de clasificación dentro de un pipeline mayor.

## Enlaces

- Hugging Face: https://huggingface.co/ltg/norbert-doc-score-1b
- Modelo base: https://huggingface.co/ltg/norbert4-xlarge
- Corpus curado: https://huggingface.co/datasets/ltg/norwegian-hq-corpus
- Repositorio NorBERT3 (imagen y referencia de la familia): https://huggingface.co/ltg/norbert3-base
