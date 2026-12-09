# kaitchup/Qwen4-35B-A3B-chimachima-kaiPTQ

## Resumen

Qwen4-35B-A3B-chimachima-kaiPTQ es una coleccion de checkpoints cuantizados en baja precision del modelo Qwen4-35B-A3B, desarrollada por kaitchup para su motor de inferencia kaiLLM. El modelo base es un transformer MoE (mixture of experts) de Qwen, del que este repositorio ofrece cuatro variantes (IQ2_XXS, IQ2_XS, Q2_K_S y Q3_K_S) que comprimen el modelo para que quepa en GPU de consumo, manteniendo la mayor fidelidad posible respecto al BF16 original.

La innovacion principal es el esquema de cuantizacion kaiPTQ: los expertos enrutados usan codigos trellis con pequenos compensadores BF16, mientras que las capas densas emplean formatos GGUF de precision mixta ajustados de extremo a extremo contra BF16. La tabla de embeddings de tokens se mantiene sin cuantizar en BF16 (1,02 GB). Ademas, el modelo base incorpora un encoder de vision, un drafter MTP para decodificacion especulativa y una tabla n-gram por capa (Engram) que se distribuye por separado.

Es relevante porque permite ejecutar un MoE de gran tamano con capacidades multimodales y de razonamiento en hardware asequible: la variante mas agresiva ocupa solo 7,98 GB en GPU, con una caida de calidad medida y acotada respecto al BF16. El repositorio incluye evaluacion held-out con metricas KL@10 y EAR@10 frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con encoder de vision y drafter MTP |
| Parametros totales | 11.067.358.336 (segun safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B (indicado en el nombre A3B) |
| Longitud de contexto | 262.144 tokens (usado en la evaluacion GPQA) |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, Q2_K_S, Q3_K_S (GGUF); encoder de vision en BF16; MTP en Q8_0 |
| Idiomas soportados | no disponible (la evaluacion menciona texto web en ingles y multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors como referencia del modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE): dispone de 35.000 millones de parametros nominales de los que solo activa aproximadamente 3.000 millones por token, lo que reduce el coste computacional de inferencia. Incorpora un encoder de vision (mmproj, 0,90 GB en BF16), lo que le confiere capacidades multimodales, y un drafter MTP (multi-token prediction) que habilita decodificacion especulativa para acelerar la generacion. Tambien incluye una tabla n-gram compartida por capa (Engram) que se distribuye como archivo externo.

Sobre el entrenamiento del modelo base no se proporciona informacion detallada en la documentacion disponible (numero de tokens, composicion del dataset, uso de RLHF/DPO). Lo que si se documenta es el proceso de cuantizacion post-entrenamiento (PTQ) de kaitchup: los expertos enrutados se comprimen con codigos trellis kaiPTQ mas compensadores BF16 de baja precision, las capas densas usan formatos GGUF mixtos optimizados end-to-end contra el modelo BF16, y la tabla de embeddings se preserva en BF16. Los checkpoints se actualizaron con una asignacion de bits mejorada.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso, con modo de razonamiento configurable (la evaluacion usa "xhigh reasoning effort").
- Razonamiento cientifico y de dominio experto (evaluado en GPQA Diamond).
- Generacion de codigo, incluida generacion de codigo para voxels 3D (benchmark voxel-dev) y codificacion agentica.
- Matematicas e instrucciones complejas (incluidas en el conjunto de evaluacion hc2).
- Capacidades multimodales a traves del encoder de vision incluido como archivo separado.
- Decodificacion especulativa mediante el drafter MTP incluido (compatible con llama.cpp y kaiLLM).
- Soporte multilingue parcial (la evaluacion incluye texto web multilingue, aunque no se detallan los idiomas).
- Compatibilidad con endpoints (tag endpoints_compatible) y uso conversacional.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento cientifico en local: la variante Q3_K_S alcanza un 89,6 % en GPQA Diamond, por lo que puede usarse para asistir en preguntas de nivel experto en fisica, quimica y biologia sobre hardware de consumo.
- Generacion de codigo en estaciones de trabajo: con 7,98 GB en GPU (IQ2_XXS) el modelo cabe en una RTX 4090 y permite autocompletado y generacion de funciones en editores, con la ventaja de mantener contexto largo de hasta 262.144 tokens.
- Agentes de codificacion multi-paso: la evaluacion hc2-L mide razonamiento duro y codificacion agentica; el modelo es adecuado para tareas que requieren planificacion y varias llamadas encadenadas.
- Analisis de documentos largos: la ventana de 262.144 tokens permite procesar manuales, informes o bases de codigo extensas en una sola pasada.
- Asistente conversacional con vision: gracias al encoder mmproj se pueden construir asistentes que respondan sobre imagenes (capturas, diagramas) ademas de texto.
- Prototipado e investigacion en cuantizacion: los checkpoints y las metricas KL@10/EAR@10 publicadas sirven para estudiar el impacto de la baja precision en modelos MoE.
- Despliegue en entornos con VRAM limitada: las variantes IQ2 permiten servir el modelo en GPUs de 8-12 GB, util para demos y pruebas de concepto.

## Benchmarks y rendimiento

Evaluacion held-out frente a BF16 (KL@10 menor es mejor; EAR@10 mayor es mejor). GPQA Diamond en porcentaje.

| Checkpoint | On-GPU GB | hc2 KL@10 | hc2 EAR@10 | hc2-L EAR@10 | voxel-dev EAR@10 | GPQA Diamond |
|---|---:|---:|---:|---:|---:|---:|
| chimachima IQ2_XXS | 7,98 | 0,1991 | 85,74 % | 85,02 % | 87,63 % | 81,1 |
| chimachima IQ2_XS | 9,98 | 0,1437 | 88,28 % | 87,66 % | 90,53 % | 83,3 |
| chimachima Q2_K_S | 11,98 | 0,1081 | 90,21 % | 89,47 % | 92,49 % | 85,6 |
| chimachima Q3_K_S | 15,98 | 0,0753 | 92,20 % | 91,75 % | 94,73 % | 89,6 |
| dondon IQ2_XXS | 7,99 | 0,3170 | 81,15 % | 80,73 % | 85,18 % | 73,2 |
| dondon Q3_K_S | 15,99 | 0,0942 | 90,76 % | 90,12 % | 93,88 % | 87,6 |
| unsloth UD-IQ2_XXS | 11,09 | 0,2524 | 84,69 % | 84,06 % | 90,11 % | 83,8 |
| unsloth UD-Q4_K_XL | 23,83 | 0,0684 | 93,37 % | 92,82 % | 95,79 % | 88,9 |
| ISTA-DASLab GSQ-RCO-IQ3_S | 15,11 | 0,1440 | 89,76 % | 89,01 % | 93,60 % | 88,4 |
| Qwen4-35B-A3B BF16 | 69,11 | — | — | — | — | 87,4 |

## Requisitos de hardware

- VRAM estimada en GPU (excluyendo tabla Engram y MTP): 7,98 GB (IQ2_XXS), 9,98 GB (IQ2_XS), 11,98 GB (Q2_K_S) y 15,98 GB (Q3_K_S). El archivo descargable incluye ademas 1,02 GB de embeddings BF16.
- La tabla Engram debe descargarse aparte: 11,52 GB (IQ4_NL), 15,36 GB (Q5_1), 21,76 GB (Q8_0) o 40,96 GB (BF16), y se pasa via KAILLM_QWEN4_PLE o --ple.
- GPU recomendadas: RTX 4090 (24 GB) para cualquier variante; RTX 4080/4070 Ti (16 GB) para Q3_K_S; GPUs de 12 GB para Q2_K_S; GPUs de 8-10 GB para IQ2_XXS e IQ2_XS. Para BF16 completo se necesitan ~69 GB, es decir, A100/H100 de 80 GB.
- Opciones de despliegue: kaiLLM (motor nativo de estos checkpoints), llama.cpp (para el MTP en Q8_0 y para los checkpoints dondon del mismo autor), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada. La decodificacion especulativa via MTP puede reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| chimachima kaiPTQ (este) | 35B MoE / 3B activos | 262.144 | Apache 2.0 | GGUF (kaiLLM) | Mejor relacion calidad/tamano segun la tabla del autor |
| dondon GGUF (kaitchup) | 35B MoE / 3B activos | 262.144 | Apache 2.0 | GGUF (llama.cpp nativo) | Misma base, compatible con llama.cpp; peor KL/EAR a igual tamano |
| unsloth UD-* | 35B MoE / 3B activos | 262.144 | Apache 2.0 | GGUF | IQ2_XXS ocupa 11,09 GB frente a 7,98 GB de chimachima |
| ISTA-DASLab GSQ-RCO | 35B MoE / 3B activos | 262.144 | Apache 2.0 | GGUF | IQ3_S con 15,11 GB; peor EAR que chimachima Q3_K_S |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad medible: incluso la mejor variante (Q3_K_S) baja de 87,4 % a 89,6 % en GPQA respecto a BF16, pero las variantes IQ2 se alejan mas (81,1 % en IQ2_XXS).
- Los checkpoints estan pensados para kaiLLM; para llama.cpp nativo el autor remite a la variante dondon.
- El encoder de vision, el drafter MTP y la tabla Engram se distribuyen como archivos separados y deben descargarse y configurarse manualmente; omitirlos degrada capacidades.
- La tabla Engram es grande (hasta 40,96 GB en BF16) y no esta incluida en los tamanos anunciados, lo que puede desbordar la VRAM prevista.
- No se detalla la lista de idiomas soportados ni sesgos conocidos del modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- Las cifras de evaluacion son del propio autor y este recomienda probar el modelo antes de confiar en ellas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kaitchup/Qwen4-35B-A3B-chimachima-kaiPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante dondon para llama.cpp: https://huggingface.co/kaitchup/Qwen4-35B-A3B-dondon-GGUF
- Tabla Engram (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/engram
- Motor kaiLLM: https://github.com/the-kaitchup/kaiLLM
- Newsletter del autor: https://kaitchup.substack.com/subscribe
- Apoyo al autor: https://buymeacoffee.com/kaitchup
- Papers citados: arXiv:2505.22988 y arXiv:2406.11235
