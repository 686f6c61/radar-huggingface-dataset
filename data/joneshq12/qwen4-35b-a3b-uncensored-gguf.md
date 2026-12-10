# Joneshq12/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una cuantización y modificación del modelo multimodal Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por Alibaba Qwen. La modificación, atribuida a AtomicChat y redistribuida por el usuario Joneshq12, aplica una técnica de "abliteration" para eliminar los mecanismos de rechazo del modelo original, dando como resultado un modelo que responde a instrucciones que el original declinaría. Se distribuye principalmente en formato GGUF para su uso con llama.cpp y Atomic Chat, con variantes que van desde aproximadamente 23 GB hasta 60 GB según la cuantización.

El modelo base es un MoE con 35B parámetros totales y 3B activos por token, y pipeline image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto. La ficha oficial no detalla la longitud de contexto, la composición del dataset ni los resultados de benchmarks del modelo base. La relevancia de esta versión radica en su orientación a despliegue local sin filtros de contenido, un nicho con demanda entre investigadores que estudian comportamiento de modelos y desarrolladores que necesitan control total sobre las respuestas.

La información disponible es limitada: la model card se centra en instrucciones de descarga, cuantizaciones y resultados de un test de rechazos, sin especificaciones técnicas completas del modelo base. Esta ficha refleja únicamente los datos verificables proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, transformer; detalles no disponibles |
| Parametros totales | 35B (según nombre del modelo); el campo safetensors del repo indica 26.817.024, dato no coherente con el nombre |
| Parametros activos | 3B (según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; además BF16, FP8 y NVFP4 en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors (BF16, FP8, NVFP4) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos, con pipeline multimodal image-text-to-text. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de alineación (RLHF/DPO) del modelo original en la información proporcionada.

La modificación "Uncensored" se aplica mediante una técnica de abliteration, que según la model card elimina los rechazos del modelo original. La versión 1.8 se distribuye como LoRA aplicable sobre el BF16 original y como safetensors fusionados en BF16, FP8 y NVFP4. Existe además un build 1.5 "projected per-layer" con adaptador en la carpeta recompute. Las GGUFs emplean cuantización con imatrix y una tabla n-gram separada: el shard 2 contiene únicamente el tensor de lookup `per_layer_token_embd.weight`, y el resto de tensores están en el shard 1 y posteriores. Según la model card, en sus pruebas el Qwen original rechazó 19 de 20 prompts dañinos, mientras que AD-IQ4_XS no rechazó ninguno de ellos ni de 20 prompts seguros.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text (entrada de imagen y texto).
- Respuesta a instrucciones sin mecanismos de rechazo tras la abliteration.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking: no disponible.
- Despliegue local mediante llama.cpp y Atomic Chat.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar el comportamiento del modelo original frente a la versión abliterated en conjuntos de prompts dañinos y benignos, usando los resultados publicados como referencia metodológica.
- Despliegue local en estaciones de trabajo: las cuantizaciones IQ2_XXS e IQ3_S permiten ejecutar el modelo en equipos con VRAM limitada mediante llama.cpp, partiendo los shards en una misma carpeta.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede emplearse para extraer y describir contenido de imágenes combinado con texto en pipelines locales.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o material editorial donde el modelo base rechazaría temáticas sensibles.
- Evaluación de cuantizaciones: el repo ofrece un espectro de IQ2 a Q8_0 y builds alternativos (1.5 y 1.8), útil para medir la degradación de calidad según bits por peso.
- Integración en aplicaciones de chat local: Atomic Chat proporciona una vía de ejecución directa, y llama.cpp permite integrarlo en herramientas propias.
- Uso vía API: la model card enlaza un endpoint en aimlapi.com para quienes no quieran desplegar localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de rechazo: el original rechazó 19/20 prompts dañinos; AD-IQ4_XS rechazó 0/20 dañinos y 0/20 seguros; el build 1.5 alcanza 0/50 dañinos y 0/50 benignos en OR-Bench, 1/128 rechazos en inglés a 512 tokens y 00STest.

## Requisitos de hardware

- VRAM estimada: el rango de ficheros indicado va de 23 GB a 60 GB según cuantización. IQ2_XXS e IQ3_S se sitúan en el extremo bajo; Q8_0 en el alto.
- El shard 2 contiene solo el tensor de lookup n-gram, por lo que debe descargarse junto al shard 1 en la misma carpeta.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño de fichero, las cuantizaciones bajas podrían caber en GPUs de consumo con 24 GB o más, y las altas requieren GPUs de datacenter (A100, H100) o configuraciones multi-GPU.
- Cabe en GPU de consumo: probablemente las cuantizaciones IQ2/IQ3 en tarjetas de 24 GB; no confirmado oficialmente.
- Opciones de despliegue: llama.cpp (abriendo el shard 1), Atomic Chat, y API externa vía aimlapi.com.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF, safetensors | Abliterated, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Con rechazos, multimodal |
| Otras variantes uncensored de Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables |

## Limitaciones y advertencias

- La abliteration elimina los rechazos, lo que implica que el modelo puede generar contenido dañino, ilegal o inseguro sin filtro; no es apto para aplicaciones orientadas al público sin moderación externa.
- Riesgo elevado de alucinación y de respuestas no veraces, no cuantificado en la información disponible.
- Los datos de parámetros son inconsistentes: el nombre indica 35B y 3B activos, pero el campo safetensors del repo registra 26.817.024; conviene verificar antes de planificar hardware.
- Longitud de contexto e idiomas no documentados; no se puede garantizar comportamiento multilingüe.
- El repo tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; es una redistribución de un trabajo de AtomicChat, no del autor original del modelo base.
- La licencia Apache 2.0 se hereda del modelo base, pero el uso comercial de una versión sin filtros conlleva responsabilidad legal sobre el contenido generado.
- La cuota de almacenamiento de la organización se agotó según la model card; algunos ficheros de mayor número de bits quedaron pendientes, por lo que la disponibilidad de cuantizaciones puede ser parcial.
- El shard 2 solo contiene el tensor de lookup n-gram; un uso incorrecto (abrir solo el shard 1 sin el 2) puede provocar fallos de carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Joneshq12/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo de AtomicChat (referencia): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Resultados de test: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter): https://x.com/atomic_chat_hq
- API: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
