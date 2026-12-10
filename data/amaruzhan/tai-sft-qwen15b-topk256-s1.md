# amaruzhan/tai-sft-qwen15b-topk256-s1

## Resumen

`tai-sft-qwen15b-topk256-s1` es un ajuste fino supervisado (SFT) del modelo Qwen2.5-Math-1.5B, publicado por el usuario amaruzhan en Hugging Face. Se trata de un modelo de generación de texto de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones), construido sobre la arquitectura Qwen2 y entrenado con la librería TRL sobre hardware `a100-large` mediante Hugging Face Jobs. El nombre del modelo sugiere una configuración de muestreo top-k de 256 y una primera etapa de entrenamiento (`s1`), aunque la model card no detalla estos hiperparámetros.

El modelo parte de una base especializada en matemáticas (Qwen2.5-Math-1.5B), por lo que su propósito previsible es el razonamiento matemático y la resolución de problemas, aunque el ajuste SFT podría haber desplazado sus capacidades hacia dominios conversacionales o de instrucciones generales. No obstante, la información publicada es muy escasa: no se especifican el dataset de entrenamiento, los idiomas soportados, la licencia ni resultados de evaluación.

Su relevancia actual es limitada y de nicho: se trata de un experimento de ajuste fino reproducible (etiquetas `hf_jobs`, `trackio`, `trl`) más que de un modelo listo para producción. Resulta útil como referencia para quienes quieran replicar el pipeline de SFT con TRL sobre una base matemática pequeña, pero carece de documentación suficiente para evaluar su calidad o sus condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la base Qwen2.5-Math-1.5B soporta 32.768 tokens, pero no se confirma en este ajuste) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización GGUF/AWQ no publicada) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card indica `licence: license` sin concretar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2, un transformer decoder-only con atención causal estándar, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). Con 1.543.714.304 parámetros, se sitúa en la franja de modelos pequeños, adecuados para inferencia en GPU de consumo. La base Qwen2.5-Math-1.5B fue entrenada por el equipo de Qwen con énfasis en razonamiento matemático y chain-of-thought, e incorpora un tokenizador multilingüe.

El ajuste se realizó mediante SFT con TRL 1.20.0, Transformers 5.27.0, PyTorch 2.15.0, Datasets 5.2.0 y Tokenizers 0.23.3, sobre hardware `a100-large` de Hugging Face Jobs. El seguimiento del entrenamiento se registró en Trackio. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas posteriores de RLHF o DPO. El sufijo `topk256` sugiere una configuración de muestreo top-k durante la generación o el entrenamiento, y `s1` apunta a una primera etapa de un pipeline, pero ninguno de estos detalles está documentado en la model card.

## Capacidades

- Generación de texto conversacional en formato de chat (la model card incluye un ejemplo con `pipeline` y mensajes con rol `user`).
- Razonamiento matemático heredado de la base Qwen2.5-Math-1.5B, orientado a resolución de problemas paso a paso.
- Generación de código y matemáticas básicas, presumiblemente conservadas del modelo base, aunque no verificado.
- Soporte de tool calling / function calling: no documentado; la base Qwen2.5 lo soporta, pero no se confirma tras el ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; la base Qwen2.5 es multilingüe, pero no se especifica qué idiomas conserva el ajuste.
- Capacidades especiales (modo thinking, visión, audio): no documentadas.

## Casos de uso

- Experimentación académica con SFT: el modelo sirve como referencia para replicar un pipeline de ajuste fino con TRL sobre una base matemática pequeña, comparando hiperparámetros y configuraciones de muestreo.
- Prototipado de tutores matemáticos: dado su origen en Qwen2.5-Math, puede emplearse para generar explicaciones paso a paso de problemas aritméticos y algebraicos en entornos de prueba, siempre con validación humana.
- Generación de datasets sintéticos de razonamiento: útil para producir cadenas de razonamiento que luego se filtren y se usen en el entrenamiento de modelos mayores.
- Evaluación de técnicas de muestreo: el sufijo `topk256` sugiere que el modelo fue entrenado o configurado con top-k 256; puede usarse para estudiar el efecto de este parámetro en la diversidad y calidad de las respuestas.
- Investigación sobre degradación de capacidades tras SFT: permite analizar cómo un ajuste supervisado sobre una base matemática afecta a las capacidades conversacionales y de código originales.
- Despliegue en entornos con recursos limitados: con 1,5 mil millones de parámetros, cabe en GPU de consumo (por ejemplo, RTX 3060 de 12 GB en fp16) para demos locales o pruebas de integración con `text-generation-inference`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 4-6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6 GB de pesos; en 4 bits, unos 0,8 GB.
- GPU recomendadas: A100 (usada en el entrenamiento), H100, L40S, RTX 4090, RTX 3090, RTX 3060 de 12 GB.
- Cabe en GPU de consumo: sí, en modelos con al menos 6-8 GB de VRAM para fp16 y contextos cortos; en cuantización de 4 bits, en GPU con 4 GB o incluso CPU.
- Opciones de despliegue: `transformers` (pipeline), `text-generation-inference` (la model card incluye la etiqueta `text-generation-inference` y `endpoints_compatible`), vLLM, llama.cpp y Ollama previa conversión a GGUF (no publicada).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tai-sft-qwen15b-topk256-s1 | 1,54 B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen2.5-Math-1.5B (base) | 1,54 B | 32.768 tokens | Apache 2.0 (según la base) | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens | Apache 2.0 | Hugging Face, muy extendido |
| DeepSeek-Math-1.3B | 1,3 B | 4.096 tokens | MIT (según la base) | Hugging Face |

La comparación se limita a parámetros y disponibilidad, ya que no hay datos de rendimiento publicados para el modelo ajustado. Frente a la base Qwen2.5-Math-1.5B, este ajuste añade una capa de SFT conversacional, pero pierde la documentación y garantías de licencia de la base original.

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de entrenamiento, lo que impide evaluar sesgos, calidad y posibles contaminaciones.
- Riesgo elevado de alucinación en razonamiento matemático: el ajuste SFT puede haber alterado el comportamiento de la base sin evaluación publicada.
- Licencia no especificada (`licence: license`), lo que impide determinar si el uso comercial está permitido; la licencia de la base Qwen2.5-Math-1.5B no se traslada automáticamente al ajuste.
- Idiomas soportados no documentados; no se puede garantizar el comportamiento multilingüe de la base.
- Longitud de contexto no confirmada para este ajuste; asumir 32.768 tokens sin verificación es arriesgado.
- Modelo con 0 descargas y 0 likes: sin validación por parte de la comunidad, sin issues reportados y sin garantías de mantenimiento.
- No hay información sobre tool calling, agentes ni modo thinking; no debe asumirse su funcionamiento en producción.
- El nombre `s1` sugiere una etapa intermedia de un pipeline mayor; podría no ser la versión final prevista por el autor.
- Fecha de creación futura (2026-12-10) en los metadatos, lo que indica posiblemente un error de registro o un experimento programado; conviene verificar la integridad del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amaruzhan/tai-sft-qwen15b-topk256-s1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
- Repositorio TRL: https://github.com/huggingface/trl
- Seguimiento del entrenamiento en Trackio: https://amaruzhan-tai-lean-sft-trackio.hf.space?project=tai-lean-sft&runs=amaruzhan-1796913923&sidebar=collapsed
- Hugging Face Jobs: https://huggingface.co/docs/huggingface_hub/guides/jobs
