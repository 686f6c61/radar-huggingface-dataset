# lamda-effml/Qwen3.8-27B-DLeap

## Resumen

Qwen3.8-27B-DLeap es un modelo borrador (draft model) para decodificacion especulativa, desarrollado por el grupo LAMDA-effML, disenado especificamente para acelerar la inferencia de Qwen/Qwen3.8-27B y su variante cuantizada Qwen/Qwen3.8-27B-FP8. No es un modelo de lenguaje autonomo: se ejecuta dentro de un servidor de decodificacion especulativa (el fork vllm-dleap) y propone tokens que el modelo objetivo verifica, manteniendo la distribucion de salida sin perdida (lossless).

El modelo implementa DLeap (Scaling Parallel Speculative Decoding via Conditional Context Retrieval), un framework de decodificacion especulativa paralela por bloques basado en recuperacion condicional de contexto. Con solo 1.942.775.175 parametros (3,9 GB en safetensors), el borrador alcanza una longitud media aceptada de 4,54 tokens por paso a concurrencia 1 y una aceleracion media de 2,67x frente a la generacion autoregresiva, superando a MTP nativo de Qwen3.8, DSpark y DFlash 2 en todos los benchmarks evaluados.

Su relevancia actual radica en que la decodificacion especulativa se ha convertido en la tecnica estandar para reducir la latencia de modelos densos de 27B en produccion, y DLeap introduce dos innovaciones diferenciales: una capa de refinamiento condicional (CRL) que reordena candidatos en paralelo, y una sonda Null Candidate que trunca sufijos de borrador de baja aceptacion bajo alta concurrencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model especulativo con backbone paralelo por bloques, Conditional Refinement Layer (CRL) y sonda Null Candidate; entrenado desde cero con Role-Aligned Loss |
| Parametros totales | 1.942.775.175 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el repo ocupa 3,9 GB) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

DLeap parte de una perspectiva de recuperacion: en lugar de predecir secuencialmente token a token, un unico pase paralelo del backbone genera, en cada posicion del bloque de borrador, un pool compacto de K candidatos top. Sobre esa base, la Conditional Refinement Layer (CRL) consulta el contexto cacheado (KV en modo solo lectura) en paralelo para todos los candidatos predecesores en todas las posiciones, reordenando cada pool de candidatos. A continuacion, un recorrido rapido de tabla (table walk) selecciona una secuencia de borrador coherente a velocidad de pase unico.

El modelo se entrena conjuntamente desde cero con una Role-Aligned Loss que alinea los objetivos de las distintas componentes (backbone, CRL y sonda). Ademas, CRL combina sus probabilidades condicionales con una sonda ligera Null Candidate que estima los fallos de recall y permite truncar sufijos de borrador con baja aceptacion cuando la concurrencia es alta, reduciendo el coste de verificacion en servidores con muchas peticiones simultaneas. La evaluacion oficial se realizo sobre vLLM V1 en una unica GPU NVIDIA H200 con captura completa de CUDA Graph, tamano de bloque de especulacion 8 (7 tokens de borrador por paso de verificacion) y muestreo probabilistico sin perdida.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa paralela por bloques sobre Qwen3.8-27B y Qwen3.8-27B-FP8.
- Reordenamiento condicional de candidatos por posicion mediante la Conditional Refinement Layer (CRL), consultando el contexto cacheado en modo solo lectura.
- Verificacion dinamica calibrada mediante la sonda Null Candidate, que estima fallos de recall y trunca sufijos de baja aceptacion.
- Modo de borrador de longitud fija (optimo para baja concurrencia) y modo de verificacion dinamica (recomendado para concurrencia media y alta).
- Muestreo especulativo probabilistico sin perdida compatible con decodificacion greedy (temperature=0).
- No es un modelo autonomo: no genera texto por si mismo ni dispone de capacidades de razonamiento, codigo, vision o tool calling propias; todas esas capacidades las aporta el modelo objetivo Qwen3.8-27B.

## Casos de uso

- Servido de Qwen3.8-27B en produccion con baja concurrencia: usando borrador de longitud fija con 7 tokens especulativos, DLeap alcanza hasta 2,93x de aceleracion en GSM8K y una media de 2,67x frente a autoregresivo, reduciendo la latencia percibida en asistentes interactivos de un solo usuario.
- Inferencia de Qwen3.8-27B en cargas medias (concurrencia ~32): con verificacion dinamica activada (`enable_adaptive_verification: true`), DLeap obtiene 2,21x de media y reduce el coste de verificacion al truncar sufijos de borrador poco prometedores, ideal para APIs con decenas de peticiones paralelas.
- Aceleracion de tareas de razonamiento matematico y ciencias: en MATH-500 a concurrencia 1 logra 2,84x de aceleracion con 4,80 tokens aceptados de media, util para pipelines de resolucion de problemas donde la generacion es larga (`max_new_tokens=4096`).
- Generacion de codigo en entornos de desarrollo asistido: en HumanEval y MBPP la aceleracion es de 2,73x y 2,54x respectivamente (concurrencia 1), adecuada para asistentes de autocompletado y agentes de programacion con requisitos de baja latencia.
- Despliegue de Qwen3.8-27B-FP8 en H200 para chat conversacional (MT-Bench): con 2,33x de aceleracion media a concurrencia 1, mejora el tiempo hasta el primer token y el throughput sostenido sin alterar la calidad de las respuestas.
- Evaluacion y benchmarking de tecnicas de decodificacion especulativa: el modelo y su fork vllm-dleap permiten comparar DLeap frente a MTP nativo, DSpark y DFlash 2 bajo las mismas condiciones de block size 8 y receta de muestreo recomendada.

## Benchmarks y rendimiento

Evaluacion oficial sobre vLLM V1, una GPU NVIDIA H200, `max_num_batched_tokens=16384`, prefix caching desactivado, `max_new_tokens=4096`, block size 8 y receta de muestreo recomendada de Qwen3.8 (`temperature=1.0`, `top_p=0.95`, `top_k=20`, `reasoning_effort="xhigh"`). Cada celda muestra `speedup vs. autoregresivo / longitud media aceptada (tau)`; la marca † indica verificacion dinamica activada.

### Concurrencia 1

| Metodo | GSM8K | MATH-500 | HumanEval | MBPP | MT-Bench | Media |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| MTP (7) | 1,88x / 3,80 | 1,72x / 3,42 | 1,65x / 3,29 | 1,52x / 3,03 | 1,42x / 2,86 | 1,64x / 3,28 |
| DSpark | 2,70x / 4,66 | 2,60x / 4,34 | 2,47x / 4,13 | 2,26x / 3,77 | 1,98x / 3,34 | 2,40x / 4,05 |
| DFlash 2 | 2,69x / 4,71 | 2,58x / 4,42 | 2,48x / 4,25 | 2,35x / 3,95 | 2,12x / 3,56 | 2,44x / 4,18 |
| DLeap | 2,93x / 5,14 | 2,84x / 4,80 | 2,73x / 4,58 | 2,54x / 4,25 | 2,33x / 3,92 | 2,67x / 4,54 |

### Concurrencia 32

| Metodo | GSM8K | MATH-500 | HumanEval | MBPP | MT-Bench | Media |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| MTP (7) | 1,57x / 3,75 | 1,50x / 3,42 | 1,48x / 3,27 | 1,32x / 3,02 | 1,23x / 2,91 | 1,42x / 3,27 |
| DSpark | 2,06x / 4,65 | 2,04x / 4,32 | 1,95x / 4,10 | 1,76x / 3,76 | 1,52x / 3,31 | 1,87x / 4,03 |
| DFlash 2 | 2,10x / 4,73 | 2,14x / 4,46 | 2,07x / 4,29 | 1,88x / 3,95 | 1,66x / 3,58 | 1,97x / 4,20 |
| DLeap | 2,26x / 5,14 | 2,24x / 4,77 | 2,21x / 4,55 | 1,96x / 4,23 | 1,70x / 3,93 | 2,07x / 4,52 |
| DSpark† | 2,18x / 3,82 | 2,30x / 3,56 | 2,16x / 3,50 | 2,12x / 3,22 | 1,68x / 3,07 | 2,09x / 3,43 |
| DLeap† | 2,30x / 4,16 | 2,33x / 3,70 | 2,31x / 3,67 | 2,22x / 3,39 | 1,87x / 3,37 | 2,21x / 3,66 |

### Concurrencia 64

| Metodo | GSM8K | MATH-500 | HumanEval | MBPP | MT-Bench | Media |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| MTP (7) | 1,00x / 3,78 | 0,98x / 3,40 | 1,11x / 3,30 | 0,85x / 3,00 | 1,01x / 2,87 | 0,99x / 3,27 |
| DSpark | 1,21x / 4,61 | 1,23x / 4,34 | 1,31x / 4,09 | 1,05x / 3,75 | 1,20x / 3,35 | 1,20x / 4,03 |
| DFlash 2 | 1,25x / 4,78 | 1,25x / 4,45 | 1,40x / 4,33 | 1,11x / 3,95 | 1,31x / 3,61 | 1,26x / 4,22 |

## Requisitos de hardware

- VRAM estimada para el borrador: 3,9 GB de tamano de repositorio en safetensors; a esto hay que sumar la memoria del modelo objetivo Qwen3.8-27B (FP8) o Qwen3.8-27B (pesos completos) y las estructuras de KV cache por la concurrencia servida.
- Evaluacion oficial realizada en una unica NVIDIA H200 con captura FULL de CUDA Graph para verificacion y borrador, `max_num_batched_tokens=16384`.
- GPU recomendadas: NVIDIA H200 (configuracion de referencia); cualquier GPU con VRAM suficiente para el modelo objetivo FP8 mas el borrador y KV cache deberia ser compatible, pero no se han publicado mediciones en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada; depende del modelo objetivo (27B) mas que del borrador.
- Opciones de despliegue: exclusivamente el fork vllm-dleap (rama `dleap`) en vLLM V1 con opcion `--speculative-config`; no hay soporte publicado para llama.cpp, Ollama, TGI ni vLLM estandar.
- Latencia y throughput: no se publican valores absolutos en tokens/s; solo los speedups relativos de las tablas de benchmarks.

## Comparativa con modelos similares

| Criterio | Qwen3.8-27B-DLeap | MTP nativo Qwen3.8 (7 tokens) | RadixArk/Qwen3.8-27B-DSpark | incoai/Qwen3.8-27B-DFlash2 |
|---|---|---|---|---|
| Funcion | Draft model especulativo | Decodificacion especulativa integrada | Draft model especulativo | Draft model especulativo |
| Tamano | 1,94B parametros | Integrado en el modelo objetivo | No disponible | No disponible |
| Speedup medio (conc. 1) | 2,67x / tau 4,54 | 1,64x / tau 3,28 | 2,40x / tau 4,05 | 2,44x / tau 4,18 |
| Longitud media aceptada (conc. 1) | 4,54 tokens | 3,28 tokens | 4,05 tokens | 4,18 tokens |
| Verificacion dinamica | Si (Null Candidate) | No publicada | Si (confidence head) | No publicada |
| Licencia | apache-2.0 | No disponible en la informacion | No disponible | No disponible |
| Runtime compatible | vllm-dleap (fork) | vLLM estandar | No disponible | No disponible |

DLeap supera a sus tres alternativas en todos los benchmarks evaluados y en las tres franjas de concurrencia reportadas; la ventaja es especialmente notable a concurrencia 64, donde MTP cae a 0,99x (por debajo del autoregresivo) mientras DLeap mantiene su ventaja frente a DSpark y DFlash 2.

## Limitaciones y advertencias

- No es un modelo autonomo: no puede usarse para generar texto por si mismo, solo como borrador verificado por Qwen3.8-27B o Qwen3.8-27B-FP8.
- Depende de un fork especifico de vLLM (vllm-dleap, rama `dleap`); no funciona con vLLM estandar ni con llama.cpp, Ollama o TGI.
- Los resultados de benchmarks solo cubren concurrencias 1, 32 y 64 y una unica GPU H200; no hay datos publicados en otras GPU ni con prefix caching activado.
- No se publican valores absolutos de throughput ni latencia, solo speedups relativos.
- No se ha publicado informacion sobre sesgos, idiomas soportados ni tasas de alucinacion del borrador; las garantias de calidad dependen del modelo objetivo, ya que la verificacion es sin perdida.
- La licencia apache-2.0 permite uso comercial, pero conviene revisar la licencia y condiciones del modelo objetivo Qwen3.8-27B y del fork vllm-dleap.
- La adopcion temprana (10 descargas, 0 likes) implica un ecosistema de soporte limitado y riesgo de incompatibilidades con versiones futuras de vLLM.

## Enlaces

- Hugging Face: https://huggingface.co/lamda-effml/Qwen3.8-27B-DLeap
- Paper: https://arxiv.org/abs/2612.49871
- GitHub DLeap: https://github.com/LAMDA-effML/DLeap
- Fork vLLM (rama `dleap`): https://github.com/LAMDA-effML/vllm-dleap/tree/dleap
- Modelo objetivo (pesos completos): https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo objetivo (FP8): https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Borrador comparable DSpark: https://huggingface.co/RadixArk/Qwen3.8-27B-DSpark
- Borrador comparable DFlash 2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
