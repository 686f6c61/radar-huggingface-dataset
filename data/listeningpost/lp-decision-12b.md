# listeningpost/LP-Decision-12B

## Resumen

LP-Decision-12B es un modelo de decisión tipado ("typed decision engine") desarrollado por Listening Post y construido sobre el modelo base google/gemma-4-12B-it. Se presenta como un motor de decisión de pesos abiertos y seguro para uso comercial, con un enfoque de programación en el espacio de pesos (weight-space programming) que combina dos subsistemas: un "System 1" rápido de 12.0B parámetros en FP8 con 128k de contexto y ~32 ms de latencia mediana, y un "System 2" adicional de 0.26B parámetros implementado como un toggle de LoRA invertido (rank-64) que se co-aloja en la misma GPU.

La relevancia del modelo radica en su arquitectura de enrutamiento: un router L47 (h46||h47) de 0.001 ms decide si se activa el System 2 (razonamiento extendido, con max_think=512) según umbrales configurados (tau_obj=0.995, tau_lp=0.60, w_sys2=0.50). El autor reporta un Decision Index público de 0.3 de 70.69 (raw 77.51, speed-locked) con cobertura del 100% (0 errores, 0 no soportados, 0 truncamientos) sobre 243 peticiones estratificadas en una RTX PRO 6000.

El modelo está orientado a tareas de decisión estructurada con entrada de estado y preguntas, no a generación de texto general. Su licencia Apache 2.0 y su origen "100% US open-weight" lo posicionan como una alternativa comercialmente permisiva frente a modelos de decisión propietarios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 12B) con doble sistema: System 1 + System 2 (LoRA rank-64 invertido) y router L47 |
| Parámetros totales | 12.26B servidos (12.0B System 1 + 0.26B System 2) |
| Parámetros activos | No es MoE; el System 2 (0.26B) se activa condicionalmente vía router |
| Longitud de contexto | 128k tokens (System 1) |
| Tipos de cuantización | FP8 (System 1 en vLLM con TRITON_ATTN); pesos base en bfloat16 para reconstrucción |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 24.5 GB); LoRA en lp12b_think_lora_r64.safetensors; router en router_12b.pt |

## Arquitectura y entrenamiento

El modelo se construye sobre google/gemma-4-12B-it mediante programación en el espacio de pesos. El System 1 (12.0B, FP8, 128k de contexto) actúa como modelo de decisión base con ~32 ms de latencia mediana. El System 2 se implementa como un delta de LoRA de rango 64 (lp12b_think_lora_r64.safetensors) que codifica la diferencia ΔW = W_gemma-4-12B-it − W_sys1 mediante SVD truncada, con valores singulares plegados simétricamente: B = U_r √Σ_r y A = √Σ_r V_r^T. La reconstrucción se aplica como W_think = (W_sys1.float() + (lora_B.float() @ lora_A.float())).to(bfloat16), con signo +1.0, escala 1.0 y sin alpha separado.

Ambos sistemas se co-alojan en una sola GPU mediante vLLM en FP8 con backend TRITON_ATTN. El enrutamiento entre System 1 y System 2 lo realiza un router L47 (h46||h47) con latencia de 0.001 ms, gobernado por los parámetros tau_obj=0.995, tau_lp=0.60, max_think=512 y w_sys2=0.50. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el ajuste del modelo base.

## Capacidades

- Motor de decisión tipado: recibe un estado ("state") y un conjunto de preguntas ("questions") y devuelve una decisión estructurada.
- Razonamiento condicional en dos niveles: System 1 para respuestas rápidas (~32 ms) y System 2 para razonamiento extendido (hasta 512 tokens de "think"), activado por el router L47.
- Contexto largo de 128k tokens en el System 1, adecuado para estados extensos.
- Cobertura completa reportada: 100% de cobertura (0 errores, 0 no soportados, 0 truncamientos) sobre 243 peticiones estratificadas.
- Despliegue en vLLM con FP8 y TRITON_ATTN; reconstrucción reproducible del System 2 mediante script incluido.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Enrutamiento de decisiones en producción: el modelo puede integrarse como motor de decisión tipado que recibe un estado y devuelve una decisión estructurada, con latencia mediana de ~32 ms en System 1 y activación condicional del System 2 para casos que requieren razonamiento extendido.
- Clasificación y triaje de solicitudes: gracias a su contexto de 128k tokens, puede procesar estados extensos (historiales, documentos, registros) y emitir decisiones tipadas sin truncamiento, según la cobertura del 100% reportada.
- Sistemas de decisión con presupuesto de latencia: el router L47 de 0.001 ms permite mantener un p50 de ~31.76 ms y un p80 de ~352.70 ms, adecuado para pipelines que exigen SLA estrictos y solo escalan a razonamiento cuando es necesario.
- Despliegue en una sola GPU: al co-alojar System 1 y System 2 en vLLM FP8 con un pico de 43.58 GiB de VRAM, es viable en tarjetas de 48 GB (con kv_cache_memory_bytes=4 GiB) o 80 GB, lo que facilita entornos on-premise.
- Evaluación reproducible de decisiones: el repositorio incluye scripts/build_think_vllm.py y commits fijados de karpo-decision y decision-index, lo que permite reproducir el entorno y auditar resultados del Decision Index.
- Investigación en programación del espacio de pesos: el enfoque de LoRA invertido con SVD truncada y plegado simétrico de valores singulares sirve como referencia metodológica para construir toggles de razonamiento sobre modelos base.
- Uso comercial en productos propietarios: la licencia Apache 2.0 y el origen "100% US open-weight" permiten integrar el modelo en productos comerciales sin restricciones de licencia copyleft.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Decision Index público 0.3 (raw) | 77.51 |
| Decision Index público 0.3 (speed-locked) | 70.69 |
| Cobertura | 100.0% (0 errores, 0 no soportados, 0 truncamientos) |
| Peticiones evaluadas | 243 estratificadas, bs=1 |
| Latencia p50 | 31.76 ms |
| Latencia media | 800.11 ms |
| Latencia p80 | 352.70 ms |
| VRAM pico | 43.58 GiB |
| Hardware de prueba | RTX PRO 6000 (96 GB) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: pico medido de 43.58 GiB en FP8 con System 1 + System 2 co-alojados y bs=1.
- GPU recomendadas: RTX PRO 6000 (96 GB) para la prueba publicada; cabe en tarjetas de 80 GB sin ajustes y en tarjetas de 48 GB configurando kv_cache_memory_bytes=4 * 1024**3.
- Cabe en GPU consumer: no se documenta compatibilidad con GPUs consumer (p. ej. RTX 4090 de 24 GB); el pico de 43.58 GiB lo descarta en configuración FP8 completa.
- Opciones de despliegue: vLLM 0.34.1rc1.dev474+g6b013f577 con FP8 y TRITON_ATTN; reconstrucción del System 2 mediante scripts/build_think_vllm.py; entorno fijado con Python 3.12.16, CUDA 13.0, torch 2.14.0, transformers 5.24.1 y safetensors 0.8.0.
- Latencia y throughput: p50 de 31.76 ms, media de 800.11 ms y p80 de 352.70 ms con bs=1 sobre 243 peticiones; no se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LP-Decision-12B | 12.26B servidos (12.0B + 0.26B) | 128k | Motor de decisión tipado con doble sistema y router | Apache 2.0 | Hugging Face (listeningpost/LP-Decision-12B) |
| google/gemma-4-12B-it | 12B | No disponible | Modelo base instructivo de propósito general | No disponible en la información | Hugging Face (modelo base) |
| Alternativas de decisión tipada | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer comparativas cuantitativas con modelos de decisión alternativos.

## Limitaciones y advertencias

- El modelo está especializado en decisión tipada (entrada de estado y preguntas); no se documenta como modelo de generación de texto general.
- No se dispone de información sobre sesgos conocidos ni sobre evaluación de sesgo.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo emite decisiones estructuradas, pero no se reportan métricas de calibración ni de fiabilidad más allá del Decision Index.
- Idiomas soportados: no disponible; no se confirma soporte multilingüe.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero el modelo base google/gemma-4-12B-it puede tener sus propios términos que deben verificarse.
- El despliegue requiere un stack muy específico y fijado (Python 3.12.16, CUDA 13.0, torch 2.14.0, vLLM 0.34.1rc1.dev474, transformers 5.24.1) y commits exactos de karpo-decision y decision-index; desviaciones pueden romper la reproducibilidad.
- La reconstrucción del System 2 exige ejecutar scripts/build_think_vllm.py con los checkpoints correctos; no es un modelo listo para usar sin ese paso.
- El pico de 43.58 GiB de VRAM impide el despliegue en GPUs consumer de 24 GB en la configuración documentada.
- Las métricas de rendimiento provienen de una única prueba con 243 peticiones en una RTX PRO 6000; no hay validación independiente ni resultados en otros hardware.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/listeningpost/LP-Decision-12B
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio karpo-decision (commit fijado): https://github.com/machinepulse-ai/karpo-decision@e5826d41e36c58e9e0829e4329c66c955903ddcd
- Repositorio decision-index (commit fijado): https://github.com/apolinario/decision-index@25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d
