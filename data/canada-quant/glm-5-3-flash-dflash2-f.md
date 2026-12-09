# canada-quant/GLM-5.3-Flash-DFlash2-F

## Resumen

GLM-5.3-Flash-DFlash2-F es un modelo borrador (draft model) de decodificación especulativa por difusión de bloques de tipo DFlash2, entrenado por canada-quant para acelerar la inferencia de GLM-5.3-Flash, el modelo de lenguaje de zai-org. No es un modelo generativo autónomo: se acopla a un target grande (GLM-5.3-Flash en BF16 o en su cuantización INT4 W4A16-MTP del mismo autor) y propone bloques de tokens que el modelo principal verifica en paralelo, reduciendo la latencia por token generado.

Técnicamente es un transformer de 8 capas con atención completa y backbone estilo Qwen3, de unos 1.840 millones de parámetros en el checkpoint (3.111 millones contando embeddings y cabeza de salida no atados), con 4.096 de dimensión oculta, 32 cabezas de atención y 8 cabezas KV. Se alimenta de 9 taps de estados ocultos del target en las capas [5, 9, 14, 19, 24, 28, 33, 38, 42] y propone bloques de 8 posiciones, es decir, K=7 tokens especulativos por paso.

Su relevancia es doble: por un lado alcanza paridad medida con el drafter de referencia de incoai (3,626 frente a 3,632 de longitud media de aceptación a K=7 y concurrencia 16, en 8× B300) y supera a su predecesor DFlash2-E en +0,065; por otro, se distribuye bajo Apache-2.0 sin cláusulas NC/ND, a diferencia de la referencia, y todo su pipeline de entrenamiento es propio y reproducible, con datos generados por el propio target.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DFlash2 block-diffusion drafter (`DFlash2DraftModel`), backbone estilo Qwen3, 8 capas decoder con atención completa |
| Parámetros totales | 3.111.069.696 (checkpoint con `embed_tokens` y `lm_head` no atados); ~1,84 B parámetros de drafter |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 posiciones máximas |
| Tipos de cuantización | checkpoint en bf16; pensado para servir junto a target W4A16 (INT4 pesos / activaciones FP16) o BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería vLLM); incluye `mask_embedding.pt` |
| Dimensión oculta / intermedia | 4096 / 12288 |
| Cabezas de atención / KV | 32 / 8, head_dim 128 |
| Taps del target | 9 estados ocultos en capas [5, 9, 14, 19, 24, 28, 33, 38, 42] |
| Tamaño de bloque | 8 (K = 7 tokens especulativos) |
| Selector | rank 256, top_k 16, conv dinámica agrupada (kernel 2, grupo 16) |
| Mask token id | 154856 |
| Tamaño del repo | 6,2 GB |

## Arquitectura y entrenamiento

El drafter es un transformer de 8 capas con atención completa (sin ventana deslizante) que consume los estados ocultos intermedios del target en nueve capas y genera propuestas por difusión de bloques: en lugar de predecir token a token, produce un bloque de 8 posiciones del que se aceptan hasta 7 tokens especulativos (`num_speculative_tokens: 7`). Incluye un selector entrenado (rank 256, top_k 16, convolución dinámica agrupada con kernel 2 y grupo 16) y un mask embedding aprendible distribuido como `mask_embedding.pt`. El checkpoint conserva `embed_tokens` y `lm_head` sin atar, lo que explica que los parámetros totales (3,11 B) superen los ~1,84 B del drafter propiamente dicho.

El entrenamiento partió de un warm start sobre DFlash2-E y consistió en una pasada sobre 449.600 muestras autogeneradas (las 350.260 de -E más 99.340 completaciones nuevas de prompts no vistos), en 41.279 pasos con learning rate 1e-4 → 1e-5 con decaimiento coseno, ponderación de cola gamma-6,5 y pérdida CE más KL top-20, durante 16,5 horas en 8× NVIDIA B300. Los prompts provienen de conjuntos públicos de instrucciones (ultrachat_200k, OpenR1-Math-220k, OpenMathReasoning, OpenScienceReasoning-2, OpenCodeReasoning/OpenCodeInstruct, evol-codealpaca-v1), pero todas las completaciones fueron regeneradas por el propio target con thinking activado, temperatura 1,0 y top_p 0,95, hasta 4.096 tokens. No se usaron pesos ni trazas de drafters de terceros; el drafter de referencia de incoai nunca formó parte del entrenamiento.

## Capacidades

- Decodificación especulativa: propone hasta 7 tokens por paso que el target verifica, acelerando la generación sin alterar la distribución del modelo principal.
- Aceptación por posición (K=7, c16): 0,750 · 0,555 · 0,415 · 0,316 · 0,244 · 0,193 · 0,153.
- Compatibilidad con target BF16 y con la cuantización INT4 W4A16-MTP del mismo autor.
- Integración nativa con vLLM mediante `speculative-config` con método `dflash`.
- Soporte multi-GPU: tensor parallelism TP=4 en x86 (H100/H200/B300) y TP=2 en 2× DGX Spark (SM121).
- No genera texto de forma autónoma, no soporta tool calling ni razonamiento multi-turno por sí mismo: hereda el comportamiento del target.
- Capacidades multilingües: no disponibles (dependen del target y no se documentan).

## Casos de uso

- Servicio de inferencia de GLM-5.3-Flash con baja latencia: acoplar el drafter al target en vLLM reduce el tiempo por token en cargas interactivas, con una longitud media de aceptación de 3,626 a concurrencia 16.
- Despliegue en 2× DGX Spark: el launcher preconstruido del repositorio monta el drafter en tiempo de ejecución (`DRAFTER_HOST_PATH`) sin recompilar, lo que permite acelerar el target en hardware de borde con SM121.
- Sustitución directa de DFlash2-E: misma arquitectura y mismo contrato de servicio, con +0,065 de aceptación media a K=7, por lo que migrar solo requiere cambiar la ruta del modelo en la configuración.
- Alternativa con licencia permisiva al drafter de referencia: al ser Apache-2.0 sin cláusulas NC/ND, se puede integrar en productos comerciales donde incoai/GLM-5.3-Flash-DFlash2 no sería viable.
- Evaluación y benchmarking de decodificación especulativa: el repositorio incluye kit de evaluación y todas las mediciones en bruto, útil para reproducir curvas de aceptación en hardware propio antes de fijar un número de tokens especulativos.
- Investigación sobre drafters autogenerados: el registro `PROVENANCE.txt` y la receta completa permiten estudiar el efecto de datos generados por el propio target en la aceptación de la decodificación especulativa.
- Ajuste del compromiso latencia/throughput: con K=4 se obtiene 3,085 de aceptación a c16 y con K=7 3,626, lo que permite elegir la configuración según la carga del servidor.

## Benchmarks y rendimiento

Evaluación en holdout de 500 prompts no vistos, thinking activado, T=1,0 / top_p 0,95, max_tokens 1024, borradores greedy, TP=4, medida en 8× B300 el mismo día con la misma build de vLLM y backend `FLASHINFER_MLA_SPARSE`.

| Longitud media de aceptación (tok/s de salida) | K=7, c16 | K=4, c16 | K=7, c1 |
|---|---|---|---|
| DFlash2-F (este modelo) | 3,626 (1.406) | 3,085 (1.339) | 3,677 (313) |
| incoai/GLM-5.3-Flash-DFlash2 (CC-BY-NC-ND-4.0) | 3,632 (1.425) | 3,136 (1.369) | 3,667 (328) |
| DFlash2-E (release anterior del autor) | 3,561 (1.397) | no disponible | no disponible |

En H200, la campaña anterior midió DFlash2-E en 3,568 / 3,067 / 3,585. En 2× DGX Spark, DFlash2-E reprodujo su aceptación de H200 con una desviación del 0,3 % (3,5788 a c16 y 3,5970 a c1); para DFlash2-F en Spark no se ha publicado todavía la comparación A/B en el mismo equipo.

## Requisitos de hardware

- VRAM del drafter: 6,2 GB en bf16; se suma a la memoria del target, no la sustituye.
- Target asociado: GLM-5.3-Flash en BF16 o en W4A16-MTP (INT4), este último pensado para reducir la huella del modelo principal.
- GPU validadas: 8× NVIDIA B300 (TP=4), H100/H200 en x86, y 2× DGX Spark (SM121) con TP=2.
- GPU de consumo: no disponible; no se documenta despliegue en RTX 4090 ni similares.
- Opciones de despliegue: vLLM nightly ≥ 2026-09-08 con los dos parches de bind-mount para DFlash2 de GLM-5.3-Flash, más la configuración `{"method": "dflash", "model": "...", "num_speculative_tokens": 7}`.
- Throughput medido: 1.406 tok/s a K=7 y c16, 1.339 tok/s a K=4 y c16, 313 tok/s a K=7 y c1 (B300, TP=4).
- Latencia: no se publican valores absolutos de latencia, solo longitudes de aceptación y throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Aceptación K=7 c16 (B300) | Licencia |
|---|---|---|---|---|---|
| canada-quant/GLM-5.3-Flash-DFlash2-F | DFlash2 drafter, 8 capas | 3,11 B (checkpoint) | 1.048.576 | 3,626 | Apache-2.0 |
| incoai/GLM-5.3-Flash-DFlash2 | DFlash2 drafter de referencia | no disponible | no disponible | 3,632 | CC-BY-NC-ND-4.0 |
| canada-quant/GLM-5.3-Flash-DFlash2-E | DFlash2 drafter, generación anterior | mismo diseño | 1.048.576 | 3,561 | Apache-2.0 |

## Limitaciones y advertencias

- No es un modelo de propósito general: sin el target GLM-5.3-Flash no produce salidas útiles.
- La aceptación depende del hardware y de la build de vLLM; las cifras varían unas centésimas entre generaciones de GPU, por lo que solo son comparables mediciones en el mismo equipo y el mismo día.
- A K=4 queda un 1,6 % por debajo del drafter de referencia (−0,051), concentrado en las primeras posiciones del borrador.
- Requiere vLLM nightly posterior al 2026-09-08 y dos parches específicos; no funciona con versiones estables sin ellos.
- No se documentan sesgos, comportamiento multilingüe ni tasas de alucinación del drafter; estos riesgos los hereda del target.
- El rendimiento en DGX Spark de esta versión aún no se ha medido públicamente; el autor recomienda re-medir con el kit de evaluación antes de citar cifras en ese hardware.
- Aunque la licencia es Apache-2.0, el uso comercial del conjunto target + drafter debe verificar también la licencia del modelo base zai-org/GLM-5.3-Flash.
- El repositorio tiene un volumen de descargas bajo (108) y ningún like en el momento de la consulta, lo que limita la validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/canada-quant/GLM-5.3-Flash-DFlash2-F
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Cuantización INT4 asociada: https://huggingface.co/canada-quant/GLM-5.3-Flash-W4A16-MTP
- Release anterior: https://huggingface.co/canada-quant/GLM-5.3-Flash-DFlash2-E
- Drafter de referencia: https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2
- Repositorio con receta, parches y kit de evaluación: https://github.com/canada-quant/vllm-glm53-flash-sm121/tree/main/drafter
- Launcher TP=2 incluido en el repo: launch_dflash2_tp2.sh
- Paper citado en las etiquetas: arXiv:2602.06036
