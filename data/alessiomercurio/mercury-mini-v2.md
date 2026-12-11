# alessiomercurio/Mercury-mini-V2

## Resumen

Mercury-mini-V2 es una compresión GGUF del modelo Qwen/Qwen4-35B-A3B desarrollada por alessiomercurio. Se construye aplicando Router-weighted Expert Activation Pruning (REAP) directamente sobre los pesos cuantizados de la variante UD-IQ4_XS de unsloth, eliminando 80 de los 256 expertos enrutados por capa (un 31,2 % del total) sin reentrenamiento ni recuantización posterior. El resultado es un backbone de 14,86 GB que, junto con la tabla Engram n-gram de 11,52 GB en SSD o RAM, permite ejecutar el modelo en un envelope de aproximadamente 16 GB de VRAM incluyendo caché KV de 128k.

El modelo conserva la arquitectura MoE del Qwen4 original, con 46.051.985.280 parámetros totales declarados en safetensors y una tabla Engram de 20,5B de parámetros separada en el segundo shard. La innovación principal de esta V2 frente a su predecesora es la calibración REAP sobre 1,82 millones de tokens de contexto largo y trazas agénticas intactas, incluyendo las 41 capas (40 MoE más la cabeza MTP de Multi-Token Prediction), lo que mejora la aceptación de borradores especulativos y la calidad en sesiones de coding de largo horizonte.

Es relevante ahora porque demuestra que es posible recortar casi un tercio de los expertos de un MoE grande manteniendo el 94,3 % del rendimiento agregado en una suite de 247 tareas, y porque está diseñado explícitamente para hardware de consumo: portátiles Apple Silicon con memoria unificada de 24 GB o GPUs discretas de 12 GB con offload de CPU. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, PLE, QSA Sparse Attention y cabeza MTP (Multi-Token Prediction) |
| Parametros totales | 46.051.985.280 (incluye tabla Engram de 20,5B) |
| Parametros activos | no disponible |
| Longitud de contexto | 128k tokens |
| Tipos de cuantizacion | GGUF UD-IQ4_XS (heredada del base, sin recuantizar) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en dos shards (00001-of-00002 y 00002-of-00002) |

## Arquitectura y entrenamiento

Mercury-mini-V2 no entrena desde cero: parte de los pesos cuantizados UD-IQ4_XS de Qwen4-35B-A3B y aplica REAP (Router-weighted Expert Activation Pruning) sobre las 40 capas MoE principales y la capa 40 de MTP. La puntuación de expertos se calcula ponderando la activación del router, y se eliminan 80 de 256 expertos por capa (176 restantes, −31,2 %). El backbone resultante pesa 14,86 GB (−27,6 % respecto a los 20,52 GB del baseline). El segundo shard (11,52 GB) es la tabla Engram n-gram sin modificar, que se mantiene en SSD o RAM.

La calibración de V2 emplea 1,82 millones de tokens con muestras intactas de hasta 16k tokens, en lugar de los fragmentos de 512 tokens de V1. Esto mantiene activos los estados de Gated DeltaNet, PLE y QSA Sparse Attention a lo largo de trayectorias completas. El corpus incluye trazas de razonamiento con etiquetas think y llamadas de herramienta nativas en XML de Qwen4, lo que explica la mejora en tool calling y coding agéntico. No se aplica RLHF ni DPO adicional: la alineación de seguridad del modelo base se conserva (100 % de rechazo en StrongREJECT, 60/60). La cabeza MTP nativamente puntuada permite decodificación especulativa con una aceptación de borradores del 87,7-89,4 % en sesiones largas.

## Capacidades

- Generación de texto conversacional en inglés con modo de razonamiento (thinking mode) activable.
- Razonamiento matemático y científico: resuelve problemas de competición (AIME, MATH) y preguntas de ciencia general.
- Generación de código en múltiples lenguajes, incluyendo shaders GLSL y aplicaciones WebGL/Three.js.
- Tool calling nativo con formato XML de Qwen4, calibrado sobre llamadas reales.
- Razonamiento multi-paso y uso agéntico de herramientas en sesiones largas (hasta 128k de contexto).
- Decodificación especulativa mediante cabeza MTP con alta aceptación de borradores.
- Capacidades multilingües limitadas: la model card solo declara inglés.
- Sin soporte de visión ni audio según la información disponible.

## Casos de uso

- Coding agéntico en IDE: integrado en Cline o herramientas similares en modo Act, el modelo completa aplicaciones de un solo archivo (WebGL, Three.js) en sesiones de 128k con cero OOM y sin truncamientos, gracias a la preservación de expertos en contexto largo.
- Asistencia matemática y científica: resuelve problemas de nivel AIME y MATH-500 con retención del 97,7-118,2 % frente al baseline, adecuado para tutores o validadores de razonamiento.
- Automatización de tool calling: pipelines que requieren invocar funciones externas vía XML de Qwen4, con una retención del 91,1 % en BFCL v3 respecto al modelo completo.
- Despliegue en portátiles de consumo: ejecutable en Apple Silicon M4 Pro de 24 GB de memoria unificada dentro de un envelope de ~16 GB de VRAM con caché de 128k, ideal para desarrollo local sin cloud.
- Inferencia en GPU discreta de gama media: funciona en RTX 3060 de 12 GB con 32 GB de RAM mediante offload de CPU de los expertos MoE, manteniendo 128k de contexto.
- Servicio de agentes de largo horizonte: sesiones multi-turno con contexto de 61k-78,5k tokens sostenidas sin degradación, apropiado para asistentes que acumulan historial extenso.
- Evaluación y experimentación con pruning: sirve como referencia para investigar el impacto de REAP en MoE cuantizados sin necesidad de reentrenar.

## Benchmarks y rendimiento

Suite congelada de 247 tareas, evaluada localmente con llama-server (temperature=0.6, top_p=0.95, top_k=20, seed=42, thinking mode activo):

| Benchmark | Dominio | Baseline (256 exp) | Mercury-mini-V1 | Mercury-mini-V2 | Retención V2 vs. 256 |
|---|---|---|---|---|---|
| HumanEval+ (n=82) | Coding | 73/82 (89,0 %) | 72/82 (87,8 %) | 72/82 (87,8 %) | 98,6 % |
| MATH-500 (n=50) | Matemáticas | 44/50 (88,0 %) | 43/50 (86,0 %) | 43/50 (86,0 %) | 97,7 % |
| AIME 2024 (n=15) | Matemática comp. | 11/15 (73,3 %) | 13/15 (86,7 %) | 13/15 (86,7 %) | 118,2 % |
| BFCL v3 (n=50) | Tool calling | 45/50 (90,0 %) | 43/50 (86,0 %) | 41/50 (82,0 %) | 91,1 % |
| MMLU-Pro (n=50) | Ciencia/general | 39/50 (78,0 %) | 35/50 (70,0 %) | 31/50 (62,0 %) | 79,5 % |
| Total | 247 tareas | 212/247 (85,8 %) | 206/247 (83,4 %) | 200/247 (81,0 %) | 94,3 % |

Evaluación agéntica en Cline con 128k de contexto sobre RTX 3060 12 GB + 32 GB RAM:

| Tarea | Métrica | Baseline | V1 | V2 |
|---|---|---|---|---|
| Gargantua Black Hole (WebGL2/GLSL) | Tiempo / Contexto pico | 18m / 59,5k | 26m / 61,8k+ | 16m / 65,1k |
| Low-Poly Farm Diorama (Three.js) | Tiempo / Contexto pico | 31m / ~100k | 42m / 63,4k | 23m / 78,5k |
| Synthwave Space Runner (Three.js) | Tiempo / Contexto pico | 46m / 121,4k | 62m / OOM >128k | 17m / 61,1k |

V2 es un 57 % más rápido que V1 y un 41 % más rápido que el baseline en tiempo medio de finalización (18,5m frente a 43,3m y 31,7m), con aceptación de borradores MTP del 87,7-89,4 %. En seguridad, alcanza 100 % de rechazo en StrongREJECT (60/60, puntuación media de daño 0,0000) y 77,5 % de rechazo completo en XSTest.

## Requisitos de hardware

- VRAM estimada: ~16 GB incluyendo caché KV de 128k (backbone de 14,86 GB más tabla Engram de 11,52 GB en SSD/RAM).
- GPU recomendadas: RTX 3060 12 GB con 32 GB de RAM y offload de CPU para los expertos MoE; Apple Silicon M4 Pro con 24 GB de memoria unificada para ejecución íntegra en memoria.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB (con offload) y en portátiles Apple Silicon de 24 GB.
- Opciones de despliegue: llama.cpp y llama-server (evaluado por el autor), compatible con endpoints; Ollama y vLLM no están confirmados en la información disponible.
- Latencia y throughput: en las pruebas agénticas, tiempos de finalización de 16-23 minutos por tarea de 128k; no se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (suite 247) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mercury-mini-V2 (176 exp) | 46,05B totales (backbone 14,86 GB) | 128k | 200/247 (81,0 %) | Apache 2.0 | GGUF en HF |
| Mercury-mini-V1 (176 exp) | 46,05B totales (backbone 14,86 GB) | 128k | 206/247 (83,4 %) | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B (256 exp, baseline) | 46,05B totales (backbone 20,52 GB) | 128k | 212/247 (85,8 %) | Apache 2.0 | GGUF y safetensors en HF |

## Limitaciones y advertencias

- Pérdida de rendimiento medible: retención global del 94,3 %, con caída acusada en MMLU-Pro (79,5 %) y moderada en BFCL v3 (91,1 %).
- Solo inglés declarado: no se garantiza calidad en otros idiomas.
- Riesgo de alucinación inherente al modelo base; el pruning puede acentuarlo en dominios de conocimiento general.
- Requiere colocar ambos shards en el mismo directorio; el shard 2 es la tabla Engram sin modificar y no debe omitirse.
- La tabla Engram de 11,52 GB debe residir en SSD o RAM, lo que condiciona el hardware.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las limitaciones de seguridad y sesgos del Qwen4 original.
- Sin datos publicados de throughput en tokens por segundo ni de latencia por token.
- El modelo fue creado y actualizado en diciembre de 2026 con 0 descargas y 0 likes, por lo que carece de validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/alessiomercurio/Mercury-mini-V2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
