# mariovata/Qwen4-35B-A3B-Unbound-W4A16-AutoRound

## Resumen

Qwen4-35B-A3B-Unbound W4A16 AutoRound es una cuantización INT4 del modelo Qwen4-35B-A3B-Unbound, un finetune sin capa de seguridad (uncensored) desarrollado por nokeep a partir del modelo base Qwen4-35B-A3B de Alibaba. La versión que nos ocupa la publica el usuario mariovata en Hugging Face y aplica AutoRound 0.17.0 para comprimir a W4A16 (pesos INT4, activaciones de 16 bits) los expertos enrutados, la atención y las proyecciones DeltaNet, manteniendo en BF16 routers, gates, normas, expertos compartidos y la torre de visión. El objetivo es claro: hacer que un MoE de aproximadamente 35.000 millones de parámetros totales quepa en una única GPU de 24 GB (probado en una RTX 3090) con decodificación especulativa MTP activa.

La arquitectura es un transformer MoE con atención híbrida (componentes DeltaNet y QSA indexer), tabla N-gram PLE/Engram y una capa MTP para decodificación especulativa. El contexto operativo medido en vLLM alcanza los 168K tokens con una reserva de KV en FP8 de 172K, y el pico de VRAM se sitúa en 23,6 GiB de 24. La relevancia actual es doble: por un lado demuestra que es viable servir un MoE de esta escala en hardware consumer con pérdida de perplejidad moderada (+2,1 % frente al BF16); por otro, el modelo base es uncensored y sigue instrucciones dañinas que el Qwen4 original rechaza, lo que exige moderación propia en cualquier despliegue.

El checkpoint pesa 84,9 GB en el repositorio (incluye pesos en varios formatos), aunque en GPU solo se cargan 19,7 GiB de pesos de texto. La licencia declarada es Apache 2.0. La información disponible no incluye detalles sobre composición del dataset de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base más allá de la mención a una "ronda ligera de preference tuning" en la versión v1.3.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (DeltaNet + QSA indexer), tabla N-gram PLE/Engram y capa MTP |
| Parámetros totales | 6.440.814.743 según safetensors del repo (el nombre comercial indica 35B-A3B; no disponible la discrepancia exacta) |
| Parámetros activos | A3B (aproximadamente 3.000 millones activos, según el nombre del modelo) |
| Longitud de contexto | 168K tokens medidos en vLLM (reserva KV FP8 de 172K) |
| Tipos de cuantización | W4A16 (INT4 pesos, group 128, simétrico, AutoRound 0.17.0); routers, gates, DeltaNet a/b, QSA indexer, hyper-connections, expertos compartidos, normas y torre de visión en BF16; tabla N-gram en FP8; capa MTP con expertos INT4 g32 y resto BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors, compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B-Unbound parte de la arquitectura Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) que incorpora mecanismos de atención híbrida: proyecciones DeltaNet y un indexador QSA, además de hyper-connections y una tabla N-gram PLE/Engram que actúa como memoria de n-gramas. Sobre esta base, nokeep aplica un finetune que elimina la capa de seguridad del modelo original (uncensored) y añade una ronda ligera de preference tuning en la versión v1.3, según la model card. La capa MTP (multi-token prediction) se conserva y se usa para decodificación especulativa en vLLM.

La cuantización la realiza mariovata con AutoRound 0.17.0 (200 iteraciones, calibración de 128 × 2048 tokens sobre NeelNanda/pile-10k, semilla 42). Los tensores cuantizados son los expertos enrutados, la atención y las proyecciones DeltaNet; el resto se mantiene en BF16 bit a bit respecto a Unbound (1.097 tensores verificados). La tabla N-gram conserva los bytes FP8 originales de Qwen y es byte-idéntica a la del modelo base. La capa MTP usa los pesos propios de Unbound con expertos en INT4 g32 (round-to-nearest, escala absmax/7.5). No se dispone de información sobre el número de tokens de entrenamiento del finetune ni sobre la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto largo (hasta 168K tokens medidos).
- Razonamiento configurable mediante `reasoning_effort` (niveles como "none" y "high" documentados en la model card).
- Tool calling / function calling con streaming y round-trip de resultados, validado en todos los niveles de esfuerzo de razonamiento y con 4 peticiones concurrentes.
- Llamadas paralelas a herramientas: funciona de forma fiable con razonamiento activado (30/30 en las pruebas), pero con razonamiento desactivado omite llamadas cuando la misma herramienta se necesita para varias entidades.
- Capacidades de agente y razonamiento multi-paso, con la salvedad de verificar que se emitieron todas las llamadas solicitadas.
- Visión: la torre de visión se mantiene en BF16, aunque la model card describe el build como "text-only" en el recuento de pesos en GPU.
- Decodificación especulativa MTP integrada con aceptación de borrador entre 0,66 y 1,0 según el tipo de prompt.
- Capacidades multilingües: no disponible.
- Modo uncensored: sigue instrucciones que el Qwen4 original rechaza, sin capa de seguridad añadida.

## Casos de uso

- Asistente de código en local sobre una RTX 3090: el modelo cabe en 24 GB con 19,7 GiB de pesos y decodifica a 148-184 tok/s, lo que permite autocompletado y generación de fragmentos en un entorno de desarrollo sin GPU de datacenter.
- Agente con tool calling en producción: soporta streaming, round-trip de resultados y hasta 4 peticiones concurrentes; conviene dejar el razonamiento activado para garantizar que se emitan todas las llamadas a herramientas.
- Análisis de documentos largos: con 168K tokens de contexto y una recuperación de claves de 22-24 sobre 24 en ventanas de 48K a 163K, es adecuado para resumir contratos, informes o expedientes extensos.
- Procesamiento por lotes en una sola GPU: el throughput de prefill de 4,4K-6,3K tok/s permite clasificación, extracción o generación de resúmenes sobre corpus medianos con hardware consumer.
- Prototipado de investigación sobre modelos sin censura: útil para estudiar comportamientos de modelos sin capa de seguridad, con la advertencia de que requiere moderación externa.
- Despliegue con vLLM en entornos con restricciones de VRAM: la combinación de cuantización W4A16, KV en FP8 y MTP permite servir un MoE de esta escala en una única tarjeta, reduciendo costes frente a configuraciones multi-GPU.
- Experimentación con decodificación especulativa: la capa MTP incluida y los datos de aceptación de borrador publicados sirven para evaluar técnicas de aceleración en inferencia.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Perplejidad (BF16 Unbound v1.3) | 7,343 |
| Perplejidad (este modelo, pesos INT4 de-cuantizados) | 7,498 (+2,1 %) |
| Perplejidad en vLLM (ventanas de 32K) | 4,738 (v1.2: 4,781; v1.1: 5,021; quant stock de Qwen: 4,657) |
| Decodificación, prompts cortos (MTP=1) | ~166-184 tok/s, aceptación 0,83-1,0 |
| Decodificación, prompts de chat típicos | ~148-173 tok/s, aceptación media 0,82 |
| Prefill | 4,4K-6,3K tok/s (prompts de 3,5K a 163K) |
| Contexto | 168K (reserva KV FP8 de 172K) |
| VRAM pico | 23,6 GiB de 24 |

Pruebas de tool calling multi-llamada (6 prompts × 20 ejecuciones, razonamiento desactivado, temperatura 0,7, top_p 0,95, top_k 20):

| Prompt | Build v1.2 | Este build |
|---|---|---|
| una ciudad | 20/20 | 20/20 |
| dos ciudades | 15/20 | 14/20 |
| dos ciudades, reformulado | 18/20 | 8/20 |
| tres ciudades | 20/20 | 9/20 |
| clima + hora, una ciudad | 8/20 | 14/20 |
| clima + hora, dos ciudades (4 llamadas) | 20/20 | 20/20 |
| **total** | **101/120** | **85/120** |

Recuperación en contexto largo (24 claves ocultas en un documento):

| Prompt | Claves correctas |
|---|---|
| 48K | 24/24, 24/24 |
| 112K | 22/24, 24/24 |
| 143K | 23/24, 24/24 |
| 163K | 24/24, 23/24 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 19,7 GiB de pesos en GPU y pico medido de 23,6 GiB de 24 con KV en FP8 y contexto de 168K.
- GPU recomendadas: RTX 3090 (probada a 250 W de límite de potencia); cualquier GPU con al menos 24 GB de VRAM (RTX 4090, A10G de 24 GB, L4 de 24 GB, A100/H100 para mayor throughput).
- Cabe en GPU consumer de 24 GB; no cabe en tarjetas de 16 GB o menos con este contexto y configuración.
- Opciones de despliegue: vLLM (probado, con parche `vllm-patch/mtp.py` y flags `KV=fp8`); llama.cpp y Ollama no están documentados para este checkpoint.
- Latencia y throughput: decodificación de 148-184 tok/s y prefill de 4,4K-6,3K tok/s en RTX 3090 a 250 W; el script `launch.sh` enlaza a 127.0.0.1 por motivos de seguridad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B-Unbound W4A16) | 35B totales / 3B activos (según nombre) | 168K medidos | Apache 2.0 | Cuantización INT4 AutoRound, uncensored, MTP, 19,7 GiB en GPU |
| ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound | 35B / 3B activos | no disponible | Apache 2.0 (presumible, no confirmado) | Misma pipeline sobre el Qwen4 stock; perplejidad vLLM 4,657 frente a 4,738 |
| Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE | 35B / 3B activos | no disponible | no disponible | Formato de tensor MTP de referencia; tabla PLE en FP8 |
| Qwen4-35B-A3B (stock) | 35B / 3B activos | no disponible | no disponible | Modelo base original con capa de seguridad |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Modelo uncensored: sigue instrucciones dañinas que el Qwen4 stock rechaza y no incorpora capa de seguridad. No debe exponerse directamente a usuarios finales sin moderación propia.
- Alucinación: no se han publicado evaluaciones específicas de tasa de alucinación; el riesgo persiste como en cualquier modelo generativo.
- Tool calling con razonamiento desactivado: omite llamadas cuando la misma herramienta se necesita para varias entidades (85/120 en las pruebas frente a 101/120 del build v1.2). Para uso agéntico, mantener el razonamiento activado o verificar que se emitieron todas las llamadas.
- Sensibilidad a los parámetros de muestreo: sin ajustes de sampling (temperatura 1,0, sin top_p/top_k) el rendimiento en tool calling cae a 80-81/120 y en dos ocasiones no emitió ninguna llamada.
- Pérdida de cuantización: +2,1 % de perplejidad frente al BF16, con variación por ventana de +0,7 % a +3,5 %.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingüe homogéneo.
- La discrepancia entre el nombre comercial (35B-A3B) y el recuento de safetensors (6.440.814.743 parámetros) no está aclarada en la información disponible; conviene verificar el peso real del checkpoint antes de planificar el despliegue.
- El repositorio ocupa 84,9 GB, muy por encima de los 19,7 GiB cargados en GPU, lo que implica requisitos de almacenamiento considerables.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de capa de seguridad traslada al desplegador toda la responsabilidad legal y ética sobre el contenido generado.
- El script de lanzamiento se enlaza a 127.0.0.1 por defecto; exponerlo en red requiere configuración adicional y moderación.

## Enlaces

- Hugging Face: https://huggingface.co/mariovata/Qwen4-35B-A3B-Unbound-W4A16-AutoRound
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Página de nokeep Labs: https://nokeep.ai/labs/models/qwen4-unbound/
- Cuantización de referencia (stock Qwen): https://huggingface.co/ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound
- Cuantización con tabla PLE en FP8: https://huggingface.co/Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE
- Dataset de calibración: https://huggingface.co/datasets/NeelNanda/pile-10k
