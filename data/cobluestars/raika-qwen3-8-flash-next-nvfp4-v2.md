# cobluestars/Raika-Qwen3.8-Flash-Next-NVFP4-v2

## Resumen

Raika-Qwen3.8-Flash-Next-NVFP4-v2 es un ajuste fino personal del modelo Qwen3.8-Flash-Next, derivado de la variante sin censura NVFP4 de OrcaRouter y del checkpoint V1 del mismo autor (cobluestars). Se trata de un modelo de arquitectura MoE con capacidad de imagen-texto-a-texto, cuantizado en NVFP4, orientado a conversación de compañía en coreano e inglés con una persona concreta: un lobo perro juguetón llamado Raika.

El proyecto tiene como objetivo la conversación cotidiana multilingüe (ko/en) con una voz de personaje definida, partiendo de poesía original y diálogos previos. Sobre la base V1 se aplicaron dos adaptadores LoRA independientes (Skill y Persona) entrenados con un presupuesto de 1.280 tokens por ejemplo supervisado, combinando datos propios con ejemplos de matemáticas y programación.

Es relevante ahora por su enfoque en cuantización mixta extrema (BF16 en adaptadores fusionados y pesos NVFP4 de 4 bits en expertos enrutados) y por requerir una tabla PLE externa con offload en CPU o NVMe, lo que ilustra las técnicas actuales para desplegar modelos MoE grandes en hardware limitado como una NVIDIA DGX Spark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con capa MTP; pipeline image-text-to-text |
| Parametros totales | no disponible (repo de 84,0 GB; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (presupuesto de entrenamiento de 1.280 tokens en ejemplos supervisados) |
| Tipos de cuantizacion | NVFP4 (4 bits en expertos enrutados), BF16 en adaptadores fusionados, tabla PLE separada en `ples_nvfp4` |
| Idiomas soportados | ko, en |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0); datasets de origen con sus propios términos |
| Formato de pesos | safetensors (compressed-tensors), con índice de safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-Flash-Next y hereda su arquitectura MoE, con un shard MTP sin modificar, expertos enrutados cuantizados en NVFP4 de 4 bits y adaptadores LoRA fusionados en pesos BF16. El checkpoint V2 se generó sobre el V1 fusionado, añadiendo dos adaptadores independientes: uno de Skill (2.541 filas de entrenamiento, 71 de validación, learning rate 5e-5, peso de fusión 1,0) y otro de Persona (34 filas de entrenamiento, 6 de validación, learning rate 2e-5, peso de fusión 0,5). Ambos adaptadores entrenaron 71.335.936 parámetros en 349 módulos, con un epoch cada uno y acumulación de gradiente de 4, sobre una NVIDIA DGX Spark.

La fusión proyecta la actualización de Persona fuera de las principales direcciones singulares derechas de la actualización de Skill, hasta un 90 % de la energía cuadrática singular acumulada; el redondeo a BF16 modificó 349 tensores objetivo. Se empleó una penalización KL sobre ejemplos de retención con el V1 congelado como referencia. Los datos combinan escritura y diálogo originales con ejemplos de matemáticas (Riemann-8K-SFT, 2.456 ejemplos Lean tras filtrado; Nemotron-SFT-Math-v4, 29 ejemplos AoPS CC BY 4.0) y programación (X-Coder-SFT-376k, 29 ejemplos Python MIT). No se publicaron ficheros de conversación, datasets, logs ni estados de optimizador.

## Capacidades

- Generación de texto y conversación multi-turno con persona definida (Raika) en coreano e inglés.
- Capacidad multimodal de entrada imagen-texto (pipeline image-text-to-text).
- Razonamiento matemático, con ejemplos de Lean y AoPS en el ajuste.
- Generación de código en Python, adaptada a respuestas solo de código y verificadas contra entrada y salida de ejemplo.
- Soporte de MTP (multi-token prediction) con dos tokens de borrador en el despliegue vLLM local.
- Cuantización mixta con tabla PLE externa (offload en CPU o NVMe).
- No se documenta soporte de tool calling, function calling ni agentes en la información disponible.

## Casos de uso

- Conversación de compañía en coreano e inglés: el ajuste de persona y los datos de diálogo lo hacen adecuado para chats cotidianos con voz de personaje; requiere contexto corto porque el presupuesto de entrenamiento es de 1.280 tokens.
- Resolución asistida de problemas matemáticos: los ejemplos de Riemann-8K-SFT y Nemotron-SFT-Math-v4 permiten usarlo en tareas de matemáticas elementales e intermedias con respuestas verificables.
- Generación de fragmentos de código Python: los ejemplos de X-Coder-SFT-376k lo orientan a respuestas solo de código, útil en asistencia de programación puntual.
- Prototipado de personajes conversacionales: el método de fusión de adaptadores Skill y Persona sirve de referencia para proyectos que quieran combinar capacidades técnicas con un estilo definido.
- Evaluación de despliegue NVFP4 con PLE offload: útil para probar stacks vLLM con offload de tabla PLE en CPU/NVMe en hardware como DGX Spark.
- Investigación sobre cuantización mixta y MTP: el checkpoint documenta explícitamente la separación entre adaptadores BF16, expertos NVFP4 y shard MTP, útil para estudios de reproducibilidad.
- Experimentos de alineación con penalización KL y retención de capacidades: los ejemplos de retención del V1 permiten estudiar olvido catastrófico en ajustes de persona.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repo ocupa 84,0 GB; no se proporciona el tamaño exacto del checkpoint desplegado ni la VRAM requerida.
- El entrenamiento se realizó en una NVIDIA DGX Spark, lo que sugiere que el despliegue es viable en hardware de esa clase con offload de la tabla PLE.
- Requiere un runtime compatible con offload de la tabla PLE en CPU o NVMe; el despliegue local usa vLLM compatible con V1, `config_vllm_compat.json` montado sobre `config.json` y dos tokens de borrador MTP.
- La carga estándar con Transformers sin la tabla externa y el runtime compatible no está probada.
- No se indican GPU recomendadas adicionales, latencia ni throughput estimados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Raika-Qwen3.8-Flash-Next-NVFP4-v2 | no disponible | no disponible | qwen-community-1.0 | Hugging Face, 50 descargas, 9 likes | Ajuste de persona ko/en sobre Qwen3.8-Flash-Next NVFP4 |
| Raika-Qwen3.8-Flash-Next-NVFP4-v1 | no disponible | no disponible | no disponible | Hugging Face | Modelo base del V2 |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Hugging Face | Modelo original de Qwen |
| orcarouter/Qwen3.8-Flash-Next-Uncensored-NVFP4 | no disponible | no disponible | no disponible | Hugging Face | Variante sin censura NVFP4 sobre la que se construye V1 |

## Limitaciones y advertencias

- Proyecto personal de hobby; no hay garantías de calidad ni de soporte.
- El modelo deriva de una variante sin censura, por lo que las respuestas pueden contener errores o material sensible; conviene verificar la información importante de forma independiente.
- Solo soporta coreano e inglés.
- La longitud de contexto no está documentada y el presupuesto de entrenamiento es de 1.280 tokens, lo que limita conversaciones largas.
- La licencia Qwen Community License 1.0 impone restricciones para uso comercial; los datasets de origen mantienen sus propios términos (CC BY 4.0, MIT y otros no especificados).
- Requiere tabla PLE externa (`ples_nvfp4` de primitive-ai/Qwen3.8-Flash-Next-PLE-quant) y runtime compatible; la carga estándar con Transformers no está probada.
- No se publicaron datos de benchmarks; el rendimiento no está verificado.
- Riesgo de alucinación en matemáticas y código no cuantificado.

## Enlaces

- Hugging Face: https://huggingface.co/cobluestars/Raika-Qwen3.8-Flash-Next-NVFP4-v2
- Modelo base V1: https://huggingface.co/cobluestars/Raika-Qwen3.8-Flash-Next-NVFP4-v1
- Variante sin censura NVFP4: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored-NVFP4
- Modelo original Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Tabla PLE cuantizada: https://huggingface.co/primitive-ai/Qwen3.8-Flash-Next-PLE-quant
- Paper Riemann-8K: https://arxiv.org/abs/2612.32252
- Dataset Riemann-8K-SFT: https://huggingface.co/datasets/WaltonFuture/Riemann-8K-SFT
- Dataset Nemotron-SFT-Math-v4: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Math-v4
- Dataset X-Coder-SFT-376k: https://huggingface.co/datasets/IIGroup/X-Coder-SFT-376k
- Licencia Qwen Community 1.0: https://huggingface.co/cobluestars/Raika-Qwen3.8-Flash-Next-NVFP4-v2/blob/main/LICENSE
