# ai-forever/Viridian-1-8B-Midtrain-256K-Flash-Preview

## Resumen

Viridian-1-8B-Midtrain-256K-Flash-Preview es un modelo de lenguaje decoder-only híbrido desarrollado por ai-forever (Sberbank) dentro de la familia Viridian. Combina 24 capas KDA (atención lineal) y 8 capas MLA (Multi-head Latent Attention) intercaladas en ocho grupos, con Attention Residuals como mecanismo de conexión entre bloques. El modelo tiene 8.351 millones de parámetros en el cuerpo principal más una cabeza de predicción multi-token (MTP) de 250 millones de parámetros orientada a decodificación especulativa.

La variante Flash adapta los bloques MLA para emplear Qwen Sparse Attention (QSA) junto con sliding-window attention (SWA) y attention sinks explícitos, lo que según el autor proporciona una aceleración superior a 4× en cargas de contexto largo. El modelo omite por completo codificaciones posicionales explícitas (NoPE) y soporta una ventana nativa de 262.144 tokens, extensible hasta 1M.

Se trata de un checkpoint de midtraining (etapa 3, variante Flash), no de un modelo ajustado con SFT ni alineado con RLHF. Está entrenado sobre 5,26 billones de tokens en pretraining, 400.000 millones en midtraining y 21.600 millones en SFT, con foco en matemáticas, tareas agénticas y datos en ruso introducidos durante el midtraining. Es relevante porque demuestra que arquitecturas híbridas de 8B pueden competir con modelos de mayor tamaño en contexto largo manteniendo eficiencia de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only híbrida: 24 capas KDA + 8 capas MLA en 8 grupos intercalados, con Attention Residuals y NoPE |
| Parametros totales | 8.351.287.882 (8B cuerpo principal + 250M cabeza MTP) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos (extensible a 1M) |
| Tipos de cuantizacion | No disponible en este checkpoint (el autor anuncia cuantizaciones para la release completa) |
| Idiomas soportados | Inglés (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere trust_remote_code) |

## Arquitectura y entrenamiento

La arquitectura es una transformer híbrida decoder-only que alterna capas KDA (atención lineal con estado recurrente) y capas MLA (atención latente multi-cabeza) en ocho grupos intercalados. Los bloques se conectan mediante Attention Residuals, que según el autor mejoran la estabilidad de entrenamiento y reducen la pérdida de entropía cruzada con el mismo presupuesto de tokens. El modelo elimina las codificaciones posicionales explícitas (NoPE) por completo. En la variante Flash, los bloques MLA incorporan Qwen Sparse Attention junto con sliding-window attention y attention sinks explícitos para acelerar el prefill en contextos largos.

El entrenamiento se estructuró en tres fases: pretraining con 5,26 billones de tokens y contexto de 4K; midtraining en tres etapas (4K con 151.030 millones de tokens, 64K con 150.860 millones y 256K con 100.120 millones); y SFT con 21.600 millones de tokens a 64K de contexto. Este checkpoint concreto corresponde a la etapa Midtrain Stage 3 Flash, con 33.000 millones de tokens a 256K más 4.000 millones adicionales. Se aplicó model souping con pesos EMA tras cada etapa para mejorar la estabilidad de los checkpoints. El autor indica que todos los datos de entrenamiento son públicos y están bajo licencias permisivas, y que se publican las recetas completas de entrenamiento, mezclas de datasets y código de evaluación.

## Capacidades

- Generación de texto autoregresiva en inglés y ruso, con foco declarado en matemáticas y tareas agénticas.
- Procesamiento de contexto largo nativo de 262.144 tokens, extensible a 1M, con 100% de recall en tareas NIAH (RULER) según el autor.
- Decodificación especulativa mediante la cabeza MTP de 250 millones de parámetros.
- Razonamiento multi-paso y tareas agénticas como área prioritaria de entrenamiento (el alineamiento con RL agéntico se anuncia para la release completa).
- Inferencia eficiente gracias a la combinación de capas KDA (lineales) y MLA con sparse attention en la variante Flash.
- Compatibilidad con vLLM mediante plugin incluido y con Transformers usando trust_remote_code.
- No es un modelo de chat: es un checkpoint base de midtraining, por lo que no incorpora formato de conversación ni ajuste instructivo.

## Casos de uso

- Procesamiento de documentos largos: análisis y resumen de contratos, informes o expedientes de hasta 262K tokens en una sola pasada, aprovechando la ventana nativa y el recall del 100% en NIAH. Adecuado porque evita técnicas de chunking y recuperación que introducen pérdida de contexto.
- Razonamiento matemático en pipelines de evaluación: el entrenamiento prioriza matemáticas, por lo que sirve como base para fine-tuning específico en resolución de problemas y generación de demostraciones paso a paso.
- Agentes autónomos de múltiples pasos: la cabeza MTP y el foco en tareas agénticas permiten acelerar la generación de secuencias de acciones en bucles de planificación, aunque el alineamiento RL agéntico llegará en la release completa.
- Atención al cliente en ruso e inglés: el modelo cubre ambos idiomas de forma nativa, lo que permite desplegar sistemas bilingües sin modelos separados por idioma. Requiere fine-tuning SFT o usar el checkpoint SFT Flash de la familia.
- Servicio de inferencia de alto rendimiento con vLLM: la combinación de KDA y sparse attention en la variante Flash reduce el coste de prefill en contextos largos (más de 4× de aceleración según el autor), lo que lo hace apto para servir cargas con prompts extensos en GPU únicas.
- Generación de código y completado de repositorios: el contexto de 256K permite incluir múltiples ficheros de un proyecto en el prompt para tareas de completado y refactorización, aunque el modelo no está específicamente ajustado para código.
- Investigación en arquitecturas híbridas: al publicarse recetas completas, datasets y código de evaluación, sirve como referencia reproducible para estudiar KDA, MLA, Attention Residuals y NoPE en modelos de 8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor afirma en la model card que el modelo establece un nuevo estado del arte entre LLMs híbridos densos de 8B y que logra 100% de recall en NIAH dentro de RULER, pero no se incluyen tablas numéricas de MMLU, GSM8K, HumanEval ni comparativas cuantitativas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16,7 GB solo para pesos (8.351M parámetros × 2 bytes), más overhead de KV cache y activaciones. Con contexto de 256K la KV cache puede ser significativa, aunque las capas KDA reducen el estado recurrente frente a atención completa.
- GPU recomendadas: A100 40GB/80GB, H100 80GB para contexto completo de 256K; L40S o RTX 6000 Ada para contextos medios.
- Cabe en GPU consumer: sí en RTX 4090 (24 GB) para contextos moderados en bfloat16; para contexto completo conviene cuantización (no disponible todavía en este checkpoint) o GPUs con más memoria.
- Opciones de despliegue: vLLM 0.34.0 con el plugin incluido (recomendado para GPU, Python 3.11.18 en entorno separado); Transformers con trust_remote_code (backend KDA de referencia en PyTorch, lento en prefills largos); no se menciona soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor indica una aceleración superior a 4× en cargas de contexto largo para la variante Flash frente a la variante no Flash, sin cifras absolutas.

## Comparativa con modelos similares

No se han proporcionado datos cuantitativos de benchmarks que permitan una comparativa numérica fiable. A continuación se compara a nivel de especificaciones con alternativas de tamaño y categoría similares.

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Viridian-1-8B-Midtrain-256K-Flash-Preview | 8,35B (+250M MTP) | 262K (ext. 1M) | Híbrida KDA+MLA, NoPE | Apache 2.0 | Hugging Face (preview) |
| Llama 3.1 8B | 8B | 128K | Transformer densa | Llama 3.1 Community | Hugging Face |
| Qwen3 8B | 8B | 128K (ext. 1M con RoPE scaling) | Transformer densa | Apache 2.0 | Hugging Face |
| Mistral 7B v0.3 | 7,3B | 32K | Transformer densa con GQA | Apache 2.0 | Hugging Face |

La ventaja diferencial de Viridian es la ventana nativa de 262K con arquitectura híbrida y decodificación especulativa integrada; su desventaja actual es que este checkpoint es de midtraining (sin SFT ni alineamiento) y no tiene cuantizaciones publicadas.

## Limitaciones y advertencias

- Es un checkpoint de midtraining, no un modelo instructivo ni de chat: no sigue instrucciones de conversación y requiere fine-tuning o usar el checkpoint SFT Flash de la familia.
- Riesgo de alucinación propio de un modelo base sin alineamiento con RLHF/DPO; no se han publicado evaluaciones de seguridad ni de sesgos.
- Cobertura lingüística limitada a inglés y ruso; no se garantiza rendimiento en castellano ni en otros idiomas.
- El backend KDA de referencia en PyTorch es lento para prefills largos; para producción con contexto largo es necesario usar la integración con vLLM.
- Requiere trust_remote_code en Transformers, lo que implica ejecutar código del autor; conviene auditar el código antes de desplegar en entornos sensibles.
- Sin cuantizaciones publicadas en este checkpoint, lo que dificulta el despliegue en GPU consumer con contexto completo.
- El autor anuncia una release completa con mayor presupuesto de pretraining, alineamiento RL agéntico y cuantizaciones; este preview puede quedar obsoleto.
- El contexto efectivo de servicio de 256K debe verificarse en producción: la model card indica que el contexto de entrenamiento de 64K queda registrado en max_position_embeddings para el checkpoint SFT Flash, lo que sugiere posibles diferencias entre ventana de servicio y ventana de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-256K-Flash-Preview
- Checkpoint Pretrain: https://huggingface.co/ai-forever/Viridian-1-8B-Pretrain-Preview
- Checkpoint Midtrain 4K: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-4K-Preview
- Checkpoint Midtrain 64K: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-64K-Preview
- Checkpoint Midtrain 256K: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-256K-Preview
- Checkpoint SFT: https://huggingface.co/ai-forever/Viridian-1-8B-Preview-SFT
- Checkpoint SFT Flash: https://huggingface.co/ai-forever/Viridian-1-8B-Preview-SFT-Flash
- Artículo en Habr (ruso): https://habr.com/ru/companies/sberbank/articles/1112484/
