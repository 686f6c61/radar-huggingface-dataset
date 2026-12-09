# kaitchup/Qwen4-35B-A3B-dondon-GGUF

## Resumen

Qwen4-35B-A3B-dondon-GGUF es una coleccion de cuantizaciones GGUF de baja precision del modelo Qwen4-35B-A3B, publicada por el usuario kaitchup bajo licencia Apache 2.0. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen, con 35.037.607.040 parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B). Esta version "dondon" aplica una asignacion de precision mixta por capa, optimizada extremo a extremo contra el modelo BF16, para reducir el peso en GPU hasta 7.99 GB sin perder demasiada fidelidad respecto al original.

La relevancia de esta publicacion es practica: permite ejecutar un MoE de 35B parametros en GPUs de consumo mediante llama.cpp o kaiLLM, con checkpoints que van desde IQ2_XXS (9.00 GB de archivo) hasta Q3_K_S (17.01 GB). El autor incluye evaluaciones held-out con metricas KL@10 y EAR@10 frente a BF16, ademas de resultados en GPQA Diamond, y compara sus checkpoints con alternativas de Unsloth e ISTA-DASLab.

El repositorio ocupa 100.9 GB e incluye tambien el encoder de vision (mmproj, 0.90 GB) y un drafter MTP (Q8_0) en archivos GGUF separados. La tabla Engram compartida no se duplica en este repo y debe descargarse por separado desde la carpeta de Unsloth. El modelo esta disenado para generacion de texto conversacional y soporta decodificacion especulativa mediante MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), modelo base Qwen4-35B-A3B |
| Parametros totales | 35.037.607.040 |
| Parametros activos | aproximadamente 3.000 millones (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, Q2_K_S, Q3_K_S (GGUF de precision mixta por capa) |
| Idiomas soportados | no disponible (la evaluacion menciona texto web en ingles y multilingue, sin listado cerrado) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp y kaiLLM); token_embd en BF16 sin cuantizar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos de 35B parametros totales y unos 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso equivalente. Esta version dondon no reentrena el modelo: aplica cuantizacion post-entrenamiento con asignacion de precision mixta por capa en formato GGML, donde cada capa recibe el tipo de cuantizacion que mejor encaja en su presupuesto de tamano. Las escalas y las capas densas se ajustan extremo a extremo contra el modelo BF16 de referencia, y el tensor `token_embd.weight` (1.02 GB) se mantiene en BF16 sin cuantizar, con posibilidad de offload a CPU mediante `-ot token_embd.weight=CPU` en llama.cpp.

El autor incluye ademas un drafter MTP construido a partir de la actualizacion `1207` de Qwen, que habilita decodificacion especulativa, y un encoder de vision separado (mmproj, 0.90 GB) que sugiere capacidades multimodales heredadas del modelo base. La tabla Engram por capa (n-gram compartido) no se duplica en este repositorio y debe descargarse aparte en la precision deseada (IQ4_NL 11.52 GB, Q5_1 15.36 GB, Q8_0 21.76 GB o BF16 40.96 GB) y pasarse mediante `--ple` o la variable `KAILLM_QWEN4_PLE`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Razonamiento de varios pasos y modo de razonamiento extendido (la evaluacion usa `xhigh` reasoning).
- Generacion de codigo, incluida generacion de codigo de voxels 3D (dataset `voxel-dev` en la evaluacion).
- Razonamiento matematico y cientifico (evaluado en GPQA Diamond).
- Capacidades multimodales a traves del encoder de vision mmproj incluido como archivo separado.
- Decodificacion especulativa mediante drafter MTP (Q8_0), que acelera la inferencia.
- Soporte multilingue parcial (la evaluacion incluye texto web multilingue, sin listado cerrado de idiomas).
- Compatible con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp.

## Casos de uso

- Inferencia local en GPU de consumo: los checkpoints IQ2_XXS (7.99 GB en GPU) y IQ2_XS (9.99 GB) permiten ejecutar un MoE de 35B en tarjetas de 12-16 GB de VRAM, algo inviable con el modelo BF16 (69.11 GB en GPU).
- Asistente de codigo en estacion de trabajo: el checkpoint Q3_K_S (15.99 GB en GPU) mantiene un EAR@10 del 90.12% en tareas de razonamiento y codigo agentico (`hc2-L`), adecuado para autocompletado y generacion de funciones en un IDE local.
- Razonamiento cientifico yQA: con un 87.6% en GPQA Diamond en Q3_K_S, sirve para responder preguntas de nivel experto en dominios tecnicos donde no se puede enviar datos a la nube.
- Procesamiento de documentos con vision: el encoder mmproj permite tareas de imagen a texto (descripcion, extraccion de datos) combinando el checkpoint de texto con el encoder separado.
- Despliegue en servidores con VRAM limitada: mediante llama.cpp con offload del tensor `token_embd` a CPU y la tabla Engram externa, se puede servir el modelo en GPUs de 8-16 GB con latencia aceptable para chat.
- Generacion de codigo de voxels y contenido 3D: el checkpoint IQ2_XS alcanza un EAR@10 del 88.95% en `voxel-dev`, util para pipelines de generacion de geometria procedural.
- Experimentacion e investigacion en cuantizacion: los heatmaps de precision por capa y las metricas KL@10 permiten estudiar el impacto de la asignacion de bits en un MoE de gran tamano.

## Benchmarks y rendimiento

Resultados held-out publicados por el autor. KL@10 y EAR@10 miden la concordancia con BF16; GPQA Diamond con `198 × 2 = 396` muestras en kaiLLM.

| Checkpoint | On-GPU GB | hc2 KL@10 (menor mejor) | hc2 EAR@10 | hc2-L EAR@10 | voxel-dev EAR@10 | GPQA Diamond (%) |
|---|---:|---:|---:|---:|---:|---:|
| dondon IQ2_XXS | 7.99 | 0.3170 | 81.15% | 80.73% | 85.18% | 73.2 |
| dondon IQ2_XS | 9.99 | 0.2160 | 84.83% | 84.36% | 88.95% | 81.8 |
| dondon Q2_K_S | 11.98 | 0.1618 | 87.35% | 86.79% | 91.15% | 83.3 |
| dondon Q3_K_S | 15.99 | 0.0942 | 90.76% | 90.12% | 93.88% | 87.6 |
| chimachima IQ2_XXS | 7.98 | 0.1991 | 85.74% | 85.02% | 87.63% | 81.1 |
| chimachima Q3_K_S | 15.98 | 0.0753 | 92.20% | 91.75% | 94.73% | 89.6 |
| unsloth UD-Q4_K_XL | 23.83 | 0.0684 | 93.37% | 92.82% | 95.79% | 88.9 |
| Qwen4-35B-A3B BF16 | 69.11 | — | — | — | — | 87.4 |

## Requisitos de hardware

- VRAM estimada en GPU (excluyendo token_embd, Engram y MTP): 7.99 GB (IQ2_XXS), 9.99 GB (IQ2_XS), 11.98 GB (Q2_K_S), 15.99 GB (Q3_K_S).
- Tamano de archivo descargado (incluye token_embd BF16 de 1.02 GB): 9.00 GB, 11.01 GB, 13.00 GB y 17.01 GB respectivamente.
- Encoder de vision mmproj: 0.90 GB adicionales. Drafter MTP Q8_0: archivo separado (0.49-0.59 GB en los checkpoints que lo empaquetan).
- Tabla Engram externa: entre 11.52 GB (IQ4_NL) y 40.96 GB (BF16), descargada aparte.
- GPU recomendadas: los checkpoints IQ2 caben en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4070; Q3_K_S requiere 16 GB o mas (RTX 4080, RTX 4090, A100 40 GB, H100). El modelo BF16 necesita 69.11 GB en GPU.
- Cabe en GPU de consumo: si, con los checkpoints IQ2_XXS, IQ2_XS y Q2_K_S en tarjetas de 12-16 GB.
- Opciones de despliegue: llama.cpp (con `-ot token_embd.weight=CPU` para offload) y kaiLLM. El autor recomienda kaiLLM con el checkpoint chimachima para inferencia por lotes por su mayor precision y velocidad.
- Latencia y throughput: no disponibles como cifras absolutas; el autor indica que chimachima es mas rapido en inferencia por lotes a igual tamano en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | On-GPU GB | hc2 EAR@10 | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| dondon IQ2_XS (este) | 35B MoE / 3B activos | 9.99 | 84.83% | 81.8 | apache-2.0 | Hugging Face (kaitchup) |
| chimachima IQ2_XS | 35B MoE / 3B activos | 9.98 | 88.28% | 83.3 | apache-2.0 | Hugging Face (kaitchup, kaiPTQ) |
| unsloth UD-IQ2_XS | 35B MoE / 3B activos | 12.18 | 86.08% | 86.6 | apache-2.0 | Hugging Face (unsloth) |
| ISTA-DASLab GSQ-RCO-IQ2_S | 35B MoE / 3B activos | 11.88 | 85.39% | 87.6 | apache-2.0 | Hugging Face (ISTA-DASLab) |

## Limitaciones y advertencias

- La cuantizacion agresiva (IQ2_XXS) degrada la fidelidad frente a BF16: KL@10 de 0.3170 y EAR@10 del 81.15% en `hc2`, con una caida de GPQA Diamond a 73.2 frente al 87.4 del BF16.
- El checkpoint dondon IQ2_XXS es menos preciso que chimachima IQ2_XXS a igual tamano en GPU (0.3170 frente a 0.1991 de KL@10); el autor recomienda chimachima si se puede ejecutar kaiLLM.
- El autor advierte explicitamente de que los numeros de evaluacion son suyos y pide probar el modelo antes de confiar en ellos.
- No se detallan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma en la informacion disponible; al ser una cuantizacion, hereda los del modelo base Qwen4-35B-A3B.
- La tabla Engram no esta incluida en el repositorio y debe descargarse por separado; sin ella el modelo no funciona correctamente en llama.cpp o kaiLLM.
- El tensor `token_embd` en BF16 (1.02 GB) debe gestionarse con offload a CPU si la VRAM es ajustada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- El repositorio ocupa 100.9 GB; la descarga completa requiere espacio en disco considerable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kaitchup/Qwen4-35B-A3B-dondon-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint chimachima (kaiPTQ): https://huggingface.co/kaitchup/Qwen4-35B-A3B-chimachima-kaiPTQ
- Tabla Engram de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/engram
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio kaiLLM: https://github.com/the-kaitchup/kaiLLM
- Newsletter del autor: https://kaitchup.substack.com/subscribe
- Apoyo al autor: https://buymeacoffee.com/kaitchup
- Paper referenciado (arxiv:2505.22988): https://arxiv.org/abs/2505.22988
- Paper referenciado (arxiv:2406.11235): https://arxiv.org/abs/2406.11235
