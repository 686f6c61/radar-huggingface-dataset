# DuHeng0128/Qwen3-1.7B-Tool-Use

## Resumen

Qwen3-1.7B-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parámetros completos, derivado del modelo base Qwen/Qwen3-1.7B de Alibaba Qwen. Lo publica el usuario DuHeng0128 en Hugging Face y está especializado en una única tarea: el uso de herramientas y el function calling en modo no-thinking, es decir, forzando el prefijo de etiquetas think vacías para que el modelo responda directamente con la llamada a herramienta sin pasar por una fase de razonamiento extendido.

El modelo resuelve un problema concreto: los modelos Qwen3 pequeños, cuando se usan en pipelines de agentes, tienden a activar el modo de razonamiento y a degradar la fiabilidad del formato de llamada a herramienta en escenarios multi-turno y de memoria. Este SFT reentrena el modelo con un esquema de herramientas plano y una serialización JSON estándar, mejorando categorías del benchmark BFCL como multi-turno o irrelevancia a costa de una ligera pérdida en tareas simples.

Con 1.720.574.976 parámetros reales (1,7 mil millones), licencia Apache 2.0 y un tamaño de repositorio de 6,9 GB en safetensors BF16, es un modelo ligero pensado para despliegue en GPU de consumo y para integrarse como componente de function calling en sistemas de agentes. Es relevante ahora porque los flujos de agentes exigen modelos pequeños, rápidos y con formato de herramienta fiable, y este checkpoint ofrece una alternativa afinada específicamente para ese fin.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino SFT de parámetros completos en BF16 |
| Parámetros totales | 1.720.574.976 (1,7 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 6.144 tokens durante el entrenamiento (max_context); contexto nativo del base Qwen3-1.7B no confirmado en la información disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16; cuantizaciones GGUF/AWQ no documentadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3, y se somete a un ajuste fino supervisado de parámetros completos en BF16. El entrenamiento usa 16.150 tareas con 42.979 pasos supervisados del asistente, empaquetados en 8.152 secuencias con `pack_length=4096` y `max_context=6144`. El formato de datos es 100 % de esquema de herramienta plano (`parameters.type="dict"`) con serialización estándar de `<tool_call>` en JSON con espacios, y se fuerza el prefijo de etiquetas think vacías para operar en modo no-thinking.

La optimización consistió en 1 época (509 pasos) con LR coseno de 2,25e-6, `grad_accum=16` y una pérdida final de entrenamiento de 0,1599. El autor realizó una auditoría de solapamiento: 0 coincidencias exactas de turnos de usuario contra BFCL, comprobando 20.233 turnos de entrenamiento frente a 4.793 turnos únicos de BFCL, lo que reduce el riesgo de contaminación del benchmark. No se documentan fases de RLHF ni DPO; es exclusivamente SFT.

## Capacidades

- Generación de llamadas a herramienta (function calling) en formato JSON con etiquetas `<tool_call>`, orientada a esquemas planos.
- Operación en modo no-thinking mediante prefijo de etiquetas think vacías, lo que evita la fase de razonamiento extendido.
- Manejo de escenarios multi-turno de uso de herramientas (multi_turn_base, multi_turn_miss_func, multi_turn_miss_param).
- Detección de irrelevancia: decide no invocar herramientas cuando la petición no lo requiere (irrelevance, live_irrelevance).
- Memoria conversacional para herramientas: categorías memory_kv, memory_vector y memory_rec_sum del benchmark BFCL.
- Generación de texto general heredada del modelo base Qwen3-1.7B.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión, audio ni tool calling anidado más allá del esquema plano.

## Casos de uso

- Agentes de atención al cliente: el modelo puede decidir cuándo invocar funciones de consulta de pedidos, devoluciones o estado de cuenta, y abstenerse cuando la consulta es conversacional, gracias a su mejora en las categorías de irrelevancia (+2,92 pp y +3,17 pp en BFCL).
- Orquestación de herramientas en pipelines de CI/CD: al emitir llamadas JSON planas y deterministas en modo no-thinking, encaja como nodo de decisión que selecciona scripts o APIs a ejecutar sin latencia de razonamiento.
- Asistentes de copiloto con memoria de sesión: las mejoras en memory_kv, memory_vector y memory_rec_sum permiten recordar argumentos y resultados de herramientas previas en conversaciones largas.
- Enrutamiento de consultas en sistemas RAG: el modelo clasifica si una pregunta requiere recuperación (llamada a herramienta de búsqueda) o respuesta directa, usando la categoría de irrelevancia entrenada.
- Automatización de tareas multi-turno: flujos donde el usuario aporta parámetros de forma incremental y el modelo debe completar la llamada con los datos faltantes (multi_turn_miss_param).
- Despliegue en GPU de consumo para prototipado de agentes: con 1,7 B de parámetros en BF16 cabe en tarjetas de 8-12 GB, lo que permite iterar localmente antes de escalar a modelos mayores.
- Backend de function calling en asistentes de voz o chat de baja latencia: el modo no-thinking reduce tokens generados por turno, adecuado para respuestas en tiempo real.

## Benchmarks y rendimiento

Evaluación BFCL Focus (10 categorías, 2.789 preguntas, peso oficial del 55,83 %). Configuración: `bfcl-eval==2026.3.23`, `QwenFCHandler`, `vLLM==0.8.5`, BF16, `temperature=0.7`, `top_p=0.8`, `top_k=20`, `seed=42`, prefijo no-thinking.

| Categoría | Base (Qwen3-1.7B) | v12 (SFT) | Delta |
|---|---:|---:|---:|
| simple_python | 369/400 (92,25 %) | 366/400 (91,50 %) | -0,75 pp |
| multiple | 183/200 (91,50 %) | 177/200 (88,50 %) | -3,00 pp |
| irrelevance | 207/240 (86,25 %) | 214/240 (89,17 %) | +2,92 pp |
| live_irrelevance | 700/884 (79,19 %) | 728/884 (82,35 %) | +3,17 pp |
| multi_turn_base | 15/200 (7,50 %) | 30/200 (15,00 %) | +7,50 pp |
| multi_turn_miss_func | 7/200 (3,50 %) | 24/200 (12,00 %) | +8,50 pp |
| multi_turn_miss_param | 12/200 (6,00 %) | 18/200 (9,00 %) | +3,00 pp |
| memory_kv | 9/155 (5,81 %) | 15/155 (9,68 %) | +3,87 pp |
| memory_vector | 16/155 (10,32 %) | 21/155 (13,55 %) | +3,23 pp |
| memory_rec_sum | 36/155 (23,23 %) | 48/155 (30,97 %) | +7,74 pp |
| Contribución ponderada (55,83 %) | 15,23 pp | 17,86 pp | +2,64 pp |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica 5-6 GB para inferencia con contexto moderado.
- VRAM estimada en cuantización de 8 bits: unos 2 GB de pesos; en 4 bits, alrededor de 1 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100, H100 o L40S para despliegue de producción con vLLM; RTX 4090, RTX 3090, RTX 4080 y RTX 4070 para desarrollo y pruebas.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en BF16; en 4-6 GB con cuantización, aunque no se distribuyen pesos cuantizados oficialmente.
- Opciones de despliegue: vLLM (usado por el autor con `QwenFCHandler`), llama.cpp u Ollama previa conversión a GGUF, y TGI si se genera la configuración correspondiente.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo de 1,7 B en modo no-thinking, se espera una generación corta por turno, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Tool-Use (este) | 1,7 B | 6.144 en entrenamiento | SFT para function calling no-thinking | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (base) | 1,7 B | no confirmado en la información disponible | Modelo general con modo thinking y no-thinking | Apache 2.0 | Hugging Face |
| Alternativas de function calling de 1-2 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros modelos afinados para tool calling de tamaño similar no está disponible en la información proporcionada. Frente a su base, este checkpoint mejora la contribución ponderada en BFCL de 15,23 pp a 17,86 pp (+2,64 pp), con ganancias en multi-turno y memoria y una ligera pérdida en simple y multiple.

## Limitaciones y advertencias

- Sesgos: no documentados por el autor; al heredar el modelo base Qwen3, puede reproducir sesgos de sus datos de preentrenamiento.
- Riesgo de alucinación: presente como en cualquier modelo de 1,7 B; en function calling puede inventar nombres de funciones o argumentos si el esquema no se proporciona con precisión.
- Pérdida en tareas simples: cae 0,75 pp en simple_python y 3,00 pp en multiple respecto al base, por lo que no es la mejor opción para llamadas de una sola herramienta triviales.
- Rendimiento bajo en multi-turno y memoria en términos absolutos: aunque mejora, las puntuaciones siguen siendo bajas (15 % en multi_turn_base, 9,68 % en memory_kv), lo que limita su uso en agentes complejos sin capas adicionales de control.
- Formato restringido: entrenado exclusivamente con esquema plano (`parameters.type="dict"`); puede fallar con esquemas anidados o serializaciones distintas.
- Contexto limitado a 6.144 tokens en entrenamiento; conversaciones más largas pueden degradar el rendimiento.
- Idiomas: no se especifican; el comportamiento multilingüe del ajuste no está evaluado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar la licencia del modelo base Qwen3-1.7B.
- Repositorio con 200 descargas y 0 likes: ecosistema de validación muy reducido, sin garantías de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DuHeng0128/Qwen3-1.7B-Tool-Use
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Benchmark BFCL: https://gorilla.cs.berkeley.edu/leaderboard.html
- vLLM: https://github.com/vllm-project/vllm
