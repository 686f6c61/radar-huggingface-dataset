# Bizuayeu/GLM-5.3-Flash-Jammed-XSFP4-NZ5

## Resumen

GLM-5.3-Flash Jammed XSFP4 NZ5 es un checkpoint derivado y cuantizado del modelo multimodal `nvidia/GLM-5.3-Flash-FP4-Local`, publicado por el usuario Bizuayeu en Hugging Face. No se trata de un lanzamiento oficial de NVIDIA ni de Z.AI, sino de una re-cuantización experimental orientada a sistemas GB10 (clase DGX Spark) que sirve el modelo repartido en dos máquinas (TP=2). El modelo mantiene la arquitectura MoE del original, con 331.033.893.726 parámetros totales y un repositorio de 172 GB distribuido en 132 ficheros safetensors.

La innovación técnica central es el uso del formato `e2m1_nz5`: en los expertos enrutados de las capas 3 a 44, el código 4-bit `0b1000` de E2M1 (que normalmente representa −0) se reasigna para nombrar el valor +5. De este modo, sin añadir ningún bit, el 1,98 % de los pesos de esos expertos aprovechan el hueco más amplio del rango (entre 4 y 6) para reducir el error de redondeo. El resto de tensores, incluida la capa MTP de borrador y la torre de visión, se conservan byte a byte del checkpoint FP4-Local original.

El modelo es relevante para investigadores de formatos de cuantización de 4 bits y para quienes despliegan GLM-5.3-Flash en clústeres de dos GB10, ya que ofrece una fidelidad a BF16 ligeramente mejor que su predecesor Jammed XSFP4 (KL 0,0440 frente a 0,0470) con el mismo tamaño y una penalización de velocidad en decodificación de solo el 0,8-0,9 %. Su adopción está limitada a un motor concreto, TensorFold 1.2.10 o superior, con los kernels NVFP4_NZ5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con capa MTP de borrador y torre de visión |
| Parametros totales | 331.033.893.726 |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens (ventana indicada en la model card) |
| Tipos de cuantizacion | NVFP4 / XSFP4 con variante `e2m1_nz5` en expertos enrutados; bloques de 32 pesos con escalas CSF0; 8-bit (tag modelopt) |
| Idiomas soportados | ja, en |
| Licencia | nvidia-open-model-agreement (other) |
| Formato de pesos | safetensors (132 ficheros, 172 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) multimodal que procesa entradas de imagen y texto, heredado íntegramente de `nvidia/GLM-5.3-Flash-FP4-Local`. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información corresponde al modelo base original y no se reproduce aquí. Lo que sí se especifica es que la cuantización se aplica exclusivamente a los expertos enrutados de las capas 3 a 44, mientras que la capa MTP (multi-token prediction) y la torre de visión permanecen en el formato E2M1 original.

La innovación técnica es la reasignación del código `0b1000` de E2M1 (tradicionalmente −0) al valor +5 en los expertos enrutados. Los expertos se re-cuantizaron desde BF16 aplicando la regla de Jammed XSFP4: cada escala se elige minimizando el error cuadrático dentro de los pasos de 32 pesos de cada fila. El resultado es que el 1,98 % de los pesos de esos expertos toman el nuevo código, y los pesos cercanos a 5 unidades de la escala del bloque quedan con un error máximo de media unidad en lugar de una unidad completa. La idea procede del trabajo RaZeR (Chen et al., arXiv:2501.04052). No se añade ningún bit al formato: se reutiliza un código infrautilizado.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y japonés.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), con torre de visión conservada del modelo base.
- Razonamiento y generación de código heredados del modelo GLM-5.3-Flash subyacente (no verificados de forma independiente en esta ficha).
- Decodificación especulativa mediante la capa MTP de borrador incluida en el checkpoint.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a los idiomas declarados (ja, en); no se documentan otros.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación de formatos de cuantización de 4 bits: el checkpoint permite estudiar empíricamente el efecto de reasignar un código E2M1 (−0 a +5) sobre la fidelidad a BF16, comparando directamente con Jammed XSFP4 sobre las mismas posiciones de pesos.
- Despliegue de GLM-5.3-Flash en clústeres de dos GB10: el modelo está pensado para servirse con TensorFold 1.2.10+ a TP=2, ocupando 83,53 GiB por máquina con ventana de 40.960 tokens, un stream y visión desactivada.
- Servicio conversacional multimodal en inglés y japonés: la torre de visión intacta y el contexto de 40.960 tokens permiten gestionar diálogos con imágenes intercaladas.
- Evaluación comparativa de kernels: al requerir los kernels NVFP4_NZ5 de TensorFold, sirve para medir el rendimiento de esos kernels frente a los de NVFP4 estándar en el mismo hardware.
- Reproducción de experimentos de cuantización: la model card documenta la regla de selección de escalas y los porcentajes por proyección, lo que facilita replicar el procedimiento sobre otros checkpoints.
- Pruebas de fidelidad KL: útil para validar pipelines de evaluación que midan divergencia KL frente a BF16 en modelos MoE de gran tamaño.

## Benchmarks y rendimiento

La información disponible incluye una única métrica de fidelidad (divergencia KL frente a BF16, menor es mejor) y datos de rendimiento en servicio, pero no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K).

| Metrica | Valor |
|---|---|
| KL frente a BF16 (PyTorch) | 0,0440 |
| KL de Jammed XSFP4 (referencia) | 0,0470 |
| KL de XSFP4 (referencia) | 0,0410 |
| Penalizacion de decodificacion (TP=2, drafts off) | 0,8-0,9 % mas lento que Jammed XSFP4 |
| Prefill (TP=2) | indistinguible de Jammed XSFP4 |
| Memoria por maquina (TP=2) | 83,53 GiB (ventana 40.960, un stream, vision off) |

## Requisitos de hardware

- VRAM estimada: el modelo completo ocupa 172 GB en disco; en servicio a TP=2 consume 83,53 GiB por máquina (83,63 GiB en la main de TensorFold del 2026-11-16).
- GPU recomendadas: sistemas GB10 (clase DGX Spark). Se requieren dos máquinas; con una sola GB10 no es viable.
- Configuración de tres GB10: no probada con este checkpoint.
- Cabe en consumer GPU: no; el tamaño y el requisito de dos GB10 lo excluyen.
- Opciones de despliegue: exclusivamente TensorFold 1.2.10 o superior con los kernels NVFP4_NZ5 (PR #2894). vLLM, otros cargadores NVFP4 y TensorFold sin esos kernels no pueden leerlo. El motor GLM-5.3-Flash BIZ 3.16.0 lo sirve por defecto a TP=2.
- Latencia y throughput: no se publican valores absolutos; solo la comparación relativa de decodificación (0,8-0,9 % más lento) y prefill indistinguible respecto a Jammed XSFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash Jammed XSFP4 NZ5 (este) | 331,03 B | 40.960 | XSFP4 con `e2m1_nz5` | nvidia-open-model-agreement | Hugging Face, requiere TensorFold 1.2.10+ |
| GLM-5.3-Flash Jammed XSFP4 | mismo tamaño (172 GB) | 40.960 | XSFP4 (bloque 32, CSF0) | nvidia-open-model-agreement | Hugging Face |
| nvidia/GLM-5.3-Flash-FP4-Local | mismo modelo base | no disponible | NVFP4 | nvidia-open-model-agreement | Hugging Face |

Frente a Jammed XSFP4, este checkpoint mejora la fidelidad KL (0,0440 frente a 0,0470) con idéntico tamaño y una penalización de velocidad mínima. Frente a XSFP4, la KL es peor (0,0440 frente a 0,0410), pero se trata de recetas de cuantización distintas sobre posiciones de pesos distintas. No se dispone de comparaciones con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- No es un lanzamiento oficial de NVIDIA ni de Z.AI; es un checkpoint derivado de un tercero.
- Solo funciona con TensorFold 1.2.10 o superior con kernels NVFP4_NZ5; no es compatible con vLLM ni con otros cargadores NVFP4.
- Requiere dos sistemas GB10; no cabe en una sola máquina ni en GPUs de consumo.
- Idiomas declarados únicamente japonés e inglés; el rendimiento en castellano no está documentado.
- La licencia nvidia-open-model-agreement impone condiciones específicas para uso comercial; debe revisarse antes de producción.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero heredados del modelo base GLM-5.3-Flash.
- La fidelidad KL es peor que la de XSFP4 (0,0440 frente a 0,0410), aunque mejor que la de Jammed XSFP4.
- La capa MTP y la torre de visión conservan E2M1; solo los expertos enrutados de las capas 3 a 44 usan `e2m1_nz5`.
- Solo 152 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy reducido.

## Enlaces

- Hugging Face: https://huggingface.co/Bizuayeu/GLM-5.3-Flash-Jammed-XSFP4-NZ5
- Modelo base NVIDIA: https://huggingface.co/nvidia/GLM-5.3-Flash-FP4-Local
- Predecesor Jammed XSFP4: https://huggingface.co/Bizuayeu/GLM-5.3-Flash-Jammed-XSFP4
- Paper RaZeR: https://huggingface.co/papers/2501.04052
- PR de TensorFold #2894: https://github.com/ashhart/TensorFold/pull/2894
- Motor GLM-5.3-Flash BIZ: https://github.com/Bizuayeu/GLM-5.3-Flash-DGX-Sparks-BIZ
- Explicación de Jammed XSFP4 NZ5: https://claude.ai/artifact/2uL3T5qfYTi1kLnXWQgubs
- Explicación de Jammed XSFP4: https://claude.ai/artifact/Jmo5srGuQYCrPSUdYpbSRv
- Explicación de NVFP4, OSFP4 y XSFP4: https://claude.ai/artifact/AGG4jdSbUCtX98CExJWv16
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
