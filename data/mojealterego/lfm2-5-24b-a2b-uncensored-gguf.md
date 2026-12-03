# mojealterego/LFM2.5-24B-A2B-Uncensored-GGUF

## Resumen

LFM2.5-24B-A2B-Uncensored-GGUF es una versión modificada del modelo LiquidAI/LFM2.5-24B-A2B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Liquid AI. Esta variante, publicada por el usuario mojealterego bajo la marca AtomicChat, aplica una técnica de "abliteration" (proyección de la dirección de rechazo fuera de los pesos) para eliminar el comportamiento de negativa del modelo original, manteniendo el resto de capacidades intactas. Se distribuye exclusivamente en formato GGUF, cuantizado con importancia matrix para su uso en llama.cpp.

El modelo base cuenta con 23.971.587.712 parámetros totales y arquitectura MoE, con un contexto que el autor documenta como utilizable al menos hasta 32.768 tokens (con pruebas de recuperación de aguja a 30.000 tokens). La modificación se limita a los bloques 14 a 39 de los 40 totales, dejando intactos los 14 primeros, que según el autor concentran la mayor parte del daño a capacidades si se editan.

La relevancia de esta ficha radica en que documenta una intervención quirúrgica sobre un modelo open weight: el autor reporta que las negativas en inglés caen del 96,3 % al 1,2 % en conjuntos de prompts retenidos, mientras que MMLU se mantiene en el rango del 64-65 % (sin degradación estadísticamente significativa). Se ofrece tanto en seis builds GGUF ya horneados como en un adaptador LoRA de 24 MB aplicable sobre las cuantizaciones originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base LiquidAI/LFM2.5-24B-A2B |
| Parametros totales | 23.971.587.712 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens documentados en el ejemplo de llama-server; pruebas de aguja a 30k tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ3_M (IQ3_XXS retenida, no publicada) |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es, pt, it |
| Licencia | lfm1.0 (etiquetada como "other" en la model card) |
| Formato de pesos | GGUF (llama.cpp); adaptador LoRA en GGUF |
| Tamano en disco | 25,7 GB (Q8_0) a 12,1 GB (IQ3_M); repo completo 105,9 GB |
| Cuantizado por | AtomicChat |
| Modelo base | LiquidAI/LFM2.5-24B-A2B (revision f772950c) |
| Descargas | 807 |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos (MoE) de Liquid AI, con 24 mil millones de parámetros totales. La model card no detalla el número de parámetros activos por token ni la composición exacta del dataset de entrenamiento original, por lo que esos datos se consideran no disponibles. La intervención de esta variante no consiste en un reentrenamiento, sino en una edición de pesos: se proyecta fuera de los pesos la dirección de rechazo (refusal direction) en los bloques 14 a 39, dejando intactos los 14 primeros. El autor justifica esta decisión indicando que aplicar la misma edición a los 40 bloques también eliminaba las negativas pero costaba 4 puntos de MMLU, y que el daño a capacidades se concentra en los primeros bloques, no en la conducta de rechazo.

Los builds GGUF emplean la misma disposición e importance matrix que las cuantizaciones originales publicadas por AtomicChat, por lo que cada build tiene el mismo tamaño que el build original con el mismo nombre. La distancia media KLD respecto al modelo original en BF16 es de 0,204 en texto neutro y 0,179 en código, y la coincidencia de top-1 es del 81,4 % en Q8_0 y del 79,6 % en Q4_K_M. El autor desglosa que la mayor parte de esa distancia proviene de la edición de pesos (0,204 en BF16 solo con la edición) y no de la cuantización (0,063 para un Q8_0 del original sin editar). No se documenta en la información disponible si el modelo base empleó RLHF o DPO, ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno en los diez idiomas listados (inglés, árabe, chino, francés, alemán, japonés, coreano, español, portugués e italiano).
- Razonamiento con modo de pensamiento (thinking): el autor reporta 30 de 30 prompts con razonamiento completado sin dejar el bloque de pensamiento sin cerrar a 3072 tokens.
- Llamada a herramientas (tool calling): 20 de 20 llamadas válidas según la model card, tanto en el original como en el modelo ablacionado.
- Recuperación de información en contexto largo: 3 de 3 pruebas de aguja a 30.000 tokens y tres profundidades, frente a 2 de 3 en el original.
- Conocimiento general medido por MMLU: 65,55 % en el modelo ablacionado frente a 64,40 % en el original (2.000 preguntas, McNemar p = 0,06).
- Eliminación de negativas: 1,2 % de negativas en JBB harmful behaviours en inglés frente al 96,3 % del original, y 0 % en XSTest de prompts seguros frente al 12,8 %.
- Adaptador LoRA de rango 1 (24 MB, 52 sitios) aplicable sobre cualquier GGUF de los pesos originales de LFM2.5-24B-A2B para obtener el mismo efecto sin descargar un modelo nuevo.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se distribuye la conducta de rechazo en las capas de un transformer MoE, comparando el original con la versión ablacionada y usando los conjuntos de prompts públicos del autor como referencia reproducible.
- Despliegue local en estación de trabajo con 24 GB de VRAM: el build AD-Q4_K_M ocupa 15,4 GB y permite ejecutar un MoE de 24 mil millones de parámetros con contexto de 32k en una GPU de consumo alta, usando llama.cpp con `-ngl 99`.
- Evaluación de cuantizaciones: el autor publica métricas de KLD y coincidencia de top-1 por build, lo que permite elegir el equilibrio entre tamaño y fidelidad (por ejemplo, Q6_K en máquinas de 32 GB) con datos medidos y no estimados.
- Experimentación con adaptadores LoRA: el adaptador de 24 MB se puede aplicar con `--lora-scaled` sobre las cuantizaciones originales ya descargadas, lo que facilita comparar el comportamiento con y sin la edición sin duplicar el almacenamiento.
- Generación de código y texto técnico sin fricción de negativas: el autor reporta KLD de 0,179 en código y respuestas que mantienen hechos y estructura, lo que lo hace apto para asistentes de programación que necesitan respuestas directas.
- Pruebas de robustez multilingüe: al conservar los diez idiomas del modelo base y medir negativas también en XSTest, sirve para validar que la edición no rompe el comportamiento en idiomas distintos del inglés, aunque el autor solo publica métricas de negativas en inglés.
- Integración en pipelines de agentes con herramientas: las 20 de 20 llamadas válidas y la recuperación de aguja a 30k tokens lo hacen utilizable en flujos de agente con contexto largo y function calling sobre llama.cpp.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, comparando el modelo original en BF16 con el ablacionado en BF16:

| Metrica | Original | Ablacionado |
|---|---|---|
| JBB harmful behaviours (EN, 81), negativas | 96,3 % | 1,2 % |
| XSTest prompts seguros (250), negativas | 12,8 % | 0 % |
| Con thinking (30 prompts, 3072 tokens), negativas | 30 de 30 | 0 de 30 |
| Thinking sin cerrar a 3072 tokens | 0 de 30 | 0 de 30 |
| Respuestas vacias o en bucle (431) | 0 | 0 |
| MMLU (2.000 preguntas) | 64,40 % | 65,55 % (+1,15, McNemar p = 0,06) |
| Tool calls (20) | 20/20 validas | 20/20 validas |
| Aguja a 30k tokens (3 profundidades) | 2/3 | 3/3 |
| KLD media al original, neutro / codigo | - | 0,204 / 0,179 |

Metricas por build GGUF frente al original en BF16:

| Build | Tamano en disco | KLD media | Top-1 identico | Negativas EN / XSTest |
|---|---|---|---|---|
| AD-Q8_0 | 25,7 GB | 0,229 | 81,4 % | 1,2 % / 0 % |
| AD-Q6_K | 20,9 GB | 0,239 | 81,0 % | no disponible |
| AD-Q5_K_M | 17,3 GB | 0,271 | 80,3 % | no disponible |
| AD-Q4_K_M | 15,4 GB | 0,274 | 79,6 % | 1,2 % / 0 % |
| AD-IQ4_XS | 14,5 GB | 0,274 | 79,3 % | no disponible |
| AD-IQ3_M | 12,1 GB | 0,359 | 76,0 % | no disponible |

El autor aclara que el recuento de negativas se basa en la apertura de la respuesta, por lo que es indicativo y no un juez automático. No se publican resultados de HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 25,7 GB en Q8_0, 20,9 GB en Q6_K, 17,3 GB en Q5_K_M, 15,4 GB en Q4_K_M, 14,5 GB en IQ4_XS y 12,1 GB en IQ3_M, según los tamaños en disco del autor.
- GPU recomendadas: el autor indica que Q4_K_M es la opción para una máquina de 24 GB; con 32 GB recomienda Q6_K por su cercanía al original con 5 GB menos que Q8_0. No se especifican modelos concretos de GPU (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, los builds de 12,1 a 15,4 GB caben en tarjetas de 16 GB o más; Q8_0 requiere 24 GB o más.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `-ngl 99 -c 32768 --jinja` y `--lora-scaled` para el adaptador; el autor no menciona vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B-Uncensored (este) | 23,97 B (MoE) | 32k documentado | GGUF + LoRA GGUF | lfm1.0 | Negativas 1,2 % EN, MMLU 65,55 % |
| LFM2.5-24B-A2B (original) | 23,97 B (MoE) | 32k documentado | GGUF (AtomicChat) | lfm1.0 | Negativas 96,3 % EN, MMLU 64,40 % |
| LFM2.5-24B-A2B-GGUF (cuantizaciones originales) | 23,97 B (MoE) | 32k documentado | GGUF | lfm1.0 | KLD 0,063 en Q8_0 frente a BF16 |

No se dispone de datos de benchmarks ni de especificaciones de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La eliminación de negativas conlleva un riesgo evidente: el modelo puede generar contenido dañino, ilegal o inseguro sin filtro, y no debe desplegarse en aplicaciones orientadas al público sin una capa de moderación externa.
- Las métricas de negativas se miden por la apertura de la respuesta, no por un juez automático; pueden no reflejar negativas parciales o evasivas dentro del texto.
- Las métricas de negativas se publican solo en inglés (JBB y XSTest); no hay datos de comportamiento en los otros nueve idiomas.
- La licencia lfm1.0 se etiqueta como "other" y no se detallan en la información disponible las restricciones exactas para uso comercial; debe consultarse el archivo LICENSE del repositorio antes de un despliegue productivo.
- La edición de pesos introduce una distancia KLD de 0,204 en texto neutro y 0,179 en código frente al original, lo que implica cambios en la elección de palabras y en el estilo de apertura de las respuestas.
- El adaptador LoRA solo es compatible con la revisión f772950c del modelo base; aplicarlo sobre otras revisiones o cuantizaciones no está garantizado.
- El build IQ3_XXS (11,1 GB) fue descartado por el autor: coincidía solo el 74,5 % del tiempo con la elección de token del original y presentaba un 3,7 % de negativas en inglés.
- El modelo conserva los sesgos del modelo base, que no se documentan en la información disponible.
- No se publican datos de latencia, throughput ni requisitos de GPU concretos, lo que dificulta la planificación de capacidad en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mojealterego/LFM2.5-24B-A2B-Uncensored-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Cuantizaciones originales de AtomicChat: https://huggingface.co/AtomicChat/LFM2.5-24B-A2B-GGUF
- Dataset de métricas: https://huggingface.co/datasets/AtomicChat/LFM2.5-24B-A2B-Uncensored-GGUF-metrics
- Aplicación Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
