# gostar77/muse-glimmer-1.5-30b-iq6r-v4-radiance

## Resumen

Muse Glimmer 1.5 30B IQ6R-V4 Radiance es una cuantización de 30.000 millones de parámetros del modelo base Muse Glimmer 1.5 30B (autoría de meta-models), publicada por el usuario gostar77 en formato nativo de Radiance (`.rad`). No se distribuye como checkpoint de Transformers, GGUF ni safetensors: el contenedor de 26,734 GiB requiere el runtime Radiance 2.12.1 o superior con la arquitectura ampliada `arch/museglimmer` (PR #1725 de Codeberg) y los kernels `libr4d`. El modelo está etiquetado como `text-generation`, aunque el repositorio incluye pesos de torre de visión sin cuantizar.

La cuantización aplica un esquema IQ6R-V4 sobre una rejilla FWHT de 128 elementos, con códigos trellis TCQ de 16 bits (256 filas), GPTQ en orden de columna contra hessianas de calibración y escalas f32 por fila. Incluye además un drafter DFlash2 para decodificación especulativa. La relevancia práctica es que ofrece un contenedor de precisión mixta (~6,4 bits efectivos) verificado en dos Radeon AI PRO R9700 con TP2, con métricas de divergencia KL frente al modelo BF16 de referencia.

El autor compara el contenedor con las cuantizaciones KTQ de keptn sobre el mismo hardware y la misma referencia BF16, reportando mejor KL media en banda corta y larga frente a la variante KTQ v1 m595 de tamaño casi idéntico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con trunk `arch/museglimmer` ampliado (grupo-128 IQR rotado); incluye torre de visión y drafter DFlash2 |
| Parametros totales | 30B (según nombre del modelo base); el contenedor tiene 1.261 pesos |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en el modelo base; la configuración de servicio verificada usa `max-model-len: 8192` y la validación en banda larga usa contexto de 139.264 tokens |
| Tipos de cuantizacion | IQ6R-V4: u5, u6, u7, int8 y bf16 según proyección (TCQ tcq=16, tcq_rows=256, GPTQ, tcq_order=1); drafter DFlash2 en u4/u3/u2 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.rad` (Radiance); no es safetensors ni GGUF |

Detalle por proyección relevante: `attn_q` y `attn_gate` en u6; `ffn_down` en u6; `ffn_gate_up` en u6 (44 capas) y u5 (8 capas: 30, 33, 36, 39, 42, 45, 48 y 50); `attn_output` en u7 (24 capas) y u6 (28 capas); `attn_k` y `attn_v` en bf16; `output.weight` en int8 con grupo 128. `token_embd`, torre de visión, norms y biases se conservan en precisión de origen.

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 30B, del cual este repositorio es una cuantización, no un reentrenamiento. El contenedor emplea la arquitectura `arch/museglimmer` ampliada del runtime Radiance, con trunk en rejilla de 128 elementos y rotaciones IQR por grupo. La receta de conversión contiene 48 reglas exactas que determinan qué pesos se cuantizan (293), cuáles se castean a bf16 (104) y cuáles se mantienen tal cual (864). Se distribuye el archivo `data/recipes/museglimmer-1.5-30b-iq6r-v4.recipe` para reproducir la conversión con `rad-convert`.

La calibración se realizó con las matrices RADGRAM2 publicadas en el dataset `gostar77/muse-glimmer-1.5-30b-iq6r-v4-calibration`, aplicando GPTQ en orden de columna contra las hessianas correspondientes. El drafter DFlash2 se cuantizó con valores u4 en atención y fc, u3 en FFN y u2 en la cabeza de draft, mediante nearest-round sin Gram. No hay información disponible sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF o DPO).

## Capacidades

- Generación de texto con decodificación especulativa mediante el drafter DFlash2 incluido en el contenedor.
- Procesamiento multimodal: el repositorio mantiene pesos de torre de visión en precisión de origen, aunque la model card no detalla las tareas de visión soportadas.
- Razonamiento y matemáticas: la validación incluye los dominios metamathqa y magicoder, lo que indica capacidad en los mismos, sin cuantificar.
- Generación de código: dominio evaluado en validación (magicoder, 61.581 posiciones).
- Conversación multiturno: dominios de validación ultrachat y wildchat (118.370 y 96.284 posiciones).
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia de texto de alta fidelidad en AMD RDNA4: el contenedor está verificado en 2x Radeon AI PRO R9700 con TP2 y kernels `libr4d`, siendo la opción directa para quien dispone de esa plataforma y quiere el modelo en ~26,7 GiB en lugar de BF16.
- Despliegue en producción con decodificación especulativa: el drafter DFlash2 incluido permite configurar `num-speculative-tokens: 15` para reducir latencia de generación por token, con `max-num-seqs: 1` y `max-num-batched-tokens: 128` como límites conservadores.
- Generación de código asistida: el modelo mantiene buena fidelidad en el dominio magicoder (KL media de 0,000783 frente a la referencia BF16), por lo que es adecuado para tareas de completado y refactorización.
- Razonamiento matemático: el dominio metamathqa registra KL media de 0,000669, el mejor resultado por categoría del contenedor, útil para pipelines de resolución de problemas con verificación posterior.
- Conversación multiturno: los dominios ultrachat y wildchat se mantienen con KL media de 0,001958 y 0,002061, suficiente para asistentes conversacionales donde el contexto se limita a los 8192 tokens de la configuración verificada.
- Reproducción de cuantizaciones: la receta de 48 reglas y el dataset RADGRAM2 permiten reconstruir el contenedor desde el modelo BF16, útil para quien necesite versiones adaptadas a otra cuantización o a otro hardware.
- Evaluación de calidad de cuantización: los scripts de validación permiten medir KL en banda corta y larga frente a la referencia BF16 para decidir entre este contenedor y variantes KTQ.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de divergencia KL frente a la referencia BF16 (`muse-glimmer-1.5-30b-bf16.rad`) en 2x R9700 TP2, `libr4d`, KV BF16 y `num-speculative-tokens: 0`. Banda corta: 379.003 posiciones en 297 documentos con contexto de 8192; banda larga: 361.525 posiciones en 3 documentos con contexto de 139.264.

| Contenedor | Tamano (GiB) | Corta media | Corta mediana | Corta p99 | Corta top-1 | Larga media | Larga mediana | Larga p99 | Larga top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| IQ6R-V4 (este) | 26,734 | 0,001444 | 0,000134 | 0,01813 | 98,766 % | 0,001423 | 0,000111 | 0,01796 | 98,738 % |
| KTQ v1 m595 (keptn) | 26,752 | 0,001558 | 0,0001483 | 0,01957 | 98,715 % | 0,001612 | 0,000128 | 0,02010 | 98,665 % |
| KTQ v1 m555 (keptn) | 25,58 | 0,002286 | 0,000227 | 0,02870 | 98,320 % | 0,002292 | — | — | — |
| KTQ v1 h750 IQ8R (keptn) | 32,50 | 0,000874 | 0,0000817 | 0,01060 | 99,024 % | 0,000960 | — | — | — |

Desglose por dominio en banda corta frente a KTQ m595:

| Fuente | Posiciones | IQ6R-V4 | KTQ m595 | Delta |
|---|---:|---:|---:|---:|
| magicoder | 61.581 | 0,000783 | 0,000906 | -13,6 % |
| metamathqa | 102.768 | 0,000669 | 0,000766 | -12,7 % |
| ultrachat | 118.370 | 0,001958 | 0,002119 | -7,6 % |
| wildchat | 96.284 | 0,002061 | 0,002129 | -3,2 % |

Verificación independiente de keptn con KTQ v2.1-m595 frente a IQ6R-V4:

| Conjunto | Métrica | KTQ v2.1-m595 | IQ6R-V4 |
|---|---|---:|---:|
| wikitext-2-raw-v1 (287,9k pos, OOD) | KLD media | 0,001703 | 0,001920 |
| wikitext-2-raw-v1 | Mediana | 0,000510 | 0,000602 |
| wikitext-2-raw-v1 | p99 | 0,0218 | 0,0239 |
| wikitext-2-raw-v1 | Máximo | 0,586 | 1,935 |
| wikitext-2-raw-v1 | Top-1 | 98,34 % | 98,23 % |
| eval160 (263,5k pos, 39 dominios OOD) | KLD media | 0,016686 | 0,018398 |
| eval160 | Mediana | 0,000346 | 0,000430 |
| eval160 | p99 | 0,3143 | 0,3585 |
| eval160 | Top-1 | 97,73 % | 97,55 % |

## Requisitos de hardware

- Tamano del contenedor: 28.705.853.440 bytes (26,734 GiB), sin contar KV cache ni overhead del runtime.
- VRAM estimada: la referencia verificada es 2x Radeon AI PRO R9700 con TP2, `gpu-headroom-mib: 1024` y KV cache en bf16. No se han publicado mediciones en una única GPU.
- GPU recomendadas: Radeon AI PRO R9700 (verificada en configuración dual). Para otros modelos (A100, H100, RTX 4090) no hay datos.
- Cabe en consumer GPU: no hay datos; por tamaño del contenedor, una RTX 4090 de 24 GB no puede alojarlo íntegramente sin offload.
- Opciones de despliegue: exclusivamente Radiance 2.12.1 o superior con `arch/museglimmer` ampliado y kernels `libr4d`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, dado que el formato `.rad` no es safetensors ni GGUF.
- Configuración de servicio verificada: `tp: 2`, `kv-cache-dtype: bf16`, `max-num-seqs: 1`, `max-model-len: 8192`, `max-num-batched-tokens: 128`, `num-speculative-tokens: 15`, `no-prefix-cache: true`.
- Latencia y throughput: no se han publicado cifras de tokens por segundo.

## Comparativa con modelos similares

| Contenedor | Tamano (GiB) | KL media corta | KL media larga | Top-1 corta | Licencia/host |
|---|---:|---:|---:|---:|---|
| IQ6R-V4 (este) | 26,734 | 0,001444 | 0,001423 | 98,766 % | Apache 2.0; Radiance |
| KTQ v1 m595 (keptn) | 26,752 | 0,001558 | 0,001612 | 98,715 % | no disponible; Radiance |
| KTQ v1 m555 (keptn) | 25,58 | 0,002286 | 0,002292 | 98,320 % | no disponible; Radiance |
| KTQ v1 h750 IQ8R (keptn) | 32,50 | 0,000874 | 0,000960 | 99,024 % | no disponible; Radiance |

Frente a la alternativa OOD de keptn, KTQ v2.1-m595 obtiene menor KL media (0,001703 frente a 0,001920 en wikitext-2 y 0,016686 frente a 0,018398 en eval160), aunque no se acompaña del tamaño en GiB en la información disponible.

## Limitaciones y advertencias

- Formato propietario: no es un checkpoint de Transformers, GGUF ni safetensors. Sin Radiance 2.12.1+ y la arquitectura ampliada `arch/museglimmer` no es utilizable.
- Dependencia de hardware: verificado únicamente en AMD RDNA4 (2x Radeon AI PRO R9700). No hay datos de funcionamiento en GPU NVIDIA ni en CPU.
- Configuración de servicio muy restrictiva (`max-num-seqs: 1`, `max-num-batched-tokens: 128`, `no-prefix-cache: true`), lo que limita el throughput en producción.
- Sin datos de sesgos, idiomas soportados ni evaluación en benchmarks estándar.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- En pruebas OOD independientes, KTQ v2.1-m595 superó a este contenedor en todas las métricas KL, con un máximo de KL notablemente menor (0,586 frente a 1,935 en wikitext-2). Para cargas sensibles a errores extremos, conviene valorar esa variante.
- Licencia Apache 2.0 declarada, pero el repositorio incluye un archivo `USAGE_POLICY.md` cuyos términos no se detallan en la información disponible; conviene revisarlo antes de uso comercial.
- El contenedor mantiene un drafter DFlash2 en cuantizaciones muy agresivas (u2 en la cabeza de draft) cuya fidelidad no se ha medido por separado.
- Cero «likes» y 1082 descargas en el momento de la consulta; el proyecto es reciente (creado el 24 de diciembre de 2026) y con validación externa limitada.

## Enlaces

- Repositorio del modelo: https://huggingface.co/gostar77/muse-glimmer-1.5-30b-iq6r-v4-radiance
- Dataset de calibración RADGRAM2: https://huggingface.co/datasets/gostar77/muse-glimmer-1.5-30b-iq6r-v4-calibration
- Pull request de la arquitectura ampliada `arch/museglimmer`: https://codeberg.org/StillDeadcode/radiance/pulls/1725
- Repositorio de Radiance: https://codeberg.org/StillDeadcode/radiance
- Modelo base (referencia): meta-models/Muse-Glimmer-1.5-30B (no se proporciona URL)
