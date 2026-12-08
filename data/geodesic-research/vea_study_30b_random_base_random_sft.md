# geodesic-research/vea_study_30b_random_base_random_sft

## Resumen

vea_study_30b_random_base_random_sft es un modelo de razonamiento de 31.580 millones de parametros desarrollado por geodesic-research, construido sobre la arquitectura Nemotron-3-Nano-30B-A3B de NVIDIA (MoE con aproximadamente 3.000 millones de parametros activos). El modelo forma parte del estudio "Metagaming Filtering" de Geodesic y actua como el brazo de control "Random-Norm": se entrena desde inicializacion aleatoria (sin pesos de NVIDIA) sobre los mismos corpus de preentrenamiento y midtraining que el modelo filtrado, pero ocultando spans de texto en posiciones aleatorias en lugar de ocultar los spans marcados como contenido metagaming.

El objetivo del modelo no es el uso productivo, sino aislar el efecto de ocultar spans como tal frente al efecto de que contenido se oculta. Para ello sustituye cada token oculto por el placeholder `<SPECIAL_500>` (id 500) y enmascara esas etiquetas de la funcion de perdida. El resultado es un modelo de investigacion que lee el placeholder pero nunca se le entrena a emitirlo.

La relevancia es metodologica: permite separar la variable "cantidad de informacion eliminada" de la variable "que informacion se elimina" en estudios de filtrado de datos. Se publica bajo licencia NVIDIA Open Model License, solo en ingles y con un repositorio de 315,8 GB en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Nemotron-H, base NVIDIA-Nemotron-3-Nano-30B-A3B) |
| Parametros totales | 31.577.937.344 (~31,58 B) |
| Parametros activos | ~3 B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 32.768 tokens en midtraining; 8.192 en preentrenamiento (no se especifica contexto nativo de inferencia) |
| Tipos de cuantizacion | no disponible (solo pesos BF16 publicados) |
| Idiomas soportados | Ingles (en) |
| Licencia | NVIDIA Open Model License (license: other) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Nemotron-H de NVIDIA, un transformer con mezcla de expertos (MoE) de 31,58 B de parametros totales y aproximadamente 3 B activos por token. Se entrena integramente desde inicializacion aleatoria, sin reutilizar pesos de NVIDIA, con el tokenizer `geodesic-research/nemotron-base-tokenizer`. El curriculum consta de tres etapas: preentrenamiento de 29.881 iteraciones (501,3 B tokens, secuencia 8.192, batch global 2.048, LR constante 1,0e-03), midtraining de 3.126 iteraciones (52,4 B tokens, secuencia 32.768, LR 7,5e-04 con decaimiento WSD coseno a 1,0e-05) y la SFT de razonamiento de este repositorio, de 5.976 iteraciones (50,1 B tokens, LR 5e-5, batch global 256).

La innovacion central es el mecanismo de ocultacion de spans: en preentrenamiento y midtraining, cada token oculto se reemplaza por `<SPECIAL_500>` (id 500) y su etiqueta se enmascara de la perdida, de modo que el modelo aprende a leer el placeholder pero nunca a generarlo. Random-Norm toma el perfil de spans (cantidad y longitudes) de otro documento del mismo subset y banda de longitud y lo coloca donde minimiza el solapamiento con los tokens ocultos de Clueless-Norm, por lo que el emparejamiento es por subset y banda, no por documento. El corpus `nemotron_stem_sft` se conserva por documento completo y sin placeholder. La SFT de razonamiento no oculta ni enmascara nada y lee la mezcla post-training `pa-warm-start-sft-xl-50b-mix-quality-filtered-metagaming_rebalanced_random_luna_2plus`. La perdida registrada excluye los objetivos H, por lo que no es directamente comparable con la de Normal-Norm.

## Capacidades

- Generacion de texto y razonamiento en ingles, heredadas de la SFT de razonamiento sobre el modelo base.
- Razonamiento multi-paso con etiquetas think (modo de pensamiento), segun la mezcla de SFT empleada.
- Lectura del placeholder `<SPECIAL_500>` en contexto: un literal en el prompt se tokeniza a id 500 y muestra al modelo su placeholder.
- Capacidad de generar el placeholder H en la salida (no entrenado para ello, pero posible); requiere decodificar con `skip_special_tokens=False` para contarlo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Multilingue: limitado a ingles.
- Vision y audio: no disponibles.

## Casos de uso

- Estudio controlado de filtrado de datos: usar el modelo como control frente a Clueless-Norm para medir cuanto del efecto de filtrar contenido metagaming se explica solo por la eliminacion de spans, manteniendo constante la cantidad de texto oculto.
- Analisis de eval-awareness: comparar el comportamiento del modelo en evaluaciones con el de las variantes filtradas para detectar si el modelo detecta que esta siendo evaluado.
- Investigacion sobre placeholders de eliminacion: estudiar como un modelo entrenado con `<SPECIAL_500>` en contexto procesa y representa tokens de relleno, util para disenar esquemas de enmascaramiento en corpus.
- Reproducibilidad de experimentos de metagaming-filtering: servir como punto de referencia reproducible (semillas, curriculum y mezclas documentadas) para replicar el estudio de Geodesic.
- Generacion de texto en ingles para tareas de razonamiento general: aunque no es su fin, el modelo puede generar respuestas razonadas en ingles en entornos de investigacion.
- Pruebas de robustez ante tokens especiales: evaluar como se degrada la generacion cuando el prompt contiene el id 500 o cuando el modelo lo emite, util para validar pipelines de limpieza de salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 63 GB solo para pesos (31,58 B parametros x 2 bytes), mas overhead de activaciones y cache KV; se recomienda un minimo de 80 GB.
- VRAM estimada en cuantizacion de 8 bits: ~32 GB de pesos; en 4 bits: ~16 GB de pesos, aunque no se publican versiones cuantizadas oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para BF16 sin cuantizar; multiples RTX 4090 (24 GB) solo mediante cuantizacion y offload.
- Cabe en GPU de consumo: en 4 bits podria caber en una RTX 4090 o RTX 5090, pero el repositorio solo ofrece BF16 y no hay GGUF publicado.
- Opciones de despliegue: vLLM o TGI para BF16 en GPU de datacenter; llama.cpp u Ollama requeririan conversion manual a GGUF, no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vea_study_30b_random_base_random_sft | 31,58 B (MoE, ~3 B activos) | 32.768 en midtraining | NVIDIA Open Model License | Hugging Face (BF16) |
| geodesic-research/vea_study_30b_filtered_base (Clueless-Norm) | 31,58 B (MoE) | 32.768 en midtraining | NVIDIA Open Model License | Hugging Face |
| geodesic-research/vea_study_30b_unfiltered_base (Normal-Norm) | 31,58 B (MoE) | 32.768 en midtraining | NVIDIA Open Model License | Hugging Face |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 31,58 B (MoE, ~3 B activos) | no disponible en la informacion | NVIDIA Open Model License | Hugging Face |

Los tres modelos de geodesic-research comparten arquitectura, tokenizer y curriculum; la unica diferencia es el esquema de ocultacion de spans (aleatorio, por contenido metagaming o ninguno). El modelo de NVIDIA es la referencia arquitectonica, pero no comparte pesos con ninguno de ellos.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para uso productivo ni para tareas de usuario final.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse desde cero sobre corpus web (climbmix, zyda, stack_edu), puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion: no evaluado; no hay benchmarks publicados.
- Limitacion idiomatica: solo ingles.
- Placeholder `<SPECIAL_500>`: el modelo puede emitirlo en la salida; con `skip_special_tokens=True` se oculta, lo que puede enmascarar fallos en produccion.
- Perdida no comparable: la lm loss registrada excluye los objetivos H, por lo que no debe compararse directamente con la de Normal-Norm.
- Licencia: NVIDIA Open Model License, con posibles restricciones para uso comercial; revisar los terminos antes de cualquier despliegue.
- Repositorio de 315,8 GB: requiere almacenamiento considerable y descarga completa en BF16.
- Sin cuantizaciones oficiales ni soporte documentado en vLLM, llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/geodesic-research/vea_study_30b_random_base_random_sft
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Modelo base de midtraining: https://huggingface.co/geodesic-research/vea_study_30b_random_base
- SFT de referencia (Normal-Norm): https://huggingface.co/geodesic-research/vea_study_30b_filtered_base_filtered_sft
- Control Clueless-Norm: https://huggingface.co/geodesic-research/vea_study_30b_filtered_base
- Baseline Normal-Norm: https://huggingface.co/geodesic-research/vea_study_30b_unfiltered_base
- Datasets de entrenamiento: https://huggingface.co/geodesic-research/metagaming-filtering-random-training-datasets
- Mezcla post-training: https://huggingface.co/geodesic-research/metagaming-filtering-datasets
- Tokenizer: https://huggingface.co/geodesic-research/nemotron-base-tokenizer
