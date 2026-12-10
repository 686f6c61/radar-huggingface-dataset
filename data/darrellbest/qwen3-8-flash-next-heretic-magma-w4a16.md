# darrellbest/Qwen3.8-Flash-Next-heretic-Magma-W4A16

## Resumen

Qwen3.8-Flash-Next-heretic-Magma-W4A16 es una cuantizacion no oficial, publicada por el usuario darrellbest, del modelo trohrbaugh/Qwen3.8-Flash-Next-heretic-2, que a su vez es una version "abliterated" (decensurada mediante la tecnica de abliteration) del Qwen/Qwen3.8-Flash-Next de Alibaba. El repositorio no aporta pesos nuevos en cuanto a comportamiento: su funcion es empaquetar los mismos pesos del checkpoint heretic en formato compressed-tensors W4A16 (int4 simetrico, grupo 128) listo para servirse con vLLM, reduciendo el peso de los expertos enrutados y las proyecciones de atencion a 4 bits.

El modelo subyacente es un transformer de tipo mixture-of-experts (MoE) con atencion hibrida: 12 capas de atencion completa y el resto con atencion lineal (GDN), ademas de una tabla n-gram (PLE) de 102 GB y una cabeza MTP (multi-token prediction). El checkpoint cuantizado declara 179.999.981.459 parametros totales y un tamano de repositorio de 179,9 GB, lo que refleja que buena parte de los tensores (expertos compartidos, routers, embeddings, lm_head, torre de vision y tabla PLE) se mantienen en bf16 byte a byte.

La relevancia de esta ficha es doble: por un lado documenta un caso de cuantizacion W4A16 calibrada con una imatrix recalculada sobre los pesos heretic; por otro, advierte de que se trata de un modelo abliterated, es decir, que acepta peticiones daninas con mucha mas frecuencia que el modelo original, y de que su evaluacion en vLLM esta pendiente segun la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (12 capas de atencion completa + capas de atencion lineal GDN), tabla n-gram (PLE) y cabeza MTP |
| Parametros totales | 179.999.981.459 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (int4 simetrico, grupo 128, pack-quantized) en expertos enrutados y proyecciones q/k/v/o de las 12 capas de atencion completa; resto en bf16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors con compressed-tensors (vLLM); tabla PLE en ficheros `model-ple-*.safetensors` separados |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer MoE con atencion hibrida: 12 capas usan atencion completa y el resto atencion lineal del tipo GDN (gated delta network, segun la nomenclatura de la model card). Incorpora una tabla n-gram de 102 GB (PLE) que se mantiene en RAM de host mediante el offload de CPU de vLLM, una cabeza MTP para decodificacion especulativa y una torre de vision, lo que indica capacidades multimodales. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion de este checkpoint concreto es la cuantizacion: los expertos enrutados (tensores por experto) y las proyecciones q/k/v/o de las 12 capas de atencion completa se cuantizan a int4 g128, eligiendo la escala de cada grupo para minimizar el error ponderado por la imatrix heretic (recalculada respecto a la del modelo original). El resto de tensores se copia en bf16 byte a byte desde el checkpoint heretic. Segun la model card, la abliteration de Heretic afecta solo a 26 tensores: los `down_proj` de expertos y expertos compartidos de las capas 31-35 y las proyecciones de salida de atencion (`o_proj` / `out_proj` de atencion lineal) de las capas 32-47. La tabla PLE y la cabeza MTP son byte identicas al Qwen3.8-Flash-Next original en los 128 shards comparados.

## Capacidades

- Generacion de texto y razonamiento multi-turno, heredados del modelo base Qwen3.8-Flash-Next.
- Capacidades de codigo y matematicas, segun el proposito declarado de la calibracion ("calibrated for coding and agent use").
- Vision: el checkpoint conserva la torre de vision en bf16, por lo que mantiene las capacidades multimodales del modelo base.
- Tool calling / function calling: no se documenta explicitamente en la model card, aunque el modelo base Qwen3.8-Flash-Next lo soporta por familia.
- Agentes y razonamiento multi-paso: la calibracion esta orientada a uso agéntico y la cabeza MTP permite decodificacion especulativa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Servible con vLLM, incluyendo expert parallel y offload de la tabla PLE a RAM de host.

## Casos de uso

- Servicio de inferencia a gran escala con vLLM: el formato compressed-tensors W4A16 permite cargar el modelo en vLLM con `--enable-expert-parallel` en configuraciones de tensor parallelism, reduciendo el peso de los expertos enrutados frente al checkpoint bf16.
- Generacion de codigo en pipelines de CI/CD: la calibracion esta declarada para uso en coding, de modo que el modelo puede integrarse en herramientas de autocompletado, revision de parches o generacion de tests dentro de un flujo automatizado.
- Agentes autonomos multi-paso: la cabeza MTP y la arquitectura MoE permiten decodificacion especulativa y un coste por token menor en tareas de planificacion y ejecucion de herramientas.
- Procesamiento de documentos con vision: la torre de vision en bf16 permite tareas de OCR, extraccion de tablas o comprension de capturas dentro de un pipeline multimodal.
- Investigacion sobre abliteration y alineacion: al ser un modelo decensurado con solo 26 tensores modificados respecto al original, sirve para estudiar el efecto de la abliteration sobre el comportamiento y la calidad.
- Evaluacion de tecnicas de cuantizacion: la imatrix recalculada sobre los pesos heretic permite comparar el impacto de calibradores distintos en un mismo conjunto de pesos.
- Despliegue en clústeres con GPU de 80 GB: al mantener la tabla PLE en RAM de host mediante el offload de vLLM, se reduce la VRAM necesaria para el servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion en vLLM esta pendiente ("Evaluation pending: vLLM was not available on the build machine") y remite al repositorio GGUF del mismo autor para las cifras medidas de KL y de refusal sobre los mismos pesos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta en la informacion proporcionada. El repositorio ocupa 179,9 GB, pero parte de ese peso (tabla PLE de 102 GB) puede residir en RAM de host mediante el offload de vLLM.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del checkpoint, el despliegue realista requiere multiples GPU de 80 GB (A100, H100) con tensor parallelism y expert parallel.
- Cabe en GPU consumer: no disponible; por el volumen de pesos y la necesidad de expert parallel, no es un modelo apto para GPU consumer de 24 GB.
- Opciones de despliegue: vLLM es el runtime objetivo declarado (formato compressed-tensors W4A16). No se documentan otras opciones en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| darrellbest/Qwen3.8-Flash-Next-heretic-Magma-W4A16 | 179.999.981.459 | no disponible | W4A16 (int4 g128) | qwen-community-1.0 | Hugging Face, 0 descargas |
| trohrbaugh/Qwen3.8-Flash-Next-heretic-2 (modelo base) | no disponible | no disponible | bf16 | qwen-community-1.0 | Hugging Face |
| VnimanieAI/Qwen3.8-Flash-Next-W4A16 | no disponible | no disponible | W4A16, mismo tensor set y `quantization_config` | no disponible | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (modelo original) | no disponible | no disponible | bf16 | qwen-community-1.0 | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- Modelo abliterated: la model card advierte de que los modelos abliterated cumplen peticiones daninas con mucha mas frecuencia que el original; la responsabilidad de uso recae en el usuario.
- Cuantizacion no oficial: no esta afiliada ni respaldada por Qwen, Alibaba ni los autores de Heretic.
- Evaluacion pendiente: vLLM no estaba disponible en la maquina de construccion, por lo que no hay mediciones propias de calidad en este checkpoint; las cifras de KL y refusal del autor corresponden al repositorio GGUF.
- Licencia Qwen Community License 1.0: obliga a mantener el aviso; un producto con mas de 100 millones de usuarios activos mensuales o 20 millones de USD de ingresos mensuales debe mostrar el nombre del modelo; un negocio de Model-as-a-Service o AI Work Assistant requiere licencia separada de Qwen antes del uso comercial. El texto de `LICENSE` prevalece sobre el resumen de la model card.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados y longitud de contexto: no disponibles en la informacion proporcionada.
- Despliegue: requiere vLLM y, con tensor parallelism, `--enable-expert-parallel`; el ancho de 640 de la entrada del `down_proj` de los expertos se divide por debajo de un grupo por rank si no se activa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-W4A16
- Modelo base (abliterated): https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio de referencia de cuantizacion: https://huggingface.co/VnimanieAI/Qwen3.8-Flash-Next-W4A16
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
