# amaruzhan/tai-sft-qwen15b-topk1024-s1

## Resumen

`tai-sft-qwen15b-topk1024-s1` es un ajuste fino supervisado (SFT) del modelo Qwen2.5-Math-1.5B, desarrollado por el usuario amaruzhan y publicado en Hugging Face. Se trata de un modelo de generación de texto de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) construido sobre la arquitectura Qwen2, especializado originalmente en razonamiento matemático y reentrenado aquí mediante TRL para tareas conversacionales.

El modelo se ha entrenado con la librería TRL 1.20.0 sobre hardware `a100-large` de Hugging Face Jobs, lo que indica un proceso de ajuste fino relativamente ligero y automatizado. El nombre del repositorio sugiere una variante con selección top-k de 1024 (probablemente sobre el dataset o los tokens de entrenamiento), aunque la model card no detalla esta configuración.

Su relevancia es limitada en el ecosistema actual: se trata de un experimento de ajuste fino con cero descargas y cero likes en el momento de la consulta, sin licencia declarada explícitamente ni idiomas especificados. Resulta útil como ejemplo de flujo de trabajo SFT con TRL sobre un modelo base matemático pequeño, pero no como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen2.5-Math-1.5B, no confirmada en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Math-1.5B, un transformer decoder-only de la familia Qwen2 con atención causal estándar y 1,5 mil millones de parámetros. Sobre esta base se aplicó un ajuste fino supervisado (SFT) mediante TRL 1.20.0, Transformers 5.27.0, PyTorch 2.15.0, Datasets 5.2.0 y Tokenizers 0.23.3. El entrenamiento se ejecutó en hardware `a100-large` a través de Hugging Face Jobs.

La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El sufijo `topk1024` sugiere algún tipo de selección top-k (posiblemente filtrado de datos o de tokens durante el entrenamiento), pero no se documenta. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en formato chat (la model card incluye un ejemplo con `pipeline` y mensajes con rol `user`).
- Razonamiento matemático heredado del modelo base Qwen2.5-Math-1.5B, aunque el SFT puede haber desplazado parte de esta capacidad hacia el diálogo general.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Experimentación académica con SFT: el modelo sirve como ejemplo reproducible de ajuste fino con TRL sobre un modelo base pequeño, útil para investigar cómo el SFT afecta a las capacidades matemáticas de Qwen2.5-Math-1.5B.
- Prototipado de asistentes conversacionales ligeros: al ser un modelo de 1,5B, puede desplegarse en entornos con recursos limitados para pruebas de concepto de diálogo multi-turno.
- Generación de respuestas matemáticas en entornos educativos: aprovechando la base Qwen2.5-Math, puede emplearse para resolver problemas aritméticos y algebraicos sencillos en un contexto conversacional.
- Evaluación comparativa de checkpoints SFT: útil para medir el impacto de distintas configuraciones de entrenamiento (el sufijo `s1` sugiere una serie de experimentos) frente al modelo base.
- Fine-tuning posterior (continued SFT o DPO): al estar en formato safetensors y ser compatible con Transformers, puede servir como punto de partida para nuevos ajustes.
- Investigación sobre degradación de capacidades: permite estudiar si el SFT conversacional erosiona las habilidades matemáticas originales del modelo base, un fenómeno documentado en la literatura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica de 4-6 GB en total para contextos moderados).
- VRAM estimada en cuantización 8 bits: ~1,6 GB para pesos; en 4 bits: ~0,8 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente; también cabe en GPUs de 8 GB en fp16 con contextos cortos.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs con al menos 6-8 GB de VRAM.
- Opciones de despliegue: transformers (pipeline), vLLM, TGI (el tag `text-generation-inference` y `endpoints_compatible` lo indican), llama.cpp y Ollama previa conversión a GGUF (no se distribuye GGUF oficialmente).
- Latencia y throughput estimados: no disponibles (no publicados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tai-sft-qwen15b-topk1024-s1 | 1,5B | No disponible | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-Math-1.5B (base) | 1,5B | No disponible en esta ficha | Apache 2.0 (según el modelo base original) | Hugging Face (ampliamente usado) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (según ficha oficial de Qwen) | Apache 2.0 | Hugging Face (muy popular) |

La comparación directa con el modelo base y con Qwen2.5-1.5B-Instruct es la más pertinente por tamaño y familia. El modelo aquí descrito no aporta datos de rendimiento que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia no especificada: la model card indica "licence: license" sin detallar términos, lo que impide confirmar si el uso comercial está permitido. Verificar antes de cualquier uso en producción.
- Idiomas no declarados: no se confirma el soporte multilingüe ni la calidad en castellano.
- Riesgo de alucinación: inherente a los modelos de 1,5B y acentuado por un SFT ligero; no hay evaluaciones publicadas que lo cuantifiquen.
- Posible degradación de capacidades matemáticas: el SFT conversacional sobre un modelo especializado en matemáticas puede reducir su precisión en tareas de razonamiento numérico.
- Sesgos conocidos: no documentados; se heredan los del modelo base Qwen2.5-Math-1.5B y los del dataset de SFT, que no se describe.
- Sin datos de entrenamiento publicados: no se conoce el dataset, el número de tokens ni la composición, lo que dificulta evaluar su comportamiento fuera de distribución.
- Cero adopción: sin descargas ni likes, no hay evidencia de uso en la comunidad ni reportes de calidad.
- Contexto no confirmado: aunque el base Qwen2.5 soporta ventanas largas, no se garantiza que este checkpoint las preserve tras el SFT.
- Fecha de creación futura (2026-12-10): metadato anómalo que conviene tener en cuenta al evaluar la trazabilidad del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amaruzhan/tai-sft-qwen15b-topk1024-s1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
- Repositorio TRL: https://github.com/huggingface/trl
- Panel de Trackio del entrenamiento: https://amaruzhan-tai-lean-sft-trackio.hf.space?project=tai-lean-sft&runs=amaruzhan-1796913906&sidebar=collapsed
