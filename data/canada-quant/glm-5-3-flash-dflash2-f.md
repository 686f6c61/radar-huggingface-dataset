# canada-quant/GLM-5.3-Flash-DFlash2-F

## Resumen

GLM-5.3-Flash-DFlash2-F es un modelo borrador (draft model) de decodificación especulativa por difusión de bloques, entrenado por canada-quant para acelerar la inferencia de GLM-5.3-Flash, el modelo objetivo de zai-org. No es un modelo de propósito general: es una pieza de infraestructura que predice varios tokens futuros de golpe para que el modelo grande solo tenga que verificarlos, reduciendo el coste por token generado sin alterar la distribución de salida.

El borrador usa una arquitectura DFlash2 con backbone de estilo Qwen3 de 8 capas de atención completa, 4096 de dimensión oculta y 32 cabezas de atención (8 KV). Se alimenta de 9 tomas de estado oculto del modelo objetivo en las capas [5, 9, 14, 19, 24, 28, 33, 38, 42] y propone bloques de 8 posiciones, es decir, K=7 tokens especulativos. El checkpoint en bf16 ocupa 6,2 GB y el recuento de safetensors indica 3.111.069.696 parámetros totales.

Su relevancia es doble: por un lado iguala en aceptación al borrador de referencia incoai/GLM-5.3-Flash-DFlash2 medido el mismo día y en el mismo hardware, y por otro se distribuye con licencia Apache-2.0, sin las cláusulas NC/ND del de referencia, y fue entrenado íntegramente con datos autogenerados por el propio modelo objetivo. Supersede a la versión anterior DFlash2-E con una mejora de +0,065 en aceptación media a K=7.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 block-diffusion drafter (DFlash2DraftModel), backbone estilo Qwen3, 8 capas decoder con atención completa |
| Parametros totales | 3.111.069.696 (según safetensors); la model card indica ~1,84B de parámetros del borrador y checkpoint bf16 de 6,2 GB con embed_tokens y lm_head sin atar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.048.576 posiciones máximas |
| Tipos de cuantizacion | El borrador se distribuye en bf16; se usa junto al objetivo cuantizado W4A16 (canada-quant/GLM-5.3-Flash-W4A16-MTP) o en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería vLLM) |

## Arquitectura y entrenamiento

El modelo es un borrador de difusión de bloques: en lugar de generar token a token, propone un bloque completo de 8 posiciones (K=7 tokens especulativos) que el modelo objetivo verifica en paralelo. La columna vertebral es un transformer de 8 capas con atención completa (sin ventana deslizante), dimensión oculta 4096, intermedia 12288, 32 cabezas de atención con 8 cabezas KV y head_dim 128. Incorpora 9 tomas de estado oculto del objetivo en capas intermedias y profundas, un selector entrenado de rango 256, top_k 16 y convolución dinámica agrupada (kernel 2, grupo 16), y una máscara de embedding aprendible distribuida como mask_embedding.pt con mask_token_id 154856.

El entrenamiento partió de un warm-start desde dflash2E y consistió en una pasada sobre 449.600 muestras autogeneradas (las 350.260 de la versión E más 99.340 completaciones nuevas de prompts nunca vistos), en 41.279 pasos con learning rate de 1e-4 a 1e-5 con decaimiento coseno, ponderación de cola gamma-6.5 y pérdida CE más KL top-20, sobre 8 GPU NVIDIA B300 durante 16,5 horas. Los prompts provienen de conjuntos públicos de instrucciones (ultrachat_200k, OpenR1-Math-220k, OpenMathReasoning, OpenScienceReasoning-2, OpenCodeReasoning/OpenCodeInstruct y evol-codealpaca-v1), pero todas las completaciones fueron regeneradas por el propio modelo objetivo con thinking activado, temperatura 1.0 y top_p 0.95, hasta 4096 tokens. El borrador de referencia de incoai nunca se usó como entrada de entrenamiento.

## Capacidades

- Decodificación especulativa de bloques: propone K=7 tokens por paso que el modelo objetivo verifica, acelerando la generación sin cambiar la distribución final.
- Aceptación por posición a K=7 y concurrencia 16: 0,750 · 0,555 · 0,415 · 0,316 · 0,244 · 0,193 · 0,153.
- Integración con vLLM mediante speculative-config con método "dflash" y num_speculative_tokens 7.
- Compatible como drop-in con el mismo contrato de servicio que la versión DFlash2-E.
- Funciona junto al objetivo cuantizado W4A16-MTP o con GLM-5.3-Flash en BF16.
- Soporte de despliegue en x86 (H100, H200, B300) con vLLM nightly y en 2× DGX Spark (SM121) con imagen precompilada.
- No realiza generación de texto autónoma ni tool calling por sí mismo: su única función es proponer tokens para el modelo objetivo.

## Casos de uso

- Aceleración de inferencia en producción de GLM-5.3-Flash: desplegar el borrador junto al objetivo en vLLM con tensor-parallel 4 y expert-parallel para elevar el throughput de salida; en la evaluación alcanza 1.406 tokens/s a K=7 con concurrencia 16 frente a los 1.425 del borrador de referencia.
- Reducción de coste por token en servicios de chat: con una aceptación media de 3,626 tokens por paso especulativo, se amortiza parte del coste de verificación del modelo grande en cargas conversacionales de contexto largo.
- Despliegue en estaciones DGX Spark: el launcher TP=2 del repositorio permite montar el borrador en tiempo de ejecución (DRAFTER_HOST_PATH) sin recompilar la imagen, útil para prototipos en hardware de sobremesa.
- Sustitución directa del borrador de referencia por motivos de licencia: al ser Apache-2.0 sin cláusulas NC/ND, encaja en productos comerciales donde incoai/GLM-5.3-Flash-DFlash2 no sería admisible.
- Evaluación y ajuste de pipelines especulativos: el kit de evaluación del repositorio permite re-medir la aceptación en el propio hardware antes de fijar cifras de capacidad.
- Investigación en decodificación especulativa: al ser reproducible de extremo a extremo (receta, código, parches y mediciones crudas publicadas), sirve como base para estudiar el efecto de K, la concurrencia y el hardware en la aceptación.
- Servicio de razonamiento y código con thinking activado: el borrador fue entrenado contra completaciones con thinking ON, por lo que el modo de razonamiento del objetivo es su régimen natural de uso.

## Benchmarks y rendimiento

Evaluación de holdout con 500 prompts nunca vistos, thinking ON, temperatura 1.0, top_p 0.95, max_tokens 1024, borradores greedy, TP=4 y concurrencia 16 (la fila c1 son 100 prompts con concurrencia 1). Todas las filas se midieron en el mismo 8× B300 en un intervalo de seis horas, con la misma build de vLLM y el mismo backend FLASHINFER_MLA_SPARSE.

| Longitud media de aceptación (tok/s de salida) | K=7, c16 | K=4, c16 | K=7, c1 |
|---|---|---|---|
| dflash2F (este modelo) | 3,626 (1.406) | 3,085 (1.339) | 3,677 (313) |
| incoai/GLM-5.3-Flash-DFlash2 (CC-BY-NC-ND-4.0) | 3,632 (1.425) | 3,136 (1.369) | 3,667 (328) |
| dflash2E (release anterior) | 3,561 (1.397) | no disponible | no disponible |

Aceptación por posición a K=7 y c16: 0,750 · 0,555 · 0,415 · 0,316 · 0,244 · 0,193 · 0,153 (incoai: 0,75 · 0,55 · 0,41 · 0,32 · 0,25 · 0,20 · 0,16). El autor señala paridad con la referencia a K=7 (−0,006) y en flujo único (+0,010), ambas dentro del ruido de ±0,015 del protocolo, y un déficit del 1,6 % a K=4 (−0,051). En H200, la campaña anterior midió para dflash2E 3,568 / 3,067 / 3,585. En 2× DGX Spark, dflash2E reprodujo su aceptación de H200 con un margen del 0,3 % (3,5788 c16 / 3,5970 c1); para dflash2F en Spark no hay cifra publicada y el autor recomienda re-medir con el kit de evaluación.

## Requisitos de hardware

- El borrador en bf16 ocupa 6,2 GB, por lo que su huella de VRAM es pequeña frente a la del modelo objetivo.
- El despliegue medido usa 8× NVIDIA B300 con TP=4 para el objetivo y el borrador montado en el mismo servicio.
- También se ha validado en H100, H200 y en 2× DGX Spark (SM121) con el launcher TP=2 del repositorio.
- Requiere vLLM nightly de fecha igual o posterior al 2026-09-08 y los dos parches de bind-mount de DFlash2 para GLM-5.3-Flash del repositorio.
- Configuración de servicio: block-size 64, sin prefix caching, tensor-parallel 4, expert-parallel activado.
- Throughput medido a K=7 y c16: 1.406 tokens/s de salida; a c1, 313 tokens/s. No se dispone de latencia por petición en la información proporcionada.
- No se indica compatibilidad con llama.cpp, Ollama o TGI; la librería declarada es vLLM.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Aceptación K=7 c16 | Licencia |
|---|---|---|---|---|---|
| GLM-5.3-Flash-DFlash2-F (este) | Borrador DFlash2, 8 capas | 3.111.069.696 según safetensors (~1,84B según card) | 1.048.576 | 3,626 | Apache-2.0 |
| incoai/GLM-5.3-Flash-DFlash2 | Borrador DFlash2 de referencia | No disponible | No disponible | 3,632 | CC-BY-NC-ND-4.0 |
| canada-quant/GLM-5.3-Flash-DFlash2-E | Borrador DFlash2 previo | No disponible | No disponible | 3,561 | Apache-2.0 (según la card) |

La diferencia frente a la referencia es de −0,006 en aceptación a K=7 y de +0,010 en flujo único, dentro del ruido declarado; la ventaja real es la licencia Apache-2.0 y la reproducibilidad completa del entrenamiento. Frente a DFlash2-E, la ganancia es de +0,065 a K=7.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: no produce respuestas por sí mismo, solo propone tokens para GLM-5.3-Flash; usarlo sin el objetivo no tiene sentido.
- La aceptación depende del hardware y de la build de vLLM; el autor advierte que las cifras varían unas centésimas entre generaciones de GPU y recomienda medir en el propio equipo.
- A K=4 el rendimiento queda un 1,6 % por debajo de la referencia, concentrado en las primeras posiciones del borrador.
- No hay cifras publicadas de aceptación para este modelo en DGX Spark; las cifras de Spark corresponden a la versión anterior.
- El recuento de parámetros de safetensors (3.111.069.696) no coincide con el ~1,84B que indica la model card; conviene verificar el peso real del checkpoint antes de dimensionar memoria.
- No se dispone de información sobre sesgos, idiomas soportados ni tasas de alucinación del borrador; al heredar la distribución del objetivo, cualquier sesgo del modelo grande se mantiene.
- Requiere parches específicos sobre vLLM nightly y una configuración concreta (block-size 64, sin prefix caching); no es un despliegue estándar.
- La licencia Apache-2.0 cubre el borrador, pero el uso del modelo objetivo GLM-5.3-Flash se rige por su propia licencia, que debe revisarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/canada-quant/GLM-5.3-Flash-DFlash2-F
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Cuantización asociada: https://huggingface.co/canada-quant/GLM-5.3-Flash-W4A16-MTP
- Release anterior: https://huggingface.co/canada-quant/GLM-5.3-Flash-DFlash2-E
- Borrador de referencia: https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2
- Repositorio con receta, código, parches y mediciones: https://github.com/canada-quant/vllm-glm53-flash-sm121/tree/main/drafter
- Launcher TP=2 incluido en el repo del modelo: launch_dflash2_tp2.sh
- Paper referenciado en los tags: arXiv:2602.06036
