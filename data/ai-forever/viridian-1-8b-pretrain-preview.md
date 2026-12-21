# ai-forever/Viridian-1-8B-Pretrain-Preview

## Resumen

Viridian-1-8B (Preview) es un modelo de lenguaje decoder-only híbrido desarrollado por ai-forever (Sberbank), con 8.000 millones de parámetros en el modelo principal más una cabeza de predicción multi-token (MTP) de 250 millones de parámetros destinada a decodificación especulativa. Su arquitectura combina capas KDA (atención lineal) y MLA (atención latente multi-cabeza) intercaladas en ocho grupos, unidas mediante Attention Residuals, y prescinde por completo de codificaciones posicionales explícitas (NoPE).

El checkpoint publicado es la fase de preentrenamiento (base model), entrenada sobre 5,26 billones de tokens con una ventana de contexto configurada de 4.096 tokens. La familia completa incluye fases posteriores de midtraining (hasta 256K de contexto) y SFT (21,6 mil millones de tokens), con foco en matemáticas y tareas agénticas, e incorporación de ruso durante el midtraining. La relevancia actual reside en que demuestra que un modelo denso de 8B con arquitectura híbrida puede soportar contexto nativo de 256K (extensible a 1M) con recall del 100 % en tareas NIAH de RULER, y que la combinación KDA + Attention Residuals mejora la estabilidad de entrenamiento y reduce la pérdida de entropía cruzada con el mismo presupuesto de tokens.

La licencia Apache 2.0, la publicación de recetas de entrenamiento completas y el uso de datasets con licencias permisivas lo convierten en una referencia útil para investigación en arquitecturas híbridas y para despliegue en entornos con requisitos de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only híbrida: 8 grupos intercalados con 24 capas KDA y 8 capas MLA, conectadas mediante Attention Residuals; NoPE (sin codificación posicional explícita); cabeza MTP de 250M parámetros |
| Parametros totales | 8.313.537.098 (modelo principal 8B + cabeza MTP 250M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens en este checkpoint (preentrenamiento); la arquitectura KDA soporta 256K nativos, extensibles a 1M en checkpoints posteriores |
| Tipos de cuantizacion | No disponible en la información proporcionada (la model card indica que la cuantización llegará en la release completa) |
| Idiomas soportados | Inglés (en) y ruso (ru); el ruso se introduce durante el midtraining |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (también compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only híbrido que alterna 24 capas KDA (atención lineal) con 8 capas MLA (atención latente multi-cabeza), organizadas en ocho grupos intercalados y conectadas mediante Attention Residuals. El modelo elimina por completo las codificaciones posicionales explícitas (NoPE). Las capas KDA habilitan una ventana de contexto nativa de 256K tokens, extensible a 1M. La variante Flash adapta los bloques MLA para usar Qwen Sparse Attention (QSA) junto con sliding-window attention (SWA) y attention sinks explícitos, logrando una aceleración superior a 4× en cargas de contexto largo. Se emplea model souping con pesos EMA tras cada etapa de entrenamiento para mejorar la estabilidad de los checkpoints.

El preentrenamiento consumió 5,26 billones de tokens, seguido de 400 mil millones de tokens de midtraining y 21,6 mil millones de tokens de SFT. El foco de entrenamiento son matemáticas y tareas agénticas, con datasets en ruso introducidos en el midtraining. Todos los datos de entrenamiento son públicos y con licencias permisivas. La cabeza MTP de 250M parámetros permite decodificación especulativa. La model card indica que la release completa incluirá un mayor presupuesto de tokens de preentrenamiento, alineamiento con RL agéntico y cuantización.

## Capacidades

- Generación de texto autoregresiva en inglés y ruso (este checkpoint es un base model, no un modelo instruido).
- Razonamiento matemático y tareas agénticas como foco declarado del entrenamiento (especialmente en las fases posteriores de midtraining y SFT).
- Procesamiento de contexto largo: 256K nativos en la arquitectura KDA, extensibles a 1M, con 100 % de recall en tareas NIAH de RULER según la model card.
- Decodificación especulativa mediante la cabeza MTP de 250M parámetros.
- Inferencia eficiente gracias a la combinación KDA + MLA y a la variante Flash con QSA, SWA y attention sinks.
- Compatibilidad con vLLM (plugin incluido) y con transformers mediante `trust_remote_code=True`.
- No se indica soporte de tool calling, function calling, visión, audio ni modo de razonamiento explícito en la información disponible para este checkpoint.

## Casos de uso

- Investigación en arquitecturas híbridas: el checkpoint de preentrenamiento permite reproducir y analizar el comportamiento de la combinación KDA + MLA + Attention Residuals sin codificación posicional, útil para estudios comparativos frente a transformers densos clásicos.
- Procesamiento de documentos largos en ruso e inglés: con los checkpoints de midtraining a 256K (extensibles a 1M) y 100 % de recall en NIAH, el modelo es adecuado para resumen y QA sobre contratos, informes técnicos o expedientes extensos.
- Generación de código y matemáticas en pipelines de investigación: el foco de entrenamiento en matemáticas y tareas agénticas hace que las fases SFT sean candidatas para evaluación en benchmarks de razonamiento y generación de código.
- Decodificación especulativa en producción: la cabeza MTP de 250M parámetros permite acelerar la generación en despliegues con vLLM sin necesidad de un modelo draft independiente.
- Despliegue en entornos con requisitos de contexto largo y presupuesto moderado: un modelo denso de 8B con ventana de 256K y licencia Apache 2.0 es viable en una sola GPU de 80 GB para cargas de contexto extendido.
- Fine-tuning y adaptación con datos propios: al ser un base model con licencia permisiva y recetas de entrenamiento publicadas, sirve como punto de partida para SFT o LoRA en dominios específicos en inglés y ruso.
- Evaluación de estabilidad de entrenamiento: los pesos EMA y las recetas abiertas permiten reproducir experimentos sobre model souping y Attention Residuals.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card afirma que el modelo establece un nuevo estado del arte entre LLMs híbridos densos de 8B y que compite con modelos de mayor coste, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni otros benchmarks en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16-17 GB para los 8.313 millones de parámetros (2 bytes por parámetro), más overhead de KV cache y activaciones.
- GPU recomendadas: A100 80 GB o H100 80 GB para contexto largo (256K) y despliegue con vLLM; A100 40 GB o L40S para contextos moderados.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 3090, RTX 4090) para contexto corto en bfloat16; con cuantización (no disponible aún en esta release) cabría en 12-16 GB.
- Opciones de despliegue: vLLM 0.34.0 con el plugin incluido (entorno Python 3.11.18) para serving nativo en GPU; transformers con `trust_remote_code=True` y dtype bfloat16 para uso en investigación. El backend KDA de referencia en PyTorch prioriza corrección y es lento en prefills largos.
- Latencia y throughput estimados: no disponibles. La model card indica una aceleración superior a 4× en cargas de contexto largo para la variante Flash con QSA, pero sin cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Viridian-1-8B (Preview) | 8B + 250M MTP | 4K en este checkpoint; 256K nativos en la arquitectura, extensibles a 1M | Híbrida KDA + MLA, NoPE, Attention Residuals | Apache 2.0 | Hugging Face, vLLM |
| Qwen3-8B | 8B | 32K nativo, extensible | Transformer denso | Apache 2.0 | Hugging Face, vLLM, Ollama |
| Llama 3.1 8B | 8B | 128K | Transformer denso | Llama 3.1 Community License | Hugging Face, vLLM, Ollama |
| Gemma 2 9B | 9B | 8K | Transformer denso con atención alternada | Gemma Terms of Use | Hugging Face, vLLM |

La comparativa se basa en categorías de tamaño y disponibilidad; no se dispone de resultados de benchmarks de Viridian-1-8B para establecer comparaciones cuantitativas de rendimiento.

## Limitaciones y advertencias

- Este checkpoint es un base model de preentrenamiento con contexto de 4.096 tokens: no está alineado para instrucciones ni para conversación multi-turno, y no debe usarse directamente como asistente.
- Riesgo de alucinación: al ser un modelo de preentrenamiento sin alineamiento, la generación puede producir contenido factualmente incorrecto o incoherente.
- Sesgos conocidos: no se documentan en la información disponible; el entrenamiento con datasets públicos y permisivos puede heredar sesgos de esos corpus.
- Limitaciones de idioma: solo inglés y ruso; el ruso se introduce en el midtraining, por lo que este checkpoint de preentrenamiento puede tener un rendimiento inferior en ruso que las fases posteriores.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no hay restricciones adicionales documentadas.
- Caveats para producción: la release es una preview; la model card anuncia una release completa con mayor presupuesto de tokens, RL agéntico y cuantización. El backend KDA de referencia en PyTorch es lento en prefills largos; para serving en producción se requiere vLLM 0.34.0 con el plugin incluido.
- El modelo requiere `trust_remote_code=True` en transformers, lo que implica ejecutar código personalizado del repositorio.
- La ventana de contexto de 4.096 tokens de este checkpoint limita su uso directo en tareas de contexto largo; para ello deben usarse los checkpoints de midtraining a 64K o 256K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-forever/Viridian-1-8B-Pretrain-Preview
- Checkpoint Midtrain 4K: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-4K-Preview
- Checkpoint Midtrain 64K: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-64K-Preview
- Checkpoint Midtrain 256K: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-256K-Preview
- Checkpoint Midtrain 256K Flash: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-256K-Flash-Preview
- Checkpoint SFT: https://huggingface.co/ai-forever/Viridian-1-8B-Preview-SFT
- Checkpoint SFT Flash: https://huggingface.co/ai-forever/Viridian-1-8B-Preview-SFT-Flash
- Artículo en Habr (ruso): https://habr.com/ru/companies/sberbank/articles/1112484/
