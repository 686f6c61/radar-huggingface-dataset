# FuryLogic-Labs/Ryno-0.8B

## Resumen

Ryno-0.8B es un modelo de lenguaje de 805,6 millones de parámetros desarrollado por FuryLogic-Labs, construido sobre el tronco de Qwen3.5-0.8B y post-entrenado con tres modificaciones arquitectónicas propias: DBAttention, SublayerNets y MuonClip. Su propuesta central es sustituir el KV cache residente en GPU por un almacén externo en base de datos, de forma que la atención lee y escribe sus filas K/V dentro del propio cálculo atencional. Esto convierte el contexto largo de un problema de VRAM en un problema de almacenamiento y ancho de banda.

El modelo declara 262 144 tokens de contexto nativo y hasta 2 000 000 con DBAttention activada, sin KV cache interno. Con pesos fp16 ocupa 1,37 GB en un único `model.safetensors` de 1013 tensores y un pico de VRAM de 1,94 GB, lo que lo sitúa en el rango de GPU de consumo. La relevancia actual reside en que propone un patrón poco explorado (memoria K/V persistente y reutilizable entre sesiones) y lo acompaña de dos preprints citables en Zenodo.

Es un modelo de investigación, con licencia Apache 2.0, orientado a generación de texto y razonamiento en inglés. No es un modelo conversacional pulido ni un asistente de propósito general: es una plataforma para experimentar con atención respaldada por base de datos y con profundidad de subcapas a parámetros constantes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (18 bloques gated-DeltaNet + 6 bloques de atención) con DBAttention, SublayerNets y MuonClip; `model_type: ryno` |
| Parámetros totales | 805.563.958 (805,6 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262 144 tokens nativo; hasta 2 000 000 con DBAttention |
| Tipos de cuantización | no disponible (pesos publicados en fp16; las mediciones de DBAttention usan filas K/V en int8) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un único `model.safetensors`, 1013 tensores, 1,37 GB en fp16) |

Otros datos técnicos declarados: dimensión del modelo d=1024, FFN=3584, 8 cabezas de consulta y 2 de clave/valor, `head_dim` 256, vocabulario de 248 320 tokens con cabeza atada, 25 bloques en total. Tamaño del repositorio: 1,4 GB.

## Arquitectura y entrenamiento

El tronco es Qwen3.5-0.8B, con 25 bloques de los cuales 18 son gated-DeltaNet (estado recurrente de tamaño constante) y solo 6 son bloques de atención clásica. Sobre ese tronco se aplican tres aportaciones. DBAttention traslada las filas K/V de los bloques de atención a una base de datos externa: el bloque escribe sus K/V y recupera las filas necesarias dentro del cómputo de atención, de modo que el modelo no mantiene KV cache. Admite dos políticas, `window=None` (recupera todo el historial almacenado de esa capa, atención exacta limitada por ancho de banda de almacenamiento) y `window=N` (solo los últimos N tokens, para chat en streaming con conversación no acotada).

SublayerNets sustituye la actualización lineal de cada bloque por una pila de subcapas residuales anidadas; con profundidad 2 se añaden 811 K parámetros y se mide un cambio de pérdida del 0,97 % respecto a profundidad 1. El puente entre subcapas es `tanh(bg) · (x·W_b)·W_u`. El autor documenta un fallo relevante: con `bg = 0` el puente queda muerto por construcción (el gradiente se multiplica por `tanh(0)`), y el checkpoint publicado es anterior a la corrección, por lo que los puentes de subcapa están inertes, no dañinos. El entrenamiento emplea el optimizador MuonClip (Muon más QK-Clip, de Kimi AI / Moonshot AI), sin Adam sobre ningún parámetro matricial, para estabilizar los logits de atención.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en inglés, con pipeline declarado `text-generation` y etiquetas de `reasoning` y `conversational`.
- Extracción de características (`feature-extraction`) además de generación.
- Contexto largo: 262 144 tokens nativos y hasta 2 000 000 con DBAttention, sin KV cache residente.
- Memoria K/V persistente y reutilizable entre peticiones y sesiones, al residir en un almacén externo.
- Dos modos de recuperación de contexto: ventana completa (atención exacta) y ventana acotada (streaming con conjunto de trabajo fijo).
- Compatibilidad con `transformers` mediante `trust_remote_code=True`, con `auto_map` a `configuration_ryno` y `modeling_ryno`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Conversación de larga duración con VRAM acotada: con la política `window=N`, el modelo mantiene un conjunto de trabajo fijo y traslada el historial a almacenamiento, de modo que una sesión de chat puede crecer sin agotar la memoria de la GPU. Es el escenario para el que se diseñó la ventana acotada.
- Procesamiento de documentos extensos en una sola pasada: con contexto nativo de 262 144 tokens y hasta 2 M con DBAttention, permite analizar contratos, expedientes o corpus largos sin trocear en fragmentos que rompan la coherencia.
- Reutilización de memoria entre peticiones: al ser las filas K/V reutilizables entre sesiones, un mismo contexto (por ejemplo, la documentación de un producto) puede almacenarse una vez y consultarse en múltiples peticiones sin recomputar el prefijo.
- Investigación sobre atención y memoria: el modelo es una plataforma reproducible para estudiar el compromiso entre atención exacta y ventana acotada, con métricas de VRAM, tamaño de almacén y velocidad de prefill publicadas.
- Experimentación con arquitecturas híbridas en hardware de consumo: con 1,94 GB de pico en fp16, cabe en GPU de 8 GB y permite probar bloques gated-DeltaNet combinados con atención clásica sin infraestructura dedicada.
- Evaluación de profundidad efectiva por parámetro: los SublayerNets permiten medir qué aporta la profundidad anidada a parámetros constantes, útil para líneas de investigación sobre eficiencia arquitectónica.
- Despliegue de bajo coste en entornos con almacenamiento local: al no requerir KV cache en VRAM, el coste se desplaza a disco y ancho de banda, lo que encaja en entornos donde la GPU es el recurso escaso y el almacenamiento es abundante.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados de forma independiente):

| Modelo | Tarea | Dataset | Métrica | Valor |
|---|---|---|---|---|
| Ryno-0.8B | Text generation | Ryno novel MCQ (80 ítems), split test | accuracy | 78,8 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas con modelos de referencia.

Mediciones de DBAttention declaradas por el autor (pesos RynoSor-0.8B, un dispositivo de 8 GB, filas en int8, chunk 256):

| Tokens | VRAM con KV residente | VRAM con DBAttention | Almacén | Argmax vs nativo | Prefill tok/s |
|---|---|---|---|---|---|
| 512 | 1,61 GB | 1,56 GB | 3,5 MB | idéntico | 1 313 → 3 012 |
| 4 096 | 3,04 GB | 1,68 GB | 27,2 MB | idéntico | 3 251 → 3 057 |
| 4 096, `window=1024` | — | 1,58 GB | 27,2 MB | idéntico | 3 471 |
| 8 192 | OOM | 1,61 GB | 54,1 MB | sin referencia | 3 457 |

Datos adicionales medidos: un único almacén compartido para todas las capas no ahorra espacio (seis almacenes por capa y uno solo con claves `(session, layer, block)` ocupan ambos 168,5 MB para 40 000 filas); solo 6 de los 25 bloques necesitan filas, ya que los 18 gated-DeltaNet mantienen estado recurrente de tamaño constante; 2 M tokens equivalen a 49,2 GB en fp16 o aproximadamente 17,7 GB en int8, no a 204 GB.

## Requisitos de hardware

- VRAM estimada: 1,94 GB de pico en fp16 según el autor; 1,37 GB de pesos en disco.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre para inferencia en fp16; el autor valida el funcionamiento en un dispositivo de 8 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 4 GB o superiores (GTX 1650, RTX 3050, RTX 4060 y superiores); las mediciones se realizaron en una GPU de 8 GB.
- Almacenamiento: requisito adicional derivado de DBAttention. El almacén ocupa 3,5 MB para 512 tokens, 27,2 MB para 4 096, 54,1 MB para 8 192 y aproximadamente 17,7 GB en int8 para 2 M tokens.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (vía oficial documentada); scripts incluidos `db_attention_demo.py` y `bench/run_benchmark.py`. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: prefill de 1 313 a 3 012 tok/s a 512 tokens, 3 057 a 3 251 tok/s a 4 096, 3 457 a 3 471 tok/s a 8 192. No se publican cifras de decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque de memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ryno-0.8B | 805,6 M | 262 144 nativo; 2 M con DBAttention | K/V en base de datos externa, sin KV cache | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (modelo base) | no disponible en la información | no disponible en la información | KV cache convencional | no disponible en la información | Hugging Face |
| Alternativas de ~0,8 B (Llama, Gemma, Qwen de tamaño similar) | no disponible | no disponible | KV cache convencional | no disponible | no disponible |

La información proporcionada solo permite comparar con el modelo base Qwen3.5-0.8B, del que se conocen las dimensiones del tronco (25 bloques, d=1024, FFN=3584, vocabulario 248 320) pero no sus resultados de benchmarks ni su licencia. No hay datos suficientes para una comparativa de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de investigación: los propios autores lo etiquetan como tal; no está orientado a producción sin validación adicional.
- Solo inglés: la model card declara únicamente `en`, sin capacidades multilingües documentadas.
- Benchmarks no verificados: el único resultado del `model-index` (78,8 de accuracy en un MCQ de 80 ítems propio) está marcado como `verified: false` y procede de un dataset del propio autor, no de un benchmark estándar.
- Puentes de subcapa inertes: los pesos publicados son anteriores a la corrección de `bridge_init`, por lo que los SublayerNets no aportan la mejora de profundidad prevista; están presentes pero sin efecto.
- Requiere `trust_remote_code=True`: implica ejecutar código personalizado del repositorio, con el riesgo de seguridad que conlleva en entornos de producción.
- Dependencia de almacenamiento: el contexto largo traslada el coste a disco y ancho de banda; 2 M tokens requieren aproximadamente 17,7 GB en int8. Un almacén lento degrada la latencia de forma directa.
- Degradación a ventana acotada: con `window=N` la atención deja de ser exacta sobre el historial completo; el autor solo verifica paridad de argmax contra la atención nativa hasta 4 096 tokens.
- Riesgo de alucinación: no cuantificado en la información disponible; en un modelo de 0,8 B es esperable un nivel alto en tareas de conocimiento factual.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3.5-0.8B conviene verificar las condiciones del modelo base antes de explotación comercial.
- Compatibilidad de ecosistema limitada: no hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI, lo que restringe las opciones de despliegue escalado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FuryLogic-Labs/Ryno-0.8B
- Paper DBAttention (DOI): https://doi.org/10.5281/zenodo.24529787
- Paper SublayerNets (DOI): https://doi.org/10.5281/zenodo.24530110
- PDF DBAttention en el repositorio: `papers/DBAttention-preprint-v1.0.pdf`
- PDF SublayerNets en el repositorio: `papers/SublayerNets-preprint-v1.0.pdf`
- BibTeX DBAttention: `papers/DBATTENTION.bib`
- BibTeX SublayerNets: `papers/SUBLYERNETS.bib`
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de evaluación: `furylogic/novel-mcq` (referenciado en el `model-index`)
