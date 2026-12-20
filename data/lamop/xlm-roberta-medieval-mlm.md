# LaMOP/xlm-roberta-medieval-mlm

## Resumen

xlm-roberta-medieval-mlm es un modelo de lenguaje enmascarado (masked language modeling) desarrollado por LaMOP, un laboratorio de investigación francés vinculado a los estudios medievales. Se trata de un fine-tuning de FacebookAI/xlm-roberta-base especializado en latín medieval y francés antiguo/medieval, orientado a tareas de relleno de máscaras (fill-mask) y puntuación de plausibilidad de frases históricas.

El modelo parte de la arquitectura XLM-RoBERTa Base (transformer encoder-only) con 278.295.186 parámetros y una ventana de contexto de 512 tokens, la estándar de la familia RoBERTa. No es un modelo generativo: está diseñado para predecir tokens enmascarados y puntuar secuencias, lo que lo hace útil en humanidades digitales para tareas de normalización, corrección y análisis filológico de textos medievales.

Su relevancia radica en la escasez de modelos especializados en latín medieval y francés antiguo con licencia permisiva (MIT) y pesos abiertos en formato safetensors, lo que facilita su integración en pipelines de investigación filológica y edición crítica digital.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (XLM-RoBERTa Base) |
| Parametros totales | 278.295.186 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (estándar de XLM-RoBERTa Base) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; no se documentan cuantizaciones GGUF) |
| Idiomas soportados | la (latín), fro (francés antiguo), frm (francés medio) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | fill-mask |
| Modelo base | FacebookAI/xlm-roberta-base |
| Tamaño del repo | 1.1 GB |
| DOI | 10.57967/hf/12604 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de XLM-RoBERTa Base, un transformer encoder-only con 12 capas, 768 dimensiones de representación y 12 cabezas de atención, preentrenado originalmente por Facebook AI sobre 100 idiomas. La especialización se ha realizado mediante masked language modeling sobre corpus de latín medieval y francés antiguo/medieval, aunque la model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de regularización o curriculum learning.

La innovación principal no es arquitectónica sino de dominio: el modelo adapta las representaciones multilingües de XLM-RoBERTa al registro lingüístico medieval, mejorando la predicción de tokens en contextos donde el latín clásico y el francés moderno fallan. La model card documenta dos modos de uso: `fill-mask` para predicción de tokens y scoring por log-probabilidad media para evaluar la plausibilidad de frases (útil para detección de errores de copia o variantes textuales). No se documenta el uso de RLHF, DPO ni decodificación especulativa, lo cual es coherente con un modelo encoder-only.

## Capacidades

- Predicción de tokens enmascarados (fill-mask) en latín medieval y francés antiguo/medieval.
- Puntuación de plausibilidad de secuencias mediante log-probabilidad media por token.
- Detección implícita de errores textuales (por comparación de scores entre variantes).
- Procesamiento de textos filológicos con vocabulario histórico (antropónimos, topónimos, fórmulas diplomáticas).
- Capacidades multilingües limitadas a los tres códigos declarados (la, fro, frm); el modelo base aporta cobertura multilingüe residual.
- No soporta generación de texto libre, tool calling, agentes ni razonamiento multi-paso (es encoder-only).
- No soporta visión ni audio.

## Casos de uso

- Edición crítica digital: el modelo permite puntuar variantes textuales de manuscritos medievales comparando log-probabilidades medias, ayudando al editor a decidir entre lecturas alternativas en aparatos críticos.
- Normalización de latín medieval: dado un fragmento con abreviaturas o formas corruptas, `fill-mask` propone tokens plausibles según el contexto diplomático (por ejemplo, fórmulas como "Comes <mask> Nerra dedit terram").
- Detección de errores de copia: el scoring por log-probabilidad permite identificar duplicaciones o omisiones (como el ejemplo "dedit dedit" documentado en la model card, con score -2.48 frente a -1.97 de la versión correcta).
- Análisis de antropónimos y topónimos: el modelo predice nombres propios plausibles en contextos históricos, útil para desambiguación onomástica en corpus de cartularios.
- Enriquecimiento de corpus para humanidades digitales: integrable en pipelines de procesamiento de textos latinos y franceses medievales para anotación automática de tokens enmascarados en proyectos de corpus.
- Investigación filológica comparada: permite comparar la plausibilidad de formas latinas frente a romances en documentos bilingües o de transición lingüística.
- Clasificación indirecta mediante embeddings: aunque no está documentado, los embeddings del encoder pueden extraerse para tareas downstream (NER histórico, clasificación de documentos), si bien requeriría fine-tuning adicional no incluido en el repo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye ejemplos cualitativos de `fill-mask` y scoring sobre frases de ejemplo ("Comes de Nerra dedit terram Sancti Germani" con score 0.995 para el token "de"), sin métricas agregadas como perplexity, accuracy en datasets de validación ni comparaciones sistemáticas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.1 GB en fp32 (278M parámetros × 4 bytes) o ~0.55 GB en fp16. Con overhead de activaciones y batch pequeño, cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para estas últimas.
- Cabe en consumer GPU: sí, en cualquier GPU moderna (incluso integradas con ≥2 GB) y en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (pipeline `fill-mask`), TorchScript, ONNX Runtime; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplica a encoder-only en la mayoría de estos servidores).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Para un modelo de 278M parámetros en GPU consumer, se espera latencia de decenas de milisegundos por frase corta, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LaMOP/xlm-roberta-medieval-mlm | 278M | 512 | la, fro, frm | MIT | Hugging Face |
| FacebookAI/xlm-roberta-base | 278M | 512 | 100 idiomas | MIT | Hugging Face |
| LatinBERT (Bowman et al.) | ~110M (BERT-base) | 512 | la | MIT (según repo) | GitHub / Hugging Face |
| PhilBERTa / Latin models (varios) | variable | 512 | la | variable | Hugging Face |

La comparativa principal es con XLM-RoBERTa Base: el modelo de LaMOP comparte arquitectura y tamaño, pero está especializado en registro medieval, lo que debería mejorar la perplejidad en corpus históricos a costa de degradar ligeramente el rendimiento en lenguas modernas. Frente a LatinBERT, el modelo de LaMOP cubre también francés antiguo y medieval, ampliando su aplicabilidad a corpus romances. No se dispone de benchmarks comparativos publicados que cuantifiquen estas diferencias.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre corpus medievales, hereda sesgos de los textos fuente (perspectiva eclesiástica, nobiliaria, europea occidental); no se documenta análisis de sesgo.
- Riesgo de alucinación: en fill-mask, el modelo siempre propone tokens plausibles estadísticamente, aunque no existan en el texto original; el scoring debe interpretarse como plausibilidad lingüística, no como verdad histórica.
- Limitaciones de contexto: 512 tokens, insuficiente para documentos completos o pasajes extensos; requiere fragmentación.
- Limitaciones de idioma: cobertura declarada solo para la, fro y frm; el rendimiento en latín clásico o francés moderno no está garantizado y puede degradarse respecto al modelo base.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución; no hay restricciones documentadas adicionales.
- Caveats para producción: el modelo es encoder-only, no genera texto; no debe usarse como chatbot ni para tareas generativas. La model card no documenta evaluación sistemática, por lo que su uso en producción requiere validación propia. El repo tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere escasa validación comunitaria.
- La model card está redactada en francés y contiene erratas ("Utilistion", "taches"); no afecta al modelo pero sí a la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/LaMOP/xlm-roberta-medieval-mlm
- DOI: https://doi.org/10.57967/hf/12604
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper de XLM-RoBERTa (referencia del base): https://arxiv.org/abs/1911.02116
- Repositorio de transformers: https://github.com/huggingface/transformers
