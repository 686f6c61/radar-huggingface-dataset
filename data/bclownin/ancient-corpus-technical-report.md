# bclownin/ancient-corpus-technical-report

## Resumen

El repositorio `bclownin/ancient-corpus-technical-report` no es un modelo en sí, sino un informe técnico que consolida el trabajo del autor en torno a la modelización de lenguas antiguas. El documento describe dos líneas de investigación diferenciadas: por un lado, un decodificador de 201,8 millones de parámetros entrenado desde cero sobre textos primarios antiguos (`ancient-corpus-v10`); por otro, una familia de adaptadores LoRA sobre modelos modernos de instrucciones (`ancient-translator-granite-3b`, `granite-8b` y `gemma-12b`) orientados a la traducción de egipcio antiguo, acadio, griego antiguo, latín, copto y siriaco hacia inglés o alemán.

El interés del informe radica en su enfoque de gobernanza de derechos y evaluación reproducible: el corpus de preentrenamiento (`r5`) se congeló tras un filtrado estricto de fuentes sin licencias NC/ND, y los resultados se publican con intervalos de confianza y métricas de retención. La arquitectura del decodificador combina atención local deslizante con capas globales intercaladas y una memoria de n-gramas hasheados denominada Engram, lo que constituye una innovación poco habitual en modelos de este tamaño.

Conviene subrayar que el propio autor advierte que `v10-chat` no es un modelo de pregunta-respuesta: genera prosa latina o griega con registro fluido, no respuestas factuales. La ficha siguiente recoge los datos disponibles en el informe; cualquier parámetro no documentado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder híbrido con atención local deslizante y capas globales intercaladas, más memoria Engram de n-gramas hasheados |
| Parametros totales | 201.768.456 (decodificador `ancient-corpus-v10`); adaptadores LoRA sobre modelos base de 3B, 8B y 12B en la familia `ancient-translator-*` |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens de entrenamiento en `ancient-corpus-v10`; no disponible para los adaptadores LoRA |
| Tipos de cuantizacion | ONNX `q4_b16_asym` (339,9 MB) y `q8` (400,6 MB) para exportación WebGPU; no disponible para los adaptadores |
| Idiomas soportados | Acadio, latín, griego antiguo, egipcio, copto, siriaco, noruego antiguo y sánscrito (corpus); traducción a inglés y alemán en la suite de traductores |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (modelo base y adaptadores LoRA); ONNX para exportaciones WebGPU |

## Arquitectura y entrenamiento

El decodificador `ancient-corpus-v10` emplea una geometría de 24 capas con anchura 768 y FFN de 2048 con activación SwiGLU, GQA con 12 cabezas de consulta y 4 de clave/valor (d_head de 64), RMSNorm con epsilon 1e-5 y embeddings de entrada/salida atados de 32.768 x 768 (25.165.824 parámetros). La hibridación de contexto combina 18 capas locales con ventana deslizante de 1.024 y RoPE theta 10.000, intercaladas con 6 capas globales en los índices 3, 7, 11, 15, 19 y 23 con RoPE theta 1.000.000. La memoria Engram añade 25.570.056 parámetros (de los cuales 25.166.848 son pesos de tabla) mediante n-gramas hasheados de órdenes 2 y 3, con 4 cabezas por orden, d_head de 64 y buckets primos de 32.771 y 65.537, inyectados tras el bloque 0 mediante compuerta sigmoide y una ShortConv causal de kernel 4.

El preentrenamiento se realizó sobre el corpus `r5`, congelado el 19 de noviembre de 2026, compuesto por 481.670 filas, 46.224.122 palabras y 91.189.888 tokens BPE con el tokenizador `ancient-v10-bpe-32768`, sin fuentes con licencias NC/ND. El ajuste conversacional Run 2 se ejecutó durante 3 épocas (519 pasos, lr 5e-5) sobre 2.284 conversaciones codificadas (880.282 tokens supervisados), manteniendo las tablas Engram congeladas bit a bit y con un 20% de repetición de objetivos `r5`. La decodificación voraz falla (17 de 27 bucles verbatim), por lo que se recomienda muestreo con temperatura 0,7, top_p 0,9, penalización de repetición 1,15 y no_repeat_ngram de 4.

## Capacidades

- Generación de texto en registro histórico para latín y griego antiguo, con fidelidad de script de 74 sobre 75 en las pruebas de muestreo.
- Modelización de lenguas antiguas en contexto: el corpus cubre acadio, latín, griego antiguo, egipcio, copto, siriaco, noruego antiguo y sánscrito.
- Traducción de lenguas antiguas a inglés y alemán mediante los adaptadores LoRA de la familia `ancient-translator-*`.
- Ejecución nativa en navegador vía WebGPU con los exports ONNX cuantizados.
- No es un modelo de pregunta-respuesta: no debe esperarse QA factual ni razonamiento multi-paso.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Investigación en lingüística histórica: el modelo permite generar y analizar prosa en latín y griego antiguo con registro coherente, útil para estudiar variación estilística sobre corpus primarios.
- Demostración interactiva en navegador: el export ONNX `q4_b16_asym` (339,9 MB) se ejecuta a 6,4–6,8 tok/s en WebGPU (R9700), lo que permite ofrecer una demo de generación de texto antiguo sin backend.
- Traducción asistida de inscripciones acadias: el adaptador `variants/b3b-akkadian-cpt` (rango 32, CPT+SFT) sobre `granite-4.2-3b` sirve para pre-traducción de tablillas con revisión humana posterior.
- Traducción de textos latinos bidireccional: el slot reservado `variants/t518-latin-bidirectional` apunta a flujos de traducción latín-inglés y vuelta, útil en edición de textos clásicos.
- Evaluación reproducible de modelos de lenguas antiguas: el harness `ancient-translator-eval` (CE1, CE1b, Bible, hits_excluded, compare_kshot) permite comparar adaptadores bajo reglas idénticas y con registros JSON saneados.
- Docencia y divulgación: la generación de prosa latina o griega con registro adecuado sirve para crear materiales didácticos y ejercicios de lectura.
- Investigación sobre memoria de n-gramas: la arquitectura Engram con buckets primos y compuerta sigmoide es un banco de pruebas de bajo coste (201,8 M de parámetros) para estudiar memorias hasheadas en decodificadores pequeños.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| BPC agrupado en test (`v10-r5-base-202m`) | 1,4979 [1,4479, 1,5669] sobre 6.827 documentos |
| BPC por lengua (akk / lat / grc) | 1,0822 / 1,3566 / 1,5172 |
| BPC por lengua (egy / cop / syr) | 2,4897 / 2,6246 / 2,6578 |
| BPC por lengua (non / san) | 2,7915 / 3,4197 |
| Retención macro tras SFT (`dev`) | +0,0258 BPC [0,0249, 0,0267] |
| Fidelidad de script con `sample_rp` | 74/75 (29/30 griego, 45/45 latín) |
| Parada en EOS | 49/75 (26/75 alcanzan el tope de 256 tokens) |
| Reproducción verbatim (`T345`) | NO_FLAG (coincidencia exacta máxima de 73 tokens frente a umbral de 200) |
| Throughput WebGPU `q4_b16_asym` | 6,4–6,8 tok/s en R9700 (paridad 27/27 vs CPU Node); 4,2–4,6 tok/s en RTX 4060 Ti (paridad 12/27) |
| Divergencia CPU `q8` vs FP32 | 0/27 (`q4_b16_asym`: 8/27) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia del decodificador de 201,8 M de parámetros: cabe holgadamente en GPU de consumo; el export `q4_b16_asym` ocupa 339,9 MB y el `q8` 400,6 MB.
- GPU recomendadas: RTX 4060 Ti (4,2–4,6 tok/s en WebGPU), R9700 (6,4–6,8 tok/s en WebGPU); cualquier GPU con soporte WebGPU puede ejecutar los exports ONNX.
- Cabe en GPU de consumo: sí, incluso en iGPU con WebGPU; también en CPU vía Node.
- Opciones de despliegue: ONNX Runtime con WebGPU, ejecución nativa en navegador; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Adaptadores LoRA: requieren el modelo base correspondiente (`granite-4.2-3b`, `granite-4.2-8b`, `gemma-4-12b-it`); los requisitos de VRAM dependen del base y de la cuantización elegida, no disponibles en el informe.
- Latencia y throughput: medidos solo para el decodificador en WebGPU (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ancient-corpus-v10` | 201,8 M | 2.048 | Decodificador desde cero sobre corpus antiguo | Apache 2.0 | Pesos y exports ONNX |
| `ancient-translator-granite-3b` (FT1b) | Base 3B + LoRA | No disponible | Traducción de lenguas antiguas | Apache 2.0 | Adaptador LoRA |
| `ancient-translator-granite-8b` (FT2-G8) | Base 8B + LoRA | No disponible | Traducción de lenguas antiguas | Apache 2.0 | Adaptador LoRA |
| `ancient-translator-gemma-12b` (FT2-G12) | Base 12B + LoRA | No disponible | Traducción de lenguas antiguas | Apache 2.0 | Adaptador LoRA |

No se dispone de comparativas con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- `v10-chat` no es un modelo de pregunta-respuesta: genera prosa con registro histórico, no respuestas factuales; usarlo para QA produce resultados engañosos.
- La decodificación voraz produce bucles verbatim en 17 de 27 casos; es obligatorio usar el esquema de muestreo `sample_rp`.
- El 26 de 75 casos de prueba alcanzan el tope de 256 tokens sin emitir EOS, lo que indica problemas de terminación.
- El contexto de entrenamiento es de solo 2.048 tokens; no se documenta extensión de contexto.
- El corpus cubre ocho lenguas antiguas con BPC muy desigual (1,0822 en acadio frente a 3,4197 en sánscrito), lo que refleja menor calidad de modelización en algunas lenguas.
- Riesgo de alucinación: no evaluado explícitamente en el informe; la naturaleza generativa del decodificador lo hace probable en usos factuales.
- Sesgos conocidos: no documentados.
- Licencia Apache 2.0 permite uso comercial, pero el informe no detalla restricciones adicionales sobre los datos de entrenamiento más allá del filtrado de fuentes NC/ND.
- Los adaptadores LoRA dependen de modelos base de terceros (`ibm-granite`, `google/gemma`), cuyas licencias propias deben respetarse.
- El slot `v10.1` y el adaptador `t518-latin-bidirectional` están reservados y no disponibles como artefactos finales.

## Enlaces

- Informe técnico: https://huggingface.co/bclownin/ancient-corpus-technical-report
- Modelo base: https://huggingface.co/bclownin/ancient-corpus-v10
- Traductor sobre Granite 3B: https://huggingface.co/bclownin/ancient-translator-granite-3b
- Traductor sobre Granite 8B: https://huggingface.co/bclownin/ancient-translator-granite-8b
- Traductor sobre Gemma 12B: https://huggingface.co/bclownin/ancient-translator-gemma-12b
- Dataset de evaluación: https://huggingface.co/datasets/bclownin/ancient-translator-eval
- Modelo base Granite 4.2 3B: https://huggingface.co/ibm-granite/granite-4.2-3b
- Modelo base Granite 4.2 8B: https://huggingface.co/ibm-granite/granite-4.2-8b
- Modelo base Gemma 4 12B IT: https://huggingface.co/google/gemma-4-12b-it
