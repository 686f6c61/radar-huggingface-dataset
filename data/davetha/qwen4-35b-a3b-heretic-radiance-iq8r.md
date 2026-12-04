# davetha/Qwen4-35B-A3B-Heretic-Radiance-IQ8R

## Resumen

Qwen4-35B-A3B-Heretic-Radiance-IQ8R es un contenedor de cuantización int8 publicado por el usuario davetha sobre su propio modelo Qwen4-35B-A3B-Heretic, que a su vez es una versión "abliterated" (sin mecanismos de rechazo) de un modelo de la familia Qwen4 con arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos. El contenedor emplea el formato Radiance, un runtime orientado a GPUs AMD con soporte ROCm y arquitectura RDNA4, y está pensado para ejecutarse en dos tarjetas de 32 GB mediante tensor parallelism de grado 2.

El modelo se distribuye bajo licencia Apache 2.0 y se encuentra en estado "in progress": el autor indica explícitamente que el contenedor, los resultados de rechazo, la divergencia KL frente al modelo bf16 y las cifras de velocidad se publicarán cuando el trabajo esté terminado. En el momento de redactar esta ficha no hay pesos disponibles, ni pipeline declarado, ni idiomas documentados, ni benchmarks publicados.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización int8 data-free (sin datos de calibración) aplicada a un MoE con mezcladores de hiperconexión; por otro, ejemplifica el ecosistema de variantes "abliterated" y "uncensored" que eliminan las negativas del modelo base, con las implicaciones legales y de seguridad que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con mezcladores de hiperconexión y tabla de n-gramas; contenedor Radiance |
| Parametros totales | 35B (aproximado, segun el nombre del modelo) |
| Parametros activos | 3B (aproximado, segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 data-free: tronco, expertos y claves/valores PLE rotados int8 (grupo 128, fwht128); mezcladores E4M3; lm_head int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance (no es safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, lo que sitúa la inferencia en un régimen de cómputo muy inferior al de un modelo denso del mismo tamaño. La variante Heretic 2.1 aplica una ablación de las direcciones de rechazo (abliteration), un procedimiento de edición de pesos que elimina la tendencia del modelo a negarse a responder determinadas peticiones. Sobre esa base, el contenedor IQ8R aplica una receta de cuantización int8 sin datos de calibración: rotación de las matrices de claves y valores del tronco, de los expertos y de las proyecciones PLE, cuantización por grupos de 128 con transformada de Walsh-Hadamard (fwht128), mezcladores de hiperconexión en formato E4M3, tabla de n-gramas y lm_head en int8. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica destacable es la cuantización data-free con rotaciones que reducen los valores atípicos antes de cuantizar, un enfoque similar al de QuaRot o SpinQuant, combinada con un runtime específico para GPUs AMD (Radiance) y tensor parallelism de grado 2 para repartir el modelo entre dos tarjetas de 32 GB. El contenedor requiere el soporte de Qwen4 incluido en el pull request 801 del repositorio Radiance.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo Qwen4 base (no verificadas en esta variante).
- Generación de código y matemáticas, presumiblemente presentes en el modelo base, aunque sin benchmarks publicados.
- Respuestas sin rechazo: el modelo está diseñado para cumplir peticiones que el modelo original rechazaría.
- Ejecución en GPUs AMD mediante ROCm y arquitectura RDNA4, con reparto en dos tarjetas de 32 GB.
- Capacidades multilingües: no documentadas en la información disponible.
- Tool calling, function calling, modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y rechazo: el modelo permite estudiar qué comportamientos se eliminan con la abliteración y cómo afecta al resto de capacidades, comparando contra el modelo base bf16 mediante la divergencia KL que el autor promete publicar.
- Evaluación de cuantización int8 data-free: sirve como banco de pruebas para medir la pérdida de calidad de la receta IQ8R (rotaciones fwht128, grupo 128) frente al modelo en bf16 en tareas de razonamiento y generación.
- Despliegue en hardware AMD de consumo o profesional: al usar Radiance con ROCm y RDNA4, es adecuado para entornos con dos GPUs AMD de 32 GB donde no se dispone de CUDA.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido para adultos donde el modelo base aplicaría negativas; requiere revisión humana por las implicaciones legales.
- Pruebas de robustez y red teaming: útil para generar respuestas que un modelo alineado bloquearía y evaluar filtros de seguridad externos.
- Experimentación con tensor parallelism en MoE: el contenedor con tp=2 permite medir el rendimiento de un MoE de 35B repartido entre dos tarjetas y comparar con alternativas densas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que los resultados de rechazo (con juez estricto, contando respuestas sustitutivas como fallos), la divergencia KL frente al modelo bf16 y las cifras de velocidad se publicarán cuando el contenedor esté terminado.

## Requisitos de hardware

- VRAM estimada: el contenedor está diseñado para dos tarjetas de 32 GB (64 GB en total) con tensor parallelism de grado 2; el peso int8 de un modelo de 35B parámetros ronda los 35 GB, más overhead de activaciones y tabla de n-gramas.
- GPUs recomendadas: tarjetas AMD con soporte ROCm y arquitectura RDNA4; no se documenta compatibilidad con NVIDIA CUDA.
- GPU de consumo: no cabe en una única GPU de consumo de 24 GB; requiere dos tarjetas de 32 GB.
- Opciones de despliegue: runtime Radiance (con el soporte de Qwen4 del PR 801); no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos no es GGUF ni safetensors.
- Latencia y throughput: no disponibles; el autor promete publicar cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-Radiance-IQ8R | 35B totales / 3B activos | no disponible | Apache 2.0 | Radiance int8 | En progreso, sin pesos |
| Qwen4-35B-A3B-Heretic (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | no disponible | Publicado por davetha |
| Qwen4-35B-A3B-Radiance-IQ8R | 35B totales / 3B activos | no disponible | Apache 2.0 | Radiance int8 | Publicado por davetha, misma receta sin abliteración |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo no está terminado: no hay pesos publicados, ni pipeline, ni resultados de evaluación; no debe usarse en producción.
- La abliteración elimina los mecanismos de rechazo, lo que puede producir contenido dañino, ilegal o inseguro; el autor declara explícitamente que el modelo cumplirá peticiones que el original rechaza y que la responsabilidad recae en el usuario.
- Riesgo de alucinación no evaluado en esta variante; la cuantización int8 puede degradar la calidad respecto al bf16 y la divergencia KL aún no se ha publicado.
- Idiomas soportados y longitud de contexto no documentados.
- Dependencia de un runtime específico (Radiance) y de un pull request no fusionado; el formato no es portable a vLLM, llama.cpp ni Ollama.
- Compatibilidad limitada a GPUs AMD con ROCm y RDNA4; sin soporte CUDA documentado.
- La licencia Apache 2.0 permite uso comercial, pero las implicaciones legales del contenido generado sin filtros recaen sobre el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davetha/Qwen4-35B-A3B-Heretic-Radiance-IQ8R
- Modelo base (Heretic): https://huggingface.co/davetha/Qwen4-35B-A3B-Heretic
- Variante sin abliteración con la misma receta: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ8R
- Repositorio Radiance: https://codeberg.org/StillDeadcode/radiance
- Pull request de soporte Qwen4 en Radiance: https://codeberg.org/StillDeadcode/radiance/pulls/801
- Comunidad Launch80 (Discord): https://discord.gg/launch80
