# Goghor/Swift-1.5-Qwen3.8-27B-INT8-W8A16-AutoRound-MTP

## Resumen

Swift-1.5-Qwen3.8-27B-INT8-W8A16-AutoRound-MTP es una cuantización numérica del modelo Qwen3.8-27B, publicada por el usuario Goghor sobre el checkpoint base ukisai/Swift-Qwen3.8-27b. No se trata de un fine-tune, sino de una conversión de pesos a INT8 con activaciones en BF16/FP16 (esquema W8A16) realizada con AutoRound y empaquetada en formato compressed-tensors para su uso con vLLM. El objetivo declarado es ofrecer una inferencia de alta fidelidad en GPUs de arquitectura Ampere, donde no existe ejecución nativa de tensor cores FP8.

El modelo conserva la torre de visión, los controles de razonamiento (thinking), el contexto nativo de 262.144 tokens y una cabeza MTP (multi-token prediction) en BF16 para decodificación especulativa. Con 27.781.427.952 parámetros y un checkpoint de 31,6 GB, está diseñado para desplegarse en configuraciones de doble RTX 3090 de 24 GB mediante tensor parallelism 2 en vLLM.

Su relevancia actual radica en que permite ejecutar un modelo multimodal de gran contexto en hardware consumer de gama alta sin renunciar a la precisión del BF16 original: el autor reporta una divergencia KL media de 0,000894 frente a BF16, inferior a la del FP8 oficial de Qwen (0,004396). La licencia Apache 2.0 facilita su adopción comercial, aunque la información sobre idiomas soportados no está disponible en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) con atención híbrida y compuertas GDN recurrentes; derivada de Qwen3.8-27B |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos; extensible a 1.000.000 con YaRN estático según Qwen (no validado en este despliegue) |
| Tipos de cuantizacion | INT8 W8A16 (pesos INT8 simétricos, activaciones BF16/FP16), group size 128, RTN data-free; checkpoint empaquetado en compressed-tensors / pack-quantized; caché KV FP8 E4M3 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, pack-quantized); checkpoint de 31,6 GB / 29,44 GiB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-27B, un transformer multimodal con torre de visión y mecanismos de atención híbridos que incluyen compuertas GDN (gated delta network) recurrentes. La cuantización preserva en BF16 la torre de visión, el `lm_head`, la cabeza MTP y las compuertas GDN recurrentes, mientras que las capas lineales se convierten a INT8 con granularidad de grupo 128 mediante AutoRound en modo RTN simétrico sin datos de calibración. El kernel despachado en vLLM es `CompressedTensorsWNA16`, que resuelve a `MarlinLinearKernel`, verificado en los logs del servidor.

La innovación principal es la combinación de cuantización W8A16 de alta fidelidad con decodificación especulativa MTP: la cabeza de predicción multi-token en BF16 se detecta en tiempo de ejecución y comparte embeddings y `lm_head` con el modelo objetivo, generando tres tokens borrador por paso. El autor no documenta el volumen ni la composición de los datos de entrenamiento del modelo base, ni si hubo etapas de RLHF o DPO; esa información debe consultarse en la model card upstream de Qwen. La cuantización en sí no añade entrenamiento: es puramente numérica.

## Capacidades

- Generación de texto y razonamiento multi-step con modo thinking controlable.
- Procesamiento de imagen y texto (pipeline image-text-to-text): la torre de visión se mantiene en BF16.
- Comprensión de contexto largo: hasta 262.144 tokens nativos por petición.
- Decodificación especulativa mediante cabeza MTP en BF16, con tres tokens borrador.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible; debe verificarse contra la model card de Qwen3.8-27B.
- Soporte de agentes: no documentado en la información disponible.
- Inferencia con caché KV en FP8 E4M3, verificada a `max_model_len=262144` en doble RTX 3090.

## Casos de uso

- Análisis de documentos largos con imágenes: informes, contratos o expedientes de hasta 262.000 tokens que combinan texto y figuras; la torre de visión en BF16 preserva la calidad de extracción y el contexto nativo evita técnicas de troceado.
- Asistencia técnica sobre bases de código extensas: el modelo puede ingerir repositorios completos o grandes volúmenes de logs en una sola petición, con decodificación MTP que acelera la generación de parches y explicaciones.
- Despliegue on-premise en estaciones de trabajo con doble RTX 3090: el perfil validado (TP2, 14,85 GiB por GPU, 266.537 tokens de pool KV compartido) permite servir un modelo de 27B multimodal sin hardware de centro de datos.
- Procesamiento por lotes de alto contexto: con prefill medido de 1.203-1.747 tok/s y TTFT de 0,8 s a 106,6 s según longitud, es adecuado para pipelines que priorizan throughput de entrada sobre latencia interactiva.
- Investigación en cuantización: sirve como referencia reproducible de W8A16 con AutoRound frente a FP8, gracias a las métricas de KLD y acuerdo top-1 publicadas.
- Prototipado de aplicaciones multimodales con licencia Apache 2.0: permite integrar el modelo en productos comerciales sin restricciones de licencia, sujeto a las condiciones del modelo base.
- Evaluación de decodificación especulativa: útil para medir la aceptación de borradores MTP en cargas reales, dado que el autor documenta que la tasa depende del prompt.

## Benchmarks y rendimiento

El autor no publica benchmarks de tareas (MMLU, HumanEval, GSM8K), pero sí métricas de fidelidad de cuantización y de serving medidas el 2026-08-15 con llama-benchy 0.4.0 contra el endpoint compatible con OpenAI de vLLM, una petición concurrente, longitudes exactas y caché de prefijo fría.

| Metrica | Este W8A16 | FP8 oficial de Qwen |
|---|---:|---:|
| KLD media vs BF16 | 0,000894 | 0,004396 |
| Acuerdo top-1 | 99,36% | 98,53% |
| Tamano de pesos | 29,44 GiB | 28,75 GiB |

| Prompt (tokens) | Generacion (tokens) | Prefill (tok/s) | Generacion (tok/s) | TTFT |
|---:|---:|---:|---:|---:|
| 1.024 | 512 | 1.675 | 65,6 | 0,8 s |
| 1.024 | 1.024 | 1.633 | 58,0 | 0,8 s |
| 8.192 | 512 | 1.747 | 42,3 | 4,9 s |
| 8.192 | 1.024 | 1.683 | 51,2 | 5,1 s |
| 32.000 | 512 | 1.560 | 44,1 | 20,7 s |
| 32.000 | 1.024 | 1.557 | 49,7 | 20,7 s |
| 64.000 | 512 | 1.414 | 64,5 | 45,5 s |
| 64.000 | 1.024 | 1.411 | 60,8 | 45,6 s |
| 128.000 | 512 | 1.203 | 64,5 | 106,6 s |
| 128.000 | 1.024 | 1.204 | 69,8 | 106,5 s |

El throughput multi-stream no está publicado: el autor indica que las peticiones concurrentes pueden provocar caídas intermitentes del motor con la versión de vLLM fijada, a la espera de la release que incluya vllm#50021.

## Requisitos de hardware

- VRAM: checkpoint de 31,6 GB; 14,85 GiB de modelo cargado por GPU en configuración TP2; pool KV compartido de 266.537 tokens con caché FP8 E4M3.
- GPU validadas: 2×RTX 3090 de 24 GB, PCIe sin NVLink ni P2P, vLLM con tensor parallelism 2, activaciones BF16 y `--max-num-batched-tokens 8192`.
- GPUs Ampere (sm_86) objetivo por la ausencia de tensor cores FP8 nativos; en GPUs Hopper o Ada con FP8 nativo puede ser preferible el checkpoint FP8 oficial.
- No cabe en una única GPU consumer de 24 GB: requiere al menos dos.
- Despliegue: vLLM (librería declarada), con kernels Marlin vía compressed-tensors. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 1.203-1.747 tok/s, generación de 42,3-69,8 tok/s por petición con MTP, TTFT de 0,8 s (1K tokens) a 106,6 s (128K tokens).
- Capacidad de contexto simultáneo: 1,02 peticiones a contexto nativo completo; con cuatro peticiones, aproximadamente 66.634 tokens por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Swift-1.5-Qwen3.8-27B INT8 W8A16 MTP) | 27,78B | 262.144 nativo | INT8 W8A16 + KV FP8 | Apache 2.0 | Hugging Face, 82 descargas |
| Qwen/Qwen3.8-27B (BF16) | 27B (no disponible el dato exacto) | 262.144 nativo, 1M con YaRN | BF16 | no disponible en la información | Hugging Face |
| Qwen/Qwen3.8-27B-FP8 | 27B (no disponible el dato exacto) | 262.144 nativo | FP8 W8A8 | no disponible en la información | Hugging Face |
| ukisai/Swift-Qwen3.8-27b (base de esta cuantización) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La ventaja diferencial frente al FP8 oficial es la fidelidad numérica en Ampere (KLD 0,000894 frente a 0,004396) y la preservación de la cabeza MTP en BF16; el coste es un checkpoint ligeramente mayor (29,44 frente a 28,75 GiB).

## Limitaciones y advertencias

- Es una cuantización numérica, no un fine-tune: la calidad funcional depende enteramente de Qwen3.8-27B; la KLD publicada no evalúa tool use, cumplimiento de esquemas JSON, código, calidad multimodal ni recuperación en contexto largo.
- Inestabilidad en concurrencia: el autor reporta caídas intermitentes del motor con peticiones paralelas en la versión de vLLM fijada, pendiente de vllm#50021.
- El contexto de 1M tokens con YaRN no está validado ni soportado por capacidad: el pool KV de 266.537 tokens no puede alojar una petición de esa longitud.
- Cerca del límite de 262K solo cabe una petición de longitud completa a la vez; hay que reservar margen para tokens de salida.
- El TTFT crece de forma aproximadamente lineal a partir de 32K tokens (106,6 s con 128K), lo que limita el uso interactivo con prompts muy largos.
- Idiomas soportados no disponibles en la información; verificar en la model card upstream antes de desplegar en producción multilingüe.
- Sesgos y riesgo de alucinación: no documentados en la información disponible; son heredados del modelo base.
- Licencia Apache 2.0 en este checkpoint, pero conviene confirmar las condiciones del modelo base ukisai/Swift-Qwen3.8-27b y de Qwen3.8-27B para uso comercial.
- Solo se documenta soporte en vLLM con kernels Marlin; otros runtimes no están verificados.

## Enlaces

- Hugging Face: https://huggingface.co/Goghor/Swift-1.5-Qwen3.8-27B-INT8-W8A16-AutoRound-MTP
- Modelo base de la cuantización: https://huggingface.co/ukisai/Swift-Qwen3.8-27b
- Modelo upstream Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Configuración YaRN de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B#processing-ultra-long-texts
- vLLM: https://github.com/vllm-project/vllm
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Pull request vllm#50021: https://github.com/vllm-project/vllm/pull/50021
- llama-benchy: https://pypi.org/project/llama-benchy/
