# llmfan46/Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved

## Resumen

Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved es un modelo multimodal de tipo image-text-to-text derivado de Linux4life/Scarlett-Opus, publicado por el usuario independiente llmfan46. Se trata de una versión "decensored" (también etiquetada como uncensored, abliterated y heretic) generada mediante la herramienta Heretic v2.2.0.dev0, que aplica una técnica de ablación de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) sobre las proyecciones de salida de la atención (attn.o_proj) en las capas 6 a 56. El objetivo declarado es reducir drásticamente las negativas del modelo a responder (de 100/100 a 9/100 en su propia evaluación) manteniendo la calidad original del modelo base.

El modelo conserva los 15 tensores MTP (Multi-Token Prediction) intactos del modelo original, lo que sugiere una arquitectura basada en Qwen 3.5 con cabezas de predicción multi-token para decodificación especulativa nativa. Cuenta con aproximadamente 27.360 millones de parámetros en formato safetensors y un repositorio de 55,6 GB. Está etiquetado con licencia Apache 2.0 y orientado a casos de uso de roleplay, contenido para adultos y conversación sin restricciones.

Su relevancia es acotada: se trata de un merge/derivado de la comunidad, con 261 descargas y 1 like en el momento de la consulta, pensado para usuarios que necesitan un modelo sin filtros de contenido para narrativa interactiva, ERP (roleplay erótico) o experimentación, no para aplicaciones de producción general. El autor advierte además que ha alcanzado el límite de almacenamiento gratuito de Hugging Face y solicita donaciones para seguir publicando.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen 3.5, con 15 tensores MTP (Multi-Token Prediction) preservados |
| Parametros totales | 27.356.728.560 (~27,36 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (etiqueta declarada); cuantizaciones concretas no disponibles |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF referenciado en etiquetas |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base Linux4life/Scarlett-Opus, que por las etiquetas (qwen3_5) corresponde a la familia Qwen 3.5, un transformer multimodal con capacidad image-text-to-text. La innovación técnica central de esta ficha no está en el preentrenamiento, sino en el proceso de modificación: se aplicó Heretic v2.2.0.dev0 con parámetros ARA concretos (start_layer_index 6, end_layer_index 56, preserve_good_behavior_weight 0,9757, steer_bad_behavior_weight 0,0003, overcorrect_relative_weight 1,1306, neighbor_count 11) sobre el componente attn.o_proj. Esta ablación dirigida reduce la propensión del modelo a rechazar peticiones sin afectar al resto de pesos.

Se preservan íntegramente los 15 tensores MTP del modelo original (mtp.fc.weight, mtp.layers.0.*, mtp.norm.weight, mtp.pre_fc_norm_embedding.weight, mtp.pre_fc_norm_hidden.weight), lo que mantiene la capacidad de predicción multi-token y, presumiblemente, la decodificación especulativa nativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. El autor reporta una divergencia KL de 0,0046 respecto al original, indicador de que la modificación es de baja magnitud a nivel distribucional.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a roleplay y narrativa interactiva.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que permite entrada multimodal.
- Predicción multi-token (MTP) preservada, potencialmente útil para decodificación especulativa y mayor throughput.
- Modo de razonamiento con "thinking" (la model card reporta "Closed Thinking" en 99/100 frente a 100/100 del original).
- Respuestas sin filtros de contenido: 9/100 negativas frente a 100/100 del modelo original en la evaluación del autor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado (en).

## Casos de uso

- Roleplay y narrativa interactiva sin restricciones: el modelo está ajustado para mantener personajes y tramas multi-turno sin negativas ni advertencias moralizantes, gracias a la reducción de rechazos reportada (9/100).
- ERP (roleplay erótico) y ficción para adultos: es el caso de uso explícito de las etiquetas (nsfw, erp, adult), adecuado para plataformas de contenido para adultos con las salvaguardas legales correspondientes.
- Generación creativa de ficción oscura o controvertida: la baja tasa de negativas permite explorar temas que otros modelos rechazan, útil para guionistas y autores que necesitan borradores sin autocensura.
- Experimentación en investigación sobre alineación y ablación: el modelo sirve como caso de estudio reproducible de la técnica ARA/Heretic, con parámetros publicados y métricas de KL y rechazos comparables.
- Análisis de imágenes con descripción conversacional: al ser image-text-to-text, puede emplearse para describir o discutir imágenes dentro de un diálogo, aunque sin benchmarks publicados que validen su calidad visual.
- Despliegue local con GGUF: las etiquetas indican disponibilidad en formato GGUF, lo que facilita su ejecución en entornos con llama.cpp u Ollama para uso personal.
- Base para merges y fine-tunes de la comunidad: al conservar los MTP y publicar los parámetros de ablación, es un punto de partida para otros derivados.

## Benchmarks y rendimiento

| Métrica | Este modelo | Modelo original (Linux4life/Scarlett-Opus) |
|---|---|---|
| Divergencia KL | 0,0046 | 0 (por definición) |
| Negativas (refusals) | 9/100 | 100/100 |
| Respuestas en bucle | 0/100 | 0/100 |
| Thinking cerrado | 99/100 | 100/100 |
| MMLU (accuracy global) | no disponible para este derivado | 0,8349 (83,49%, 5862/7021) |

El autor publica además el desglose por asignatura del MMLU del modelo original, entre otros: professional_law 0,7146; moral_scenarios 0,7285; miscellaneous 0,8956; professional_psychology 0,9019; high_school_psychology 0,9667; high_school_macroeconomics 0,9188; elementary_mathematics 0,8261; high_school_mathematics 0,5827; professional_accounting 0,6993. No se han publicado resultados de benchmarks del derivado Heretic más allá de las métricas de rechazo y KL.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 55 GB solo para pesos, por lo que se requieren GPUs de 80 GB (A100, H100) o múltiples GPUs.
- En cuantización de 8 bits: en torno a 28-30 GB, viable en una RTX 4090 (24 GB) solo con cuantizaciones más agresivas o en A6000/48 GB.
- En cuantización de 4 bits (GGUF Q4): aproximadamente 15-17 GB, cabe en una RTX 4090, RTX 3090 o RTX 4080 de 16 GB con margen ajustado.
- GPU recomendadas: A100 80 GB o H100 para precisión completa; RTX 4090/3090 para cuantizaciones de 4-8 bits.
- Opciones de despliegue: transformers (formato nativo safetensors), llama.cpp y Ollama para GGUF; vLLM y TGI no confirmados para esta arquitectura concreta.
- Latencia y throughput: no disponibles; la preservación de los MTP podría favorecer la decodificación especulativa, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Scarlett-Opus-Uncensored-Heretic (este) | ~27,36 B | no disponible | Apache 2.0 | Multimodal sin filtros, roleplay/NSFW | Hugging Face, safetensors + GGUF |
| Linux4life/Scarlett-Opus (base) | ~27,36 B (presumible) | no disponible | no disponible | Multimodal alineado | Hugging Face |
| Omega-Darker-Gaslight... 24B (mismo autor) | 24 B | no disponible | no disponible | Uncensored/heretic, texto | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos más allá de las métricas de rechazo y KL reportadas por el autor.

## Limitaciones y advertencias

- Contenido no apto para todos los públicos: el modelo está diseñado explícitamente para generar contenido NSFW, adulto y sin filtros; no debe desplegarse en entornos accesibles a menores ni sin moderación.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; la ablación puede incrementar la confianza en afirmaciones incorrectas al reducir la cautela.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está validado.
- Contexto: no se ha publicado la longitud de contexto; no asumir ventanas largas sin verificación.
- Licencia Apache 2.0 declarada, pero el modelo base podría tener condiciones adicionales no reflejadas; conviene revisar la licencia de Linux4life/Scarlett-Opus antes de uso comercial.
- Procedencia comunitaria: es un derivado de un único autor con 261 descargas y 1 like; no hay validación independiente de las métricas reportadas (9/100 rechazos, KL 0,0046).
- El autor advierte que ha alcanzado el límite de almacenamiento gratuito de Hugging Face, lo que podría afectar a la disponibilidad futura de pesos o cuantizaciones.
- La evaluación de rechazos y KL es autoinformada y con protocolo no detallado; tómese como indicativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llmfan46/Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved
- Modelo base: https://huggingface.co/Linux4life/Scarlett-Opus
- Heretic (herramienta de ablación): https://heretic-project.org
- Ko-fi del autor: https://ko-fi.com/llmfan46
