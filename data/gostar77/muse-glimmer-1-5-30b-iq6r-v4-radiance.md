# gostar77/muse-glimmer-1.5-30b-iq6r-v4-radiance

## Resumen

Muse Glimmer 1.5 30B IQ6R-V4 Radiance es una cuantización comunitaria del modelo base meta-models/Muse-Glimmer-1.5-30B, empaquetada en un contenedor de inferencia nativo de Radiance (`.rad`) en lugar de los formatos habituales safetensors o GGUF. El autor es gostar77 y la publicación se apoya en el soporte ampliado de la arquitectura `arch/museglimmer` de Radiance (PR #1725), con un drafter DFlash2 incluido para decodificación especulativa.

El interés de esta ficha radica en que ilustra una tendencia creciente: cuantizaciones de precisión mixta (u6/u7 en las lineales del trunk, bf16 en atenciones K/V y torre de visión) con calibración propia mediante matrices RADGRAM2 y codebooks trellis calculados (TCQ), orientadas a GPUs AMD RDNA4. El resultado es un contenedor de 26,734 GiB que, según las mediciones del autor, reduce la divergencia KL frente a cuantizaciones KTQ de tamaño comparable.

Conviene señalar que no es un checkpoint de Transformers, GGUF ni safetensors, por lo que solo es utilizable con el runtime Radiance 2.12.1 o superior y kernels `libr4d`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se dispone de información sobre idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura `arch/museglimmer` (grupo 128, rotated-IQR trunk) y drafter DFlash2 para decodificación especulativa |
| Parámetros totales | 30B (según el nombre del modelo base) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 139.264 tokens en las pruebas del autor; configuración de servicio de ejemplo limitada a 8.192 tokens |
| Tipos de cuantización | Mixta: u6/u5 en `ffn_gate_up`, u6/u7 en `attn_output`, u6 en `attn_q`/`attn_gate`/`ffn_down`, bf16 en `attn_k`/`attn_v`, int8 en `output.weight`, precisión de origen en embeddings/normas/sesgos; DFlash2 en u4/u3/u2 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` nativo de Radiance (no safetensors, no GGUF); 28.705.853.440 bytes (26,734 GiB), 1.261 tensores |

## Arquitectura y entrenamiento

El modelo base es un transformer de 30.000 millones de parámetros con una arquitectura propia denominada `museglimmer`, que en Radiance se implementa con un trunk "rotated-IQR" de grupo 128. La cuantización IQ6R-V4 opera sobre las matrices lineales del trunk con códigos trellis calculados (TCQ con `tcq=16`, `tcq_rows=256`), GPTQ en orden de columna contra hessianos de calibración y `tcq_order=1`. Las proyecciones de atención K y V se mantienen en bf16, y la torre de visión, normas, sesgos y embeddings conservan la precisión del checkpoint original.

La calibración se realizó con matrices RADGRAM2 publicadas en el dataset `gostar77/muse-glimmer-1.5-30b-iq6r-v4-calibration`, y la receta exacta de conversión consta de 48 reglas en `data/recipes/museglimmer-1.5-30b-iq6r-v4.recipe`. El contenedor incluye además un drafter DFlash2 (atención y capas fully-connected en u4, FFN en u3, cabeza de draft en u2) que habilita decodificación especulativa con hasta 15 tokens de borrador. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en modo `text-generation`, con soporte de decodificación especulativa mediante el drafter DFlash2 incluido.
- Presencia de una torre de visión en el checkpoint (mantenida en precisión de origen), lo que sugiere capacidades multimodales, aunque la model card no las detalla.
- Razonamiento de contexto largo: el autor reporta validación con documentos de hasta 139.264 tokens.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia de contexto largo en GPUs AMD RDNA4: el contenedor está verificado en 2x Radeon AI PRO R9700 con TP2 y BF16 KV, y las pruebas de banda larga cubren documentos de hasta 139.264 tokens, lo que lo hace adecuado para resumen y análisis de documentos extensos en hardware AMD.
- Servicio de generación de texto con Radiance: mediante `radiance --config FILE` con la configuración de ejemplo (TP2, `max-model-len: 8192`, `num-speculative-tokens: 15`), orientado a despliegues de baja concurrencia (`max-num-seqs: 1`).
- Evaluación de cuantizaciones: el contenedor sirve como referencia reproducible para comparar recetas de cuantización (IQ6R-V4 frente a KTQ m595, m555 y h750) con métricas de KL y acuerdo top-1 sobre bandas corta y larga.
- Reproducción de la conversión: con `rad-convert`, el modelo BF16 base, el asistente DFlash2 y el dataset de calibración, se puede regenerar el contenedor `.rad` paso a paso, útil para auditar pipelines de cuantización.
- Investigación en decodificación especulativa: el drafter DFlash2 en u2/u3/u4 permite medir tasas de aceptación (0,103–0,348 en las pruebas del autor) y latencia por paso (25,2–27,5 ms/step) en configuraciones TP2.
- Integración en pipelines de CI para validación de kernels: el autor reporta que `museglimmer_test` pasa 38 casos / 6.716 comprobaciones y `recipe_test` 34 casos / 33.431 comprobaciones en la rama del PR, lo que permite usar el contenedor como fixture de regresión.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización (KL top-128 + tail sparse) frente a la referencia BF16 `muse-glimmer-1.5-30b-bf16.rad`, en 2x R9700 TP2, `libr4d`, BF16 KV y `num-speculative-tokens: 0`. Banda corta: 379.003 posiciones / 297 documentos (contexto 8.192). Banda larga: 361.525 posiciones / 3 documentos (contexto 139.264).

| Contenedor | Tamaño (GiB) | Corta media | Corta mediana | Corta p99 | Corta top-1 | Larga media | Larga mediana | Larga p99 | Larga top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| IQ6R-V4 (este) | 26,734 | 0,001444 | 0,000134 | 0,01813 | 98,766 % | 0,001423 | 0,000111 | 0,01796 | 98,738 % |
| KTQ v1 m595 (keptn) | 26,752 | 0,001558 | 0,0001483 | 0,01957 | 98,715 % | 0,001612 | 0,000128 | 0,02010 | 98,665 % |
| KTQ v1 m555 (keptn) | 25,58 | 0,002286 | 0,000227 | 0,02870 | 98,320 % | 0,002292 | no disponible | no disponible | no disponible |
| KTQ v1 h750 IQ8R (keptn) | 32,50 | 0,000874 | 0,0000817 | 0,01060 | 99,024 % | 0,000960 | no disponible | no disponible | no disponible |

Desglose por categoría en banda corta frente a KTQ m595:

| Fuente | Posiciones | IQ6R-V4 | KTQ m595 | Δ |
|---|---:|---:|---:|---:|
| magicoder | 61.581 | 0,000783 | 0,000906 | −13,6 % |
| metamathqa | 102.768 | 0,000669 | 0,000766 | −12,7 % |
| ultrachat | 118.370 | 0,001958 | 0,002119 | −7,6 % |
| wildchat | 96.284 | 0,002061 | 0,002129 | −3,2 % |

Rendimiento de decodificación con drafter (modo `diagnose`, profundidad 15, 1 stream, TP2, 6 prompts integrados, 1 ejecución medida): IQ6R-V4 entre 25,2 y 27,5 ms/step (101–226 tok/s, aceptación del borrador 0,103–0,348); KTQ m595 entre 28,5 y 30,6 ms/step (86,8–258 tok/s, aceptación 0,099–0,433). No se han publicado resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor pesa 26,734 GiB; con KV cache en bf16 y `gpu-headroom-mib: 1024`, la configuración de ejemplo en TP2 requiere aproximadamente 13,4 GiB de pesos por GPU más el margen y la caché KV.
- GPU recomendadas: verificado en 2x Radeon AI PRO R9700 (RDNA4) con tensor parallelism 2; el autor no reporta pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; el tamaño de 26,7 GiB excede la VRAM de una RTX 4090 (24 GB) en una sola GPU, y no se documenta despliegue en configuraciones de consumo.
- Opciones de despliegue: exclusivamente Radiance 2.12.1 o superior con `arch/museglimmer` ampliado (PR #1725) y kernels `libr4d`; no es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser GGUF ni safetensors.
- Latencia y throughput estimados: 25,2–27,5 ms/step y 101–226 tok/s con drafter DFlash2 a profundidad 15, TP2, 1 stream y `max-num-seqs: 1`.
- Restricciones de configuración: `no-prefix-cache: true`, `max-num-batched-tokens: 128`, `max-num-seqs: 1` y `max-model-len: 8192` en la configuración de ejemplo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (KL corta media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B IQ6R-V4 (este) | 30B | hasta 139.264 en pruebas | 0,001444 | Apache 2.0 | Contenedor `.rad`, Radiance |
| KTQ v1 m595 (keptn) | 30B (base equivalente) | no disponible | 0,001558 | no disponible | Contenedor KTQ |
| KTQ v1 m555 (keptn) | 30B (base equivalente) | no disponible | 0,002286 | no disponible | Contenedor KTQ |
| KTQ v1 h750 IQ8R (keptn) | 30B (base equivalente) | no disponible | 0,000874 | no disponible | Contenedor KTQ, 32,50 GiB |

La comparación se limita a cuantizaciones del mismo modelo base; no se dispone de datos frente a modelos de otros autores o familias.

## Limitaciones y advertencias

- Formato propietario: el contenedor `.rad` solo funciona con Radiance 2.12.1+ y la rama del PR #1725; no es portable a ecosistemas estándar (Transformers, llama.cpp, vLLM).
- Dependencia de hardware: validado únicamente en 2x Radeon AI PRO R9700 con TP2 y kernels `libr4d`; no hay evidencia de funcionamiento en GPUs NVIDIA ni en configuraciones de una sola GPU.
- Configuración de servicio muy restrictiva: `max-num-seqs: 1`, `max-num-batched-tokens: 128` y `no-prefix-cache: true` limitan el throughput en producción.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin validación independiente de las métricas reportadas por el autor.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación y sesgos: no disponible; no se documentan evaluaciones de seguridad ni de sesgo.
- Licencia Apache 2.0 en el contenedor, pero el uso queda sujeto además a `USAGE_POLICY.md` incluido en el repositorio, cuyos términos no se detallan en la información disponible.
- Las métricas de KL y aceptación del drafter provienen de una única ejecución medida en modo `diagnose`, por lo que su variabilidad no está caracterizada.

## Enlaces

- Hugging Face: https://huggingface.co/gostar77/muse-glimmer-1.5-30b-iq6r-v4-radiance
- Dataset de calibración: https://huggingface.co/datasets/gostar77/muse-glimmer-1.5-30b-iq6r-v4-calibration
- PR de Radiance con la arquitectura `arch/museglimmer`: https://codeberg.org/StillDeadcode/radiance/pulls/1725
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card; no se proporciona URL directa)
