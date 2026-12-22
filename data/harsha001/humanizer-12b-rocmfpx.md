# Harsha001/humanizer-12b-ROCmFPX

## Resumen

humanizer 12B es un fine-tune de Gemma 4 12B desarrollado por jialinyyzz, orientado a reescribir borradores generados por IA en ingles y chino para que suenen a escritura humana, preservando cifras, fechas, nombres y citas. Este repositorio concreto, publicado por Harsha001, distribuye el modelo en formato ROCmFPX GGUF, un fork de llama.cpp con tipos de peso de baja precision pensados para GPUs AMD (Vulkan y HIP/ROCm), incluida la APU Strix Halo.

El modelo tiene 11.907.350.904 parametros y se distribuye en cuatro cuantizaciones (8, 6 y dos de 4 bits) con escalas por tensor para compensar el rango dinamico reducido de los pesos. El repositorio ocupa 35,2 GB y acumula 6.195 descargas. La licencia es Apache 2.0.

Su relevancia actual es doble: por un lado cubre una tarea concreta de post-procesado de texto (humanizacion de borradores) con fidelidad factual verificada; por otro, sirve como banco de pruebas de cuantizacion de baja precision en hardware AMD, un ecosistema con menos herramientas maduras que el de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es un fine-tune de Gemma 4 12B; arquitectura interna no detallada en la informacion) |
| Parametros totales | 11.907.350.904 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `-c 8192` |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q6_0_ROCMFPX (6 bits, etiquetado como Q6_K en el nombre de fichero), Q4_0_ROCMFP4_STRIX, Q4_0_ROCMFP4_FAST |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (ROCmFPX, fork de llama.cpp; requiere HV3002/ROCmFPX de 23 de octubre de 2026 o posterior) |

Tamano de cada fichero:

| Fichero | Tamano | KL a BF16 | Mismo top token |
|---|---:|---:|---:|
| `humanizer-12b-Q8_0_ROCMFPX.gguf` | 12,3 GB | 0,00024 | 99,3% |
| `humanizer-12b-Q6_K_ROCMFPX.gguf` | 9,8 GB | 0,0023 | 97,8% |
| `humanizer-12b-Q4_0_ROCMFP4_STRIX.gguf` | 6,7 GB | 0,040 | 91,9% |
| `humanizer-12b-Q4_0_ROCMFP4_FAST.gguf` | 6,3 GB | 0,047 | 90,8% |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Gemma 4 12B realizado por jialinyyzz (v2), especializado en reescritura de texto. No se detalla en la informacion disponible la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Las etiquetas del repositorio incluyen `gemma4`, `humanizer`, `text-rewriting` e `imatrix`, y el modelo base declara cuantizaciones entrenadas con "quantization-aware training" en 2, 3 y 4 bits en su propio repositorio GGUF.

La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en la cuantizacion. ROCmFPX almacena una escala por bloque de pesos como float de 8 bits (UE4M3) con paso minimo 2^-10; como los pesos de este modelo son pequenos (el maximo tipico en un bloque de 32 ronda 0,02-0,04), casi todos los bloques quedaban atrapados en la escala minima y el fichero rendia como uno de 6 bits. La solucion aplicada multiplica cada matriz de pesos por una potencia de dos (2^7 a 2^10) antes de cuantizar y guarda la inversa como `<name>.scale`, que el fork vuelve a multiplicar tras el producto de matrices. La matriz de embedding y salida compartida no admite ese escalado, por lo que usa un tipo estandar de llama.cpp: Q8_0 en el fichero de 8 bits, Q6_K en el de 6 bits y STRIX, y ROCmFP4 en el FAST.

Efecto medido de las escalas por tensor (KL a BF16):

| Precision | ROCmFPX sin escalas | ROCmFPX con escalas |
|---|---:|---:|
| 8 bits | 0,0112 | 0,00024 |
| 6 bits | 0,0080 | 0,0023 |
| 4 bits STRIX | 0,053 | 0,040 |
| 4 bits FAST | 0,064 | 0,047 |

El proceso de generacion fue: partir del GGUF BF16 de jialinyyzz/humanizer-GGUF (sha256 verificado), construir una importance matrix con texto general de calibracion (`calibration_datav3`, trozos de 512 tokens) y ejecutar `llama-quantize --imatrix` con `LLAMA_ROCMFPX_TENSOR_SCALE=1` desde HV3002/ROCmFPX. Solo cambia la cuantizacion de pesos: tokenizer, plantilla de chat y valores de muestreo por defecto se heredan sin cambios.

## Capacidades

- Reescritura de texto: convierte borradores con estilo de IA en texto con apariencia humana, en ingles y chino.
- Preservacion de hechos: mantiene cifras, fechas, nombres, anos y cantidades; en la prueba del autor, los cinco hechos de un borrador de prueba sobrevivieron en todos los ficheros con decodificacion greedy en CPU.
- Generacion de texto en modalidad de completion, no de chat segun la model card ("The model does text completion, not chat").
- Multilingue limitado a dos idiomas: ingles y chino.
- No se documentan tool calling, function calling, capacidades de agente, modo de razonamiento ni vision en la informacion disponible.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con plantillas Jinja (`--jinja` en el ejemplo de ejecucion).

## Casos de uso

- Humanizacion de contenidos editoriales: redactar un borrador con un LLM y pasarlo por humanizer para eliminar marcas estilisticas reconocibles antes de publicar en blog o web, con la garantia de que cifras y nombres citados no se alteran.
- Post-procesado de resumenes financieros o informes: el modelo conserva importes, fechas y nombres propios, lo que permite reescribir resumenes generados automaticamente sin riesgo de cambiar datos economicos.
- Localizacion editorial en chino e ingles: reescribir textos traducidos o generados en cualquiera de los dos idiomas para que suenen naturales en la otra lengua, manteniendo terminologia y referencias.
- Limpieza de correos y comunicaciones internas generadas por IA: pasar plantillas generadas por modelos generales para reducir el tono roboticos en comunicaciones de empresa.
- Pipeline de evaluacion de cuantizaciones en AMD: usar los cuatro ficheros como banco de pruebas para medir deriva KL y velocidad en GPUs AMD (RX 7900, Strix Halo) con el fork ROCmFPX.
- Despliegue local en APU Strix Halo: el fichero Q4_0_ROCMFP4_STRIX (6,7 GB) esta pensado para caber y correr en memoria unificada de una APU Strix Halo, permitiendo reescritura local sin GPU dedicada.
- Generacion asistida con requisitos de fidelidad factual: cualquier tarea donde se reescriba texto con datos verificables (actas, notas de prensa, fichas tecnicas) y no se tolere la invencion de cifras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas reportadas son de fidelidad de cuantizacion frente al BF16 del autor:

| Metrica | Q8_0 ROCmFPX | Q6_K ROCmFPX | Q4_0 STRIX | Q4_0 FAST |
|---|---:|---:|---:|---:|
| KL a BF16 | 0,00024 | 0,0023 | 0,040 | 0,047 |
| Mismo top token | 99,3% | 97,8% | 91,9% | 90,8% |
| Tamano | 12,3 GB | 9,8 GB | 6,7 GB | 6,3 GB |

Comparacion con ficheros estandar de llama.cpp del mismo modelo, medidos igual:

| Fichero estandar | Tamano | KL a BF16 | Mismo top token |
|---|---:|---:|---:|
| Q8_0 | 12,7 GB | 0,00064 | 98,8% |
| Q6_K | 10,0 GB | 0,0026 | 97,8% |
| Q4_K_M | 7,4 GB | 0,0186 | 94,1% |

Metodologia: `llama-perplexity --kl-divergence` contra el BF16 del autor, 40 trozos de 512 tokens de wikitext-2 en ingles, ejecutado en GPU tras expandir cada fichero a F16. El KL mide la deriva media de probabilidades del siguiente token; "mismo top token" mide la coincidencia del token mas probable. A 4 bits, un Q4_K_M estandar queda mas cerca del modelo completo que los ficheros ROCmFP4, que priorizan velocidad y tamano.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,3 GB (Q8_0), 9,8 GB (Q6_K), 6,7 GB (STRIX) y 6,3 GB (FAST), mas overhead de contexto KV; el ejemplo usa `-c 8192`.
- GPUs recomendadas: AMD con soporte Vulkan o HIP/ROCm; el ejemplo de compilacion cita `gfx1151` (Strix Halo) y `gfx1100` (RX 7900). No se mencionan GPU NVIDIA en la model card.
- Cabe en GPU de consumo: los ficheros de 4 bits (6,3-6,7 GB) caben en GPUs de 8 GB o superiores; el de 6 bits en 12 GB; el de 8 bits en 16 GB o mas. La model card no confirma pruebas en hardware concreto.
- Opciones de despliegue: exclusivamente llama-server del fork HV3002/ROCmFPX compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON`. Stock llama.cpp, LM Studio, Ollama y otras builds de ROCmFPX pueden no cargar estos ficheros por las escalas por tensor.
- Latencia y throughput: no disponibles. La model card indica explicitamente que estos ficheros no se han probado aun en hardware AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| humanizer 12B ROCmFPX (este) | 11,9 B | no disponible | Reescritura en, zh; cuantizacion AMD | Apache 2.0 | GGUF ROCmFPX en HF |
| humanizer 12B GGUF (jialinyyzz) | 11,9 B | no disponible | Reescritura en, zh; QAT 2/3/4 bits | Apache 2.0 | GGUF estandar en HF |
| Gemma 4 12B (base) | 12 B aprox. | no disponible | Modelo generalista | no disponible | no disponible |

No hay datos de benchmarks comparativos entre humanizer y modelos generalistas en la informacion disponible. La comparacion relevante es entre las dos distribuciones GGUF de humanizer: la de jialinyyzz ofrece ficheros estandar compatibles con llama.cpp y cuantizaciones entrenadas con quantization-aware training; la de Harsha001 ofrece formatos ROCmFPX con escalas por tensor, mas precisos en 8 y 6 bits que sus equivalentes estandar, pero a costa de requerir un fork especifico y sin pruebas publicadas en AMD.

## Limitaciones y advertencias

- Solo ingles y chino; no se garantiza calidad en otros idiomas.
- Es un modelo de completion, no de chat segun la model card; el uso conversacional puede requerir ajuste de plantilla.
- No esta probado en hardware AMD todavia, segun declaracion explicita del autor.
- Requiere HV3002/ROCmFPX de 23 de octubre de 2026 o posterior; no carga en llama.cpp estandar, LM Studio ni Ollama.
- A 4 bits, la deriva KL (0,040-0,047) es mayor que la de un Q4_K_M estandar (0,0186); para maxima fidelidad conviene Q8_0 o Q6_K.
- No es una release oficial de humanizer; todo el merito del modelo es de jialinyyzz.
- La medicion de KL se hizo sobre texto general de Wikipedia, no sobre datos de reescritura; el autor indica que el Q4_K_M estandar del modelo base dio 0,021 en datos de reescritura frente a 0,0186 en este test.
- Riesgo de alucinacion: no se documenta tasa; la prueba de cinco hechos es una verificacion puntual, no una garantia.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (Gemma 4) puede tener sus propios terminos no detallados aqui.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/humanizer-12b-ROCmFPX
- Modelo base: https://huggingface.co/jialinyyzz/humanizer
- GGUF del autor original: https://huggingface.co/jialinyyzz/humanizer-GGUF
- Fork ROCmFPX usado: https://github.com/HV3002/ROCmFPX
- ROCmFPX (repo referenciado): https://github.com/charlie12345/ROCmFPX
- Modelo relacionado del mismo autor: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
