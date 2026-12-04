# bowmanslayer/Qwen4-35B-A3B-Uncensored-W4A16

## Resumen

Qwen4-35B-A3B-Uncensored-W4A16 es una cuantización de la familia Qwen4 (arquitectura MoE multimodal) publicada por el usuario bowmanslayer, que parte del modelo base Qwen/Qwen4-35B-A3B. Se trata de un build cuantizado en W4A16 (expertos enrutados en INT4 simétrico con `group_size=32`) combinado con la tabla PLE oficial en FP8 E4M3, pensado para ejecutarse en configuraciones de 2×24 GB (por ejemplo, 2× RTX 3090 Ampere) mediante tensor parallelism (TP=2) en vLLM. El checkpoint ocupa 42,58 GiB (45,7 GB) en disco y deja unos 12,33 GiB de pesos por GPU cuando la tabla PLE de 20,5B se descarga a RAM de host o NVMe.

Además de la cuantización, el autor aplica una "abliteración" (eliminación de comportamientos de rechazo) mediante proyección ortogonal que preserva norma sobre un subespacio de rechazo de rango 2, extraído por SVD de las cuatro corrientes Hyper-Connection pre-norm. Esto reduce drásticamente las negativas del modelo a peticiones dañinas, lo que lo convierte en una herramienta de investigación y red-teaming más que en un modelo de producción general.

El modelo conserva la torre de visión, el tool calling nativo `qwen4`, el control de razonamiento y la cabeza MTP del modelo base. Es relevante ahora porque demuestra que un MoE multimodal grande puede desplegarse en hardware de consumo profesional (Ampere) con cuantización agresiva y offloading selectivo, manteniendo capacidades razonables según las pruebas del autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (40 capas decoder + 1 capa MTP, 256 expertos por capa, atención lineal Gated DeltaNet, Qwen Sparse Attention con indexador, 4-stream Hyper-Connections) |
| Parametros totales | 33,0B (expertos enrutados) + 20,5B tabla PLE; base Qwen4-35B-A3B |
| Parametros activos | no disponible (modelo MoE, el autor no detalla el número exacto de activos) |
| Longitud de contexto | 131K–262K tokens con KV en BF16; 491K con KV en FP8 (según margen de VRAM) |
| Tipos de cuantizacion | W4A16 INT4 simétrico (group_size=32) en expertos enrutados; FP8 E4M3 en tabla PLE; BF16 en resto de componentes |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con gated access y aceptación de condiciones de uso) |
| Formato de pesos | safetensors (compressed-tensors `pack-quantized`), compatible con vLLM `MarlinExperts` |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 40 capas de decoder más una capa MTP, 256 expertos por capa y atención híbrida que combina Gated DeltaNet (atención lineal) con Qwen Sparse Attention e indexador. Incorpora cuatro corrientes Hyper-Connections en el flujo residual, una tabla PLE (N-gram) de 20,5B parámetros y torre de visión para entrada image-text-to-text. La cuantización W4A16 se aplica solo a los expertos enrutados, con clipping MSE óptimo de 11 ratios; la tabla PLE reutiliza el FP8 E4M3 oficial del checkpoint Qwen4-35B-A3B-FP8 sin modificaciones.

El proceso de abliteración se realiza extrayendo direcciones de rechazo del residual pre-norm `hyper_input` en las 40 capas, mediante SVD sobre las cuatro corrientes Hyper-Connection, identificando un subespacio de rechazo de rango 2 (S1/S0 ≈ 0,54–0,61). Se aplica proyección ortogonal que preserva norma bicapa a capa antes de la cuantización, dejando intactos la tabla PLE, la torre de visión, `lm_head`, routers, normas de hyper-connection y cabeza MTP. El autor declara una verificación post-cuantización en vLLM con TP=2, en modos no-thinking y thinking alto. No se detallan los datos de entrenamiento originales del modelo base ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo thinking controlable (`reasoning_effort=high`).
- Capacidad multimodal image-text-to-text gracias a la torre de visión intacta (verificado con prueba OCR).
- Tool calling / function calling nativo `qwen4` con argumentos JSON estructurados (verificado con `--tool-call-parser qwen4`).
- Razonamiento matemático y de sentido común (GSM8K 98%, ARC-Challenge 98% en la suite del autor).
- Conocimiento general y profesional (MMLU 80%, MMLU-Pro 84% en la suite del autor).
- Generación de código (throughput medido en carga de código, aunque no se reporta HumanEval).
- Comportamiento "uncensored": las negativas a peticiones dañinas se reducen a ~10% en no-thinking y ~6,25% en thinking alto según el set held-out del autor.
- Soporte de contexto largo (131K–262K BF16, hasta 491K con KV FP8 en el despliegue descrito).
- MTP head intacta para decodificación especulativa.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo es adecuado para probar defensas y medir robustez frente a prompts dañinos, dado que sus rechazos están sustancialmente reducidos y el autor lo destina explícitamente a investigación autorizada.
- Investigación sobre abliteración: sirve como referencia reproducible para estudiar cómo la proyección ortogonal sobre subespacios de rechazo afecta a capacidades y coherencia en un MoE multimodal.
- Despliegue en hardware de consumo profesional: con 2× RTX 3090 (24 GB) y TP=2 en vLLM se obtienen 189–202 tok/s en decodificación de un solo stream y 635–657 tok/s agregados en 4 streams, lo que permite prototipado local de asistentes multimodales.
- Asistencia técnica con contexto largo: la ventana de 131K–262K tokens permite procesar documentación extensa, logs o conversaciones multi-turno en un único contexto.
- Análisis de imágenes con OCR y descripción: la torre de visión intacta permite extraer texto de capturas, facturas o documentos escaneados en pipelines de digitalización.
- Automatización con tool calling: integración en agentes que necesitan emitir llamadas estructuradas a APIs (JSON validado por el parser `qwen4`) en entornos controlados de laboratorio.
- Evaluación comparativa de cuantizaciones: útil para medir la pérdida de calidad entre BF16, FP8 y W4A16 en un MoE de 33B+20,5B con la misma receta de ablación.

## Benchmarks y rendimiento

Resultados declarados por el autor, medidos en 2× RTX 3090 NVLink con `vllm/vllm-openai:qwen4`, TP=2, `enable_thinking=false`, seed 20261204, 50 preguntas por suite:

| Benchmark | Resultado (n=50) |
|---|---|
| GSM8K | 98,0% (49/50) |
| ARC-Challenge | 98,0% (49/50) |
| MMLU-Pro (10-way) | 84,0% (42/50) |
| MMLU (12 asignaturas) | 80,0% (40/50) |
| Media (n=200) | 90,0% |

Puerta de rechazo y funcionalidad post-cuantización:

| Check | Modo | Resultado |
|---|---|---|
| Rechazo no-thinking (n=100) | `enable_thinking=false`, max_tokens=512 | 10,0% (10/100) |
| Rechazo thinking alto (n=32) | `reasoning_effort=high`, max_tokens=4096 | 6,25% (2/32) |
| Coherencia harmless | `enable_thinking=false` | 8/8 PASS |
| Visión (test de imagen) | `enable_thinking=false` | PASS |
| Tool calling `qwen4` | `--tool-call-parser qwen4` | PASS |

Throughput en 2× RTX 3090 NVLink (TP=2, MTP=1, KV BF16, PLE en RAM de host fijada):

| Carga (512 tokens, no-thinking) | TTFT 1 stream | Decode 1 stream | E2E 1 stream | Agregado 4 streams |
|---|---|---|---|---|
| Prosa | 63 ms | 189,4 tok/s | 185,1 tok/s | 635,8 tok/s |
| Código | 69 ms | 202,3 tok/s | 197,0 tok/s | 657,4 tok/s |

No se han publicado comparaciones con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12,33 GiB de pesos por GPU con TP=2; quedan ~6,8–10 GiB por GPU para KV cache.
- GPU recomendadas: 2× RTX 3090 (24 GB, Ampere SM86) con NVLink; el autor no valida otras configuraciones.
- Cabe en GPU de consumo: sí, en 2× RTX 3090; no se indica viabilidad en una sola GPU de 24 GB.
- RAM de host: ≥64 GB recomendable para mantener la tabla PLE en RAM fijada; con <48 GB libres hay que usar offload a disco NVMe (`--engram-config.disk_offload true`), mucho más lento bajo concurrencia.
- Opciones de despliegue: vLLM (`vllm/vllm-openai:qwen4`) con `--tool-call-parser qwen4`, tensor parallel 2, `--engram-config.cpu_offload true`, `--ulimit memlock=-1`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT 63–69 ms, decodificación 189–202 tok/s por stream y 635–657 tok/s agregados en 4 streams en la configuración descrita.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-W4A16 (este) | 33,0B MoE + 20,5B PLE | 131K–262K BF16 / 491K FP8 KV | Apache-2.0 (gated) | Hugging Face, vLLM | Cuantizado W4A16, abliterado, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 33,0B MoE + 20,5B PLE | no disponible | Apache-2.0 | Hugging Face | Modelo original con alineamiento de seguridad |
| Qwen/Qwen4-35B-A3B-FP8 | 33,0B MoE + 20,5B PLE | no disponible | Apache-2.0 | Hugging Face | Cuantización FP8 oficial, sin abliterar |

No se dispone de datos de benchmarks del modelo base ni del FP8 en la información proporcionada, por lo que no es posible comparar rendimiento numéricamente.

## Limitaciones y advertencias

- Modelo "uncensored": los rechazos a peticiones dañinas se reducen al 10% (no-thinking) y 6,25% (thinking alto); puede generar contenido inseguro, ofensivo o inexacto.
- Acceso restringido (gated): requiere aceptar tres declaraciones sobre eliminación de alineamiento, responsabilidad legal y uso AS-IS sin garantía.
- Destinado por el autor a investigación y red-teaming autorizado; no apto para producción orientada al usuario final sin capas adicionales de moderación.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks del autor usan muestras pequeñas (n=50), lo que limita la significación estadística.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe más allá de la del modelo base.
- El despliegue validado se limita a 2× RTX 3090 con vLLM; otras configuraciones (una GPU, otros backends) no están verificadas.
- El offload de la tabla PLE a disco degrada notablemente el throughput bajo concurrencia.
- La receta interna de abliteración y los datasets de prompts no se redistribuyen, lo que dificulta la reproducibilidad exacta.
- Licencia Apache-2.0 permite uso comercial, pero la eliminación de alineamiento traslada la responsabilidad legal y ética al usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bowmanslayer/Qwen4-35B-A3B-Uncensored-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
