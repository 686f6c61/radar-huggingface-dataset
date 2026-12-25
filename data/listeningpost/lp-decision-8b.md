# listeningpost/LP-Decision-8B

## Resumen

LP-Decision-8B es un modelo de decisión tipada (decision engine) de pesos abiertos desarrollado por Listening Post, construido sobre `google/gemma-4-E4B-it` y el checkpoint Apache-2.0 `StrandsAgents/strands-decider-E4B-gemma4-v2-2611`. El modelo se presenta como una alternativa segura para uso comercial en EE. UU. y resuelve la tarea de producir decisiones estructuradas sobre un estado y un conjunto de preguntas, en lugar de texto libre. Con 8,44 B de parámetros servidos, se sitúa en el tramo `<=10B`.

La construcción no parte de un reentrenamiento, sino de una técnica que el autor denomina Weight-Space Programming: un adaptador LoRA de rango 192 (delta por SVD truncada) que reconstruye el espacio de pesos de la variante base con capacidad de razonamiento, más un router ligero de dos capas que decide qué ruta usar. El modelo expone un Decision Index público de 0,3 con una puntuación global de 63,62 (raw 72,77, breadth 62,97) y una cobertura del 100 % (0 errores, 0 no soportados).

Su relevancia actual es doble: por un lado, propone un patrón reproducible de publicación de pesos derivados de un modelo base mediante adaptadores verificables; por otro, documenta con detalle un despliegue en vLLM con dos sistemas (System 1 en BF16 y System 2 en FP8) y medidas de latencia y VRAM en GPU profesional de 96 GB. La ficha se ha elaborado el 25 de diciembre de 2026 a partir del repositorio de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre `google/gemma-4-E4B-it`, con adaptador LoRA de rango 192 y router de 2 capas (Weight-Space Programming) |
| Parametros totales | 8,44 B servidos (base ~8,0 B más ~0,44 B de adaptador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `vllm_max_model_len=16384` |
| Tipos de cuantizacion | BF16 (System 1), FP8 (System 2 en vLLM); no se documentan GGUF ni cuantizaciones de menor precisión |
| Idiomas soportados | no disponible |
| Licencia | `mitnc-1.0` (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (`lp_8b_think_lora_r192.safetensors`, `router_8b.pt`, `think_vllm/`) |

## Arquitectura y entrenamiento

El modelo se apoya en una arquitectura Gemma 4 (familia transformer) en su variante E4B instruct. Sobre ella, Listening Post aplica una reconstrucción exacta de un delta de pesos entre el modelo base `google/gemma-4-E4B-it` y el checkpoint `StrandsAgents/strands-decider-E4B-gemma4-v2-2611` (System 1). El delta se descompone por SVD truncada a rango 192 y se factoriza de forma simétrica en `B = U_r · sqrt(Σ_r)` y `A = sqrt(Σ_r) · V_r^T`, con signo +1,0 y escala 1,0 sin alpha adicional. En los tensores unidimensionales de norma y sesgo se aplica `delta_1d`. La factorización captura el 99,77 % de la energía de Frobenius del delta y añade 0,44 B de parámetros al modelo servido.

El sistema completo se estructura en dos niveles: System 1 (checkpoint de decisión en BF16) y System 2 (vLLM en FP8 con el adaptador aplicado), coordinados por un router ligero de dos capas con parámetros `tau_obj=0.75`, `tau_lp=0.60`, `w_sys2=0.30` y agregación `loglinear`. No se documenta el número de tokens de entrenamiento, la composición del dataset ni fases de RLHF o DPO. La reconstrucción de los pesos del modo de razonamiento es reproducible mediante `scripts/build_think_vllm.py`, que invoca el checkpoint System 1, la configuración de Gemma 4 y el adaptador safetensors.

## Capacidades

- Generación de decisiones tipadas a partir de un estado y una batería de preguntas, mediante la API `engine.decide({"state": ..., "questions": ...})`.
- Razonamiento en dos niveles (System 1 rápido y System 2 con "etiquetas think" para deliberación) seleccionado dinámicamente por un router.
- Funcionamiento en modo greedy determinista (`temperature=0.0`), con resultados idénticos en configuraciones de 40, 80 y 96 GB.
- Integración con la librería pública `strands-decider==0.4.0` y con `engines.lp_decision_8b_engine.LPDecision8BEngine`.
- Capacidad de categorización y cobertura amplia de preguntas: el modelo reporta 100 % de cobertura con 0 errores y 0 casos no soportados sobre el Decision Index público 0,3.
- No se documentan capacidades multilingües, de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Enrutado de decisiones en agentes: el router de dos capas permite decidir en menos de 50 ms (p50) si una consulta requiere el razonamiento deliberado de System 2 o basta con System 1, reduciendo coste frente a usar siempre el modo "think".
- Servicios de atención al cliente con preguntas estructuradas: el consumidor envía un estado y una batería de preguntas tipadas, y el modelo devuelve decisiones consistentes y deterministas con temperatura 0,0.
- Evaluación automática de políticas o criterios: al funcionar como motor de decisión sobre pares estado/preguntas, encaja en pipelines que aplican rúbricas repetibles sobre expedientes.
- Investigación sobre Weight-Space Programming: el repositorio incluye el script de reconstrucción del adaptador LoRA rank-192 y captura del 99,77 % de la energía, lo que lo hace útil para reproducir y extender la técnica.
- Despliegue en producción con latencia estricta: con p50 de 47,08 ms en una RTX PRO 6000 y 200 peticiones estratificadas, es adecuado para flujos interactivos de alto rendimiento.
- Experimentación en tarjetas de 40 GB u 80 GB: con `gpu_memory_utilization=0.25`, `kv_cache_memory_bytes=4 GiB` y `vllm_max_model_len=16384`, el pico de VRAM baja a ~30-32 GiB sin cambio en las puntuaciones greedy.
- Reproducción en entornos curados: la pila exacta documentada (Python 3.12.16, CUDA 13.0, PyTorch 2.14.0, vLLM 0.34.1rc1.dev474+g6b013f577, transformers 5.24.1, safetensors 0.8.0) facilita la reproducibilidad de resultados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Public Decision Index 0.3 | 63,62 |
| Raw | 72,77 |
| Breadth | 62,97 |
| Cobertura | 100 % (0 errores, 0 no soportados) |
| Latencia p50 (RTX PRO 6000, bs=1) | 47,08 ms |
| Latencia media | 675,97 ms |
| Latencia p80 | 524,57 ms |
| Pico de VRAM (gpu_memory_utilization=0,55) | 75,24 GiB |
| Pico de VRAM en configuración reducida | ~30-32 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~24,5 GiB de pesos combinados (~16 GiB para System 1 en BF16 y ~8,5 GiB para System 2 en FP8). Con la configuración por defecto del ejemplo (`gpu_memory_utilization=0,55`) el pico medido es de 75,24 GiB en una RTX PRO 6000 de 96 GB por la reserva de KV cache.
- Configuración reducida para tarjetas de 40 GB u 80 GB: `gpu_memory_utilization=0,25`, `kv_cache_memory_bytes=4 GiB` y `vllm_max_model_len=16384`, con pico de ~30-32 GiB y puntuaciones idénticas en modo greedy.
- GPU recomendadas: RTX PRO 6000 (96 GB) verificada; compatibilidad documentada con tarjetas de 40 GB y 80 GB.
- No se proporciona información sobre si cabe en GPU de consumo (p. ej. RTX 4090 de 24 GB); los ~24,5 GiB de pesos harían inviable esa tarjeta sin cuantización adicional no documentada.
- Despliegue: vLLM (0.34.1rc1.dev474+g6b013f577) con `strands-decider==0.4.0`; no se documentan opciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 47,08 ms, media de 675,97 ms y p80 de 524,57 ms en `bs=1` sobre 200 peticiones estratificadas en RTX PRO 6000. No se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| LP-Decision-8B | 8,44 B servidos | no disponible; 16.384 configurado en despliegue | mitnc-1.0 ("other") | Motor de decisión tipada con router System 1 / System 2 | Hugging Face `listeningpost/LP-Decision-8B` |
| google/gemma-4-E4B-it | 4 B nominales (E4B) | no disponible | no disponible | Modelo base instruct de Gemma 4 | Modelo base referenciado |
| StrandsAgents/strands-decider-E4B-gemma4-v2-2611 | ~8 B (derivado de E4B) | no disponible | Apache-2.0 | Checkpoint de decisión usado como System 1 | Modelo base referenciado |

No se han identificado comparativas con resultados cuantitativos frente a alternativas en la información disponible. La principal diferencia frente al checkpoint Strands es la incorporación del adaptador LoRA rank-192 y del router de dos capas que añaden el modo de razonamiento; la licencia cambia de Apache-2.0 a `mitnc-1.0`.

## Limitaciones y advertencias

- No se documentan sesgos ni la diversidad de idiomas de entrenamiento; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinación no cuantificado; el uso descrito se limita a decisiones tipadas sobre un estado y preguntas concretas, con modo greedy para reducir variabilidad.
- La licencia es `mitnc-1.0`, etiquetada en Hugging Face como "other". Debe revisarse el archivo `LICENSE` antes de cualquier uso comercial; la model card afirma que es "commercial-safe" y "100 % US open-weight", pero no detalla sus condiciones.
- El modelo es un derivado que no reentrena el modelo base; depende de la descarga de `google/gemma-4-E4B-it` y `StrandsAgents/strands-decider-E4B-gemma4-v2-2611`, cuyas licencias son independientes y deben cumplirse también.
- La pila de software documentada incluye una versión de vLLM en pre-release (`0.34.1rc1.dev474+g6b013f577`) y PyTorch 2.14.0 con CUDA 13.0; debería validarse estabilidad antes de producción.
- El ejemplo de despliegue está configurado para un caso de uso concreto (`engine.decide`), por lo que las afirmaciones de cobertura del 100 % y del Decision Index aplican a esa tarea y no garantizan comportamiento general.
- No se especifican longitudes de contexto máximas del modelo; el límite de 16.384 es una configuración de vLLM, no una característica declarada.
- Tamaño de repositorio de 0,9 GB y ausencia de descargas o interacciones en la plataforma en la fecha de consulta: disponibilidad ecosistémica limitada para validación independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/listeningpost/LP-Decision-8B
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Checkpoint System 1: https://huggingface.co/StrandsAgents/strands-decider-E4B-gemma4-v2-2611
- Script de reconstrucción citado: `scripts/build_think_vllm.py` (dentro del repositorio)
- Adaptador safetensors: `lp_8b_think_lora_r192.safetensors` (dentro del repositorio)
- Router: `router_8b.pt` (dentro del repositorio)
- Licencia: archivo `LICENSE` en el repositorio
