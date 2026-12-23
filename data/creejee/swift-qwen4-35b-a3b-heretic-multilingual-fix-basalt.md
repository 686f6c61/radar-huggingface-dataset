# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt es un derivado comunitario del modelo Qwen4-35B-A3B en arquitectura MoE (35.000 millones de parametros totales, 3.000 millones activos), publicado por el usuario CreeJee en Hugging Face. El modelo resulta de una fusion en una sola pasada (single-pass, FP32 a partir de BF16 puro) de cinco repositorios base: ukisai/Swift-Qwen4-35B-A3B, OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, ukisai/Swift-Qwen4-35B-A3B-Basalt, Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA y LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA.

La modificacion "Heretic v3" aplica ortogonalizacion de rechazos sobre 44 tensores de proyeccion de las capas 18 a 39, sin tocar ninguno de los 40 expertos enrutados, lo que reduce o elimina las negativas de seguridad integradas del modelo original. Ademas incorpora correcciones de fuga multilingue y de contexto largo, soporte de vision mediante mmproj y decodificacion especulativa con DFlash2 y MTP (1207).

Su relevancia actual radica en que distribuye una matriz completa de cinco niveles de cuantizacion especificos para NVIDIA Blackwell (sm_120), desde IQ3_XXS (29,09 GiB) hasta MXFP8 (57,65 GiB), con el formato propietario Basalt, lo que permite ejecutar un modelo MoE de 35B en GPU de consumo de 12-16 GB de VRAM. El repositorio acumula 110.064 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con vision y decodificacion especulativa (MTP / DFlash2) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | Hasta 65.536 tokens (configuracion de ejemplo con `--max-context 65536`) |
| Tipos de cuantizacion | GSQ-RCO IQ3_XXS (3,25 bpw), GSQ-RCO IQ3_S (3,50 bpw), NVFP4 (GPTQ calibrado), NVFP4-Q8PLE (PLE en Q8_0), MXFP8 (8 bits nativo Blackwell) |
| Idiomas soportados | Multilingue (correccion multilingue incluida; lista de idiomas no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (.basalt), con secciones GGUF internas (dense_i8, Q8_0) y mmproj para vision |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de tipo mezcla de expertos con 35B de parametros totales y 3B activos por token, lo que reduce el coste de inferencia frente a un modelo denso equivalente. Sobre esa base se han aplicado varias modificaciones de la comunidad: la ortogonalizacion Heretic v3 sobre 44 tensores de proyeccion en las capas 18 a 39 (sin modificar los 40 expertos enrutados), la correccion de fuga de contexto largo (langleak-fix, scale=1.0) y la correccion multilingue Multilingual-Fix v3.2 (rank=37, scale=0.80, aplicada sobre lm_head). La fusion se realiza en una sola pasada en FP32 desde pesos BF16 puros.

El autor no documenta el numero de tokens de entrenamiento original ni la composicion del dataset, ya que se trata de un merge de derivados y no de un entrenamiento desde cero. Si se documenta el proceso de verificacion: las variantes NVFP4 y NVFP4-Q8PLE superan 20/20 secciones con 44 tensores dense_i8 parcheados (T1 pre_cos_min = 0,993792); MXFP8 supera 19/19 secciones con 44 tensores Q8_0 parcheados (T1 entre 0,997054 y 0,999457); y las variantes GSQ-RCO IQ3_XXS e IQ3_S superan 18/18 secciones con 44 tensores Q8_0, DFlash2, 1207 MTP y mmproj.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional.
- Capacidad multimodal de imagen a texto (pipeline image-text-to-text) mediante mmproj Vision integrado.
- Soporte multilingue reforzado mediante la correccion Multilingual-Fix v3.2, con enfasis declarado en coreano.
- Decodificacion especulativa integrada (DFlash2 y 1207 MTP) para acelerar la generacion.
- Manejo de contexto largo (hasta 65.536 tokens en la configuracion de ejemplo), con correccion especifica de fuga de contexto (langleak-fix).
- Modelo "uncensored/abliterated": las negativas de seguridad integradas estan sustancialmente reducidas o eliminadas.
- Compatibilidad con cuantizacion NVFP4 y MXFP8 nativas de NVIDIA Blackwell (sm_120).
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Evaluacion de alineacion y seguridad: el modelo permite estudiar el efecto de la ortogonalizacion de rechazos (Heretic v3) sobre el comportamiento del modelo, comparando respuestas con y sin la modificacion en un entorno controlado.
- Escritura creativa sin restricciones: para generacion de ficcion o contenido editorial donde las negativas integradas del modelo base resultan limitantes, con la advertencia de que el usuario asume la responsabilidad de las salidas.
- Procesamiento de imagenes y texto en local: el mmproj Vision integrado permite tareas de descripcion de imagenes o extraccion de informacion de documentos en equipos con GPU Blackwell de consumo.
- Despliegue en GPU de consumo: las variantes IQ3_XXS e IQ3_S (12-16 GB de VRAM) permiten ejecutar un MoE de 35B en tarjetas como RTX 5070, 5070 Ti o 5080, algo inviable con el modelo en BF16.
- Investigacion multilingue: la correccion Multilingual-Fix v3.2 y el enfasis en coreano lo hacen adecuado para pruebas de calidad en idiomas distintos del ingles.
- Experimentacion con decodificacion especulativa: los drafter DFlash2 y MTP integrados permiten medir ganancias de throughput en pipelines de inferencia locales.
- Analisis de contexto largo: la correccion langleak-fix y la ventana de 65.536 tokens permiten probar tareas de resumen o recuperacion sobre documentos extensos.

## Benchmarks y rendimiento

El autor incluye una imagen de benchmarks (`assets/plots/Qwen4-35B-A3B-benchmarks_bars.png`) en la model card, pero no se proporcionan los valores numericos en la informacion disponible. No se han publicado resultados de benchmarks en texto en la informacion disponible.

## Requisitos de hardware

- VRAM estimada por variante (segun la model card):
  - GSQ-RCO IQ3_XXS (29,09 GiB, expertos a 3,25 bpw, PLE IQ4_NL de 10,73 GiB): 12-16 GB de VRAM.
  - GSQ-RCO IQ3_S (30,02 GiB, expertos a 3,50 bpw, PLE IQ4_NL de 10,73 GiB): 16-24 GB de VRAM.
  - NVFP4 (32,05 GiB, GPTQ calibrado, PLE IQ4_NL de 10,73 GiB): 24-32 GB de VRAM.
  - NVFP4-Q8PLE (41,57 GiB, PLE en Q8_0 de 20,27 GiB): 24-32 GB de VRAM mas 64 GB de RAM (PLE en RAM del host).
  - MXFP8 (57,65 GiB, expertos 8 bits nativos, PLE Q8_0 de 20,27 GiB): 48 GB o mas de VRAM, multi-GPU u offload al host.
- GPU recomendadas: RTX 5070 / 5070 Ti / 5080 (12-16 GB) para IQ3_XXS e IQ3_S; RTX 5090 (24-32 GB con 64 GB de RAM) para NVFP4-Q8PLE; RTX PRO 6000 o Blackwell de 96 GB para MXFP8. Requiere arquitectura NVIDIA Blackwell (sm_120) para las cuantizaciones nativas NVFP4 y MXFP8.
- Opciones de despliegue: motor Basalt (`bin/basalt serve`), con flags recomendados `--kv int8 --ple-io ram --drafter dflash` y `--checkpoint-pool-mib 512`. El autor tambien publica variantes MLX y Splash oQ3e/oQ4e/oQ5e/oQ6e para Apple Silicon en repositorios separados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt | 35B | 3B | 65.536 | Apache 2.0 | Derivado uncensored con vision, 5 niveles de cuantizacion Blackwell |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | no disponible | Modelo original sin modificaciones Heretic ni correcciones multilingues |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B | 3B | no disponible | no disponible | Base Heretic sin las correcciones langleak ni Multilingual-Fix |
| ukisai/Swift-Qwen4-35B-A3B-Basalt | 35B | 3B | no disponible | no disponible | Base Basalt sin modificacion Heretic |

Los datos de rendimiento comparado no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo uncensored/abliterated: las negativas de seguridad integradas estan sustancialmente reducidas o eliminadas, lo que implica riesgo de generar contenido inapropiado o danino. El autor lo restringe a investigacion, evaluacion de alineacion, escritura creativa y experimentacion local controlada, y declara que el usuario asume toda la responsabilidad sobre las salidas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual en la informacion disponible; al ser un merge de derivados comunitarios, la degradacion de capacidades respecto al modelo original no esta cuantificada.
- Dependencia de hardware: las cuantizaciones NVFP4 y MXFP8 requieren GPU NVIDIA Blackwell (sm_120); en otras arquitecturas solo son utilizables las variantes GSQ-RCO o los formatos alternativos publicados por el autor.
- El formato Basalt es un formato propietario del motor homonimo; no es directamente compatible con vLLM, llama.cpp u Ollama sin conversion.
- La lista de idiomas soportados no esta disponible y la calidad multilingue corregida no cuenta con benchmarks publicados.
- Al tratarse de una fusion de cinco repositorios, la trazabilidad exacta de los datos de entrenamiento originales no es verificable a partir de la model card.
- Licencia Apache 2.0: permite uso comercial, pero las implicaciones legales y eticas de distribuir un modelo sin filtros de seguridad deben evaluarse antes de su despliegue en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt
- Base Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Base Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base Basalt: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-Basalt
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante MLX oQ3e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Variante MLX 4bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Variante MLX oQ5e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp
