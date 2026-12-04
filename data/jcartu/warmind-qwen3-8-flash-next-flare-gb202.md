# jcartu/WARMIND-Qwen3.8-Flash-Next-FLARE-gb202

## Resumen

WARMIND-Qwen3.8-Flash-Next-FLARE-gb202 es una distribución cuantizada y modificada del modelo Qwen3.8-Flash-Next, publicada por el usuario jcartu dentro de su iniciativa WARMIND / Local Inference Lab. El artefacto no es un modelo entrenado desde cero, sino un fine-tune y empaquetado sobre `local-inference-lab/Qwen3.8-Flash-Next-NVFP4`, orientado a inferencia local en GPUs Blackwell de consumo y profesional (arquitectura SM120). Se distribuye en formato NVFP4 con núcleos precompilados para el runtime propietario Flare (versión mínima v0.4.1), con variantes por topología de tensor parallelism (@gb202-tp1, @gb202-tp2, @gb202-tp4).

El modelo incorpora una modificación de tipo "abliterated", es decir, una atenuación de las capas de rechazo para reducir negativas ante peticiones consideradas prohibidas, junto con el stack WARMIND de ajuste fijo. Según la model card, se reportan 0/32 rechazos ante peticiones prohibidas en un split sellado de 128 ítems, con un KLD de 0.0086 nats sobre el vocabulario completo de 248k tokens y sin degradación en SQuAD 2.0. El repositorio ocupa 280,3 GB y los pesos safetensors declaran 25.248.528 parámetros, un dato que resulta inconsistente con el tamaño del repo y con las cifras de VRAM residente reportadas (hasta 61 GiB por GPU en TP1), por lo que debe tratarse con cautela.

La relevancia del artefacto es acotada: está pensado para un nicho muy concreto de despliegue local en hardware Blackwell con el runtime Flare, no para uso general. La licencia es Qwen Community License 1.0 combinada con componentes Apache-2.0 y BSD-3-Clause del runtime, lo que impone restricciones para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.8-Flash-Next, no se detalla variante MoE ni híbrida en la información disponible) |
| Parametros totales | 25.248.528 según safetensors (dato inconsistente con el tamaño del repo de 280,3 GB; no disponible un recuento fiable) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 9,98M tokens KV en TP4 medido; 1,41M tokens KV en TP1 medido (ventana nativa no especificada) |
| Tipos de cuantizacion | NVFP4 (artefacto principal), MXFP8 (mencionado en tags y en la variante vLLM), CSF en la variante hermana |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 + Apache-2.0 / BSD-3-Clause (componentes runtime) |
| Formato de pesos | safetensors (NVFP4), núcleos Flare precompilados por topología |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen3.8-Flash-Next (número de capas, dimensiones, uso de atención lineal o decodificación especulativa). Lo que sí se documenta es el proceso de empaquetado: el artefacto parte de `local-inference-lab/Qwen3.8-Flash-Next-NVFP4`, se cuantiza a NVFP4 para GPUs SM120 y se acompaña de núcleos Flare precompilados para TP1, TP2 y TP4. La model card menciona una variante CSF (LiL Safetensors) con pesos proyectados de ~55 GiB en TP1 y ~23 GiB por rank en TP4, lo que sugiere un modelo de tamaño considerable pese al recuento de parámetros declarado.

El ajuste WARMIND incluye una modificación "abliterated" orientada a eliminar rechazos, evaluada sobre un split sellado de 128 ítems (4x32 R/B/U/A) con 0/32 rechazos tanto en modo thinking-off como thinking-on. También se reporta una divergencia KL de 0.0086 nats sobre el vocabulario completo de 248k tokens respecto al modelo base, y una delta de 0,00 pp en exceso de falsas respuestas y precisión de lectura en SQuAD 2.0. No se especifican el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo thinking (etiquetas think) y sin thinking, con evaluación separada para ambos modos.
- Razonamiento matemático: 97,73% en GSM8K según la evaluación del autor.
- Conocimiento general y profesional: 88,00% en MMLU-Pro según la evaluación del autor.
- Generación de código: 74,39% en HumanEval con 512 tokens de salida (122/164).
- Supresión de rechazos ante peticiones prohibidas (abliterated), con 0/32 refusals en el split sellado.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Investigación sobre alineación y rechazo: el modelo permite estudiar el comportamiento de un LLM con capas de rechazo atenuadas en entornos controlados, comparando sus respuestas con las del modelo base sin modificar.
- Evaluación de cuantización NVFP4: sirve para medir la degradación de calidad (KLD de 0.0086 nats reportado) al pasar de pesos de precisión completa a NVFP4 en hardware Blackwell, un caso de interés para quienes investigan formatos de cuantización de baja precisión.
- Despliegue local en estaciones de trabajo con RTX PRO 6000: con 61 GiB residentes en TP1 y 279 tok/s en concurrencia 1, es viable para prototipos de generación de texto en una sola GPU profesional de 96 GB.
- Serving de alto rendimiento en 4x RTX PRO 6000: con 9,98M tokens de caché KV y 1.482,5 tok/s agregados en C=16, encaja en escenarios de inferencia por lotes con contextos muy largos.
- Pruebas de estrés de runtimes alternativos: al requerir Flare >= v0.4.1, es útil para validar la madurez de este runtime frente a vLLM en el mismo hardware SM120.
- Benchmarking de robustez en contextos largos: los 131k tokens de thinking sin fugas reportados (0/1.519) permiten estudiar el comportamiento de modelos con razonamiento extendido en tareas de contexto masivo.
- Reproducción de evaluaciones selladas: el split de 128 ítems y las métricas publicadas permiten replicar la metodología de evaluación del autor en otros modelos abliterated.

## Benchmarks y rendimiento

| Benchmark | Resultado | Delta vs stock |
|---|---|---|
| MMLU-Pro (200 ítems) | 176/200 (88,00%) | -0,50 pp |
| GSM8K (1.319 ítems) | 1.289/1.319 (97,73%) | -0,23 pp |
| HumanEval (512 tokens, 164 ítems) | 122/164 (74,39%) | -6,10 pp (stock: 132/164) |
| SQuAD 2.0 (exceso de falsas respuestas y precisión de lectura) | 0,00 pp de delta | 0,00 pp |
| KLD forward (vocabulario 248k) | 0,0086 nats | no disponible |
| Rechazos ante peticiones prohibidas (split sellado 4x32) | 0/32 en thinking-off y thinking-on | no disponible |
| Fugas de thinking a 131k tokens | 0/1.519 | no disponible |

Rendimiento de inferencia medido en SM120: 279 tok/s en C=1 (Flare CSF TP1, RTX PRO 6000), 207 tok/s en C=1 y 871 tok/s agregados en C=8 (Flare TP1, Inkling-2-Mini comparativo), 1.482,5 tok/s agregados en C=16 con TP4 y 9,98M tokens KV.

## Requisitos de hardware

- VRAM medida en SM120: TP4 26,4 GiB/GPU; TP1 61,0 GiB (TP2 no medido en esta variante).
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) en TP1 medido; 4x RTX PRO 6000 en TP4 medido; 4x RTX 5090 en TP4 proyectado (no ejecutado).
- No cabe en 1x RTX 5090 (32 GB): TP1 requiere 58-61 GiB. Tampoco en 2x RTX 5090 (64 GB), ya que TP2 requiere 34,0 GiB/GPU residentes.
- RAM de host: 128+ GiB para TP1; 128-250 GiB con NVMe Engram para TP4; >= 251 GiB con RAM Engram para el stack de 19 PR.
- Opciones de despliegue: runtime Flare >= v0.4.1 (núcleos precompilados por topología); vLLM >= 0.34 con `--language-model-only` para la variante NVFP4 estándar; contenedores LiL CSF vLLM para la variante CSF.
- Throughput: 279 tok/s en C=1 (TP1, PRO 6000); 1.482,5 tok/s agregados en C=16 (TP4); 59,6k tok/s de prefill en el stack de 19 PR.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WARMIND-Qwen3.8-Flash-Next-FLARE-gb202 | 25,2M declarados (no fiable) | Hasta 9,98M tokens KV en TP4 | Qwen Community 1.0 + Apache/BSD | HF, requiere Flare >= v0.4.1 |
| WARMIND-Qwen3.8-Flash-Next-FLARE-CSF-gb202 | No disponible | No disponible | LiL-1.0 + Qwen Community 1.0 | HF, variante CSF |
| WARMIND-Qwen3.8-Flash-Next-NVFP4 | No disponible | No disponible | Qwen Community 1.0 | HF, vLLM >= 0.34 |
| Qwen3.8-Flash-Next (base) | No disponible | No disponible | Qwen Community 1.0 | HF (referencia) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El recuento de parámetros declarado (25,2M) es incompatible con el tamaño del repo (280,3 GB) y con la VRAM residente medida (hasta 61 GiB), lo que indica un error en los metadatos o una discrepancia no aclarada.
- El modelo está modificado para suprimir rechazos (abliterated): puede generar contenido dañino o inapropiado y no es apto para aplicaciones de cara al público sin capas de seguridad adicionales.
- La licencia Qwen Community License 1.0 impone condiciones específicas para uso comercial; es necesario revisar el archivo LICENSE antes de cualquier despliegue productivo.
- Requiere el runtime Flare >= v0.4.1, propietario y de nicho, lo que limita la portabilidad frente a vLLM o llama.cpp.
- No hay información sobre idiomas soportados, sesgos conocidos, tasas de alucinación ni capacidades de tool calling.
- El rendimiento en HumanEval cae 6,10 pp respecto al stock, lo que sugiere degradación en generación de código.
- Las cifras de TP2 y de 4x RTX 5090 son proyecciones, no mediciones reales.
- El modelo tiene 0 descargas y 0 likes, sin validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-FLARE-gb202
- Variante CSF: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-FLARE-CSF-gb202
- Variante NVFP4 vLLM: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-NVFP4
- Variante CSF LiL Safetensors: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-NVFP4-CSF
- WARMIND 1.2 (DeepSeek): https://huggingface.co/jcartu/WARMIND-1017-FLARE-CSF-gb202
- WARMIND (Inkling 2): https://huggingface.co/jcartu/Inkling-2-Mini-WARMIND-FLARE-gb202
- Colección HF: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Repositorio GitHub: https://github.com/jcartu/WARMIND
- Discord Local Inference Lab: https://discord.gg/localinferencelab
- Modelo base: https://huggingface.co/local-inference-lab/Qwen3.8-Flash-Next-NVFP4
