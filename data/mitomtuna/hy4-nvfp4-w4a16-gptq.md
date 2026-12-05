# mitomtuna/Hy4-NVFP4-W4A16-GPTQ

## Resumen

Hy4-NVFP4-W4A16-GPTQ es una cuantización post-entrenamiento de tipo NVFP4 W4A16 del modelo base tencent/Hy4, publicada por el usuario mitomtuna. No se trata de un modelo original, sino de un derivado cuantizado que reduce el peso de los pesos a 4 bits (NVFP4) manteniendo las activaciones en 16 bits (W4A16), con el objetivo de hacer viable el despliegue de un modelo de gran tamano en hardware con memoria limitada. El repositorio ocupa 479,3 GB y contiene 88 shards de safetensors, con un total de 774.434.002.142 parámetros reales según los metadatos de safetensors.

El modelo base, tencent/Hy4, es un modelo de la familia Hunyuan desarrollado por Tencent, con arquitectura de mezcla de expertos (MoE) según se deduce del recetario de cuantización, que menciona "routed-expert shards" y "77 routed-expert blocks". La cuantización se realizó con la herramienta local-inference-lab/quant-toolkit mediante un proceso de dos etapas: una búsqueda de escalas por MSE ventaneado sobre los pesos y una resolución GPTQ con escalas de Hessiano sobre los shards de expertos enrutados.

La relevancia de esta ficha radica en que permite evaluar si esta cuantización concreta es adecuada para producción: el autor publica métricas de divergencia KL frente al profesor BF16, gates de aceptación y un informe de procedencia export_report.json. No obstante, la información disponible no incluye la model card del modelo base, por lo que muchos datos de arquitectura, contexto, idiomas y benchmarks del modelo original no están disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) del modelo base tencent/Hy4; detalles completos no disponibles |
| Parametros totales | 774.434.002.142 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos 4 bits, activaciones 16 bits), GPTQ con escalas de Hessiano, grupos de escala de 16 columnas |
| Idiomas soportados | no disponible (la calibración incluye inglés, chino y código) |
| Licencia | tencent-hy-1.0 (other) |
| Formato de pesos | safetensors (88 shards, ~447 GiB), con sidecars JSON por shard e index |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4 es un transformer de mezcla de expertos (MoE) según la terminología del recetario de cuantización, que distingue entre "routed-expert shards" y "passthrough tensors". No se dispone de detalles sobre el número de expertos, la dimensión del modelo, el número de capas ni la composición del dataset de entrenamiento original en la información proporcionada.

La cuantización se realizó en dos etapas con la herramienta local-inference-lab/quant-toolkit, bajo la identidad de ejecución hs_d20_mix. La etapa 1 construye una base de escalas por MSE ventaneado derivada únicamente de los pesos (sin activaciones), con escalas por experto. La etapa 2 aplica GPTQ con escalas de Hessiano (damp_frac = 0.20) sobre los shards de expertos enrutados, en grupos de escala de 16 columnas, manteniendo congeladas las escalas por experto de la base MSE. La calibración utilizó 1.048.576 tokens con plantilla de chat y 524.288 tokens en bruto (wikitext-2 en inglés, pool CJK en chino y fuentes de transformers/torch para código), en ventanas de 8.192 tokens, disjuntas de los conjuntos de evaluación. Las entradas de experto se capturaron del modelo BF16.

Los gates de aceptación reportados indican que las 59.136 matrices cuantizadas (los 77 bloques de expertos enrutados) presentan menor error de calibración que la base MSE, con un ratio de objetivo de calibración agrupado de 0,4982, un error relativo medio de dequantización de 0,0881 (máximo 0,0984) y una verificación byte a byte del roundtrip del cargador sobre 59.136 matrices empaquetadas más 2.556 tensores de paso directo, sin discrepancias.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base tencent/Hy4, si bien no se detallan en la información disponible.
- Capacidades multimodales: la etiqueta hy_v4_vl sugiere soporte de visión-lenguaje, pero no se confirma en la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: la calibración incluye un subconjunto "agentic", lo que sugiere uso en escenarios de agente, pero no se detalla la capacidad nativa.
- Capacidades multilingües: la calibración cubre inglés, chino y código; no se especifica la lista completa de idiomas soportados.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Despliegue de un modelo de 774.000 millones de parámetros en clústeres de 8 GPU: la cuantización NVFP4 W4A16 reduce el peso de los pesos a 4 bits, lo que permite cargar los ~447 GiB de shards en 8× NVIDIA RTX PRO 6000 Blackwell con TP8+CP8, un escenario validado por el autor con el runtime FLARE.
- Inferencia de chat multi-turno en producción: el autor reporta una mejora del 10,0 % en divergencia KL en el pool de chat frente a la base MSE, lo que indica que la etapa GPTQ preserva mejor el comportamiento conversacional y hace adecuada esta cuantización para asistentes conversacionales.
- Razonamiento agéntico: el subconjunto agentic de calibración mejora un 8,3 % en KL, por lo que el modelo cuantizado es apto para pipelines de agentes con múltiples pasos y llamadas a herramientas, siempre que se valide el soporte de tool calling en el modelo base.
- Generación de código en pipelines de CI/CD: el subconjunto de código mejora un 2,0 % en KL, lo que respalda su uso en tareas de generación y revisión de código donde el modelo base tenga capacidad demostrada.
- Procesamiento de documentación en chino: el pool de chat en chino mejora un 12,8 % en KL, lo que lo hace adecuado para atención al cliente y análisis documental en ese idioma, con la cautela de que el pool raw en chino empeora un 16,1 %.
- Investigación en cuantización de modelos MoE: el repositorio incluye export_report.json con la procedencia completa (productor, método de escala, damp, tamano de grupo, bloques reemplazados), lo que lo convierte en un caso de estudio reproducible para evaluar técnicas GPTQ-hscale sobre expertos enrutados.
- Evaluación comparativa de precisión de cuantización: los sidecars por shard y las auditorías de CPU (un experto por bloque más un 10 % de expertos aleatorios con semilla) permiten reproducir la verificación de integridad y comparar el error de dequantización entre variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas internas de divergencia KL frente al profesor BF16 y gates de aceptación de la cuantización:

| Metrica | MSE base | q4 (este paquete) | Delta q4 vs base |
|---|---:|---:|---:|
| KL raw (40 ventanas / 327.677 tokens) | 0,51756 | 0,51609 | −0,3 % |
| KL raw inglés (12 ventanas) | 0,16530 | 0,17293 | +4,6 % |
| KL raw código (12 ventanas) | 1,45486 | 1,42539 | −2,0 % |
| KL raw chino (16 ventanas) | 0,07878 | 0,09149 | +16,1 % |
| KL chat (24 ventanas / 196.605 tokens) | 0,75171 | 0,67656 | −10,0 % |
| KL chat agentic (8 ventanas) | 0,81182 | 0,74470 | −8,3 % |
| KL chat chino (8 ventanas) | 0,56518 | 0,49276 | −12,8 % |
| KL chat general (8 ventanas) | 0,87813 | 0,79222 | −9,8 % |

Otras métricas reportadas: ratio de objetivo de calibración agrupado de 0,4982, error relativo medio de dequantización de 0,0881 (máximo 0,0984) sobre 59.136 matrices, y hash determinista del paquete 378f1e5903a9aff0de0e70a1a0fde35b26fa9ef02dc60f9f42faec017c988ae9.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 479,3 GB y los shards de pesos suman ~447 GiB; con cuantización NVFP4 W4A16 se requiere un mínimo de ~450 GB de memoria agregada para cargar los pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: el autor valida el despliegue en 8× NVIDIA RTX PRO 6000 Blackwell (SM120) con paralelismo de tensor y de contexto (TP8+CP8, world size 8). No se reportan pruebas en A100, H100 u otras GPU.
- ¿Cabe en GPU consumer? No: un modelo de 774.000 millones de parámetros cuantizado a 4 bits no cabe en una sola GPU consumer; se requiere un clúster multi-GPU.
- Opciones de despliegue: el autor valida el runtime FLARE (fork tunamitom/flare-local-inference, rama hy4, commit 1ca86cd2) con FlashInfer (fork tunamitom/flashinfer, rama hy4, commit 1c28e3107). No se publica imagen de contenedor ni Dockerfile de Hy4; la reproducción debe hacerse desde el código fuente con los commits fijados. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-NVFP4-W4A16-GPTQ (este) | 774.434.002.142 | no disponible | NVFP4 W4A16 GPTQ | tencent-hy-1.0 | Hugging Face, 211 descargas |
| tencent/Hy4 (base BF16) | no disponible en esta ficha | no disponible | BF16 | tencent-hy-1.0 | Hugging Face |
| Base MSE (referencia interna de cuantizacion) | 774.434.002.142 | no disponible | NVFP4 W4A16 (MSE) | tencent-hy-1.0 | No publicada como repositorio independiente |

No se dispone de información sobre otros modelos comparables de la misma categoría (mismo tamano o misma tarea) en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo es un derivado cuantizado, no el modelo original: todos los créditos de arquitectura y pesos corresponden a Tencent, y el autor pide citar también el repositorio tencent/Hy4.
- La cuantización introduce pérdida de precisión: el error relativo medio de dequantización es de 0,0881, con un máximo de 0,0984, y la divergencia KL absoluta es elevada en ambos brazos (NLL del profesor BF16 de 2,668 en las ventanas raw), lo que el autor atribuye a una propiedad del checkpoint y no a una regresión de la cuantización.
- El pool raw en chino empeora un 16,1 % en KL y el de inglés un 4,6 %, por lo que el uso en esos idiomas sobre texto sin plantilla de chat requiere validación adicional.
- La licencia tencent-hy-1.0 es de tipo "other"; deben revisarse las restricciones de uso comercial en el enlace de licencia del repositorio base antes de desplegar en producción.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni limitaciones de contexto o idioma del modelo base en la documentación proporcionada.
- El despliegue validado requiere 8 GPU Blackwell y un runtime construido desde código fuente con commits fijados; no hay imagen de contenedor publicada, lo que incrementa la complejidad de reproducción.
- El repositorio tiene 211 descargas y 1 like, lo que indica una validación comunitaria muy limitada.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, por lo que no es posible comparar el rendimiento de tareas con otros modelos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mitomtuna/Hy4-NVFP4-W4A16-GPTQ
- Modelo base: https://huggingface.co/tencent/Hy4
- Licencia del modelo base: https://huggingface.co/tencent/Hy4/blob/main/LICENSE
- Toolkit de cuantización: https://github.com/local-inference-lab/quant-toolkit
- Runtime FLARE (fork): https://github.com/tunamitom/flare-local-inference/tree/hy4
- FlashInfer (fork): https://github.com/tunamitom/flashinfer/tree/hy4
