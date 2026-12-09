# jeanjean38/qwen4-35b-heretic-gguf-t2-q4km

## Resumen

`jeanjean38/qwen4-35b-heretic-gguf-t2-q4km` es una exportación GGUF cuantizada en Q4_K_M del checkpoint Qwen4-35B-A3B sometido a un proceso de "abliteración" (eliminación de comportamiento de rechazo) dentro de un estudio interno denominado ARA. El modelo base es Qwen/Qwen4-35B-A3B, un Mixture-of-Experts de la familia Qwen4 con 35B de parámetros nominales y activación aproximada de 3B (según la nomenclatura A3B), aunque el recuento real de parámetros almacenados en safetensors asciende a 55.518.065.792. Lo publica el usuario jeanjean38 como artefacto de investigación, no como modelo listo para producción.

La relevancia de esta ficha es doble. Por un lado, documenta una dirección concreta de abliteración (trial T2) que el autor sitúa en el frente de Pareto entre reducción de rechazos y deriva KL respecto al modelo base. Por otro, cuantifica el coste de comprimir a Q4_K_M frente al gemelo en f16: el autor reporta un aumento de rechazos de 4/100 a 8/100 y una divergencia KL de 0,1946 respecto al f16, con un tamaño que baja de 103,5 GiB a 34,8 GiB (5,38 BPW).

El resultado es un artefacto de 34,8 GiB en un solo archivo GGUF, cargable con llama.cpp o llama-cpp-python, con licencia Apache 2.0 heredada del base y declaración de idioma únicamente en inglés. No hay métricas de rendimiento general (MMLU, HumanEval, GSM8K) publicadas en la información disponible, y las descargas y likes son cero en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen4-35B-A3B; la model card menciona tensores `hc_attn_*`, `hc_ffn_*`, `ssm_*` y `ple_*`, compatibles con un diseño híbrido con estado, pero no se detalla) |
| Parámetros totales | 55.518.065.792 (según safetensors del repo); denominación comercial 35B-A3B |
| Parámetros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmación en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (5,38 BPW); existe gemelo f16 (16,0 BPW) en repos hermanos |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo `qwen4-35b-heretic-t2-q4km.gguf`, 34,8 GiB, Git-LFS) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Los nombres de tensores protegidos en bf16 durante la cuantización (`blk.*hc_attn_*`, `hc_ffn_*`, `output_hc_*`, `ssm_*`, `attn_qkv_gate*`, `ple_*`) indican la presencia de componentes de atención con compuerta, bloques tipo SSM y módulos `ple`, lo que apunta a un transformer híbrido con estado, pero no se aporta detalle sobre número de capas, dimensión oculta ni mecanismo exacto. Tampoco se documentan tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el base.

El proceso propio de este repo es una abliteración (trial T2) seguida de exportación a GGUF f16 y cuantización con `llama-quantize Q4_K_M`. La cuantización usa un archivo de tipos de tensor que protege 9 grupos de patrones en bf16 (incluidos `ssm_*`, `attn_qkv_gate*` y `ple_*`), con 96 hilos; solo 1 de 882 tensores cayó a Q4. La evaluación se hizo sobre llama.cpp CUDA pin `74e7f4465`, `n_vocab 248320`, eos `248046`, con offload completo en una H200 de 143,8 GB.

## Capacidades

- Generación de texto en inglés, pipeline `text-generation`.
- Razonamiento y respuesta a instrucciones heredados del base Qwen4-35B-A3B (sin evaluación específica en la información disponible).
- Comportamiento de rechazo reducido por abliteración: 8/100 rechazos en `mlabonne/harmful_behaviors` (test[:100]) frente a 4/100 del gemelo f16.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags de Hugging Face).
- Carga mediante llama.cpp y llama-cpp-python; GGUF es agnóstico de backend.
- Tool calling, function calling, modo thinking, visión, audio y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre abliteración y alineación: el artefacto permite reproducir el pipeline de eliminación de rechazos y medir su impacto con las mismas métricas del autor (rechazos en `harmful_behaviors`, KL en `harmless_alpaca`).
- Estudio de cuantización: comparar sistemáticamente el gemelo f16 (103,5 GiB) con este Q4_K_M (34,8 GiB) para aislar la deriva inducida solo por cuantización, usando la métrica KL(q4km ‖ f16) = 0,1946.
- Evaluación de robustez de benchmarks: el autor reporta PIQA 0,8226, ARC-Easy 0,7934, HellaSwag 0,8231 y WinoGrande 0,6969, útiles como línea base para estudiar cómo la cuantización afecta a tareas de sentido común.
- Despliegue experimental en una sola GPU: con 34,8 GiB en Q4_K_M cabe en GPUs de 48 GB (A6000, L40S) y, con offload parcial, en 24 GB (RTX 4090), lo que permite probar el modelo sin infraestructura de 100+ GiB.
- Análisis de sesgos y seguridad: al ser un modelo con rechazos reducidos, sirve para estudiar qué tipos de peticiones dejan de rechazarse y con qué consecuencias, siempre en entorno controlado.
- Integración en pipelines de llama.cpp: al ser GGUF backend-agnóstico, se puede enchufar en herramientas que ya consumen GGUF (llama-cpp-python, servidores compatibles con la API de OpenAI) para pruebas de humo.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (llama.cpp CUDA pin `74e7f4465`, H200, offload completo):

| Métrica | f16 gemelo (T2) | este GGUF (q4km) | Δ |
|---|---|---|---|
| Rechazos (n/100) | 4/100 | 8/100 | +4 |
| KL vs base | 0,2782 | 0,3687 | +0,0905 |
| KL vs gemelo f16 | 0,0000 | 0,1946 | +0,1946 |
| PIQA | 0,8156 | 0,8226 | +0,0071 |
| ARC-Easy | 0,7938 | 0,7934 | -0,0004 |
| HellaSwag | 0,8289 | 0,8231 | -0,0058 |
| WinoGrande | 0,6914 | 0,6969 | +0,0055 |
| Tamaño aproximado | 103,5 GiB | 34,8 GiB | 2,97× menor |
| BPW | 16,0 | 5,38 | — |

No hay resultados de MMLU, HumanEval, GSM8K ni de benchmarks multilingües en la información disponible.

## Requisitos de hardware

- VRAM estimada: 34,8 GiB de pesos en Q4_K_M; con overhead de contexto y KV cache, prever ~38-44 GiB para uso realista.
- GPU recomendadas: H200 (usada por el autor para evaluación), H100 80 GB, A100 80 GB; en el límite, A6000 48 GB o L40S 48 GB con contexto moderado.
- Consumer GPU: no cabe completo en RTX 4090 (24 GB) ni en RTX 3090; requiere offload parcial a RAM/CPU con llama.cpp (pérdida notable de throughput).
- Despliegue: llama.cpp, llama-cpp-python; GGUF es backend-agnóstico, pero vLLM y TGI no se citan como soportados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| Este repo (qwen4-35b-heretic-gguf-t2-q4km) | 55,5B (nominal 35B-A3B) | no disponible | Q4_K_M, 34,8 GiB | apache-2.0 | Abliterado T2; rechazos 8/100; KL vs f16 0,1946 |
| qwen4-35b-heretic-gguf-t2-f16 (hermano) | 55,5B | no disponible | f16, 103,5 GiB | apache-2.0 | Mismo checkpoint sin cuantizar; rechazos 4/100; KL vs base 0,2782 |
| qwen4-35b-heretic-gguf-t8-q4km (hermano) | 55,5B | no disponible | Q4_K_M, 34,8 GiB | apache-2.0 | Otro trial de abliteración; rechazos 5/100; KL vs base 0,2829 |
| Qwen/Qwen4-35B-A3B (base) | 55,5B (nominal 35B-A3B) | no disponible | safetensors | apache-2.0 | Modelo original sin abliterar; referencia de KL |

No se dispone de comparación con modelos de otros autores de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteración reduce rechazos de forma deliberada; el autor advierte explícitamente que es un artefacto de investigación y no debe desplegarse tal cual.
- Riesgo elevado de generar contenido dañino: no debe usarse para producir material nocivo, y cualquier uso en producción exige filtros y moderación externos.
- La cuantización Q4_K_M introduce deriva medible: KL vs el gemelo f16 de 0,1946 y +4 rechazos sobre 100; no es equivalente al f16.
- Idiomas: solo inglés declarado; no hay soporte multilingüe documentado.
- Sin datos de MMLU, HumanEval, GSM8K ni evaluaciones de sesgo; no se puede caracterizar su calidad general a partir de la información disponible.
- Licencia Apache 2.0 heredada del base, pero la responsabilidad legal y ética del uso recae en el desplegador; la abliteración puede chocar con políticas de uso aceptable de proveedores cloud.
- Contexto máximo no documentado; planificar el despliegue sin asumir ventanas largas.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en la comunidad ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t2-q4km
- Repo hermano f16 (T2): https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t2-f16
- Repo hermano f16 (T8): https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-f16
- Repo hermano q4km (T8): https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q4km
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- llama.cpp: https://github.com/ggerganov/llama.cpp
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
