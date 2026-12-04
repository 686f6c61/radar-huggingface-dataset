# listeningpost/LP-Decision-12B

## Resumen

LP-Decision-12B es un modelo de decisión tipada construido por Listening Post sobre google/gemma-4-12B-it. No se trata de un modelo conversacional al uso, sino de un motor de decisión que recibe un estado ("state") y un conjunto de preguntas ("questions") y devuelve una respuesta estructurada. Su propuesta diferencial es un esquema de dos sistemas co-alojados en una sola GPU: un sistema 1 rápido (Gemma 4 12B en FP8, unos 32 ms de latencia mediana) y un sistema 2 opcional de razonamiento extendido, activado por un router muy ligero.

El sistema 2 se implementa mediante un adaptador de bajo rango de rango 64 ("flipped-LoRA") de solo 0,26B de parámetros que se suma a los pesos del sistema 1, alcanzando 12,26B de parámetros servidos. El autor publica además un índice de decisión propio (Public Decision Index 0.3) con una puntuación de 70,69 (77,51 en bruto), junto con métricas de cobertura del 100% y cero errores en la evaluación declarada.

Es relevante ahora porque ejemplifica una tendencia emergente: modelos especializados en toma de decisiones estructuradas con conmutación dinámica entre razonamiento rápido y lento, empaquetados con licencia Apache 2.0 y pesos abiertos en formato safetensors. La información pública disponible es, sin embargo, muy limitada más allá de la propia model card, y el modelo acumula cero descargas y cero "likes" en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 4 12B) con adaptador LoRA de rango 64 para el sistema 2 y router de conmutación |
| Parametros totales | 12,26B servidos (12,0B sistema 1 + 0,26B adaptador sistema 2) |
| Parametros activos | No aplica (no es MoE; el sistema 2 se activa dinámicamente por router, no por expertos) |
| Longitud de contexto | 128k tokens (sistema 1) |
| Tipos de cuantizacion | FP8 en el despliegue de referencia; pesos base en safetensors (bfloat16 en reconstrucción) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (checkpoint `sys1/`, adaptador `lp12b_think_lora_r64.safetensors`, router `router_12b.pt`) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, un transformer decoder-only de 12B parámetros con 128k de contexto. Sobre esa base, Listening Post define dos rutas de inferencia: el sistema 1 (`sys1/`) es el modelo Gemma 4 12B ajustado para decisión, servido en FP8; el sistema 2 se construye como un delta de pesos de bajo rango que codifica la diferencia entre los pesos del modelo base original y los del sistema 1. Ese delta se factoriza mediante SVD truncada de rango 64, plegando los valores singulares de forma simétrica en las matrices A y B (B = U_r·√Σ_r, A = √Σ_r·V_rᵀ), de modo que la reconstrucción se aplica con signo +1,0 y escala 1,0, sin alpha separado. El resultado es un segundo conjunto de pesos ("think") que se obtiene sumando el producto B·A a los pesos del sistema 1.

La conmutación entre ambos sistemas la decide un router extremadamente ligero (0,001 ms) que opera sobre las activaciones de las capas 46 y 47 (`h46||h47`), con umbrales tau_obj=0,995 y tau_lp=0,60, un máximo de 512 tokens de "thinking" y un peso w_sys2=0,50. Ambos sistemas se co-alojan en una única GPU mediante vLLM en FP8 con backend de atención TRITON_ATTN. El autor no detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; solo se documenta el procedimiento de reconstrucción reproducible mediante `scripts/build_think_vllm.py` y las versiones exactas del entorno (Python 3.12.16, CUDA 13.0, torch 2.14.0, vLLM 0.34.1rc1, transformers 5.24.1, safetensors 0.8.0).

## Capacidades

- Toma de decisiones tipada: recibe un estado y un conjunto de preguntas y devuelve una decisión estructurada, no texto libre.
- Razonamiento rápido (sistema 1) con latencia mediana de unos 32 ms por petición en GPU RTX PRO 6000.
- Razonamiento extendido opcional (sistema 2) activado dinámicamente por router, con hasta 512 tokens de "thinking" (etiquetas think).
- Conmutación automática entre modos rápido y lento según la dificultad de la decisión, sin intervención del usuario.
- Cobertura declarada del 100% en la evaluación del autor (0 errores, 0 no soportados, 0 truncamientos).
- Contexto largo de 128k tokens heredado de Gemma 4 12B, útil para estados de decisión extensos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Enrutamiento de decisiones en pipelines de negocio: el motor recibe un estado estructurado (por ejemplo, el contexto de una solicitud) y devuelve una decisión tipada; la latencia de 32 ms permite integrarlo en flujos síncronos de alta frecuencia.
- Clasificación y triaje de casos: dado un estado con múltiples campos y un conjunto de preguntas, el modelo emite decisiones consistentes con cobertura completa, adecuado para triaje de tickets o solicitudes.
- Sistemas de decisión con razonamiento adaptativo: el router activa el sistema 2 solo cuando la decisión lo requiere, lo que reduce coste computacional frente a usar siempre un modelo de razonamiento extendido.
- Automatización de políticas y reglas complejas: el contexto de 128k tokens permite pasar manuales de política extensos junto con el estado a decidir.
- Evaluación y auditoría de decisiones: el índice de decisión publicado y las métricas de cobertura permiten comparar versiones del modelo en un pipeline de validación.
- Despliegue en una sola GPU: al caber en tarjetas de 48 GB (con límite de caché KV) y holgadamente en 80 GB, es viable para entornos on-premise con requisitos de latencia estrictos.
- Investigación en weight-space programming: el procedimiento de reconstrucción del adaptador LoRA plegado sirve como referencia reproducible para experimentos de edición de pesos.

## Benchmarks y rendimiento

| Metrica | Valor | Umbral | Resultado |
|---|---|---|---|
| Public Decision Index 0.3 (raw) | 77,51 | No disponible | No disponible |
| Public Decision Index 0.3 (speed-locked) | 70,69 | No disponible | No disponible |
| Cobertura | 100,0% (0 errores, 0 no soportados, 0 truncamientos) | No disponible | No disponible |
| Latencia p50 (bs=1, 243 peticiones) | 31,76 ms | < 1.000 ms | PASS |
| Latencia media | 800,11 ms | < 1.000 ms | PASS |
| Latencia p80 | 352,70 ms | < 1.000 ms | PASS |
| VRAM pico | 43,58 GiB | No disponible | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores son las declaradas por el autor en su propia model card y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada: 43,58 GiB de pico en el despliegue de referencia (FP8, ambos sistemas co-alojados).
- GPU recomendada: RTX PRO 6000 (96 GB) para el despliegue de referencia; cabe holgadamente en tarjetas de 80 GB.
- Cabe en tarjetas de 48 GB si se limita la caché KV (`kv_cache_memory_bytes=4 * 1024**3`).
- GPU de consumo: no disponible confirmación para RTX 4090 (24 GB); por el pico de VRAM declarado, no cabría sin cuantización adicional no documentada.
- Opciones de despliegue: vLLM 0.34.1rc1 con backend TRITON_ATTN en FP8; el autor proporciona un motor propio (`engines.lp_decision_12b_engine.LPDecision12BEngine`) y un script de reconstrucción (`scripts/build_think_vllm.py`).
- Latencia: p50 de 31,76 ms, media de 800,11 ms y p80 de 352,70 ms con batch size 1 sobre 243 peticiones estratificadas.
- Throughput: no disponible en la información proporcionada.
- Entorno fijado: Python 3.12.16, CUDA 13.0, torch 2.14.0, transformers 5.24.1, safetensors 0.8.0, con commits exactos de `karpo-decision` y `decision-index`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| LP-Decision-12B | 12,26B servidos | 128k | Apache 2.0 | Motor de decisión tipada con router rápido/lento |
| google/gemma-4-12B-it | 12B | 128k | No disponible | Modelo conversacional generalista (base del anterior) |
| Alternativas de decisión tipada | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos directamente comparables en la categoría de motores de decisión tipada con conmutación de razonamiento. La comparación más fiable es con el propio modelo base, del que LP-Decision-12B hereda arquitectura y contexto, pero añade el adaptador de razonamiento y el router. Los datos de rendimiento del autor no son comparables con benchmarks públicos al usar una métrica propia (Public Decision Index).

## Limitaciones y advertencias

- La información pública es muy escasa: cero descargas y cero "likes" en Hugging Face, sin validación independiente de las métricas declaradas.
- El índice de decisión (Public Decision Index 0.3) es una métrica propietaria del autor; no es comparable con benchmarks estándar ni verificable externamente.
- No se documentan sesgos conocidos, composición del dataset de entrenamiento ni proceso de alineación (RLHF/DPO).
- Riesgo de alucinación: no evaluado en la información disponible; el modelo está orientado a decisiones tipadas, pero la base Gemma puede generar contenido no verificado.
- Idiomas soportados no especificados; no se garantiza un comportamiento multilingüe más allá del del modelo base.
- El modelo no es conversacional: requiere un formato de entrada específico (estado + preguntas) y un motor propio, lo que limita su integración directa en stacks estándar.
- El despliegue de referencia depende de versiones muy concretas y recientes (vLLM 0.34.1rc1, transformers 5.24.1, CUDA 13.0) y de commits fijados; la reproducibilidad fuera de ese entorno no está garantizada.
- El pico de VRAM de 43,58 GiB impide su uso en GPUs de consumo de 24 GB sin cuantización adicional no documentada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base google/gemma-4-12B-it, cuyos términos no se detallan en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/listeningpost/LP-Decision-12B
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio `karpo-decision` (commit fijado): https://github.com/machinepulse-ai/karpo-decision/tree/e5826d41e36c58e9e0829e4329c66c955903ddcd
- Repositorio `decision-index` (commit fijado): https://github.com/apolinario/decision-index/tree/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d
- Paper, blog o demo: no disponible en la información proporcionada.
