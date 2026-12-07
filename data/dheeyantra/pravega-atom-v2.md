# dheeyantra/pravega-atom-v2

## Resumen

Pravega-Atom v2 es un modelo de lenguaje de 708 millones de parámetros con arquitectura transformer decoder-only, desarrollado por dheeyantra y entrenado desde cero (sin pesos preentrenados de ningún tipo). Su rasgo diferencial es el foco en lenguas de escritura índica: cubre 11 lenguas índicas junto a inglés, árabe, español, francés, alemán, ruso y cinco lenguas del sudeste asiático y chino, sumando 23 idiomas. La versión v2 amplía el modelo original (645,6M parámetros, 18 idiomas) con un tokenizador mayor y 27,5B tokens adicionales de preentrenamiento, hasta un total de 76,4B tokens vistos.

El modelo emplea una combinación de innovaciones publicadas y de licencia permisiva: normas de subcapa reordenadas al estilo OLMo-2, QK-norm por cabeza al estilo Qwen3 y un patrón de atención local:global 5:1 inspirado en Gemma-3 (aunque en esta release todas las capas usan atención completa). El tokenizador SentencePiece crece de 128.000 a 176.733 piezas para cubrir las cinco nuevas lenguas, y reserva seis tokens de control para formatos de chat y tool calling posteriores.

Es relevante por su escala contenida (708M parámetros, embeddings atados, contexto de 32.768 tokens) y por haberse entrenado íntegramente en una única GPU de consumo profesional (NVIDIA RTX Pro 6000 Blackwell de 24 GB), lo que lo convierte en un caso interesante para investigación de entrenamiento desde cero en presupuestos reducidos. Es un modelo base, no instruido: no soporta chat ni tool calling sin ajuste fino adicional. Su licencia es exclusivamente de investigación, sin uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (DheeForCausalLM) con normas de subcapa reordenadas, QK-norm por cabeza y patrón local:global 5:1 (atención completa en todas las capas en esta release) |
| Parámetros totales | 707.995.648 (embeddings: 226,2M, 32%) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | No disponible (solo se documenta carga en bfloat16) |
| Idiomas soportados | 23: asamés, bengalí, guyaratí, hindi, canarés, malabar, maratí, oriya, panyabí, sánscrito, tamil, telugu, inglés, árabe, español, francés, alemán, ruso, malayo, tailandés, indonesio, vietnamita y chino |
| Licencia | dhee-research-only-v1.0 (solo investigación, sin uso comercial) |
| Formato de pesos | safetensors (con `modeling_dhee.py` y `tokenizer.model` SentencePiece; requiere `trust_remote_code=True`) |

Otras especificaciones de arquitectura: 28 capas, tamaño oculto 1280, 10 cabezas de consulta y 2 de clave/valor (GQA 5:1), dimensión de cabeza 128, tamaño de FFN 3456, vocabulario de 176.739 (176.733 piezas SentencePiece más 6 tokens de control) y embeddings atados.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only que combina tres componentes publicados y de licencia permisiva: las normas de subcapa reordenadas de OLMo-2 (la norma se aplica a la salida de cada subcapa dentro del residual, para controlar el crecimiento de la norma de activación con la profundidad), la QK-norm por cabeza de Qwen3 (normaliza consultas y claves de cada cabeza de forma independiente, manteniendo estable el logit máximo de atención, que se mantuvo en torno a 14 durante todo el entrenamiento) y el patrón de intercalado local:global 5:1 de Gemma-3, integrado en la arquitectura para atención de contexto largo eficiente, aunque en esta release todas las capas ejecutan atención completa. El trabajo propio del autor es la combinación, el tokenizador, el corpus y los pesos; la implementación deriva únicamente de código de referencia Apache-2.0.

El entrenamiento se organiza en tres etapas. Las etapas 1 y 2, compartidas con v1, cubren 93.231 pasos y 48,9B tokens sobre un corpus de 30,0B tokens en 18 idiomas. La etapa 3, nueva, añade 52.452 pasos a 524.288 tokens por paso, es decir, 27,5B tokens sobre una mezcla de 23 idiomas: 2,50B tokens de cada una de las cinco lenguas nuevas (malayo, tailandés, indonesio, vietnamita y chino) y 0,83B tokens de cada una de las 18 lenguas ya establecidas como repaso. Se usa un schedule Warmup-Stable-Decay con LR máximo de 3e-4 decaído a 3e-5 y estado de optimizador nuevo por el cambio de vocabulario. El optimizador es Muon para las matrices ocultas 2-D (481,7M parámetros) y AdamW para embeddings, LM head y normas, con z-loss para estabilidad de la escala de logits y tamaño de bloque de 8.192. Todo el entrenamiento se ejecutó en una única NVIDIA RTX Pro 6000 Blackwell de 24 GB. No se documenta RLHF ni DPO: es un checkpoint base.

## Capacidades

- Generación de texto multilingüe en 23 idiomas, con especial cobertura de escrituras índicas (asamés, bengalí, guyaratí, hindi, canarés, malabar, maratí, oriya, panyabí, sánscrito, tamil y telugu).
- Modelo base: no ha sido entrenado para instrucciones, diálogo ni chat, por lo que no sigue instrucciones de forma fiable sin ajuste fino.
- Sin soporte nativo de tool calling ni function calling; los seis tokens de control reservados (`<|sys|>`, `<|user|>`, `<|assistant|>`, `<|tool_call|>`, `<|tool_result|>`, `<|end|>`) están pensados para fine-tuning posterior.
- Sin soporte de agentes ni razonamiento multi-paso entrenado.
- Sin capacidades de visión ni audio.
- Capacidad de continuación de texto y modelado de lenguaje puro; se recomienda muestreo (temperatura en torno a 0,7) en lugar de decodificación greedy, que tiende a bucles de repetición en continuaciones largas a esta escala.
- Contexto de 32.768 tokens para modelado de documentos largos.

## Casos de uso

- Investigación sobre entrenamiento desde cero: sirve como referencia reproducible de un pipeline completo (tokenizador, corpus multilingüe, Muon + AdamW, schedule WSD) ejecutado en una sola GPU de 24 GB, útil para estudiar decisiones de arquitectura y estabilidad de entrenamiento.
- Modelado de lenguaje para lenguas índicas de bajos recursos: permite experimentar con perplejidad y generación en asamés, oriya, sánscrito o panyabí, idiomas con poca cobertura en modelos abiertos de este tamaño.
- Base para ajuste fino supervisado en tareas concretas: al ser un checkpoint base con embeddings atados y contexto de 32K, es un punto de partida razonable para fine-tuning de clasificación, resumen o extracción en dominios específicos.
- Punto de partida para instrucción y tool calling: los seis tokens de control reservados permiten construir formatos de chat y de llamada a funciones; el autor publica Dhee-Pravega-Atom-IT v2 como referencia de ese ajuste.
- Evaluación comparativa de tokenizadores multilingües: el vocabulario de 176.733 piezas SentencePiece permite estudiar la eficiencia de tokenización en escrituras índicas frente a tokenizadores de modelos mayores.
- Experimentos de destilación o como modelo alumno: su tamaño de 708M y contexto de 32K lo hacen manejable para destilar conocimiento desde modelos mayores en entornos de investigación con recursos limitados.
- Generación de texto en aplicaciones de investigación lingüística: continuación de corpus, generación de datos sintéticos para anotación o aumentación de datasets en lenguas de bajos recursos, siempre dentro del marco de uso de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 1,4 GB para los pesos (708M parámetros a 2 bytes), más overhead de activaciones y caché KV; con contexto completo de 32.768 tokens la caché KV aumenta de forma notable, aunque el GQA 5:1 (2 cabezas KV) la reduce frente a atención multi-cabeza completa.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para contexto corto en bfloat16; para contexto largo se recomienda 16 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; el propio autor entrenó el modelo en una RTX Pro 6000 Blackwell de 24 GB.
- Opciones de despliegue: la carga documentada es vía `transformers` con `trust_remote_code=True` y `modeling_dhee.py`; al ser una arquitectura personalizada, la compatibilidad con vLLM, llama.cpp, Ollama o TGI no está garantizada ni documentada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Pravega-Atom v2 | 708M | 32.768 | 23 (11 índicas) | Solo investigación | Entrenado desde cero, sin instrucción |
| Dhee-Pravega-OG Atom (v1) | 645,6M | No disponible | 18 | Solo investigación | Versión previa; v2 añade 5 idiomas y 27,5B tokens |
| Dhee-Pravega-Atom-IT v2 | No disponible | No disponible | No disponible | No disponible | Versión instruida del mismo autor, ajustada para chat y tool calling |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia dhee-research-only-v1.0: permite investigación académica, evaluación, benchmarking, red-teaming, docencia y experimentación personal, pero prohíbe el uso comercial; las licencias comerciales se negocian con el autor.
- Modelo base sin ajuste de instrucciones: no es adecuado para agentes, function calling ni diálogo sin fine-tuning previo.
- Riesgo de alucinación inherente a un modelo de 708M parámetros entrenado sobre 76,4B tokens; la calidad factual en dominios especializados es limitada.
- Decodificación greedy propensa a bucles de repetición en continuaciones largas; se recomienda muestreo con temperatura en torno a 0,7.
- Cobertura desigual entre idiomas: las cinco lenguas nuevas recibieron 2,50B tokens cada una frente a los 0,83B de repaso de las 18 anteriores, lo que puede producir diferencias de calidad entre grupos.
- Requiere `trust_remote_code=True` y código personalizado (`modeling_dhee.py`), lo que implica revisar el código antes de ejecutarlo y limita la portabilidad a frameworks de inferencia estándar.
- Los identificadores de los tokens de control cambian respecto a v1; deben leerse siempre de `specials.json` para evitar errores de formato.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dheeyantra/pravega-atom-v2
- Versión previa (v1): https://huggingface.co/dheeyantra/dhee-pravega-og-atom
- Versión instruida (IT v2): https://huggingface.co/dheeyantra/dhee-pravega-atom-it-v2
- Licencia: https://huggingface.co/dheeyantra/pravega-atom-v2/blob/main/LICENSE
