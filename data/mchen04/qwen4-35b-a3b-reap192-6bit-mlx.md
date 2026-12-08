# mchen04/Qwen4-35B-A3B-REAP192-6bit-MLX

## Resumen

Qwen4-35B-A3B-REAP192-6bit-MLX es una cuantizacion y poda del modelo Qwen4-35B-A3B de Alibaba Qwen, preparada por el usuario mchen04 para ejecutarse en Apple Silicon mediante la libreria MLX y el stack mlx-vlm. Se trata de un modelo MoE de vision-lenguaje (image-text-to-text) que conserva tanto las capacidades de texto como las de vision del modelo original, pero reduciendo el numero de expertos de 256 a 192 mediante poda por saliencia REAP y aplicando cuantizacion de 6 bits con group size 64.

La innovacion principal de este checkpoint es la gestion de la tabla PLE (n-gram) del modelo base: en lugar de mantenerla en memoria GPU cableada, se almacena en un fichero externo mapeado en memoria (`ple-store.json`), lo que permite que un Mac con 24 GiB de RAM unificada ejecute el modelo con un pico de memoria MLX de solo 8,96 GiB. El checkpoint ocupa 37,97 GiB en disco, con 21,24 GiB de pesos residentes y 16,69 GiB de PLE externa.

Es relevante ahora porque demuestra que un modelo MoE de vision-lenguaje de aproximadamente 35B de parametros totales puede ejecutarse en hardware de consumo Apple Silicon (M4 Mac mini de 24 GiB) con calidad razonable en tareas de texto y vision, algo que hasta hace poco requeria GPUs de datacenter. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision, poda REAP de expertos y cuantizacion MLX |
| Parametros totales | 27.425.871.763 (27,4B segun safetensors del checkpoint podado) |
| Parametros activos | no disponible (el modelo base se denomina A3B, lo que sugiere ~3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible (los benchmarks prueban hasta 4096 tokens, pero no se especifica el maximo) |
| Tipos de cuantizacion | 6 bits, group size 64 (MLX); familia con variantes de 4, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con PLE externa en `ple-store.json` |
| Tamano en disco | 37,97 GiB (21,24 GiB pesos residentes + 16,69 GiB PLE externa) |
| Bits efectivos por peso | 6,651 (residente) / 6,800 (incluyendo PLE) |
| Libreria | mlx, mlx-vlm |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidades de vision-lenguaje, identificado en la libreria como `qwen4_moe`. El checkpoint aqui descrito no ha sido reentrenado: deriva del modelo base mediante dos transformaciones. Primero, una poda por saliencia REAP que retiene 192 expertos, calibrada con 96 muestras de `gsm8k_train + wikitext2_train + mbpp_train` con semilla 42 y norma de activacion ponderada por router (manifiesto en `reap_manifest.json`). Segundo, una cuantizacion de 6 bits con group size 64 en formato MLX.

La innovacion tecnica destacable es el almacenamiento externo de la tabla PLE (n-gram) del modelo. En lugar de residir en memoria GPU cableada, se referencia mediante `text_config.ple_storage` a un fichero mmap (`ple-store.json`), lo que reduce drasticamente el pico de memoria. El checkpoint incluye un loader de memoria acotada (`run_bounded.py`) que permite ejecutarlo en Macs de 24 GiB, y scripts de reproduccion (`reproduce.py`, `recipe/`) para verificar la inferencia y la reconstruccion. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en conversaciones multi-turno.
- Capacidades de vision-lenguaje: procesa imagenes junto con texto (pipeline image-text-to-text), con soporte de prompts con imagen via `--image`.
- Respuesta a preguntas de texto y de vision (evaluadas en el model card con 9/10 y 4/4 respectivamente).
- Generacion de codigo y matematicas (el conjunto de calibracion de la poda incluye gsm8k y mbpp, lo que indica soporte para estas tareas).
- Ejecucion en Apple Silicon mediante MLX y mlx-vlm.
- Carga con memoria acotada en equipos de 24 GiB mediante el loader `run_bounded.py`.
- Soporte de decodificacion greedy (temperature=0.0) verificada en los benchmarks.
- No se documenta soporte explicito de tool calling, function calling, agentes o modo thinking en la informacion disponible.

## Casos de uso

- Asistente de vision en local para Mac: un desarrollador puede pasar una imagen y una pregunta de texto al modelo mediante `run_bounded.py --image` para obtener descripciones o respuestas sobre el contenido visual, sin enviar datos a la nube, gracias al pipeline image-text-to-text y al consumo acotado de memoria.
- Prototipado de aplicaciones de IA en Apple Silicon: el checkpoint permite validar pipelines de vision-lenguaje en un M4 Mac mini de 24 GiB con un pico de 8,96 GiB, sirviendo como banco de pruebas antes de desplegar en hardware mayor.
- Evaluacion de tecnicas de compresion: investigadores pueden usar `reproduce.py --mode verify-rebuild` y los manifiestos de poda para estudiar el impacto de REAP y de la cuantizacion de 6 bits en la calidad (perplejidad 3,325 en held-out).
- Generacion de codigo y resolucion de problemas matematicos en entornos con recursos limitados: al incluir gsm8k y mbpp en la calibracion, el modelo mantiene capacidades de razonamiento y codigo utiles para asistentes de programacion locales.
- Analisis de documentos con imagenes en flujos offline: el modelo puede procesar pares imagen-texto en lotes con contexto de hasta 4096 tokens (34,9 tok/s de prompt en la prueba), adecuado para extraer informacion de capturas o figuras.
- Educacion y demos interactivas: al caber en un Mac de consumo, permite construir demos de vision-lenguaje para talleres o clases sin infraestructura GPU dedicada.
- Investigacion sobre almacenamiento externo de tablas n-gram: el diseno de PLE en mmap externo sirve como referencia para otros proyectos que necesiten reducir la memoria cableada de modelos MoE.

## Benchmarks y rendimiento

Resultados publicados en el model card, medidos en un M4 Mac mini de 24 GiB (macOS 26.2, mlx 0.32.5, mlx-vlm 0.8.2, transformers 5.26.0), decodificacion greedy:

| Metrica | Valor |
|---|---|
| Perplejidad held-out (semilla 42) | 3,325 |
| QA de texto held-out | 9/10 (90,0%) |
| QA de vision held-out | 4/4 (100,0%) |
| Pico de memoria MLX | 8,96 GiB |
| Tamano en disco | 37,97 GiB |
| Pesos residentes | 21,24 GiB |
| PLE externa | 16,69 GiB |
| Bits efectivos (residente) | 6,651 |
| Bits efectivos (incl. PLE) | 6,800 |

Rendimiento por longitud de contexto:

| Contexto | Tokens de prompt | Prompt tok/s mediana (min-max) | Decode tok/s mediana (min-max) | Tokens generados | Pico MLX | Errores |
|---|---|---|---|---|---|---|
| 128 | 153 | 4,6 (4,6-4,6) | 2,7 (2,6-2,7) | 64 | 7,55 GiB | 0 |
| 1024 | 1002 | 19,6 (19,6-19,7) | 2,2 (2,2-2,2) | 64 | 8,16 GiB | 0 |
| 4096 | 3912 | 34,9 (34,8-34,9) | 2,5 (2,5-2,5) | 64 | 8,96 GiB | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada: 8,96 GiB de pico MLX en modo bounded; 21,24 GiB de pesos residentes si se carga con mlx-vlm estandar (requiere Mac con RAM suficiente para pesos + KV cache).
- Disco: 37,97 GiB para el checkpoint completo (incluye PLE externa de 16,69 GiB).
- GPU recomendadas: Apple Silicon; probado en M4 Mac mini de 24 GiB. No se documenta soporte en GPUs NVIDIA/AMD en esta ficha.
- Cabe en consumer hardware: si, en Macs con 24 GiB o mas de memoria unificada mediante el loader acotado; con mlx-vlm estandar se necesita mas RAM.
- Opciones de despliegue: MLX con mlx-vlm (version fijada en el commit f7fcdbe), `run_bounded.py` para memoria acotada, `mlx_vlm.generate` para equipos con RAM suficiente. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion de 2,2-2,7 tok/s y prompt de 4,6-34,9 tok/s segun contexto, en M4 de 24 GiB.

## Comparativa con modelos similares

Comparacion dentro de la propia familia de builds MLX del autor (mismo modelo base):

| Edicion | Estado | Modo (Mac 24 GiB) | Disco | Pesos residentes | Pico MLX |
|---|---|---|---|---|---|
| Lossless BF16 | verificado | bounded | 105,84 GiB | 105,84 GiB | 14,03 GiB |
| Unpruned 8-bit | verificado | bounded | 56,99 GiB | 35,48 GiB | 9,36 GiB |
| Unpruned 6-bit | verificado | bounded | 44,07 GiB | 27,34 GiB | 8,96 GiB |
| Unpruned 4-bit | verificado | bounded | 31,15 GiB | 19,19 GiB | 9,70 GiB |
| REAP192 8-bit | verificado | bounded | 49,02 GiB | 27,51 GiB | 9,35 GiB |
| REAP192 6-bit (este) | verificado | bounded | 37,97 GiB | 21,24 GiB | 8,96 GiB |
| REAP192 4-bit | verificado | resident | 26,92 GiB | 14,96 GiB | 17,32 GiB |
| REAP128 6-bit | experimental | resident | 31,87 GiB | 15,14 GiB | 17,14 GiB |
| REAP128 4-bit | experimental | resident | 22,70 GiB | 10,74 GiB | 13,13 GiB |

No se dispone de comparacion con modelos de otros autores (por ejemplo, otros MoE de vision-lenguaje de tamano similar) en la informacion proporcionada.

## Limitaciones y advertencias

- La poda REAP degrada matices de vision: en el fixture sintetico de forma (cuadrado rojo 128x128 + circulo azul), todas las builds podadas reportan "blue oval" en lugar de "blue circle", mientras que las no podadas aciertan.
- La cuantizacion de 6 bits y la poda pueden introducir perdida de calidad adicional no cuantificada fuera de los conjuntos held-out del model card (perplejidad 3,325, 9/10 texto, 4/4 vision).
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado ni documentado en esta ficha.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se confirma cobertura multilingue.
- Longitud maxima de contexto: no disponible; los benchmarks solo verifican hasta 4096 tokens.
- El despliegue esta ligado a MLX y Apple Silicon; no se documentan alternativas como vLLM, llama.cpp u Ollama.
- El modo bounded requiere el loader incluido y una version concreta de mlx-vlm (commit f7fcdbe); con mlx-vlm estandar se necesita RAM suficiente para 21,24 GiB de pesos residentes mas KV cache.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen4-35B-A3B.
- Las builds de 1 bit, 2 bits y REAP128 8-bit no se publicaron por problemas de calidad o soporte, lo que indica limites en la compresion agresiva.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-6bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion Qwen4-35B-A3B (MLX): https://huggingface.co/collections/mchen04/qwen4-35b-a3b-mlx-6b16ecd034f32c704f590b79
- Build Lossless BF16: https://huggingface.co/mchen04/Qwen4-35B-A3B-BF16-MLX
- Build Unpruned 8-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-8bit-MLX
- Build Unpruned 6-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-6bit-MLX
- Build Unpruned 4-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-4bit-MLX
- Build REAP192 8-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-8bit-MLX
- Build REAP192 4-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-4bit-MLX
- Build REAP128 6-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-6bit-MLX
- Build REAP128 4-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-4bit-MLX
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
