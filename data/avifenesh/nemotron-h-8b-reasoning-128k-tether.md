# Avifenesh/Nemotron-H-8B-Reasoning-128K-Tether

## Resumen

Nemotron-H-8B-Reasoning-128K-Tether es un modelo borrador (drafter) de decodificación especulativa entrenado por el usuario Avifenesh para el modelo base NVIDIA Nemotron-H-8B-Reasoning-128K, en el marco de la competición White Circle Halo Post-Training (pista ft-nemotron). No es un modelo generativo autónomo: se trata de una cabeza auxiliar de 92,7 millones de parámetros (176,24 MiB en BF16, 61 tensores) que acelera la inferencia del modelo base prediciendo tokens candidatos que el modelo grande verifica después.

El modelo base es un híbrido denso de 52 capas que combina Mamba-2 con capas feed-forward y atención GQA de 4 cabezas en las capas [7, 18, 29, 40], y que no incluye una cabeza MTP (multi-token prediction) nativa. Este repositorio cubre ese hueco con un drafter de 4 capas basado en Zero-KV Target-GQA más Top-64 Token-Feedback (v4), entrenado sobre 14.380 conversaciones on-policy disjuntas por SHA-256 y sin coste adicional de caché KV/SSM (0,00 bytes extra).

Su relevancia es práctica: en la matriz de 116 celdas medida sobre una RTX PRO 6000 Blackwell de 96 GB con vLLM 0.32.0, el drafter eleva el throughput geomean de 409,57 a 477,94 tok/s (1,1669x global, 1,399x con concurrencia 1) manteniendo el 97,8 % de los bloques KV paginados. Es, por tanto, una pieza de optimización de serving, no un modelo para uso directo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de 4 capas Zero-KV Target-GQA + Top-64 Token-Feedback (v4); modelo base híbrido Mamba-2 + FFN + GQA (4 cabezas en capas 7, 18, 29, 40) |
| Parametros totales | 92.394.496 (92,7 M) en el drafter principal; 130,2 M en la ablación Mamba-2 + GQA Dual-State |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens (heredada del modelo base Nemotron-H-8B-Reasoning-128K) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (license: other) |
| Formato de pesos | safetensors (model.safetensors y arm2_dual_state_ssm_gqa_tf.safetensors) |

## Arquitectura y entrenamiento

El drafter principal es una red de 4 capas con 61 tensores y 92,7 M de parámetros que implementa el esquema Zero-KV Target-GQA: reutiliza la atención GQA del modelo objetivo sin mantener caché KV propia, de modo que el coste de memoria adicional es de 0,00 bytes. Incorpora además Top-64 Token-Feedback (v4), un mecanismo de realimentación de tokens que condiciona la predicción del borrador. El repositorio incluye una ablación alternativa de 130,2 M de parámetros y 81 tensores con arquitectura Mamba-2 + GQA Dual-State, pensada para comparar el rendimiento del esquema híbrido frente al puramente atencional.

El entrenamiento se realizó sobre 14.380 conversaciones on-policy del dataset Avifenesh/nemotron-tether-onpolicy-multidomain, disjuntas mediante hash SHA-256 para evitar contaminación entre particiones. El modelo base sobre el que se apoya es la revisión 2dcbcfd95b103843b6ad8e79690f34480ce5a5ae de nvidia/Nemotron-H-8B-Reasoning-128K. No se detalla en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO al drafter.

## Capacidades

- Decodificación especulativa: genera tokens candidatos que el modelo base verifica en paralelo, acelerando la inferencia sin alterar la distribución de salida del modelo objetivo.
- Integración con vLLM: el repositorio incluye el script scripts.inference.serve_vllm_zero_kv para arrancar el serving con el drafter adjunto.
- Compatibilidad con el modelo base Nemotron-H-8B-Reasoning-128K, incluyendo su ventana de 128K tokens.
- Zero-KV: no consume caché KV ni SSM adicional durante la decodificación especulativa.
- Modo de razonamiento heredado del modelo base (Reasoning en el nombre), aunque el drafter en sí solo predice tokens.
- No soporta tool calling, function calling, agentes ni capacidades multimodales por sí mismo; estas dependen del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Serving de alta concurrencia con vLLM: desplegar el par modelo base + drafter en un endpoint de generación de texto para reducir la latencia por token en cargas con concurrencia baja y media, donde la ganancia medida es de 1,399x a C=1 y 1,2024x en las 96 celdas con C ≤ 32.
- Reducción de coste por token en producción: al elevar el throughput geomean de 409,57 a 477,94 tok/s, permite atender más peticiones con el mismo hardware o reducir el número de GPUs necesarias para una carga dada.
- Despliegue en GPUs Blackwell de 96 GB: la matriz de benchmarks se ejecutó en una RTX PRO 6000 Blackwell, por lo que es el escenario validado para reproducción de resultados.
- Evaluación de técnicas de decodificación especulativa: el repositorio sirve como referencia reproducible para comparar drafters Zero-KV frente a esquemas con caché propia, gracias a la ablación Mamba-2 + GQA Dual-State incluida.
- Investigación en post-entrenamiento de drafters: el dataset on-policy multidominio y la separación por SHA-256 permiten estudiar el efecto del entrenamiento on-policy en la tasa de aceptación del borrador.
- Integración en pipelines de razonamiento largo: con contexto de hasta 128K tokens, el par base + drafter es adecuado para tareas de razonamiento multi-paso donde la latencia de generación es crítica, siempre que el modelo base mantenga la calidad.
- Benchmarking de schedulers dinámicos: el schedule roofline 1-16:3, 17-32:2, 33-128:0 documentado permite validar estrategias de planificación de decodificación especulativa en función de la concurrencia.

## Benchmarks y rendimiento

Resultados publicados en la model card (entorno halo:vllm-0.32.0, matriz de 116 celdas, 1x RTX PRO 6000 Blackwell 96 GB, schedule dinámico 1-16:3, 17-32:2, 33-128:0):

| Metrica | Plain vLLM | Con drafter Tether | Mejora |
|---|---|---|---|
| Throughput geomean (116 celdas) | 409,57 tok/s | 477,94 tok/s | 1,1669x |
| Throughput a C=1 | no disponible | no disponible | 1,399x |
| Throughput en 96 celdas con C ≤ 32 | no disponible | no disponible | 1,2024x |
| Throughput en 20 celdas con C > 32 | no disponible | no disponible | 1,0107x |
| Celdas ganadas | — | 100 / 116 | — |
| Retención de caché KV paginada | — | 4.179 / 4.273 bloques (97,8 %) | — |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible, ya que el drafter no se evalúa como modelo generativo independiente.

## Requisitos de hardware

- VRAM adicional para el drafter: 176,24 MiB en BF16 para el modelo principal y 248,32 MiB para la ablación Mamba-2 + GQA Dual-State, además de la memoria del modelo base Nemotron-H-8B-Reasoning-128K.
- GPU recomendada y validada: NVIDIA RTX PRO 6000 Blackwell con 96 GB, el hardware empleado en la matriz de benchmarks.
- GPUs de gama alta compatibles por capacidad: A100 y H100 con suficiente VRAM para alojar el modelo base de 8B más la caché KV de 128K tokens; no se han publicado mediciones en estas GPUs.
- GPU de consumo: el drafter en sí cabe en cualquier GPU consumer, pero el modelo base de 8B con contexto de 128K requiere cuantización o GPUs de 24 GB o más; no se dispone de datos de rendimiento en ese escenario.
- Opciones de despliegue: vLLM 0.32.0 mediante el script scripts.inference.serve_vllm_zero_kv; no se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: 477,94 tok/s geomean y 1,399x de mejora a C=1 en el hardware de referencia; el rendimiento decae a 1,0107x con C > 32, por lo que la ganancia se concentra en regímenes de baja concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-H-8B-Reasoning-128K-Tether | 92,7 M (drafter) | 128K (heredado) | Decodificación especulativa Zero-KV para Nemotron-H-8B | NVIDIA Open Model License | Hugging Face |
| Nemotron-H-8B-Reasoning-128K (base) | 8B (denso, 52 capas) | 128K | Generación de texto y razonamiento | NVIDIA Open Model License | Hugging Face |
| Ablación Mamba-2 + GQA Dual-State (mismo repo) | 130,2 M | 128K (heredado) | Variante de drafter con estado dual | NVIDIA Open Model License | Hugging Face |
| Otros drafters EAGLE/Medusa para modelos de 8B | no disponible | no disponible | Decodificación especulativa con caché propia | varía | no disponible |

No se dispone de datos de benchmarks comparativos con otros drafters en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base nvidia/Nemotron-H-8B-Reasoning-128K para funcionar; no puede usarse para generación directa.
- La ganancia de throughput se reduce drásticamente con alta concurrencia (1,0107x en celdas con C > 32), por lo que no es adecuado para escenarios de serving masivo sin validación previa.
- Los benchmarks se limitaron a una única GPU (RTX PRO 6000 Blackwell 96 GB) y a vLLM 0.32.0; el comportamiento en otros hardwares o versiones de vLLM no está documentado.
- La licencia NVIDIA Open Model License impone condiciones específicas para uso comercial; es necesario revisar el acuerdo antes de desplegar en producción.
- Idiomas soportados no documentados; la cobertura multilingüe depende del modelo base y no se ha verificado para el par completo.
- Riesgo de alucinación y sesgos: no evaluados para este drafter; al no alterar la distribución del modelo base en teoría, hereda los del modelo objetivo, pero no se han publicado análisis específicos.
- Sin datos de benchmarks de calidad ni de tasa de aceptación del borrador más allá del throughput agregado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avifenesh/Nemotron-H-8B-Reasoning-128K-Tether
- Modelo base: https://huggingface.co/nvidia/Nemotron-H-8B-Reasoning-128K
- Dataset de entrenamiento: https://huggingface.co/datasets/Avifenesh/nemotron-tether-onpolicy-multidomain
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Competición White Circle Halo Post-Training: no disponible (no se proporciona URL)
