# kingjones777/Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF

## Resumen

Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF es una cuantización comunitaria del modelo Qwen3.8-27B de Alibaba Qwen, publicada por el usuario kingjones777. No se trata de un modelo nuevo, sino de una conversión a formato GGUF optimizada específicamente para el hardware AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151, GPU Radeon 8060S) usando un formato de tensor propietario denominado ROCmFP4 que solo existe en el fork ROCmFPX de llama.cpp. El modelo base tiene 26.895.998.464 parámetros (aproximadamente 27B) y una licencia Apache 2.0.

La relevancia de esta ficha no está en la cuantización en sí, sino en el trabajo de ajuste del cabezal de predicción multi-token (MTP) que el autor incluye y documenta. Según sus mediciones, el ajuste del MTP eleva el throughput de decodificación de 10,70 tok/s (Q4_K_M de referencia) a 30,30 tok/s en contexto de 8K, un factor de 2,83×, manteniendo paridad de perplejidad (5,8877 frente a 5,8926). El autor publica además la curva de profundidad de especulación, señalando que el valor por defecto de llama.cpp (`--spec-draft-n-max` = 16) rinde aproximadamente la mitad que el óptimo, situado en 3-4.

El repositorio ocupa 120,9 GB e incluye varias variantes (STRIX, STRIX_LEAN, FAST y una versión con imatrix y cabezal en Q6_K). El modelo está etiquetado como orientado a razonamiento, soporta tool calling y visión según las pruebas del autor, y está pensado para despliegue local en equipos con memoria unificada de 128 GB. No se dispone de información sobre los idiomas soportados ni sobre benchmarks estándar del modelo base en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B); cuantización GGUF con cabezal MTP para decodificación especulativa |
| Parámetros totales | 26.895.998.464 (aproximadamente 27B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 65.536 validados según el autor; 32.768 en el ejemplo de despliegue |
| Tipos de cuantización | ROCmFP4 (tipos ggml 103, 105, 106); variante Q4_0 con imatrix y cabezal/embeddings en Q6_K |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer de aproximadamente 27B parámetros desarrollado por Alibaba Qwen. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO. El modelo está etiquetado como orientado a razonamiento y conversación, con soporte de tool calling y capacidades de visión según las pruebas del autor de la cuantización.

La innovación técnica de esta publicación es la cuantización ROCmFP4, un formato de tensor en tiempo de ejecución que solo existe en el fork ROCmFPX de llama.cpp y que está diseñado para el hardware gfx1151 de AMD. El autor incluye además el cabezal de predicción multi-token (MTP) para decodificación especulativa, con una curva de ajuste publicada: la aceptación de tokens borrador alcanza 0,926 con `n-max` = 4, y el óptimo de throughput se sitúa en 3-4 en lugar del valor por defecto de 16. La variante más reciente añade ponderación por matriz de importancia (imatrix) obtenida de una calibración agéntica, con los tensores `output.weight` y `token_embd.weight` elevados a Q6_K, y un censo de 866 tensores (82 de tipo 100, 421 de tipo 101).

## Capacidades

- Generación de texto y razonamiento: el modelo está etiquetado como orientado a razonamiento y admite modo thinking (desactivable con `--think off`).
- Tool calling / function calling: el autor reporta 7/7 llamadas correctas con `tool_choice` en modo required y 7/7 en modo auto, y de nuevo 7/7 con thinking activado.
- Visión: el autor reporta 4/4 en una prueba de verdad espacial y funcionamiento con `-fa on` (flash attention).
- Decodificación especulativa mediante cabezal MTP, con aceptación de 0,926 a `n-max` = 4 y 1078/1467 tokens borrador aceptados en generación de código.
- Generación de código: medida en 6 prompts con hasta 256 tokens cada uno, con media de 64,0 tok/s (rango 53,0-81,2).
- Capacidades multilingües: no disponible en la información proporcionada.
- Conversación multi-turno: la etiqueta `conversational` y el pipeline `text-generation` lo indican, aunque no hay detalles adicionales.

## Casos de uso

- Asistencia de código en local sobre hardware Strix Halo: el modelo genera código a 64,0 tok/s de media en las pruebas del autor, con tool calling fiable (7/7), lo que permite integrarlo en flujos de edición y refactorización sin conexión a la nube.
- Agentes autónomos con razonamiento multi-paso: el modo thinking y el tool calling verificados permiten cadenas de razonamiento con invocación de herramientas, adecuadas para tareas de automatización en escritorio.
- Procesamiento de documentos largos: con 65.536 tokens de contexto validados y preprocesado de prompts a 627,7-680,0 tok/s, es viable analizar contratos, informes o bases de código extensas en una sola pasada.
- Despliegue en estación de trabajo con memoria unificada: el modelo cabe en 13,33-13,75 GiB y arranca en frío en 6,3 s con `-dio`, lo que facilita su uso como servicio local persistente en un Ryzen AI Max+ 395 con 128 GB.
- Análisis de imágenes con descripción textual: la capacidad de visión reportada (4/4 en verdad espacial) permite tareas de captioning, extracción de información de capturas o verificación visual básica.
- Prototipado de pipelines de inferencia con decodificación especulativa: la curva MTP publicada y el soporte del fork ROCmFPX permiten experimentar con ajustes de `--spec-draft-n-max` y medir el impacto en throughput.
- Servicio de chat conversacional de baja latencia en local: con 30,30 tok/s en contexto de 8K y MTP ajustado, es adecuado para interfaces conversacionales en entornos sin GPU dedicada de gran tamaño.

## Benchmarks y rendimiento

Mediciones del autor sobre AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.2.4, contexto 65.536, batch 1, greedy, 256 tokens generados, mediana de 3-5 repeticiones:

| Métrica | ROCmFP4-STRIX | Q4_K_M (referencia) |
|---|---:|---:|
| Decodificación 8K sin especulación | 13,46 tok/s | 10,70 tok/s |
| Decodificación 8K con MTP ajustado | 30,30 tok/s | No disponible |
| Decodificación 32K sin especulación | 12,58 tok/s | 10,12 tok/s |
| Preprocesado de prompt 8K | 317,6 tok/s | 306,0 tok/s |
| Perplejidad (wikitext-2, held out) | 5,8877 ± 0,068 | 5,8926 ± 0,069 |
| Carga en frío (13,7 GiB, `-dio`) | 6,3 s | 9,4 s |
| Aceptación MTP (`n-max` 4) | 0,926 | No aplica |

Mediciones de la variante con imatrix y cabezal Q6_K (release 0.22.8, 2026-12-13):

| Métrica | Resultado |
|---|---:|
| Preprocesado, prompt de 1566 tokens | 680,0 tok/s |
| Generación tras ese prompt (hasta 256 tokens) | 31,0 tok/s |
| Preprocesado, prompt de 13.384 tokens | 663,6 tok/s |
| Generación tras ese prompt | 23,4 tok/s |
| Preprocesado, prompt de 26.821 tokens | 627,7 tok/s |
| Generación tras ese prompt | 22,0 tok/s |
| Generación de código, 6 prompts, media (rango) | 64,0 tok/s (53,0-81,2) |
| Tool calls correctas, required / auto | 7/7 / 7/7 |
| Perplejidad (corpus de 6K tokens, contexto 4096) | 5,2830 |
| Divergencia KL frente a logits BF16 (wikitext-2) | 0,033983 |
| Acuerdo top-1 | 91,078 % |

El autor compara esta última variante con el archivo Unsloth UD-Q4_K_XL, que mide 5,1989 de perplejidad, 0,006348 de divergencia KL y 95,858 % de acuerdo top-1 en las mismas pruebas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 13,33-13,75 GiB para las variantes ROCmFP4; 17,67 GiB para la referencia Q4_K_M.
- Hardware validado: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) y 128 GB de memoria unificada, ROCm 7.2.4.
- GPU recomendadas: exclusivamente GPUs AMD gfx1151 (Strix Halo); el formato ROCmFP4 solo existe en el fork ROCmFPX de llama.cpp y no es compatible con CUDA ni con llama.cpp estándar.
- Cabe en GPU de consumo: sí, en equipos con memoria unificada de 128 GB como el Ryzen AI Max+ 395; no se reporta compatibilidad con GPUs discretas de consumo convencionales.
- Opciones de despliegue: fork ROCmFPX de llama.cpp y el servidor Super ROC (release 0.22.8) del mismo autor; el ejemplo de la model card usa `superroc serve` con `--context 32768`, `--think off` y `--speculative dflash2`.
- Latencia y throughput: preprocesado de 627,7-680,0 tok/s según longitud de prompt; generación de 22,0-31,0 tok/s sin especulación según contexto, y 30,30 tok/s con MTP ajustado en 8K; generación de código con media de 64,0 tok/s.
- Carga en frío: 6,3 s para 13,7 GiB con `-dio`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-ROCmFP4-STRIX (esta ficha) | 26,9B | 65.536 validados | GGUF ROCmFP4 | Apache 2.0 | Hugging Face, requiere fork ROCmFPX |
| Qwen3.8-27B Q4_K_M (ggml-org) | 26,9B | No disponible | GGUF Q4_K_M | Apache 2.0 | Hugging Face, llama.cpp estándar |
| Qwen3.8-27B UD-Q4_K_XL (Unsloth) | 26,9B | No disponible | GGUF Q4_K_XL | Apache 2.0 | Hugging Face, llama.cpp estándar |
| Qwen3.8-27B (modelo base, BF16) | 26,9B | No disponible | Safetensors | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que la información proporcionada no incluye datos de modelos alternativos de otros desarrolladores. En rendimiento medido, la variante ROCmFP4-STRIX con MTP ajustado supera a Q4_K_M en decodificación (30,30 frente a 10,70 tok/s en 8K) y en preprocesado (317,6 frente a 306,0 tok/s), con perplejidad equivalente.

## Limitaciones y advertencias

- El formato ROCmFP4 solo funciona en el fork ROCmFPX de llama.cpp; no es compatible con llama.cpp estándar, Ollama, vLLM, TGI ni GPUs NVIDIA.
- El hardware validado es exclusivamente AMD gfx1151 (Strix Halo); no hay datos de funcionamiento en otras GPUs.
- El valor por defecto de `--spec-draft-n-max` en llama.cpp (16) rinde aproximadamente la mitad que el óptimo (3-4); sin ajuste manual se pierde gran parte de la ventaja del MTP.
- La variante con imatrix y cabezal Q6_K presenta peor perplejidad (5,2830) y menor acuerdo top-1 (91,078 %) que el archivo Unsloth UD-Q4_K_XL (5,1989 y 95,858 %), según las propias mediciones del autor.
- Las cifras de rendimiento provienen del autor y de una única máquina; no hay verificación independiente en la información disponible.
- No se dispone de datos sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas del modelo base.
- El repositorio ocupa 120,9 GB, muy superior al tamaño de una sola variante, lo que puede complicar la descarga selectiva.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.8-27B de forma independiente.
- El autor reconoce que la comparación con otras builds ROCmFP4 se basa solo en el contenido de las model cards, sin ejecutar ni medir builds de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
- Servidor Super ROC: https://github.com/kingjones30/superroc
