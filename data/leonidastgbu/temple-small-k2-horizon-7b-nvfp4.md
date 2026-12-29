# LeonidasTGBU/Temple-Small-K2-Horizon-7B-NVFP4

## Resumen

Temple-Small-K2-Horizon-7B-NVFP4 es una variante cuantizada en NVFP4 (formato de 4 bits de punto flotante con escalado por bloques) del modelo base IFM/K2-Horizon-7B, publicada por el usuario LeonidasTGBU. El paquete se distribuye con el formato compressed-tensors y la técnica NVFP4A16, orientada a inferencia acelerada en vLLM en GPUs que soportan NVFP4 (arquitecturas Blackwell).

Sobre el modelo base se aplican varias modificaciones acumulativas documentadas por el autor: un ajuste LoRA KL de Riemann-8K con fusión en FP32, una compuerta Engram v2, un borrador especulativo DFlash-2 con un sidecar de QAT para KV, un motor WS-Loop con k=3 y una variante ternaria denominada SuperTern-v3.5 Neutrino. El autor reporta que la variante NVFP4 supera la puerta de verificación propia (ship gate) con cero fallos y conserva el 100 % en BFCL de tool calling.

El modelo es relevante para desarrolladores que necesiten desplegar un modelo de 7B con contexto extendido, tool calling y razonamiento en GPUs Blackwell con cuantización de 4 bits nativa, manteniendo licencia Apache 2.0. No obstante, la información pública es escasa (0 descargas, 0 likes, sin documentación de idiomas ni de requisitos de despliegue detallados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla; el modelo base es IFM/K2-Horizon-7B); cuantización NVFP4A16 con compressed-tensors |
| Parametros totales | 7B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 16K mencionado en benchmarks (16K Long-Horizon); longitud máxima no disponible |
| Tipos de cuantizacion | NVFP4A16 (nvfp4-pack-quantized), 8-bit según tags; variante SuperTern-v3.5 ternaria mencionada en benchmarks |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo parte de IFM/K2-Horizon-7B, un transformer de 7B parámetros. Sobre la base se aplican, según la model card, cuatro palancas secuenciales: (1) un ajuste LoRA KL de Riemann-8K con fusión de pesos en FP32 (alpha=0.55, delta_test_nll=-0.08495, true_test_kl=0.08259); (2) una compuerta Engram v2 verificada con el orden on < shuf < off; (3) un borrador especulativo DFlash-2 con sidecar KV-QAT calibrado y un motor WS-Loop con k=3; y (4) cuantización NVFP4A16 con n_drift=0 más la variante ternaria SuperTern-v3.5 Neutrino (vq4d_256, 252 lineales, mean_cos=0.94745).

La cuantización NVFP4 emplea el formato nvfp4-pack-quantized de compressed-tensors, pensado para GPUs con soporte nativo de NVFP4 (Blackwell). El autor reporta que la variante "NVFP4" superó la ship gate con `verify_ship_gate.py` (0 fallos) y que la variante Neutrino ternaria se degradó severamente en benchmarks (ARC-Challenge 23.04 %, GPQA 25.76 %). No se documentan tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés (idiomas soportados no documentados).
- Razonamiento y conocimiento general (ARC-Challenge, GPQA-Diamond).
- Matemáticas (GSM8K).
- Generación de código (HumanEval+, MBPP+).
- Tool calling / function calling (100 % en BFCL Tool-Calling).
- Seguimiento de instrucciones (IFEval).
- Contexto largo de hasta 16K (evaluado en 16K Long-Horizon).
- Decodificación especulativa mediante borrador DFlash-2.
- Variante ternaria SuperTern-v3.5 mencionada, con degradación acusada en los benchmarks reportados.
- Capacidades multimodales, de visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional de 7B en producción: el modelo conserva 100 % en BFCL y coherencia del 76,56 % en NVFP4, adecuado para chat multi-turno con tool calling en GPUs Blackwell.
- Agente con herramientas: el 100 % en BFCL permite integrarlo en flujos de agentes que llaman APIs y funciones externas.
- Generación de código asistida: HumanEval+ del 62,80 % (pass@1) en NVFP4 y MBPP+ del 67,99 %, utilizable en compleciones y revisiones de código en entornos con GPU NVFP4.
- Razonamiento matemático: GSM8K del 82,26 % en NVFP4, útil para resolución de problemas escolares y verificación de cálculos.
- Atención al cliente automatizada: contexto de hasta 16K para mantener conversaciones largas con historial, aunque la puntuación de 16K Long-Horizon cae al 25 % en NVFP4.
- Evaluación e investigación de cuantización: el bundle de receipts y SHA256SUMS permite reproducir experimentos de cuantización NVFP4 y ternaria.
- Inferencia acelerada en vLLM: el autor indica "cold-vLLM verified", por lo que es apto para despliegues de baja latencia con GPU Blackwell.

## Benchmarks y rendimiento

| Benchmark (split completo) | Base (base_native) | v2 Complete (BF16) | v2 Super (NVFP4) | v2 Neutrino (SuperTern-v3.5) |
|---|---:|---:|---:|---:|
| ARC-Challenge (1172, acc_norm) | 54,86 % | 56,14 % | 54,78 % | 23,04 % |
| GPQA-Diamond (198, acc) | 38,89 % | 41,92 % | 39,90 % | 25,76 % |
| GSM8K (1319, strict-match) | 86,88 % | 86,35 % | 82,26 % | — |
| IFEval (541, prompt-strict / inst-strict) | 76,34 % / 83,57 % | 72,64 % / 80,82 % | 65,25 % / 74,94 % | — |
| HumanEval+ (164, pass@1) | 75,61 % | 68,90 % | 62,80 % | — |
| MBPP+ (378, pass@1) | 70,63 % | 70,37 % | 67,99 % | — |
| BFCL Tool-Calling (40) | 100,00 % | 100,00 % | 100,00 % | — |
| Coherency v2 (64 probes, leaks) | 89,06 % (0 leaks) | 81,25 % (0 leaks) | 76,56 % (0 leaks) | smoke=False |
| 16K Long-Horizon (tiny, 4 familias) | 37,50 % | 12,50 % | 25,00 % | — |

Datos publicados por el autor del modelo en la model card, con receipts en `receipts/` y SHA-256 en `SHA256SUMS.txt`. No hay comparación con modelos externos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el tamaño del repositorio es de 8,2 GB y el formato cuantizado es NVFP4A16 (4 bits en las capas cuantizadas, 16 bits en las no cuantizadas), por lo que la huella de pesos ronda los 8 GB en disco.
- GPU recomendadas: el autor indica "cold-vLLM verified" con NVFP4, lo que implica GPUs con soporte nativo de NVFP4 (familia Blackwell, como B200 o RTX 50). No se indica compatibilidad con A100 ni H100.
- Cabe en GPU consumer: no disponible; por tamaño cabría en GPUs de 16 GB o más, pero NVFP4 requiere hardware compatible.
- Opciones de despliegue: vLLM (verificado por el autor con compressed-tensors). No se mencionan llama.cpp, Ollama ni TGI; el formato compressed-tensors no es compatible con llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia |
|---|---|---|---|---|
| Temple-Small-K2-Horizon-7B-NVFP4 | 7B (sin verificar) | 16K (mencionado) | HumanEval+ 62,80 %, GSM8K 82,26 %, BFCL 100 % en NVFP4 | Apache 2.0 |
| IFM/K2-Horizon-7B (base) | 7B | no disponible | HumanEval+ 75,61 %, GSM8K 86,88 %, ARC 54,86 % | no disponible |
| Alternativas de 7B abiertas similares | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de datos comparativos del propio modelo base; no se identifican modelos comparables externos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 degrada el rendimiento respecto al BF16: HumanEval+ cae de 75,61 % (base) a 62,80 %; GSM8K de 86,88 % a 82,26 %; IFEval de 76,34 % a 65,25 %; coherencia de 89,06 % a 76,56 %.
- La variante ternaria SuperTern-v3.5 Neutrino se hunde en ARC-Challenge (23,04 %) y GPQA (25,76 %) y no produce arranque válido en coherencia (smoke=False): no usar en producción.
- El rendimiento en contexto largo cae drásticamente (16K Long-Horizon: 37,50 % en base, 25,00 % en NVFP4).
- Idiomas soportados no documentados; presumiblemente centrado en inglés.
- Riesgo de alucinación inherente a modelos de 7B; sin datos de sesgos.
- Requiere hardware con soporte NVFP4 (Blackwell) para ejecutar la variante cuantizada; no se confirma compatibilidad con A100/H100.
- Recuento de parámetros sin verificar; descargas y likes en 0, poca validación de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero incluye código personalizado (`custom_code`) que debe revisarse.
- El modelo está orientado a conversación y tool calling; el autor no documenta idiomas, dataset ni proceso completo de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Small-K2-Horizon-7B-NVFP4
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Repositorio de receipts y SHA256SUMS: incluido en el propio repositorio de Hugging Face (`receipts/`, `SHA256SUMS.txt`)
- Paper, blog o demo adicionales: no disponibles.
