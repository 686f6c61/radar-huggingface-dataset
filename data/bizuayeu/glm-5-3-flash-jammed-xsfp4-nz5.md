# Bizuayeu/GLM-5.3-Flash-Jammed-XSFP4-NZ5

## Resumen

GLM-5.3-Flash Jammed XSFP4 NZ5 es un checkpoint derivado y cuantizado del modelo multimodal GLM-5.3-Flash-FP4-Local de NVIDIA, publicado por el usuario independiente Bizuayeu. No es un lanzamiento oficial ni de NVIDIA ni de Z.AI: se trata de una re-cuantización experimental orientada a sistemas GB10 (clase DGX Spark) que modifica únicamente los expertos enrutados de las capas 3 a 44. El modelo conserva la arquitectura y el tamaño del checkpoint del que deriva, con 331.033.893.726 parámetros totales y un repositorio de 172 GB distribuido en 132 archivos safetensors.

La innovación principal es el uso del formato `e2m1_nz5`: en los expertos enrutados, el código 0b1000 de E2M1, que normalmente representa el cero negativo (−0), se reutiliza para nombrar el valor +5. Como E2M1 dispone de dieciséis códigos pero solo quince números distintos (el cero aparece dos veces), este código sobrante se aprovecha para densificar la zona de mayor magnitud de cada bloque. Con ello, un peso cercano a 5 unidades de la escala de su bloque queda a una distancia máxima de media unidad en lugar de una unidad entera. El 1,98 % de los pesos de los expertos enrutados adoptan ese nuevo valor, y el error cuadrático sobre las 42 capas cae a 0,8935 del de Jammed XSFP4.

El modelo está pensado para despliegues en dos GB10 con TensorFold 1.2.10 o superior (PR #2894) y con el motor GLM-5.3-Flash BIZ 3.16.0, que lo sirve por defecto a TP=2. No es compatible con vLLM ni con otros cargadores NVFP4 estándar. Su pipeline es image-text-to-text y declara soporte para japonés e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM-5 (transformer multimodal con expertos enrutados, etiqueta `glm5_next`); capas 3 a 44 con expertos enrutados en formato `e2m1_nz5` |
| Parametros totales | 331.033.893.726 |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens (ventana configurada en la prueba de servicio a TP=2) |
| Tipos de cuantizacion | NVFP4 / XSFP4 con escalas CSF0 en bloques de 32 pesos; código `e2m1_nz5` en expertos enrutados de capas 3 a 44; MTP y torre de visión en E2M1 |
| Idiomas soportados | ja, en (declarados en la model card) |
| Licencia | nvidia-open-model-agreement (`license: other`) |
| Formato de pesos | safetensors (132 archivos, 172 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GLM-5 de Z.AI, identificada con la etiqueta `glm5_next`, con pipeline `image-text-to-text`, lo que implica una torre de visión junto al cuerpo lingüístico y una capa MTP (multi-token prediction) para decodificación especulativa. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) en la información proporcionada.

La aportación técnica de este checkpoint es puramente de cuantización. Sobre los expertos enrutados de las capas 3 a 44 se aplica una re-cuantización desde BF16 con el código `e2m1_nz5`, siguiendo la regla de Jammed XSFP4: cada escala se elige minimizando el error cuadrático dentro de la ventana de 16 pasos de cada fila. Todos los demás tensores, incluida la capa MTP y la torre de visión, son idénticos byte a byte a los de FP4-Local. El resultado es un checkpoint del mismo tamaño que Jammed XSFP4 (172 GB) pero más cercano a BF16 en divergencia KL: 0,0440 en PyTorch frente a 0,0470 de Jammed XSFP4 y 0,0410 de XSFP4.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Razonamiento y generación de código heredados del modelo base GLM-5.3-Flash.
- Decodificación especulativa mediante la capa MTP incluida en el checkpoint.
- Soporte multilingüe declarado para japonés e inglés.
- Compatibilidad con tool calling y flujos de agente: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Servicio de GLM-5.3-Flash en clústeres de dos GB10: el checkpoint está diseñado específicamente para TensorFold 1.2.10+ y GLM-5.3-Flash BIZ 3.16.0 a TP=2, por lo que es la opción natural para quien ya opera ese hardware y busca una variante más fiel a BF16 sin coste de tamaño.
- Investigación sobre formatos de cuantización de 4 bits: permite estudiar empíricamente el impacto de reutilizar el código −0 de E2M1 como +5, comparando la divergencia KL y el error cuadrático contra Jammed XSFP4 sobre las mismas posiciones.
- Asistentes multimodales en japonés e inglés: al conservar la torre de visión y el pipeline image-text-to-text, puede emplearse en tareas de descripción de imágenes y diálogo sobre contenido visual en esos dos idiomas.
- Evaluación de decodificación especulativa: la capa MTP intacta permite medir el efecto de los drafts en latencia de decode dentro del motor BIZ.
- Prototipado de pipelines de agente con contexto largo: la ventana de 40.960 tokens configurada en la prueba de servicio admite conversaciones y documentos extensos.
- Benchmarking de kernels NVFP4_NZ5: útil para validar el rendimiento de los kernels específicos de TensorFold frente a implementaciones NVFP4 estándar.

## Benchmarks y rendimiento

| Metrica | Jammed XSFP4 NZ5 | Jammed XSFP4 | XSFP4 |
|---|---|---|---|
| Divergencia KL vs BF16 (PyTorch) | 0,0440 | 0,0470 | 0,0410 |
| Error cuadratico relativo (42 capas) | 0,8935 | 1,0 (referencia) | no disponible |
| Peso de expertos enrutados con codigo especial | 1,98 % (+5) | 4,26 % (−0) | no disponible |
| Memoria a TP=2 (primer equipo) | 83,53 GiB | 83,53 GiB | no disponible |
| Memoria a TP=2 (TensorFold main 2026-11-16) | 83,63 GiB | 83,63 GiB | no disponible |
| Velocidad de decode (drafts off) | 0,8–0,9 % mas lento | referencia | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 83,5 GiB por despliegue repartido a TP=2 (unos 41,8 GiB por GB10), con ventana de 40.960 tokens, un stream y visión desactivada.
- GPU recomendadas: dos GB10 (clase DGX Spark). No cabe en una sola GB10.
- Configuraciones de tres GB10 no probadas con este checkpoint.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) por el tamaño del repositorio (172 GB) y la memoria requerida.
- Motor de despliegue: exclusivamente TensorFold 1.2.10 o superior con kernels NVFP4_NZ5 (PR #2894); también GLM-5.3-Flash BIZ 3.16.0, que lo sirve por defecto a TP=2.
- Incompatible con vLLM, otros cargadores NVFP4 y versiones de TensorFold sin los kernels NVFP4_NZ5.
- Latencia y throughput: decode entre 0,8 % y 0,9 % más lento que Jammed XSFP4 con drafts desactivados; prefill indistinguible según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KL vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash Jammed XSFP4 NZ5 | 331,0 B | 40.960 | 0,0440 | nvidia-open-model-agreement | Hugging Face (Bizuayeu) |
| GLM-5.3-Flash Jammed XSFP4 | 331,0 B (mismo tamano) | no disponible | 0,0470 | nvidia-open-model-agreement | Hugging Face (Bizuayeu) |
| GLM-5.3-Flash XSFP4 | no disponible | no disponible | 0,0410 | nvidia-open-model-agreement | Hugging Face |
| nvidia/GLM-5.3-Flash-FP4-Local | no disponible | no disponible | referencia FP4 | nvidia-open-model-agreement | Hugging Face (NVIDIA) |

## Limitaciones y advertencias

- No es un lanzamiento oficial de NVIDIA ni de Z.AI; es un checkpoint derivado de un autor independiente, sin garantías de soporte.
- Solo funciona con TensorFold 1.2.10+ y los kernels NVFP4_NZ5; vLLM y otros cargadores NVFP4 no lo leen.
- Requiere dos GB10; no cabe en uno solo y no se ha probado con tres.
- El código `e2m1_nz5` es una modificación no estándar del formato E2M1: cualquier herramienta que asuma la semántica NVFP4 estándar interpretará mal el código 0b1000.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de fidelidad en la información disponible.
- Idiomas declarados limitados a japonés e inglés; el comportamiento en castellano no está verificado.
- La licencia nvidia-open-model-agreement impone condiciones específicas para uso comercial; debe revisarse antes de producción.
- Solo se han publicado métricas de divergencia KL y error cuadrático, no evaluaciones de tareas downstream.
- El checkpoint tiene 143 descargas y 0 likes en el momento de la consulta, lo que refleja una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bizuayeu/GLM-5.3-Flash-Jammed-XSFP4-NZ5
- Modelo base NVIDIA: https://huggingface.co/nvidia/GLM-5.3-Flash-FP4-Local
- Checkpoint Jammed XSFP4: https://huggingface.co/Bizuayeu/GLM-5.3-Flash-Jammed-XSFP4
- Motor GLM-5.3-Flash BIZ: https://github.com/Bizuayeu/GLM-5.3-Flash-DGX-Sparks-BIZ
- Pull request TensorFold #2894: https://github.com/ashhart/TensorFold/pull/2894
- Explicación de Jammed XSFP4 NZ5: https://claude.ai/artifact/2uL3T5qfYTi1kLnXWQgubs
- Explicación de Jammed XSFP4: https://claude.ai/artifact/Jmo5srGuQYCrPSUdYpbSRv
- Explicación de NVFP4, OSFP4 y XSFP4: https://claude.ai/artifact/AGG4jdSbUCtX98CExJWv16
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- Paper de referencia (arXiv:2501.04052): https://arxiv.org/abs/2501.04052
