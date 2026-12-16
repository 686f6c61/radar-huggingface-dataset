# Harsha001/humanizer-12b-ROCmFPX

## Resumen

humanizer 12B es un modelo de generacion de texto especializado en reescritura de borradores generados por IA para que suenen como escritos por una persona, manteniendo intactos numeros, fechas, nombres y citas. Es un fine-tune de Gemma 4 12B desarrollado por el usuario jialinyyzz, y esta version concreta (Harsha001/humanizer-12b-ROCmFPX) es una cuantizacion en formatos ROCmFPX publicada por Harsha001 para GPUs AMD.

El modelo resuelve un problema concreto: eliminar el estilo "de IA" de textos en ingles y chino sin alterar los hechos verificables que contienen. Con 11.907.350.904 parametros y licencia Apache 2.0, es relevante ahora porque las cuantizaciones ROCmFPX permiten ejecutarlo en GPUs AMD de consumo y en APUs como Strix Halo, algo historicamente limitado en el ecosistema llama.cpp.

Esta ficha se centra en la variante cuantizada ROCmFPX, que requiere un fork especifico de llama.cpp y no es un release oficial del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Gemma 4 12B; detalles internos no disponibles) |
| Parametros totales | 11.907.350.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `-c 8192` |
| Tipos de cuantizacion | Q8_0 ROCmFPX, Q6_0 ROCmFPX (etiquetado Q6_K), ROCmFP4 STRIX, ROCmFP4 FAST |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tipos ROCmFPX con escalas por tensor) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base: solo indica que humanizer v2 es un fine-tune de Gemma 4 12B orientado a reescritura de texto en ingles y chino. No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni si se empleo RLHF o DPO.

La innovacion tecnica destacable de esta variante es el esquema de cuantizacion ROCmFPX. ROCmFPX almacena una escala por bloque de pesos como float de 8 bits (UE4M3) con paso minimo 2^-10. Como los pesos de este modelo son pequenos (el mayor valor tipico de un bloque de 32 ronda 0,02-0,04), una cuantizacion ROCmFPX estandar satura las escalas y degrada la precision. La solucion aplicada multiplica cada matriz de pesos por una potencia de dos (2^7 a 2^10) antes de cuantizar y guarda la inversa como `<name>.scale`, que el fork multiplica de vuelta tras el producto de matrices. La matriz de embedding y salida compartida no admite esa escala y usa tipos estandar de llama.cpp: Q8_0 en el archivo de 8 bits, Q6_K en los de 6 bits y STRIX, y ROCmFP4 en el FAST.

Las cuantizaciones se generaron con `llama-quantize --imatrix` desde el BF16 del autor, con una importance matrix calculada sobre texto general (`calibration_datav3`) en fragmentos de 512 tokens, usando `LLAMA_ROCMFPX_TENSOR_SCALE=1`. El tokenizer, la plantilla de chat y los valores de muestreo por defecto se heredan sin cambios del GGUF original.

## Capacidades

- Generacion de texto y reescritura estilistica: transforma borradores con estilo de IA en texto con tono humano.
- Preservacion de hechos: mantiene numeros, fechas, nombres, anios e importes; la model card reporta una prueba con cinco hechos (fecha, recuento, nombre, anio e importe) que pasan en todos los archivos cuantizados con decodificacion greedy en CPU.
- Multilingue limitado a ingles y chino.
- Conversacional: etiquetado como `conversational` en el Hub.
- Compatible con endpoints (`endpoints_compatible`).
- No se mencionan soporte de tool calling, agentes, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Limpieza de borradores generados por IA en flujos editoriales: el modelo reescribe el texto manteniendo cifras y citas, por lo que puede insertarse como paso final antes de publicar contenido asistido por IA.
- Redaccion de articulos y notas de prensa en ingles o chino: se le entrega un borrador y devuelve una version con estilo humano, reduciendo la deteccion automatica de texto sintetico.
- Localizacion de contenido entre ingles y chino: el soporte bilingue permite reescribir y adaptar textos en ambos idiomas.
- Generacion de documentacion tecnica con datos verificables: al conservar numeros y nombres, es adecuado para resumenes o informes donde los hechos no pueden alterarse.
- Despliegue en hardware AMD de consumo o Strix Halo: las cuantizaciones ROCmFP4 de 6,3-6,7 GB permiten ejecutar el modelo en GPUs AMD con poca VRAM mediante el fork ROCmFPX con backend Vulkan o HIP/ROCm.
- Evaluacion de cuantizaciones de bajo bit: los archivos incluyen metricas KL frente a BF16, utiles como caso de estudio para investigacion en cuantizacion.
- Procesamiento por lotes de textos en servidores AMD: con `llama-server` y `-ngl 999` se puede servir el modelo para reescritura masiva.

## Benchmarks y rendimiento

La model card no publica benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Si publica metricas de fidelidad de cuantizacion frente al BF16 del autor, medidas con `llama-perplexity --kl-divergence` sobre 40 fragmentos de 512 tokens de wikitext-2:

| Archivo | Tamano | KL a BF16 | Mismo token top |
|---|---:|---:|---:|
| Q8_0 ROCmFPX | 12,3 GB | 0,00024 | 99,3% |
| Q6_K ROCmFPX (Q6_0) | 9,8 GB | 0,0023 | 97,8% |
| Q4_0 ROCmFP4 STRIX | 6,7 GB | 0,040 | 91,9% |
| Q4_0 ROCmFP4 FAST | 6,3 GB | 0,047 | 90,8% |
| Stock Q8_0 | 12,7 GB | 0,00064 | 98,8% |
| Stock Q6_K | 10,0 GB | 0,0026 | 97,8% |
| Stock Q4_K_M | 7,4 GB | 0,0186 | 94,1% |

Comparativa del efecto de las escalas por tensor (KL a BF16):

| Precision | ROCmFPX sin escalas | ROCmFPX con escalas |
|---|---:|---:|
| 8 bits | 0,0112 | 0,00024 |
| 6 bits | 0,0080 | 0,0023 |
| 4 bits STRIX | 0,053 | 0,040 |
| 4 bits FAST | 0,064 | 0,047 |

En 4 bits, el Q4_K_M estandar (KL 0,0186) sigue mas cerca del BF16 que los ROCmFP4 de este repo; estos priorizan tamano y velocidad en GPUs AMD.

## Requisitos de hardware

- VRAM estimada: aproximadamente 12,3 GB para Q8_0, 9,8 GB para Q6_K, 6,7 GB para Q4_0 ROCmFP4 STRIX y 6,3 GB para Q4_0 ROCmFP4 FAST, mas overhead de contexto y KV cache (el ejemplo usa `-c 8192`).
- GPU recomendadas: GPUs AMD con soporte ROCm/Vulkan; la model card cita `gfx1151` (Strix Halo) y `gfx1100` (RX 7900). No se mencionan modelos NVIDIA.
- Cabe en GPU de consumo: los archivos de 4 bits (6,3-6,7 GB) caben en GPUs AMD de consumo con 8 GB o mas; el de 8 bits requiere unos 12-13 GB.
- Opciones de despliegue: fork HarshaVardhan3002/ROCmFPX de llama.cpp (build con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`), servidor `llama-server`. No compatible con llama.cpp estandar, LM Studio, Ollama ni otras builds ROCmFPX sin las escalas por tensor.
- Latencia y throughput: no disponibles.
- Advertencia: los archivos no han sido probados en hardware AMD por el autor de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| humanizer-12b-ROCmFPX (esta variante) | 11,9B | no disponible (ejemplo con 8192) | Apache 2.0 | GGUF ROCmFPX | Requiere fork de llama.cpp; orientado a AMD |
| jialinyyzz/humanizer-GGUF (original) | 11,9B | no disponible | Apache 2.0 | GGUF estandar | Incluye QAT de 2, 3 y 4 bits; compatible con llama.cpp estandar |
| jialinyyzz/humanizer (BF16) | 11,9B | no disponible | Apache 2.0 | safetensors/BF16 | Modelo base sin cuantizar |

No se dispone de datos de benchmarks comparativos con otros modelos de reescritura de texto en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay indicacion de otros idiomas.
- No hay datos de sesgos, alucinacion ni evaluaciones de seguridad en la model card.
- Los archivos requieren un fork concreto de llama.cpp (HarshaVardhan3002/ROCmFPX, build del 23 de octubre de 2026 o posterior); no cargan en llama.cpp estandar, LM Studio ni Ollama.
- No estan probados en hardware AMD todavia, segun el propio autor de la cuantizacion.
- En 4 bits, los ROCmFP4 son menos fieles al BF16 que un Q4_K_M estandar; si la fidelidad importa mas que la velocidad, usar Q8_0, Q6_K o los archivos del autor original.
- La cuantizacion se hizo con una importance matrix de texto general, no de datos de reescritura; el autor original uso datos propios de reescritura.
- No es un release oficial de humanizer; todo el credito del modelo corresponde a sus autores.
- La model card incluye una promocion de otro modelo (DeepSeek-V4.1-Flash-1214 para Strix Halo) sin relacion con esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/humanizer-12b-ROCmFPX
- Modelo base: https://huggingface.co/jialinyyzz/humanizer
- GGUF original del autor: https://huggingface.co/jialinyyzz/humanizer-GGUF
- Fork ROCmFPX usado: https://github.com/HarshaVardhan3002/ROCmFPX
- ROCmFPX (referencia): https://github.com/charlie12345/ROCmFPX
