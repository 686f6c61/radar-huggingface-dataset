# jalenluorion/Qwen3.8-Flash-Next-prefetchable-store

## Resumen

Qwen3.8-Flash-Next-prefetchable-store es un empaquetado específico del modelo Qwen3.8-Flash-Next de Qwen, un modelo de mezcla de expertos (MoE) de 180.000 millones de parámetros, preparado por el usuario jalenluorion para su motor de inferencia C++/Metal denominado prefetchable-store. El objetivo es ejecutar un modelo de esta escala en Macs con Apple Silicon de 16 GB o más de RAM, manteniendo los expertos enrutados y la memoria n-gram en SSD y transmitiéndolos de forma asíncrona a una caché de memoria bloqueada y acotada.

La relevancia de este empaquetado radica en que demuestra una estrategia de despliegue fuera de lo convencional: en lugar de requerir GPUs de centro de datos, utiliza almacenamiento SSD como extensión de memoria y routers de prefetch con lag de cuatro capas para anticipar qué expertos se necesitarán. El repositorio ocupa 196,3 GB e incluye únicamente la parte de texto del modelo base, sin la torre de visión ni la capa MTP original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con 48 capas (patrón LLLQ: 36 Gated DeltaNet y 12 QSA dispersas), 4× hyper-connections, dimensión oculta 2560 |
| Parametros totales | 180B (aproximadamente) |
| Parametros activos | No disponible de forma explícita; 10 expertos activos por token de 512 por capa |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Expertos enrutados en 4 bits afín (aff4_g64, grupo 64); memoria n-gram en int8 con escala f16 por fila; pesos residentes en 8 bits afín (resident_q8, grupo 64) |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | Binarios propietarios del motor prefetchable-store (store/layer_XX.bin, ngram/part_XX.bin, derived/*.bin), más embeddings.safetensors, resident.safetensors y routers_k4.npz |

## Arquitectura y entrenamiento

El modelo base es un MoE de 180B parámetros con 48 capas y 512 expertos enrutados por capa, de los cuales se activan 10 por token (24.576 expertos en total, 120,8B parámetros). El empaquetado añade routers de prefetch con lag de cuatro capas (mlp_k4, aproximadamente 576M parámetros) que predicen los expertos de las cuatro capas siguientes, y una memoria n-gram de 51,2B parámetros con 16 filas por token que se precarga inmediatamente a partir de los IDs de token. Las proyecciones de atención y normalizaciones residen en memoria (resident_q8, unos 4,9B parámetros), mientras que los expertos y la memoria n-gram se almacenan en SSD y se transmiten de forma asíncrona.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO en la información proporcionada. El empaquetado incluye innovaciones técnicas propias del motor: modos exact y fast con políticas de enrutamiento conscientes de caché (reutilización sticky con beta=0,15, número dinámico de expertos con dynk=0,80 y descarte de expertos ausentes), compuertas cache-sticky DMG2-SW, un borrador de difusión por bloques DFlash v5 (DMDF1) y un compensador residual DMC1 de rango 128.

## Capacidades

- Generación de texto en modo chat, con plantilla de conversación incluida (chat_template.jinja).
- Razonamiento y ejecución de tareas de múltiples pasos: el empaquetado se ha probado en sesiones de agente de OpenCode con contextos de 8k a 10k tokens.
- Soporte de API local compatible con OpenAI y Anthropic mediante el servidor dmserve.py, lo que permite integrarlo con herramientas como OpenCode.
- Ejecución en dos modos: exact (sin pérdidas respecto a los pesos almacenados, con 62/64 de acuerdo top-1 frente a la referencia bf16) y fast (enrutamiento aproximado con 0,22547 de KL y 85,03% de top-1).
- Decodificación especulativa mediante el borrador DFlash v5, con tau final de 1,418/8 en secuencias offline.
- Solo texto: la torre de visión y la capa MTP original no están incluidas.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local de un MoE de 180B en Mac con Apple Silicon: el empaquetado permite ejecutar el modelo en un Mac base M4 de 16 GB con 3,0 GB de caché, a 4,3-4,4 tok/s en modo exact y 5,9-6,0 tok/s en modo fast, algo inviable con un despliegue convencional en memoria.
- Sesiones de agente de programación con OpenCode: el servidor local compatible con OpenAI y Anthropic permite usar el modelo como backend de un agente que corrige errores en varios pasos; en las pruebas completó el benchmark de corrección de errores en 2m36s y 3m01s con contextos de 8k-10k tokens.
- Prototipado de modelos de gran escala en estaciones de trabajo: investigadores que quieran evaluar el comportamiento de un MoE de 180B sin acceso a clústeres GPU pueden usar el perfil mac con 127 GB o más de SSD libre.
- Generación de texto en modo chat con plantilla integrada: el binario dmeng permite conversaciones directas con la plantilla Jinja incluida, útil para pruebas de calidad cualitativa.
- Evaluación de técnicas de enrutamiento aproximado: los modos fast, las compuertas DMG2-SW y el compensador DMC1 permiten medir el impacto de políticas de caché y descarte de expertos en la calidad de salida (KL y top-1) frente al modo exact.
- Experimentación con decodificación especulativa: el borrador DFlash v5 y su integración en el motor sirven para estudiar aceleración por especulación en hardware Apple Silicon.
- Servicio de API local para aplicaciones de escritorio: dmserve.py expone un endpoint compatible con OpenAI y Anthropic en el puerto configurado, adecuado para integrar el modelo en herramientas locales de desarrollo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Acuerdo top-1 en modo exact frente a referencia bf16 | 62/64 |
| Modo fast: KL / top-1 | 0,22547 / 85,03% |
| Modo fast frente a W3_g64 | 0,24824 vs 0,28951 KL; 85,03% vs 83,77% top-1 |
| Compuertas DMG2-SW: KL / ΔNLL / top-1 | 0,08806 / +0,03297 / 91,54% |
| DMG2-SW: reducción simulada de fallos LRU@64 | -58,66% (0,270505 a 0,111824) frente a -13,45% uniforme |
| DFlash v5: tau final / acc0 / acc1 / acc2 | 1,418/8 / 0,2852 / 0,1523 / 0,1211 |
| DFlash v5: paridad C++/Metal | 0/42 diferencias; 6,54 ms Metal / 13,86 ms CPU por pasada |
| DMC1: KL en fast (held-out) | 0,263358 a 0,247207; top-1 0,8142 a 0,8259 |
| Base M4 16 GB, exact | 4,3-4,4 tok/s (692 MB/tok) |
| Base M4 16 GB, fast | 5,9-6,0 tok/s (481-485 MB/tok, 0,964-0,992 top-1 frente a exact) |
| M4 32 GB (simulación calibrada), fast especulativo | 14,69-17,88 tok/s (asumiendo W=4 τ=2,8 / W=8 τ=4,0) |
| M4 Max 64 GB (simulación calibrada), fast especulativo | 31,38-38,82 tok/s (asumiendo W=4 τ=2,8 / W=8 τ=4,0) |
| OpenCode, fast, 3,0 GB de caché, 8k-10k de contexto | 4,1-4,9 tok/s; TTFT 81,6 s en prompt frío de 7.598 tokens; TTFT 3,3 s en system prompt caliente |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- RAM: Apple Silicon Mac con 16 GB o más; el perfil mac está pensado para 16 GB+ de RAM y 127 GB+ de SSD libre.
- Almacenamiento: descarga de 75 archivos que suman 126,46 GB; el repositorio completo ocupa 196,3 GB.
- Caché de memoria: 3,0 GB en las mediciones del Mac base M4 de 16 GB.
- GPU recomendadas: Apple Silicon (M4 base, M4 32 GB, M4 Max 64 GB). No se mencionan GPUs NVIDIA en la información disponible.
- Cabe en GPU de consumo: sí, en Mac con Apple Silicon de 16 GB o más; no se indica compatibilidad con GPUs de consumo NVIDIA.
- Opciones de despliegue: motor propio prefetchable-store (C++/Metal) con binario dmeng y servidor dmserve.py compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4,3-4,4 tok/s en exact y 5,9-6,0 tok/s en fast sobre M4 base de 16 GB; hasta 31,38-38,82 tok/s en M4 Max 64 GB con proyección especulativa simulada. TTFT de 81,6 s en prompt frío de 7.598 tokens y 3,3 s en system prompt caliente.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Solo texto: no incluye la torre de visión ni la capa MTP original del modelo base.
- El modo fast introduce aproximaciones en el enrutamiento (KL de 0,22547 y top-1 del 85,03% frente al modo exact), por lo que la salida no es idéntica a la del modelo de referencia.
- Los datos de rendimiento en M4 32 GB y M4 Max 64 GB son simulaciones calibradas, no mediciones reales.
- La licencia qwen-community-1.0 es distinta de una licencia permisiva estándar; deben revisarse sus términos para uso comercial.
- El empaquetado depende de un motor propietario (prefetchable-store) y de formatos binarios específicos, lo que limita la portabilidad a otros frameworks de inferencia.
- El repositorio es un experimento con 79 descargas y 0 likes; no hay señales de mantenimiento a largo plazo ni de soporte comunitario.
- La longitud de contexto, los idiomas soportados y los sesgos conocidos no están documentados en la información disponible.
- El TTFT en prompts fríos largos es elevado (81,6 s para 7.598 tokens), lo que puede ser problemático en aplicaciones interactivas.
- Riesgo de alucinación no evaluado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/jalenluorion/Qwen3.8-Flash-Next-prefetchable-store
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio del motor: https://github.com/jalenluorion/prefetchable-store
- Documentación de modelos del motor: https://github.com/jalenluorion/prefetchable-store/blob/main/docs/MODELS.md
