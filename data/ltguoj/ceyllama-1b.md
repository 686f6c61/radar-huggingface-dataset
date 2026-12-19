# ltguoj/CeyLLaMA-1B

## Resumen

CeyLLaMA-1B es un modelo de lenguaje causal trilingüe desarrollado por Ajintha Sivakulasingam (Universidad de Jaffna, Sri Lanka) mediante preentrenamiento continuado (continual pre-training) de Meta Llama 3.2 1B sobre el corpus periodístico CeyNews. Está diseñado para generación de texto y modelado de lenguaje en tamil de Sri Lanka, cingalés (sinhala) e inglés, tres idiomas con representación muy limitada en los modelos abiertos convencionales.

El modelo parte de la arquitectura decoder-only de Llama 3.2 1B (1.560.029.184 parámetros) y amplía el vocabulario del tokenizador de 128.256 a 144.640 tokens, adaptando en consecuencia las embeddings y la cabeza de modelado. La adaptación se realizó con LoRA (rango 16, alpha 32) sobre capas de atención, feed-forward, embeddings y language modelling head, con una longitud de secuencia de 512 y un lote efectivo de 8, y los pesos entrenados se fusionaron en el checkpoint final.

Su relevancia radica en que cubre un hueco poco atendido: modelos base abiertos con cobertura real de lenguas de Sri Lanka, publicados bajo la licencia Llama 3.2 Community License y con pesos en safetensors listos para usar con Transformers. No obstante, se trata de un modelo base sin ajuste de instrucciones, con un corpus de preentrenamiento continuado relativamente pequeño (unos 181,1 millones de subtokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal language model), basado en Llama 3.2 1B |
| Parametros totales | 1.560.029.184 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; la longitud de secuencia usada en entrenamiento fue 512 |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | tamil de Sri Lanka (ta), cingalés/sinhala (si), inglés (en) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (checkpoint Transformers fusionado, ~4,29 GB) |
| Vocabulario | 144.640 tokens (ampliado desde 128.256) |
| Modelo base | meta-llama/Llama-3.2-1B |

## Arquitectura y entrenamiento

CeyLLaMA-1B es un transformer decoder-only de 1.560 millones de parámetros derivado de Llama 3.2 1B. La modificación estructural principal es la expansión del vocabulario del tokenizador de 128.256 a 144.640 tokens, con las embeddings y la language modelling head redimensionadas para acomodar los tokens nuevos. El checkpoint final es un merge de los adaptadores LoRA en los pesos base.

El entrenamiento consistió en preentrenamiento continuado sobre el corpus CeyNews (aproximadamente 181,1 millones de subtokens en los tres idiomas), con LoRA de rango 16 y alpha 32 aplicado a capas de atención, capas feed-forward, embeddings y language modelling head. La longitud de secuencia fue de 512 tokens y el lote efectivo de 8. No se documenta en la información disponible el uso de RLHF, DPO ni ajuste por instrucciones; el modelo se presenta explícitamente como base language model.

## Capacidades

- Generación de texto y completado de secuencias en tamil de Sri Lanka, sinhala e inglés.
- Modelado de lenguaje y evaluación de perplejidad en los tres idiomas.
- Representación mejorada de vocabulario específico de Sri Lanka gracias a la ampliación del tokenizador a 144.640 tokens.
- Punto de partida para fine-tuning supervisado, instruction tuning, adaptación de dominio y fine-tuning eficiente en parámetros (PEFT).
- No dispone de ajuste de instrucciones ni de modo conversacional documentado.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües limitadas a los tres idiomas indicados.

## Casos de uso

- Modelado y generación de texto periodístico en tamil de Sri Lanka y sinhala: el modelo se preentrenó específicamente sobre el corpus CeyNews, por lo que es adecuado para tareas de continuación de texto y generación de titulares o párrafos en el dominio informativo de Sri Lanka.
- Investigación en adaptación de lenguas de bajos recursos: sirve como checkpoint base para estudiar preentrenamiento continuado, ampliación de vocabulario y transferencia multilingüe en el contexto de Sri Lanka.
- Punto de partida para instruction tuning en tamil y sinhala: al ser un modelo base, se puede aplicar SFT o DPO para construir asistentes conversacionales en esos idiomas, algo escaso en el ecosistema abierto.
- Clasificación y etiquetado de texto en lenguas de Sri Lanka: mediante fine-tuning de la cabeza de clasificación o evaluación de perplejidad por clase, útil para moderación de contenido o análisis de noticias.
- Generación aumentada por recuperación (RAG) en contextos locales: combinado con un índice documental en tamil o sinhala, puede emplearse para responder consultas sobre documentación local tras un ajuste de instrucciones.
- Adaptación de dominio con PEFT: su tamaño de 1,56B permite fine-tuning con LoRA en GPUs de gama media para dominios concretos (salud, legal, administración pública) en los tres idiomas cubiertos.
- Experimentos de evaluación de perplejidad multilingüe: el modelo publica métricas de PPL por idioma que pueden servir de referencia en estudios comparativos de modelos para lenguas de Sri Lanka.

## Benchmarks y rendimiento

La model card solo reporta perplejidad (PPL) por idioma sobre datos de evaluación específicos de cada lengua:

| Idioma | Perplejidad |
|---|---:|
| Tamil de Sri Lanka | 5,53 |
| Sinhala | 4,48 |
| Inglés | 12,29 |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 3,1 GB solo para pesos (1,56B parámetros), más overhead de activaciones y caché KV; aproximadamente 4-5 GB en la práctica.
- En cuantización de 8 bits: alrededor de 1,6-2 GB de VRAM; en 4 bits, en torno a 1 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4070, RTX 4090); A100/H100 no son necesarias para inferencia.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más en fp16 y en tarjetas de 4 GB con cuantización.
- Opciones de despliegue: Transformers (soporte oficial documentado), text-generation-inference (etiqueta tgi en el Hub), endpoints compatibles; llama.cpp/Ollama no están documentados oficialmente, aunque la arquitectura Llama permitiría conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La longitud de secuencia de entrenamiento fue 512, lo que sugiere que el rendimiento puede degradarse en contextos muy largos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CeyLLaMA-1B | 1,56B | no disponible (entrenado con secuencia 512) | ta (Sri Lanka), si, en | Llama 3.2 Community License | Hugging Face (ltguoj/CeyLLaMA-1B) |
| meta-llama/Llama-3.2-1B | 1,24B | 128K tokens (según ficha de Meta) | multilingüe (8 idiomas oficiales, sin sinhala ni tamil de Sri Lanka) | Llama 3.2 Community License | Hugging Face |
| Modelos abiertos para sinhala/tamil | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas especializadas en sinhala y tamil de Sri Lanka no está disponible en la información proporcionada. Frente a su modelo base, CeyLLaMA-1B añade cobertura de vocabulario y preentrenamiento en los dos idiomas de Sri Lanka, a costa de un contexto de entrenamiento más corto documentado (512) y de un corpus de adaptación reducido (~181M subtokens).

## Limitaciones y advertencias

- Es un modelo base sin instruction tuning: no debe esperarse comportamiento conversacional ni seguimiento de instrucciones sin fine-tuning previo.
- El corpus de preentrenamiento continuado es pequeño (~181,1 millones de subtokens) y de dominio periodístico (CeyNews), por lo que el conocimiento fuera de ese dominio y registro puede ser limitado.
- La perplejidad en inglés (12,29) es notablemente peor que en tamil (5,53) y sinhala (4,48), lo que sugiere posible degradación del rendimiento en inglés respecto al modelo base original.
- No se documentan sesgos conocidos, riesgos de alucinación ni evaluaciones de seguridad en la model card.
- La longitud de contexto efectiva no está documentada; el entrenamiento usó secuencias de 512 tokens, por lo que contextos largos pueden degradar la calidad.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar sus términos antes de desplegar en producción.
- No hay cuantizaciones oficiales publicadas ni soporte documentado en llama.cpp/Ollama, lo que puede requerir conversión manual.
- El modelo tiene muy poca tracción en el Hub (84 descargas, 0 likes) y no se ha publicado paper ni evaluación externa, por lo que su calidad más allá de la perplejidad reportada no está verificada de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ltguoj/CeyLLaMA-1B
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Corpus CeyNews: https://zenodo.org/records/20579021
- Referencia arXiv citada en los tags (attention): https://arxiv.org/abs/1910.09700
