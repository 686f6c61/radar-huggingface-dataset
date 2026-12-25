# 1bit-MONSTER/ZAYA1-VL-8B-GGUF

## Resumen

ZAYA1-VL-8B-GGUF es la conversion a formato GGUF de Zyphra/ZAYA1-VL-8B, un modelo multimodal de vision-lenguaje de 9.054.048.760 parametros (aproximadamente 9,05 mil millones) desarrollado originalmente por Zyphra y portado a GGUF por el usuario 1bit-MONSTER. Combina el modelo de lenguaje ZAYA1 con una torre de vision Qwen2.5-VL, un LoRA aplicado unicamente a los tokens de imagen y atencion bidireccional dentro de cada imagen. La ficha se publico el 26 de septiembre de 2026 y se actualizo el 22 de diciembre de 2026, acumulando 4193 descargas.

El modelo resuelve el problema de disponer de un VLM de ~9B parametros ejecutable en llama.cpp, algo que no existia en GGUF hasta la publicacion de este repositorio mediante un fork de llama.cpp (PR #18). Es relevante porque permite ejecutar inferencia multimodal en hardware de consumo (por ejemplo, AMD Ryzen AI Max+ 395 con Radeon 8060S) sin depender de APIs propietarias. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje ZAYA1 + torre de vision Qwen2.5-VL, LoRA solo en tokens de imagen, atencion bidireccional intra-imagen |
| Parametros totales | 9.054.048.760 (aproximadamente 9,05B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el benchmark usa ventanas de 512 tokens; el smoke test usa ubatch de 4096) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q4_K_M (el mmproj de vision solo en F16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura del modelo base ZAYA1-VL-8B se compone del modelo de lenguaje ZAYA1 de Zyphra y una torre de vision Qwen2.5-VL. Sobre los tokens de imagen se aplica un LoRA exclusivo de vision, y la atencion dentro de cada imagen es bidireccional (no causal), comportamiento que la torre de vision declara mediante `clip.vision.decode_non_causal` en el mmproj. El port se realizo en un fork de llama.cpp (PR #18) para habilitar el formato GGUF por primera vez.

Respecto al entrenamiento detallado (numero de tokens, composicion del dataset, RLHF/DPO), la informacion disponible no lo indica; corresponde a la model card original de Zyphra, no a este repositorio de cuantizacion. Si se detalla el proceso de conversion y validacion: el F16 se genero el 26 de septiembre de 2026 desde la rama principal de Zyphra/ZAYA1-VL-8B (commit `2967258fbdfd`), con hashes de origen en `SHA256SUMS-SOURCE`. El Q6_K se cuantizo el 15 de diciembre de 2026 desde el F16 sin matriz de importancia (`llama-quantize ... Q6_K 4`). La validacion frente a la implementacion de referencia de Zyphra (FP32 en CPU) dio 100/101 de acuerdo top-1 en tres preguntas de imagen, tanto en atencion causal como bidireccional.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Comprension de imagenes: describir contenido, colores, formas y texto en imagenes (verificado con una imagen sintetica: cuadrado rojo, circulo azul y texto "HELLO 42").
- Razonamiento visual basico combinado con preguntas de texto.
- Atencion bidireccional intra-imagen, necesaria para el rendimiento esperado en vision.
- Capacidad multimodal en ruta CPU mediante el mmproj F16; en GPU HRX la peticion con imagen aborta en la torre de vision (issue engine#3549) en 1bit OS v2026.49-rc1.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes: no disponible en la informacion.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Descripcion automatica de imagenes en local: el modelo genera descripciones de imagenes (objetos, colores, texto) en hardware de consumo gracias a su huella manejable (5,71-9,71 GB en cuantizacion), util en flujos offline.
- OCR ligero y extraccion de texto: en el ejemplo de validacion reconoce el texto "HELLO 42" de una imagen, adecuado para tareas simples de lectura sin infraestructura en la nube.
- Chat multimodal interactivo: con licencia Apache 2.0 y formato GGUF, se puede desplegar en entornos de desarrollo como asistente conversacional que comenta imagenes.
- Prototipado de aplicaciones visuales embebidas: util en placas con GPU integrada como las que usan Vulkan (Strix Halo), donde se midieron 141 tok/s de decodificacion en Q4_K_M.
- Investigacion reproducible en VLM de ~9B: los ficheros con calidad medida (KLD y top-1 frente a F16) facilitan experimentos controlados de cuantizacion.
- Evaluacion de pipelines de vision en llama.cpp: el port PR #18 y la atencion bidireccional intra-imagen sirven de referencia para integrar modelos de este tipo en pipelines existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de calidad de cuantizacion y rendimiento medidos en la model card son:

| Fichero | Tamano | KLD medio vs F16 | Same top-1 |
|---|---|---|---|
| ZAYA1-VL-8B-F16.gguf (referencia) | 18,17 GB | 0,0000 | 100,00 % |
| ZAYA1-VL-8B-Q8_0.gguf | 9,71 GB | 0,0065 | 96,81 % |
| ZAYA1-VL-8B-Q6_K.gguf | 7,56 GB | 0,0194 | 92,75 % |
| ZAYA1-VL-8B-Q4_K_M.gguf | 5,71 GB | 0,0955 | 84,51 % |

Medicion realizada con `llama-perplexity --kl-divergence` sobre wikitext-2 (8 x 512 tokens, CPU, `-ngl 0`, 4 hilos, referencia F16 con PPL 14,6208 ± 0,9983).

Rendimiento medido en AMD Ryzen AI Max+ 395 (Radeon 8060S, Vulkan/HRX) con Q4_K_M: prefill pp512 2814 ± 371 tok/s; decode tg128 141 ± 13,8 tok/s. En modo CPU con F16 (Strix Halo, Vulkan): decode 38-51 tok/s. La velocidad del Q8_0 en HRX no se ha medido.

## Requisitos de hardware

- VRAM estimada (solo pesos del lenguaje, sin mmproj): ~18,2 GB en F16; ~9,7 GB en Q8_0; ~7,6 GB en Q6_K; ~5,7 GB en Q4_K_M. El mmproj de vision (F16) anade peso adicional no especificado.
- GPU recomendadas: ninguna especificada por el autor; se midio en AMD Ryzen AI Max+ 395 (Radeon 8060S, 128 GB de memoria compartida) con Vulkan. H100/A100/RTX 4090 no se han probado en la informacion disponible.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M ocupan 5,71 GB y Q8_0 9,71 GB, viables en tarjetas de 12-16 GB de VRAM.
- Opciones de despliegue: llama.cpp (fork de 1bit-MONSTER, PR #18) y el motor 1bit; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 141 tok/s de decode y 2814 tok/s de prefill con Q4_K_M en Strix Halo (HRX); 38-51 tok/s con F16 en CPU/Vulkan. Q8_0 sin medir en HRX.
- Nota importante: las peticiones con imagen abortan en la torre de vision sobre GPU HRX en 1bit OS v2026.49-rc1; hay que usar `--device cpu` para vision. El texto no se ve afectado. Para imagenes en llama.cpp se recomienda `-b 4096 -ub 4096` para decodificar cada imagen en un unico ubatch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Vision |
|---|---|---|---|---|---|
| ZAYA1-VL-8B (GGUF, este repo) | 9,05B | no disponible | Apache 2.0 | Si (F16, Q8_0, Q6_K, Q4_K_M) | Si (Qwen2.5-VL) |
| Zyphra/ZAYA1-VL-8B (original) | 9,05B (base) | no disponible | Apache 2.0 | No (transformers rama `zaya1-vl`) | Si |
| Zyphra ZAYA1-8B (solo texto) | no detallado | no disponible | Apache 2.0 | No procede en este repo | No |

No se detallan alternativas de terceros (otros VLM de ~8-9B) en la informacion disponible. La comparativa directa entre F16 GGUF y la implementacion de Zyphra mostro 100/101 de acuerdo top-1 en tres preguntas de imagen, y que la rama de vision no altera el rendimiento en texto (perplejidad en wikitext dentro de 95/96 frente a FP32).

## Limitaciones y advertencias

- Aviso explicito del autor: el Q6_K (92,75 %) y el Q4_K_M (84,51 %) no alcanzan el umbral de calidad de la familia (95 % de same top-1) y se publican como escalones medidos, no como recomendaciones. El fichero recomendado es Q8_0 (96,81 %).
- Sesgos conocidos: no disponibles; el modelo hereda los sesgos de los datos de entrenamiento de ZYphra, no documentados aqui.
- Riesgo de alucinacion: no cuantificado en la informacion. En descripciones visuales y OCR la calidad depende de la imagen y del fichero de cuantizacion usado.
- Contexto e idiomas: no se especifican. Las mediciones usan ventanas de 512 tokens; no consta la longitud maxima real.
- Restricciones de licencia: Apache 2.0 permite uso comercial; conviene revisar tambien la licencia de la torre de vision Qwen2.5-VL y la del modelo base original.
- Caveat de produccion: en 1bit OS v2026.49-rc1 sobre GPU HRX, las peticiones con imagen abortan (engine#3549); usar la ruta CPU para vision. No hay ruta Loom definida para ZAYA1 (tarea engine#3741).
- El repositorio ocupa 66,4 GB totales (varios ficheros de cuantizacion), no es el tamano de un despliegue individual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/ZAYA1-VL-8B-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1-VL-8B
- Fork de llama.cpp con el soporte ZAYA1-VL (PR #18): https://github.com/1bit-MONSTER/llama.cpp/pull/18
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Issue de vision en GPU HRX: https://github.com/1bit-MONSTER/engine/issues/3549
- Tarea de port Loom/ZAYA1: https://github.com/1bit-MONSTER/engine/issues/3741
- Familias de modelos de 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
