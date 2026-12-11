# hletrd/Qwen3.5-9B-Tensix-BFP4

## Resumen

Qwen3.5-9B-Tensix-BFP4 es una cuantización del modelo base Qwen/Qwen3.5-9B realizada por hletrd (Xylolabs) para su ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo conserva la arquitectura y capacidades del Qwen3.5-9B original, pero sus pesos de atención, DeltaNet y MLP se almacenan en formato block-floating-point bfloat4_b (BFP4), mientras que el resto de tensores permanecen en bf16 o float32. El objetivo es reducir el espacio en DRAM de los NPU Tensix y habilitar la inferencia local en hardware no-GPU.

El modelo base Qwen3.5-9B es un transformer multimodal (pipeline image-text-to-text) desarrollado por el equipo Qwen, presentado en febrero de 2026 con el artículo "Qwen3.5: Towards Native Multimodal Agents". La cuantización BFP4 produce un error medio de KL de 0,03473 frente a BF16 sobre 16.312 posiciones de texto en inglés y coreano, lo que la sitúa dentro del límite de 1,5 veces la referencia Q4_K_M definido por el autor.

La relevancia de esta ficha radica en que es una de las pocas cuantizaciones publicadas específicamente para el formato de tiles de Tenstorrent, un ecosistema emergente de NPUs de código abierto. El repositorio incluye tanto los pesos en formato de rejilla estándar (bfp4/) como empaquetados en tiles Tensix (bfp4-packed/), y scripts de verificación que garantizan la equivalencia bit a bit salvo el signo del cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con módulos DeltaNet; detalles completos de la arquitectura del base no disponibles en la información proporcionada |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) sobre atención, DeltaNet y MLP; resto en bf16/float32 |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (carpetas bfp4/, bfp4-packed/, bfp8/, bfp8-packed/) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer multimodal con módulos DeltaNet integrados, según se deduce de la model card, que menciona explícitamente la cuantización de "Attention, DeltaNet and MLP". El pipeline declarado es image-text-to-text, lo que confirma capacidad de entrada de imágenes además de texto. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica de esta ficha no está en el entrenamiento sino en la cuantización: se aplica block-floating-point con formato bfloat4_b (BFP4) y bfloat8_b (BFP8) sobre los tensores de atención, DeltaNet y MLP, dejando el resto en bf16 o float32. El autor reporta un error medio de KL de 0,03473 para BFP4 y 0,00074 para BFP8 frente a BF16, medido sobre 16.312 posiciones de WikiText-2 y Wikipedia en coreano, tanto en texto plano como con plantilla de chat. Los pesos empaquetados en tiles Tensix son idénticos a los de la rejilla salvo el signo del cero (-0.0 se carga como +0.0).

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del Qwen3.5-9B.
- Procesamiento de imágenes y texto combinados (pipeline image-text-to-text).
- Generación de código y matemáticas (capacidades típicas del base, no verificadas explícitamente en la información disponible).
- Soporte de plantilla de chat (chat template) para conversaciones multi-turno.
- Capacidades multilingües: la evaluación KL incluye inglés y coreano; el conjunto completo de idiomas no está disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Ejecución sobre NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal y ttnn.

## Casos de uso

- Inferencia local en NPUs Tenstorrent: el modelo está empaquetado para cargarse directamente en Wormhole o Blackhole mediante tt-metal v0.81.1, lo que permite desplegar un modelo de 9,6 mil millones de parámetros en hardware Tensix sin GPU.
- Prototipado de agentes multimodales en entornos de borde: al aceptar image-text-to-text, puede integrarse en pipelines que reciben capturas o documentos escaneados y generan respuestas textuales, ejecutándose en una NPU de bajo consumo.
- Investigación en cuantización block-floating-point: los scripts pack_tensix.py y verify_grid.py permiten reproducir la conversión y verificar la equivalencia tensor a tensor, útil para estudiar el impacto de BFP4 frente a BFP8 en la precisión.
- Evaluación de calidad de cuantización: el error medio de KL reportado (0,03473 para BFP4) sirve como referencia para comparar otras técnicas de cuantización sobre el mismo base.
- Despliegue en clústeres Tensix: la versión empaquetada (bfp4-packed/) reduce el tamaño de 7,962 GB a 9,374 GB en disco pero simplifica la carga en tiles, adecuada para servir el modelo en múltiples dispositivos Tensix.
- Sustitución de GPU en laboratorios con hardware Tenstorrent: permite ejecutar un modelo multimodal de 9B en infraestructura ya existente basada en Tensix, sin necesidad de adquirir GPUs NVIDIA.
- Fine-tuning o adaptación posterior sobre el base: al estar bajo Apache 2.0, los pesos cuantizados pueden servir como punto de partida para experimentos de adaptación en hardware Tensix.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 | Referencia |
|---|---|---|---|
| Error medio de KL vs BF16 | 0,03473 | 0,00074 | límite 1,5x Q4_K_M |
| Posiciones evaluadas | 16.312 | 16.312 | WikiText-2 test + Wikipedia coreano |
| Tamano empaquetado (GB) | 7,962 (rejilla) / 9,374 (tiles) | 11,422 (rejilla) / 12,833 (tiles) | — |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor remite a BENCHMARKS.md para la comparación completa con rivales, pero su contenido no está incluido en la información proporcionada.

## Requisitos de hardware

- VRAM/DRAM: el modelo BFP4 en rejilla ocupa 7,962 GB empaquetado y 9,374 GB en tiles Tensix; BFP8 ocupa 11,422 GB y 12,833 GB respectivamente. El repo completo pesa 46,4 GB por incluir todas las variantes.
- GPU: no está pensado para GPU; el destino es Tenstorrent Tensix (Wormhole, Blackhole). La model card muestra un ejemplo con transformers y device_map="auto" en bfloat16, lo que implicaría ~19 GB en memoria para el base sin cuantizar.
- Consumer GPU: no aplica directamente; para GPU convencional habría que usar el base Qwen3.5-9B con otras cuantizaciones (no incluidas en este repo).
- Despliegue: tt-metal v0.81.1 y ttnn para Tensix; transformers para carga en CPU/GPU; tensix-runner 1cd8d64 o posterior para los pesos empaquetados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-9B-Tensix-BFP4 | 9,65B | no disponible | BFP4 / BFP8 | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen3.5-9B (base) | 9,65B | no disponible | bf16 | Apache 2.0 | GPU/CPU |
| Qwen3.5-9B-Tenstorrent-Tensix (repo original) | 9,65B | no disponible | BFP4 / BFP8 | Apache 2.0 | Tenstorrent Tensix |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de la misma categoría. La comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- El error de cuantización BFP4 (KL 0,03473) es sustancialmente mayor que el de BFP8 (0,00074); para tareas sensibles a la precisión conviene usar BFP8.
- El modelo está diseñado para hardware Tenstorrent; su uso en GPU o CPU requiere el base Qwen3.5-9B sin cuantizar o adaptar los pesos.
- Los pesos empaquetados en tiles solo cargan con tensix-runner 1cd8d64 o posterior; versiones anteriores pueden fallar.
- La evaluación de calidad se limita a inglés y coreano; el comportamiento en otros idiomas no está verificado.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de fidelidad factual en esta cuantización.
- Sesgos conocidos del base no documentados en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a LICENSE y NOTICE para los cambios introducidos.
- El repositorio tiene 196 descargas y 0 likes, lo que indica poca validación comunitaria hasta la fecha.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repo original Tensix: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix
- Código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- BENCHMARKS.md: https://huggingface.co/hletrd/Qwen3.5-9B-Tensix-BFP4/blob/main/BENCHMARKS.md
