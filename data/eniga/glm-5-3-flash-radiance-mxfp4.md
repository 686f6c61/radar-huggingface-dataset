# eniga/GLM-5.3-Flash-radiance-MXFP4

## Resumen

GLM-5.3-Flash-radiance-MXFP4 es una conversión cuantizada del modelo zai-org/GLM-5.3-Flash, publicada por el usuario eniga. Se trata de un checkpoint en formato `.rad` (propietario de la herramienta radiance) que aplica cuantización MXFP4 a los expertos enrutados y compartidos de un transformer de tipo mezcla de expertos (MoE), manteniendo el resto de componentes en BF16. El modelo base cuenta con 321.000 millones de parámetros totales y 18.000 millones activos, con 288 expertos enrutados y top-8.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización agresiva (FP4 E2M1 con escala E8M0 compartida cada 32 valores) aplicada a un modelo de gran tamaño; por otro, expone las restricciones prácticas de despliegue, ya que el checkpoint solo carga en el plugin `glm5next` de radiance 1.12.0 o superior y no es compatible con GGUF, safetensors ni exl3. El repositorio ocupa 183,3 GB y el archivo de pesos 170,73 GiB.

El modelo está pensado para inferencia de texto en hardware AMD ROCm (probado en Radeon AI PRO R9700, gfx1201) con paralelismo tensorial. No es un modelo entrenado desde cero, sino una conversión de pesos, por lo que sus capacidades heredan las del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención latente, KDA, indexer, hyper-connections y capa MTP |
| Parámetros totales | 321.000 millones |
| Parámetros activos | 18.000 millones (288 expertos enrutados, top-8) |
| Longitud de contexto | Hasta 16.384 tokens en la configuración de referencia (límite impuesto por el despliegue, no necesariamente por el modelo) |
| Tipos de cuantización | MXFP4 (FP4 E2M1 con escala E8M0 cada 32 valores) en expertos enrutados y compartidos; BF16 en atención, KDA, indexer, FFN densa, hyper-connections, router, embeddings, cabeza de salida, torre de visión y capa MTP |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (radiance), 170,73 GiB; no compatible con GGUF, safetensors ni exl3 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 321.000 millones de parámetros totales y 18.000 millones activos, organizado en 288 expertos enrutados con enrutamiento top-8. Incorpora componentes específicos: atención latente, KDA (probablemente un mecanismo de atención lineal o de estado), un indexer, hyper-connections, una FFN densa, router, torre de visión y una capa MTP (multi-token prediction). La conversión preserva todos estos elementos en BF16 y solo cuantiza los expertos.

La cuantización aplicada es MXFP4: códigos FP4 E2M1 con una escala E8M0 por cada 32 valores, redondeo al más cercano y sin calibración (RTN). El error de cuantización medido es una norma de Frobenius relativa media de 0,123 sobre las 24.854 matrices de expertos, con un máximo de 0,144 en `blk.44.ffn_down_exps.184`. La receta usada es `rad-convert` de radiance 1.12.0 con el archivo `glm53-flash-mxfp4.recipe`. No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF o DPO, ya que esta ficha describe una conversión, no un entrenamiento.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base GLM-5.3-Flash, con 18.000 millones de parámetros activos por token.
- Tool calling / function calling: soportado mediante la plantilla `glm53-flash-tools.jinja` que se pasa con `--override-chat-template`; la model card indica que activa las herramientas sin cambiar la velocidad.
- Capacidades multimodales: el modelo base incluye torre de visión, pero en la configuración de referencia se desactiva con `--mm-max-patches 0` para ahorrar VRAM; queda disponible si se dispone de más memoria.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido: no disponible en la información proporcionada.
- Agentes y razonamiento multi-paso: no se documenta explícitamente, aunque el soporte de tool calling y la capa MTP sugieren capacidad para flujos multi-paso.
- Generación con predicción multi-token (MTP): la capa MTP se conserva en BF16, lo que puede habilitar decodificación especulativa si el runtime la explota.

## Casos de uso

- Servicio de generación de texto en clústeres AMD ROCm: el checkpoint está probado en dos Radeon AI PRO R9700 con 128 GB de RAM; encaja en entornos con GPUs de 32 GB y gran cantidad de memoria de sistema, usando `--tp 2` y el pool de host fijado.
- Asistentes conversacionales con tool calling: la plantilla `glm53-flash-tools.jinja` permite activar function calling, de modo que el modelo puede invocar APIs externas en flujos de atención al cliente o automatización de tareas.
- Procesamiento por lotes de documentos de hasta 16.384 tokens: con `--max-model-len 16384` y `--max-num-seqs 2` se pueden servir dos secuencias simultáneas, adecuado para resumen y extracción de información en lotes pequeños.
- Evaluación de técnicas de cuantización FP4: el checkpoint sirve como referencia reproducible (SHA-256 y receta publicados) para medir el impacto de MXFP4 en un MoE de 321.000 millones de parámetros.
- Investigación en inferencia de bajo rango dinámico: al mantener el tronco en BF16 y solo cuantizar expertos, permite estudiar el efecto de la cuantización selectiva en calidad y latencia.
- Despliegue en producción con licencia MIT: al ser MIT, se puede integrar en productos comerciales sin restricciones de licencia, siempre que se cumplan los requisitos de hardware y runtime.
- Pruebas de compatibilidad de radiance: útil para validar el plugin `glm5next` y las versiones 1.12.0 a 1.17.0 en hardware ROCm antes de adoptar el stack en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card solo reporta el error de cuantización: norma de Frobenius relativa media de 0,123 sobre 24.854 matrices de expertos, con un máximo de 0,144 en `blk.44.ffn_down_exps.184`. No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: con `--tp 2`, cada rango necesita unos 77 GiB entre VRAM y pool de host fijado, incluyendo la capa MTP. Cada tarjeta de 32 GB aloja 29,6 GiB de pesos en VRAM (tronco BF16 más unos 21 GiB de expertos) y 55,8 GiB de expertos por rango en el pool de host fijado.
- Configuración mínima probada: dos tarjetas de 32 GB con 128 GB de RAM de sistema. No arranca con dos tarjetas de 32 GB y 60 GB de RAM.
- Configuración más rápida: cuatro tarjetas de 32 GB con `--tp 4`, con unos 38 GiB de expertos por rango, mayoritariamente en VRAM.
- Más VRAM (dos tarjetas de 48 GB o mayores) reduce el requisito de pool de host y libera RAM para contexto y secuencias.
- GPU recomendadas: Radeon AI PRO R9700 (gfx1201) es la probada; no se documentan otras. El stack es ROCm, no CUDA.
- ¿Cabe en GPU de consumo? No con la configuración documentada; requiere al menos dos GPUs de 32 GB y 128 GB de RAM de sistema.
- Opciones de despliegue: exclusivamente radiance 1.12.0 o superior con el plugin `glm5next`; imagen Docker `stilldeadcode/radiance`. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuración de referencia limita a `--max-num-seqs 2` y `--max-model-len 16384` por restricciones de memoria, lo que sugiere throughput bajo.
- Nota de versión: en radiance 1.17.0 debe usarse `--host-pool-mib 57856` en lugar de 58368, porque la versión 1.17.0 fija más memoria de host y falla al arrancar con el valor antiguo.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Cuantización | Licencia | Runtime |
|---|---|---|---|---|---|
| GLM-5.3-Flash-radiance-MXFP4 (esta ficha) | 321B / 18B | 16.384 en configuración de referencia | MXFP4 en expertos, BF16 en tronco | MIT | radiance `glm5next` |
| zai-org/GLM-5.3-Flash (base) | 321B / 18B | No disponible | BF16 sin cuantizar | No disponible en la información | No disponible |
| zai-org/GLM-5.3-Flash-BF16 | 321B / 18B | No disponible | BF16 | No disponible en la información | Requerido por `rad-convert` como origen |

No se dispone de datos de rendimiento comparado con otras alternativas, por lo que la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Formato propietario: el checkpoint `.rad` solo carga en radiance con el plugin `glm5next`; no es portable a otros runtimes.
- Requisito de versión: radiance 1.12.0 o superior; probado en 1.14.0 y con nota específica para 1.17.0.
- Caché KV en BF16 obligatoria: el plugin rechaza `fp8` para las cachés de atención latente, index-tail y KDA.
- Memoria muy ajustada: la configuración de dos tarjetas de 32 GB y 128 GB de RAM deja solo unos 1,5 GiB de RAM para el resto del sistema; cualquier carga adicional provoca fallo de arranque.
- Contexto y concurrencia limitados: `--max-num-seqs 2` y `--max-model-len 16384` son el máximo que cabe en la configuración de referencia; ampliarlos requiere más VRAM o RAM.
- Visión desactivada por defecto en la configuración de referencia (`--mm-max-patches 0`); para usarla se necesita más memoria.
- Error de cuantización no despreciable: norma de Frobenius relativa media de 0,123, con máximo de 0,144; puede degradar la calidad frente al modelo BF16, aunque no se aportan benchmarks que lo cuantifiquen.
- Sin datos de sesgos, alucinación ni rendimiento multilingüe: la model card no los documenta.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo cuantizado.
- Dependencia de hardware AMD ROCm: no se documenta soporte CUDA ni otras GPUs.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/eniga/GLM-5.3-Flash-radiance-MXFP4
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Modelo base BF16: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Repositorio de radiance: https://codeberg.org/StillDeadcode/radiance
- Imagen Docker de radiance: https://hub.docker.com/r/stilldeadcode/radiance
