# canada-quant/GLM-5.3-Flash-DFlash2-G

## Resumen

GLM-5.3-Flash-DFlash2-G es un modelo borrador (drafter) de decodificación especulativa por difusión de bloques, desarrollado por canada-quant como complemento de inferencia para GLM-5.3-Flash. No es un modelo de chat general: su función es proponer tokens candidatos que el modelo objetivo verifica en paralelo, acelerando la generación sin alterar la distribución de salida. Se entrenó específicamente contra la cuantización INT4 del autor (GLM-5.3-Flash-W4A16-MTP), lo que lo hace adecuado para despliegues optimizados en memoria.

Técnicamente es un DFlash2DraftModel con backbone de estilo Qwen3 de 8 capas y atención completa, 4096 de dimensión oculta, 32 cabezas de atención y 8 de KV, con un bloque de 8 posiciones que produce K=7 tokens especulativos. Incorpora 9 tomas de estados ocultos del modelo objetivo en las capas [5, 9, 14, 19, 24, 28, 33, 38, 42] y un selector entrenado de rango 256 con top_k 16. El checkpoint en bf16 ocupa 6,2 GB y declara 3.111.069.696 parámetros totales en safetensors (frente a los ~1,84B de parámetros del borrador descritos en la model card, diferencia atribuible a embeddings y cabeza de salida no atados incluidos en el checkpoint).

Su relevancia es doble: por un lado, es la primera entrega del autor que supera al borrador de referencia incoai/GLM-5.3-Flash-DFlash2 en aceptación media con K=7 en el mismo hardware (3,676 frente a 3,632), y por otro lado se distribuye con licencia Apache-2.0, sin las cláusulas NC/ND del modelo de referencia (CC-BY-NC-ND-4.0), lo que facilita su uso comercial en pipelines de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DFlash2 block-diffusion drafter, backbone estilo Qwen3 (transformer denso) |
| Parámetros totales | 3.111.069.696 (safetensors); ~1,84B parámetros de borrador según model card |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.048.576 posiciones máximas |
| Tipos de cuantización | no disponible para el drafter (checkpoint en bf16); el objetivo recomendado es W4A16 (INT4) |
| Idiomas soportados | no disponible (entrenado con prompts en inglés mayoritariamente) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16), con `mask_embedding.pt` adicional |

## Arquitectura y entrenamiento

El modelo es un borrador de difusión de bloques: dado un bloque de 8 posiciones, predice K=7 tokens especulativos que el modelo objetivo valida. Consta de 8 capas decodificadoras con atención completa (sin ventana deslizante), dimensión oculta 4096 e intermedia 12288, 32 cabezas de atención y 8 cabezas KV con head_dim 128. Se alimenta de 9 tomas de estados ocultos del modelo objetivo en capas intermedias y finales, y emplea un selector entrenado de rango 256 con top_k 16 y convolución dinámica agrupada (kernel 2, grupo 16), además de un mask embedding aprendible con mask_token_id 154856. El checkpoint incluye `embed_tokens` y `lm_head` no atados.

El entrenamiento partió de un warm start sobre dflash2F y se prolongó durante 70.000 pasos sobre 736.675 muestras autogeneradas (0,76 épocas), con learning rate de 1e-4 a 1e-5 con decaimiento coseno, ponderación de cola gamma-6.5 y pérdida CE más KL top-20, ejecutado en 8 GPU NVIDIA B300 durante 27,4 horas a 1,41 s/paso. Los prompts provienen de conjuntos públicos de instrucciones (ultrachat_200k, OpenR1-Math-220k, OpenMathReasoning, OpenScienceReasoning-2, OpenCodeReasoning/OpenCodeInstruct, evol-codealpaca-v1, lmsys-chat-1m, WildChat-1M, NuminaMath-1.5, OpenThoughts3, xlam-function-calling-60k y Nemotron-Post-Training-v2 STEM), y todas las completaciones fueron regeneradas por el propio modelo objetivo con thinking activado, temperatura 1,0 y top_p 0,95, hasta 4096 tokens. No se usaron pesos ni trazas de terceros en la ruta de entrenamiento.

## Capacidades

- Generación de tokens especulativos para decodificación acelerada de GLM-5.3-Flash en vLLM.
- Predicción de bloques de 7 tokens con aceptación media de 3,697 en flujo único (c1) y 3,676 en concurrencia 16 (c16) con K=7.
- Compatibilidad directa con el contrato de servicio de los borradores DFlash2 anteriores (E y F), lo que permite sustitución sin cambios en el launcher.
- Soporte de decodificación especulativa sobre el objetivo cuantizado W4A16-MTP del mismo autor.
- Entrenado sobre prompts de chat real, tool calling, matemáticas difíciles, código y STEM, lo que cubre esos dominios en la fase de borrador.
- Despliegue verificado en DGX Spark (SM121) con reproducción de aceptación dentro del 0,3 % respecto a H200.
- No es un modelo de propósito general: no genera respuestas finales ni razona por sí mismo, solo propone tokens para verificación.

## Casos de uso

- Aceleración de inferencia en producción de GLM-5.3-Flash: el borrador se integra en vLLM como modelo especulativo y reduce la latencia por token al verificar 7 candidatos por paso, con una aceptación media de 3,676 a concurrencia 16.
- Despliegue en DGX Spark: es el borrador de referencia del autor para esta plataforma desde el 25 de septiembre de 2026, con la misma configuración de lanzamiento que las versiones E y F y aceptación reproducida dentro del 0,3 % de H200.
- Servicio de chat interactivo de baja concurrencia: en régimen c1 alcanza 3,697 de aceptación y 315 tok/s, adecuado para asistentes con un usuario por GPU.
- Pipelines de generación de código y matemáticas: al haberse entrenado con prompts de OpenCodeReasoning, OpenMathReasoning y NuminaMath, el borrador mantiene alta aceptación en trazas de razonamiento y código.
- Sustitución directa de borradores previos: al compartir arquitectura y contrato de servicio con dflash2E y dflash2F, se puede actualizar el despliegue sin reconfigurar el servidor.
- Uso comercial en productos derivados: la licencia Apache-2.0 permite integrarlo en servicios propietarios, a diferencia del borrador de referencia incoai con CC-BY-NC-ND-4.0.
- Evaluación comparativa de decodificación especulativa: el kit de evaluación y las mediciones crudas publicadas en el repositorio del autor permiten reproducir la comparativa en hardware propio.

## Benchmarks y rendimiento

Evaluación de retención sobre 500 prompts no vistos, thinking activado, T=1,0 / top_p 0,95, max_tokens 1024, borradores greedy, TP=4, mismo hardware (8× B300) y mismo backend (`FLASHINFER_MLA_SPARSE`):

| Aceptación media (tok/s de salida) | K=7, c16 | K=4, c16 | K=7, c1 |
|---|---|---|---|
| dflash2G (este) | 3,676 (1.410) | 3,088 (1.331) | 3,697 (315) |
| incoai/GLM-5.3-Flash-DFlash2 | 3,632 (1.425) | 3,136 (1.369) | 3,667 (328) |
| dflash2F (release previa) | 3,626 (1.406) | 3,085 (1.339) | 3,677 (313) |
| dflash2E | 3,561 (1.397) | no disponible | no disponible |

Aceptación por posición (K=7, c16): 0,753 · 0,562 · 0,422 · 0,324 · 0,253 · 0,201 · 0,161. En trazas profundas (max_tokens 4096, K=7, c16) el modelo obtiene 3,478 frente a 3,473 del borrador de referencia, es decir, paridad. En DGX Spark, la versión E reprodujo su aceptación de H200 dentro del 0,3 % (3,5788 c16 / 3,5970 c1).

## Requisitos de hardware

- VRAM estimada: el checkpoint bf16 ocupa 6,2 GB; en inferencia hay que sumar la memoria del modelo objetivo GLM-5.3-Flash, que domina el consumo total.
- GPU recomendadas: NVIDIA B300 (plataforma de entrenamiento y evaluación), H200 (validación cruzada) y DGX Spark (SM121) para despliegue en el borde.
- Cabe en GPU de consumo: no hay datos publicados sobre RTX 4090 u otras GPU consumer; el autor solo documenta B300, H200 y DGX Spark.
- Opciones de despliegue: vLLM con backend `FLASHINFER_MLA_SPARSE` y decodificación especulativa; el contrato de servicio es compatible con los borradores DFlash2 previos.
- Latencia y throughput: 1.410 tok/s a c16 con K=7 y 315 tok/s a c1 con K=7, medidos en 8× B300 con TP=4. En DGX Spark, la versión E reportó 31,35±3,52 tok/s en tg32 y 15,34 tok/s en c1 a 65k de contexto.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Aceptación K=7 c16 | Licencia |
|---|---|---|---|---|---|
| dflash2G (este) | DFlash2 drafter | ~1,84B (3,11B en safetensors) | 1.048.576 | 3,676 | Apache-2.0 |
| incoai/GLM-5.3-Flash-DFlash2 | DFlash2 drafter | no disponible | no disponible | 3,632 | CC-BY-NC-ND-4.0 |
| dflash2F | DFlash2 drafter | misma arquitectura | 1.048.576 | 3,626 | Apache-2.0 |
| dflash2E | DFlash2 drafter | misma arquitectura | 1.048.576 | 3,561 | Apache-2.0 |

La ventaja de dflash2G es de +0,044 sobre el borrador de referencia en K=7 c16 y +0,030 en c1, ambas por encima del ruido de ejecución de ±0,015 del protocolo. En K=4 sigue un 1,5 % por debajo (−0,048). Frente a dflash2F mejora +0,050 en K=7 gracias a 291.020 muestras nuevas y más diversas.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere GLM-5.3-Flash como objetivo y no produce respuestas por sí mismo.
- En K=4 la aceptación queda un 1,5 % por debajo del borrador de referencia, por lo que en configuraciones de 4 tokens especulativos el modelo de incoai sigue siendo preferible.
- En trazas de razonamiento largas (4096 tokens) la ventaja desaparece y se sitúa en paridad con la referencia; conviene citar ambos números.
- La aceptación depende del hardware: cambia varios centésimas entre generaciones de GPU, por lo que solo son comparables mediciones en el mismo equipo.
- El entrenamiento se hizo contra la cuantización W4A16-MTP del autor; el rendimiento con otros backends o cuantizaciones del objetivo no está documentado.
- Los prompts de entrenamiento son mayoritariamente en inglés (lmsys-chat-1m y WildChat-1M filtrados por moderación); no hay datos de aceptación en castellano ni en otros idiomas.
- La model card no documenta sesgos, tasas de alucinación ni evaluaciones de seguridad del borrador; al no generar texto final, el riesgo se traslada al modelo objetivo.
- La licencia Apache-2.0 permite uso comercial, pero el modelo objetivo GLM-5.3-Flash tiene su propia licencia que debe verificarse por separado.
- El repositorio tiene 195 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria todavía limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/canada-quant/GLM-5.3-Flash-DFlash2-G
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Cuantización objetivo W4A16-MTP: https://huggingface.co/canada-quant/GLM-5.3-Flash-W4A16-MTP
- Release previa dflash2F: https://huggingface.co/canada-quant/GLM-5.3-Flash-DFlash2-F
- Release previa dflash2E: https://huggingface.co/canada-quant/GLM-5.3-Flash-DFlash2-E
- Borrador de referencia: https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2
- Repositorio con receta, código, parches y mediciones: https://github.com/canada-quant/vllm-glm53-flash-sm121/tree/main/drafter
- Paper de referencia: arxiv:2602.06036
