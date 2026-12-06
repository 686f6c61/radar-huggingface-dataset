# Beling86/Qwen3.8-Flash-Next-3.55BPW-MTP

## Resumen

Qwen3.8-Flash-Next-3.55BPW-MTP es una cuantización de precisión mixta del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario Beling86 en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un checkpoint cuantizado con AutoRound (SignRound) orientado específicamente a servir el modelo con vLLM. El objetivo es reducir el peso del backbone de aproximadamente 52 GiB a una media de 3,5451 bits por peso, manteniendo una fidelidad alta respecto al modelo BF16 original.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con atención lineal GDN (Gated Delta Net) y atención QSA, que incorpora una tabla de embeddings por capa (PLE, per-layer embedding) de 51,2 mil millones de parámetros en FP8. La cuantización preserva esa tabla PLE en su formato oficial FP8 E4M3 con escala global, mientras que el resto del backbone se distribuye en W4A16, W3A16, W8A16 y BF16 según la sensibilidad de cada capa. Además, incluye una cabeza MTP (multi-token prediction) empaquetada para decodificación especulativa.

La relevancia de esta ficha es práctica: permite ejecutar un modelo MoE grande en GPUs de menor capacidad al reducir el backbone a 51,969 GiB y descargar la tabla PLE a memoria de host. Es una pieza de infraestructura de despliegue, no un modelo nuevo, y su utilidad depende de parchear vLLM y de disponer de suficiente memoria de host para la PLE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal GDN y atención QSA; incluye PLE (per-layer embedding) y cabeza MTP |
| Parametros totales | 15.531.084.195 (según safetensors del repo cuantizado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta: W4A16 g128 sim, W3A16 g64 sim, W3A16 g128 sim, W8A16 g128 sim, BF16 y FP8 E4M3 (PLE) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato `auto_round:auto_gptq`), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer MoE con 48 capas de expertos enrutados, atención lineal GDN y atención QSA, más una tabla de embeddings por capa (PLE) de 51,2 B de parámetros. Esta cuantización no entrena el modelo: aplica AutoRound 0.16.1 (SignRound) con 400 iteraciones por bloque y 192 muestras de calibración de 2.048 tokens cada una, usando la plantilla ChatML nativa de Qwen y un corpus de cinco dominios (chat, code, math, long, prose) con control de SHA y plantilla. Se usa `best-MSE=False` y el formato `auto_round:auto_gptq`.

La distribución de precisión es selectiva: los expertos enrutados de las capas 46 y 47 se mantienen en W4A16 g128; once capas (1, 3, 37 a 45) usan W3A16 g64; las 35 capas restantes usan W3A16 g128; la atención GDN, la QSA (incluido `indexer.index_qk_proj`) y los expertos compartidos usan W8A16 g128; y puertas, proyecciones `in_proj_a/b`, hiperconexiones, proyecciones PLE, embeddings, LM head y normas quedan en BF16. La cabeza MTP se empaqueta con expertos W4A16 g128 y QSA/`fc_*` en W8A16 g128. La tabla PLE se conserva en FP8 E4M3 con escala global oficial de Qwen y vLLM la descarga a memoria de host.

## Capacidades

- Generación de texto conversacional y de prosa, con fidelidad medida sobre el modelo BF16 en el dominio prose (KL medio 0,19161).
- Generación de código: es el dominio con mejor fidelidad de la cuantización (KL medio 0,08917 y 95,60 % de acuerdo top-1).
- Razonamiento matemático: KL medio 0,06035 y 94,84 % de acuerdo top-1.
- Razonamiento multi-turno y contexto largo, gracias a la ventana del modelo base (longitud exacta no disponible).
- Decodificación especulativa mediante la cabeza MTP incluida, que acelera la generación en vLLM.
- Soporte de tool calling y function calling: heredado del modelo base, no verificado en esta ficha.
- Capacidades de agente y razonamiento multi-paso: heredadas del modelo base, no verificadas en esta ficha.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue de inferencia en producción con vLLM: el checkpoint está empaquetado para `vllm serve` con `--trust-remote-code`, lo que permite servir el modelo con el backbone en 51,969 GiB y la PLE en memoria de host, reduciendo la VRAM necesaria frente al BF16.
- Generación de código asistida: el dominio code es el que mejor conserva la fidelidad (95,60 % top-1), por lo que es adecuado para autocompletado, revisión y generación de parches en pipelines de desarrollo.
- Razonamiento matemático y resolución de problemas: con 94,84 % de acuerdo top-1 en math, sirve para tutores automáticos o verificación de cálculos paso a paso.
- Chat multi-turno con contexto largo: la arquitectura GDN/QSA y la ventana del modelo base permiten conversaciones extensas; la fidelidad en chat es algo menor (88,69 % top-1), por lo que conviene validar respuestas críticas.
- Evaluación comparativa de cuantizaciones: el repo documenta la evolución desde 3.48BPW y las métricas KL, lo que lo hace útil como referencia para estudiar el impacto de la precisión mixta en MoE.
- Decodificación especulativa en servicios de baja latencia: la cabeza MTP empaquetada permite activar speculative decoding en vLLM para aumentar el throughput en cargas de generación larga.
- Investigación sobre embeddings por capa: al conservar la PLE oficial en FP8 con escala global, sirve para experimentar con offload a host y arquitecturas de embedding de gran tamaño.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad de la cuantización frente al modelo BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se presentan a continuación.

| Dominio | Posiciones | KL medio | KL mediana | KL P99 | Acuerdo top-1 | PPL bf16 → quant |
|---|---:|---:|---:|---:|---:|---:|
| all | 24552 | 0,10734 | 0,00854 | 1,7738 | 91,70 % | 3,486 → 3,408 |
| chat | 10230 | 0,10621 | 0,02603 | 1,4421 | 88,69 % | 7,668 → 6,898 |
| code | 5115 | 0,08917 | 0,00035 | 1,6966 | 95,60 % | 1,810 → 1,830 |
| math | 5115 | 0,06035 | 0,00257 | 1,1911 | 94,84 % | 2,317 → 2,388 |
| prose | 4092 | 0,19161 | 0,00619 | 2,6749 | 90,42 % | 1,837 → 1,986 |

KL P99.9: 4,8578; KL máximo: 14,022. La evaluación se hizo con teacher forcing sobre vocabulario completo, con PLE activa en ambos lados (BF16 transmitida por SSD frente a FP8 oficial).

Evolución documentada:

| Checkpoint | Cambios clave | KL medio | KL P99 | Top-1 |
|---|---|---:|---:|---:|
| 3.48BPW | Todos los MoE en W3 g128, shared_expert BF16, 104 × 2048, best-MSE=True | 0,12488 | 2,0779 | 90,92 % |
| Nov 18 3.55BPW-MTP | W4 en L46-47, W3 g64 en L1,3,37-45, W8 en shared_expert, index_qk_proj y MTP; plantilla ajena y best-MSE=True | 0,15897 | 2,4166 | 90,26 % |
| 3.55BPW-MTP (actual) | Corpus nativo ChatML de cinco dominios, 192 × 2048, BS=8, 400 iteraciones, best-MSE=False | 0,10734 | 1,7738 | 91,70 % |

## Requisitos de hardware

- VRAM estimada para el backbone no PLE: 51,969 GiB en el formato empaquetado del repo.
- La tabla PLE (unos 47,7 GiB en FP8) se descarga a memoria de host mediante vLLM con `--engram-config '{"cpu_offload": true, "use_thp": true}'`; se necesita RAM de host suficiente para alojarla.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, el backbone requiere GPUs de 80 GB o superiores (A100 80 GB, H100 80 GB) o configuraciones multi-GPU.
- GPU de consumo: el backbone de 51,969 GiB no cabe en GPUs consumer de 24 GB o 48 GB sin offload adicional; no se documenta una variante GGUF.
- Opciones de despliegue: vLLM con `--trust-remote-code`, `--dtype bfloat16` y el parche `vllm-patch.py` para la búsqueda de bit-width de INC RoutedExperts. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la cabeza MTP está pensada para decodificación especulativa y mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beling86/Qwen3.8-Flash-Next-3.55BPW-MTP | 15,53 B (según safetensors) | no disponible | safetensors, AutoRound mixto | no disponible | Hugging Face, 89 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | safetensors BF16/FP8 | no disponible | Hugging Face |
| Qwen3.8-Flash-Next-3.48BPW (mismo autor) | no disponible | no disponible | safetensors, AutoRound W3 | no disponible | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar con alternativas de la misma categoría; la comparación se limita a formato, tamaño y fidelidad KL documentada.

## Limitaciones y advertencias

- No es un modelo nuevo: es una cuantización del modelo base, por lo que hereda sus sesgos y limitaciones, no documentados en la información disponible.
- Riesgo de alucinación inherente al modelo base; la cuantización añade una divergencia medible (KL medio 0,10734, máximo 14,022), mayor en prosa y chat.
- El dominio chat presenta el peor acuerdo top-1 (88,69 %) y la prosa el mayor KL medio (0,19161); conviene validar respuestas en esos dominios.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar la licencia del modelo base Qwen/Qwen3.8-Flash-Next.
- Requiere parchear vLLM con `vllm-patch.py`; sin el parche, la búsqueda de bit-width de INC RoutedExperts puede fallar.
- Depende de offload de la PLE a memoria de host, lo que añade requisitos de RAM y puede afectar a la latencia.
- Longitud de contexto e idiomas soportados no disponibles en la información proporcionada.
- El repo ocupa 163,1 GB, muy por encima del backbone, por la inclusión de la PLE y artefactos auxiliares.
- No se documentan variantes GGUF ni soporte para llama.cpp u Ollama.

## Enlaces

- Modelo cuantizado: https://huggingface.co/Beling86/Qwen3.8-Flash-Next-3.55BPW-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio AutoRound: no disponible en la información proporcionada
- Paper o blog de AutoRound: no disponible en la información proporcionada
- Documentación de vLLM: no disponible en la información proporcionada
