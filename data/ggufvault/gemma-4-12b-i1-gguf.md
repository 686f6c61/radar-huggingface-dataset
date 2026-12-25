# ggufvault/gemma-4-12B-i1-GGUF

## Resumen

gemma-4-12B-i1-GGUF es una cuantización en formato GGUF del modelo multimodal google/gemma-4-12B, publicada por el usuario ggufvault el 22 de diciembre de 2026. El paquete emplea cuantización ponderada por matriz de importancia (iMatrix) en el nivel IQ4_XS, con un único archivo de 6,88 GB que reduce el peso del modelo original (11.907.350.576 parámetros según los metadatos del Hub) a unos 4,25 bits por peso. Está pensado para su ejecución local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base pertenece a la familia Gemma 4 de Google y se distribuye bajo la arquitectura `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`), una arquitectura multimodal del tipo *any-to-any* que, según los resultados publicados por el autor original, cubre texto, visión y audio. La ficha resulta relevante ahora porque permite desplegar un modelo de casi 12.000 millones de parámetros con capacidades multimodales en hardware de consumo con alrededor de 8,4 GB de VRAM o RAM.

Nota importante: la model card del repositorio no detalla la longitud de contexto, los idiomas soportados ni los datos de entrenamiento del modelo base; los únicos datos de referencia son los benchmarks copiados de la ficha de google/gemma-4-12B, que incluyen una fila de contexto largo MRCR v2 hasta 128k.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (gemma4_unified); multimodal any-to-any según etiquetas del repositorio |
| Parametros totales | 11.907.350.576 (11,96B según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card del repositorio (los benchmarks del modelo base incluyen MRCR v2 8 needle 128k) |
| Tipos de cuantizacion | IQ4_XS (iMatrix, ~4,25 bpw); los K-quants estáticos Q8_0, Q6_K, Q5_K_M y Q4_K_M se publican en ggufvault/gemma-4-12B-GGUF |
| Idiomas soportados | no disponible (la model card no especifica lista de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (un archivo de 6,88 GB; incluye imatrix.dat de calibración) |

## Arquitectura y entrenamiento

El modelo base utiliza la arquitectura `gemma4_unified`, identificada en la model card como `Gemma4UnifiedForConditionalGeneration`. Las etiquetas del repositorio incluyen `image-text-to-text` y `any-to-any`, y los benchmarks del modelo base tienen secciones diferenciadas de texto, visión, audio y contexto largo, lo que indica que se trata de un modelo multimodal con codificadores para imagen y audio además del decodificador de texto. No se ha publicado en la información disponible el detalle de capas, mecanismo de atención, número de cabezas ni si emplea mezcla de expertos.

El entrenamiento del modelo base no se documenta en la model card analizada: no hay datos sobre volumen de tokens, composición del dataset, RLHF, DPO ni innovaciones técnicas concretas. Lo que sí se documenta es el proceso de cuantización de este repositorio: una cuantización ponderada por matriz de importancia (imatrix) con el fichero de calibración `imatrix.dat`, generado sobre el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este corpus estratifica chat multi-turno, llamadas a herramientas, razonamiento matemático con cadena de pensamiento y fragmentos de código, y la cuantización usa un bloqueo de tensores identificado como `kaggle_27b_q8` con un `imatrix.dat` incluido en el repositorio.

## Capacidades

- Generación de texto con el formato de turnos de Gemma 4 (`<turn|>` y `<eos>` como tokens de parada) y valores por defecto de muestreo `temperature=1.0`, `top_p=0.95`, `top_k=64`.
- Capacidades multimodales de imagen a texto y *any-to-any* declaradas en las etiquetas del repositorio (`image-text-to-text`, `any-to-any`).
- Procesamiento de audio según los benchmarks del modelo base (CoVoST, FLEURS).
- Contexto largo: los resultados del modelo base incluyen MRCR v2 con 8 agujas hasta 128k.
- Razonamiento matemático y de código: los benchmarks del modelo base incluyen AIME 2026, LiveCodeBench v6, Codeforces ELO, GPQA Diamond y BigBench Extra Hard.
- Uso de herramientas y agentes: los benchmarks Tau2 del modelo base evalúan selección de herramientas; el corpus de calibración iMatrix incluye datos de *tool calling*.
- Multilingüismo: MMMLU evaluado en el modelo base (83,4%).
- Modo de razonamiento tipo *think*: los benchmarks del modelo base recogen variantes "no tools" y comparan con Gemma 3 27B "(no think)"; la model card de la cuantización no detalla más.
- Compatibilidad con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, además de la librería `transformers`.

## Casos de uso

- Ejecución local en portátil o torre con 8 GB de VRAM: desplegar el archivo IQ4_XS en Ollama o LM Studio permite tener un modelo multimodal de 12B en una GPU de consumo (por ejemplo, una RTX 3060 Ti o RTX 4070) con un consumo de memoria en torno a 8,4 GB.
- Asistente de documentación técnica con imágenes: al soportar entrada de imagen y texto, se puede integrar en un flujo que reciba capturas de diagramas de arquitectura o errores de consola y devuelva explicaciones y parches de código; la cuantización iMatrix preserva mejor la calidad en las capas sensibles si el corpus de calibración incluye código (lo incluye).
- Prototipado de pipelines de código asistido: los datos de calibración incluyen `python_code_instructions_18k_alpaca` y cadena de pensamiento matemática de GSM8K, lo que sugiere un comportamiento razonable en generación de scripts y resolución de problemas aritméticos, aunque sin evaluaciones *post-cuantización* publicadas.
- Clasificación y extracción de información sobre conversaciones multi-turno: el corpus Hybrid v6 incluye chat multi-turno y tool calling, adecuado para agentes conversacionales internos que necesiten invocar funciones externas.
- Evaluación offline en entornos sin conexión: el formato GGUF de un solo archivo y 6,88 GB permite copiar el modelo a máquinas aisladas y ejecutarlo con llama.cpp sin dependencias de red.
- Aplicaciones multimodales de audio: los benchmarks FLEURS y CoVoST del modelo base indican transcripción o traducción de voz, aunque la model card no documenta el soporte de audio en la cuantización; conviene validarlo empiricamente antes de producción.
- Servicio local en estaciones de trabajo con LM Studio o Jan para experimentación en visión por computador documental (OmniDocBench 1.5 del modelo base, 0,164 de distancia de edición media).

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo base google/gemma-4-12B antes de la cuantización; no hay benchmarks del modelo IQ4_XS. La model card incluye la etiqueta `eval-results` pero no enumera resultados de la versión cuantizada.

| | Gemma 4 31B | Gemma 4 26B A4B | Gemma 4 12B Unified | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (no think) |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| MMLU Pro | 85,2% | 82,6% | 77,2% | 69,4% | 60,0% | 67,6% |
| AIME 2026 no tools | 89,2% | 88,3% | 77,5% | 42,5% | 37,5% | 20,8% |
| LiveCodeBench v6 | 80,0% | 77,1% | 72,0% | 52,0% | 44,0% | 29,1% |
| Codeforces ELO | 2150 | 1718 | 1659 | 940 | 633 | 110 |
| GPQA Diamond | 84,3% | 82,3% | 78,8% | 58,6% | 43,4% | 42,4% |
| Tau2 (media de 3) | 76,9% | 68,2% | 69,0% | 42,2% | 24,5% | 16,2% |
| HLE no tools | 19,5% | 8,7% | 5,2% | - | - | - |
| HLE with search | 26,5% | 17,2% | - | - | - | - |
| BigBench Extra Hard | 74,4% | 64,8% | 53,0% | 33,1% | 21,9% | 19,3% |
| MMMLU | 88,4% | 86,3% | 83,4% | 76,6% | 67,4% | 70,7% |
| **Vision** |  |  |  |  |  |  |
| MMMU Pro | 76,9% | 73,8% | 69,1% | 52,6% | 44,2% | 49,7% |
| OmniDocBench 1.5 (distancia de edición media, menor es mejor) | 0,131 | 0,149 | 0,164 | 0,181 | 0,290 | 0,365 |
| MATH-Vision | 85,6% | 82,4% | 79,7% | 59,5% | 52,4% | 46,0% |
| MedXPertQA MM | 61,3% | 58,1% | 48,7% | 28,7% | 23,5% | - |
| **Audio** |  |  |  |  |  |  |
| CoVoST | - | - | 38,5* | 35,54 | 33,47 | - |
| FLEURS (menor es mejor) | - | - | 0,069* | 0,08 | 0,09 | - |
| **Long Context** |  |  |  |  |  |  |
| MRCR v2 8 needle 128k (media) | 66,4% | 44,1% | 43,4% | 25,4% | 19,1% | 13,5% |

No se han publicado resultados de benchmarks de la cuantización IQ4_XS específica en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8,4 GB de RAM/VRAM mínimos según la model card para el archivo IQ4_XS de 6,88 GB (con overhead de contexto y KV cache adicional).
- GPU recomendadas: no se indican modelos concretos en la documentación; por el tamaño, tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti 8 GB, RTX 3070 8 GB, RTX 4060 Ti 16 GB, RTX 4070/4070 Ti, RTX 4080, RTX 4090) son candidatas razonables para el archivo IQ4_XS; A100 o H100 no son necesarias para esta cuantización.
- Cabe en GPU de consumo: sí, con tarjetas de 8 GB o más si se limita el tamaño de contexto; también puede ejecutarse con CPU y memoria del sistema.
- Opciones de despliegue: llama.cpp (`llama serve -hf ggufvault/gemma-4-12B-i1-GGUF`), Ollama, LM Studio, Jan, Open WebUI, y la librería `transformers` (siendo un GGUF, la vía práctica es llama.cpp).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-12B-i1-GGUF (IQ4_XS) | 11,96B | no disponible en la ficha (base evaluado hasta 128k en MRCR v2) | Sin resultados post-cuantización; base: MMLU Pro 77,2%, LiveCodeBench 72,0%, GPQA Diamond 78,8% | apache-2.0 | Hugging Face (ggufvault); versiones estáticas Q4_K_M etc. en ggufvault/gemma-4-12B-GGUF |
| Gemma 4 26B A4B | no disponible en detalle (etiqueta de familia) | no disponible | MMLU Pro 82,6%, AIME 2026 88,3%, LiveCodeBench 77,1% | apache-2.0 (según la ficha) | Hugging Face (google/gemma-4-*) |
| Gemma 4 E4B | no disponible en detalle | no disponible | MMLU Pro 69,4%, LiveCodeBench 52,0%, GPQA 58,6% | apache-2.0 | Hugging Face (google/gemma-4-*) |
| Gemma 3 27B (no think) | 27B aprox. | no disponible | MMLU Pro 67,6%, LiveCodeBench 29,1%, GPQA 42,4% | apache-2.0 | Hugging Face (familia Gemma 3) |

No se han encontrado en la información disponible comparativas con modelos de otros proveedores.

## Limitaciones y advertencias

- No hay benchmarks publicados para la cuantización IQ4_XS; las cifras mostradas son del modelo base y la degradación por cuantización no está cuantificada.
- La model card no especifica la lista de idiomas soportados ni una longitud de contexto oficial; conviene verificar el contexto máximo en tiempo de ejecución.
- La licencia es apache-2.0 según los metadatos del repositorio y de la model card; el autor no enlaza términos adicionales, pero la licencia real depende del modelo base (google/gemma-4-12B), por lo que conviene revisar la ficha original antes de uso comercial.
- El modelo tiene 11,96B de parámetros y es multimodal; en cuantización IQ4_XS (~4,25 bpw) cabe en 8 GB pero con margen limitado, lo que puede afectar a la longitud de contexto factible en memoria.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks del base incluyen HLE con valores bajos (5,2% sin herramientas), lo que indica limitaciones en razonamiento de alto nivel.
- Los datos de calibración (corpus Hybrid v6) incluyen código, chat y tool calling, por lo que la cuantización está sesgada hacia ese tipo de uso; no hay evidencia de calidad preservada en audio o visión.
- El repositorio solo contiene IQ4_XS y `imatrix.dat`; si se requiere mayor precisión hay que usar el repositorio `ggufvault/gemma-4-12B-GGUF`.
- No se documentan sesgos conocidos en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-12B-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Repositorio de K-quants estáticos: https://huggingface.co/ggufvault/gemma-4-12B-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/ggufvault
- Fichero IQ4_XS (6,88 GB): https://huggingface.co/ggufvault/gemma-4-12B-i1-GGUF/resolve/main/gemma-4-12B.i1-IQ4_XS.gguf
- Fichero de calibración imatrix.dat: https://huggingface.co/ggufvault/gemma-4-12B-i1-GGUF/resolve/main/imatrix.dat
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
