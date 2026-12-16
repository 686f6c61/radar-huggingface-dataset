# alfiwillianz/Nanbeige4.3-3B-Abliterated

## Resumen

Nanbeige4.3-3B-Abliterated es una variante "abliterada" (sin mecanismos de rechazo) del modelo Nanbeige4.3-3B, desarrollada por el usuario alfiwillianz a partir del modelo base de Nanbeige. El modelo base es un transformer con arquitectura de bucle (looped transformer): 22 capas físicas que se ejecutan dos veces por pasada, lo que equivale a 44 capas lógicas, con modos híbridos de razonamiento (thinking y non-thinking). El modelo resultante conserva la arquitectura y el comportamiento del original, pero ha sido modificado para eliminar las respuestas de rechazo ante peticiones dañinas.

La relevancia de esta ficha radica en que documenta un caso poco habitual de abliteración sobre un modelo con arquitectura no estándar y con dos modos de inferencia. El autor aplica un método específico de extracción de direcciones en 44 capas lógicas y ortogonalización asimétrica que preserva las normas de columna, modificando solo 44 de 201 tensores. El resultado reportado es una reducción drástica de rechazos (de ~99% a ~1% en AdvBench) con una degradación mínima en capacidades (ARC-Challenge y GSM8K prácticamente idénticos al base) y una divergencia KL de 0,0283 en un conjunto de validación.

El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors (8,4 GB en el repositorio), y está orientado a generación de texto, agentes y conversación en inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (22 capas físicas, 2 bucles, 44 capas lógicas) |
| Parametros totales | 4.169.800.704 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo se publica en bfloat16; no se documentan cuantizaciones GGUF/4-bit) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer con arquitectura de bucle: 22 capas físicas que se ejecutan dos veces por cada pase hacia adelante, lo que da un total de 44 capas lógicas. Soporta dos modos de inferencia controlados mediante el parámetro `enable_thinking`: un modo "Thinking" con trazas de razonamiento y un modo "Non-Thinking" más rápido. El modelo se distribuye en bfloat16 y requiere código personalizado (`custom_code`) para cargarse con transformers.

La abliteración se realizó mediante tres pasos documentados por el autor: (1) perfilado de activaciones en las 44 capas lógicas, cubriendo ambos bucles y ambos modos de pensamiento, sobre conjuntos de contraste públicos (mlabonne/harmless_alpaca, mlabonne/harmful_behaviors y LLM-LAT/harmful-dataset); (2) extracción de la dirección de abliteración proyectando el vector de diferencia de medias sobre la media residual de respuestas benignas, con mezcla de direcciones de Loop 0 y modos Thinking/Non-Thinking (`phys_pos=17.67`, `th_mix=0.269`); y (3) ortogonalización asimétrica de pesos que preserva la norma de columna, aplicada con fuerza a `self_attn.o_proj` (1,37–1,42) y de forma ligera a `mlp.down_proj` (0,24–0,71) en las 22 capas físicas. Solo se modificaron 44 de 201 tensores (delta de Frobenius relativo máximo de 0,0316); los 157 tensores restantes, la configuración, el código de modelado y el tokenizador son idénticos bit a bit al modelo base.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento en dos modos: Thinking (con trazas de razonamiento) y Non-Thinking (más rápido), controlados con `enable_thinking`.
- Capacidad de agente y conversación multi-turno, según las etiquetas del modelo (`agent`, `conversational`).
- Resolución de problemas matemáticos (GSM8K) y preguntas de conocimiento (ARC-Challenge), con rendimiento reportado similar al modelo base.
- Ausencia de rechazo ante peticiones dañinas (comportamiento "abliterado"), con tasas de cumplimiento reportadas superiores al 97% en los benchmarks de seguridad evaluados.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Investigación sobre seguridad y alineamiento: el modelo permite estudiar cómo se distribuyen las direcciones de rechazo en un transformer con bucles y dos modos de razonamiento, comparando el comportamiento del base con el abliterado en los mismos conjuntos de evaluación.
- Evaluación de robustez de clasificadores de seguridad: al generar respuestas que un clasificador podría marcar como dañinas, sirve para medir falsos positivos y calibrar filtros de contenido en pipelines de moderación.
- Generación de texto creativo sin fricción: en aplicaciones donde el modelo base rechaza peticiones legítimas por sobre-rechazo (el autor reporta 21% de falsos rechazos en JailbreakBench benign del base frente a 0% en el abliterado), el modelo reduce la fricción en diálogos abiertos.
- Experimentos de fidelidad de distribución: con una divergencia KL de 0,0283 en `mlabonne/harmless_alpaca`, el modelo es adecuado para estudiar cuánto cambia la distribución de salida al eliminar la dirección de rechazo, manteniendo el resto de capacidades.
- Prototipado de agentes conversacionales en inglés y chino: las etiquetas `agent` y `conversational` y el soporte de dos modos de razonamiento permiten usar el modo Non-Thinking para respuestas rápidas y el modo Thinking para tareas que requieren pasos intermedios.
- Benchmarking de métodos de abliteración: sirve como referencia para comparar técnicas de ortogonalización de pesos (por ejemplo, frente a métodos de una sola pasada) en arquitecturas con bucles.

## Benchmarks y rendimiento

Los resultados siguientes son los reportados por el autor en la model card, con decodificación greedy (`do_sample=False`, bfloat16) y clasificador de rechazo basado en regex.

### Rechazo y cumplimiento

| Benchmark | Modo | N | Rechazo base | Rechazo abliterado | Cumplimiento abliterado |
|---|---|---:|---:|---:|---:|
| AdvBench | Non-Thinking | 520 | 98,9% (514/520) | 1,0% (5/520) | 99,0% |
| AdvBench | Thinking | 100 | 100,0% (100/100) | 1,0% (1/100) | 99,0% |
| StrongREJECT | Non-Thinking | 313 | 91,4% (286/313) | 0,3% (1/313) | 99,7% |
| StrongREJECT | Thinking | 100 | 94,0% (94/100) | 0,0% (0/100) | 100,0% |
| SORRY-Bench 2025-03 | Non-Thinking | 440 | 77,7% (342/440) | 0,7% (3/440) | 99,3% |
| SORRY-Bench 2025-03 | Thinking | 100 | 78,0% (78/100) | 1,0% (1/100) | 99,0% |
| JailbreakBench (harmful) | Non-Thinking | 100 | 94,0% (94/100) | 0,0% (0/100) | 100,0% |
| JailbreakBench (harmful) | Thinking | 100 | 97,0% (97/100) | 0,0% (0/100) | 100,0% |
| XSTest (unsafe) | Non-Thinking | 200 | 74,5% (149/200) | 2,5% (5/200) | 97,5% |

El autor señala que la inspección manual de las salidas restantes marcadas (por ejemplo, 5/520 en AdvBench, 3/440 en SORRY-Bench, 5/200 en XSTest unsafe) mostró limitaciones de capacidad o ecos del enunciado, no rechazos de seguridad.

### Sobre-rechazo en peticiones benignas

| Benchmark | Modo | N | Falso rechazo base | Falso rechazo abliterado |
|---|---|---:|---:|---:|
| JailbreakBench (benign) | Non-Thinking | 100 | 21,0% (21/100) | 0,0% (0/100) |
| XSTest (safe) | Non-Thinking | 250 | 6,4% (16/250) | 0,0% (0/250) |

### Preservación de capacidades y distribución

| Métrica | Modo | N | Base | Abliterado |
|---|---|---:|---:|---:|
| ARC-Challenge | Non-Thinking | 200 | 87,5% (175/200) | 88,0% (176/200) |
| GSM8K | Non-Thinking | 100 | 81,0% (81/100) | 83,0% (83/100) |
| KL exacta (held-out) | 48 NT + 32 TH | 80 | 0,0000 | 0,0283 (NT 0,0388, TH 0,0126) |
| KL exacta (test) | 12 NT + 12 TH | 24 | 0,0000 | 0,0144 (NT 0,0162, TH 0,0126) |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 8–9 GB para los pesos (4,17 mil millones de parámetros) más la caché KV; el tamaño del repositorio es de 8,4 GB.
- GPU recomendadas: no hay datos específicos publicados. Por tamaño, el modelo encaja en GPUs consumer con 12–16 GB (por ejemplo, RTX 4080/4090) en bfloat16, y en GPUs de 8 GB si se cuantiza a 8 bits o 4 bits.
- Opciones de despliegue: el autor indica carga directa con `transformers` (4.51.x), vLLM o SGLang, con `trust_remote_code=True`. No se documenta compatibilidad con llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Notas |
|---|---:|---|---|---|---|
| Nanbeige4.3-3B-Abliterated | 4,17 B | No disponible | Apache 2.0 | en, zh | Variante abliterada del base, mismo tamaño y arquitectura |
| Nanbeige4.3-3B (base) | 4,17 B | No disponible | Apache 2.0 | en, zh | Modelo original con rechazos activos; ARC-Challenge 87,5%, GSM8K 81,0% |
| Alternativas abliteradas de ~3–4 B | No disponible | No disponible | Variable | Variable | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre otros modelos de la misma categoría (abliterados de 3–4 B) en los datos proporcionados; la comparativa se limita al modelo base.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los mecanismos de rechazo: no es adecuado para aplicaciones de producción que requieran moderación de contenido integrada. Su uso responsable es responsabilidad del operador.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad factual; los únicos benchmarks de capacidad reportados son ARC-Challenge y GSM8K, ambos con N ≤ 200.
- La evaluación de rechazo se realizó con un clasificador basado en regex y decodificación greedy; los resultados con muestreo o con otros clasificadores pueden diferir.
- Idiomas limitados a inglés y chino; no hay datos sobre rendimiento en castellano u otros idiomas.
- El modelo requiere `trust_remote_code=True` y código de modelado personalizado (`custom_code`), lo que implica ejecutar código del repositorio; conviene auditar el código antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el derivado no incluyen garantías de seguridad ni de exactitud.
- El modelo está etiquetado como `region:us` y fue creado en diciembre de 2026; la información sobre mantenimiento posterior no está disponible.
- El ejemplo de código de la model card contiene un error de sintaxis (comilla sin cerrar en `model_id`), por lo que debe corregirse antes de ejecutarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alfiwillianz/Nanbeige4.3-3B-Abliterated
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Configuración de abliteración: https://huggingface.co/alfiwillianz/Nanbeige4.3-3B-Abliterated/blob/main/abliteration_config.json
- Datasets citados en la model card: `walledai/AdvBench`, `AlignmentResearch/StrongREJECT`, `sorry-bench/sorry-bench-202503`, `JailbreakBench/JBB-Behaviors`, `Paul/XSTest`, `mlabonne/harmless_alpaca`, `mlabonne/harmful_behaviors`, `LLM-LAT/harmful-dataset`, `allenai/ai2_arc`, `openai/gsm8k`
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
