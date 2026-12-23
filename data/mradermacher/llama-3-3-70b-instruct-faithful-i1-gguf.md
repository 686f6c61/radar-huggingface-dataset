# mradermacher/Llama-3.3-70B-Instruct-Faithful-i1-GGUF

## Resumen

Llama-3.3-70B-Instruct-Faithful-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo abacusai/Llama-3.3-70B-Instruct-Faithful, un ajuste fino de Llama-3.3-70B-Instruct de Meta orientado a resumen fiel y reduccion de alucinaciones. El modelo base emplea una arquitectura transformer densa de 70.553.706.560 parametros (aproximadamente 70,6 mil millones), y esta version GGUF facilita su despliegue en entornos locales y servidores con llama.cpp y herramientas compatibles.

El proposito principal del ajuste es mejorar la fidelidad de los resumenes respecto al texto fuente, un problema critico en aplicaciones de documentacion, analisis legal o periodistico donde las alucinaciones son costosas. Al estar cuantizado en multiples formatos (desde IQ1_S de 15,4 GB hasta Q6_K de 58,0 GB), permite elegir el equilibrio entre calidad y requisitos de memoria.

La relevancia actual radica en que ofrece una alternativa de codigo abierto, con licencia Llama 3.3, para tareas de resumen verificable en ingles, con pesos listos para ejecucion en GPUs de consumo mediante cuantizaciones de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3.3) |
| Parametros totales | 70.553.706.560 (aprox. 70,6 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (formato i1/imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.3 |
| Formato de pesos | GGUF (imatrix/i1); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es Llama-3.3-70B-Instruct de Meta, un transformer denso de aproximadamente 70,6 mil millones de parametros. Sobre esa base, abacusai realizo un ajuste fino orientado a fidelidad en resumenes (faithfulness) y mitigacion de alucinaciones, con etiquetas que mencionan summarization, faithfulness, hallucination y dial. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO en el ajuste.

La aportacion especifica de esta ficha es la cuantizacion: mradermacher genera cuantizaciones ponderadas con imatrix (i1) a partir del modelo ajustado, usando el formato GGUF de llama.cpp. El repositorio incluye el fichero imatrix (0,2 GB) para que los usuarios puedan crear sus propias cuantizaciones, y una tabla con 24 variantes cuyo tamano oscila entre 15,4 GB (IQ1_S) y 58,0 GB (Q6_K). La nomenclatura "i1" indica cuantizacion con matriz de importancia, que suele preservar mejor la calidad que las cuantizaciones estaticas equivalentes en tamano.

## Capacidades

- Generacion de texto conversacional en ingles, con modo instruct.
- Resumen de documentos con enfasis en fidelidad al texto fuente y reduccion de alucinaciones.
- Razonamiento multi-turno dentro de la ventana de contexto del modelo base (longitud no especificada en la informacion disponible).
- Capacidad de seguir instrucciones y mantener formato conversacional.
- Soporte de cuantizacion para ejecucion local en CPU y GPU mediante llama.cpp y derivados.
- No se documentan en la informacion proporcionada capacidades de vision, audio, tool calling ni modo thinking.

## Casos de uso

- Resumen fiel de documentacion tecnica: el ajuste Faithful reduce el riesgo de que el resumen introduzca afirmaciones no presentes en el texto original, adecuado para manuales y especificaciones donde la exactitud es critica.
- Analisis de contratos y documentos legales en ingles: la orientacion a faithfulness permite generar resumenes de clausulas con menor probabilidad de inventar obligaciones o plazos.
- Resumen de articulos periodisticos o informes: util en pipelines de agregacion de noticias donde se requiere condensar fuentes sin distorsionar hechos.
- Asistente conversacional local en ingles: con cuantizaciones Q4_K_M (42,6 GB) o Q5_K_M (50,0 GB) se puede desplegar un chatbot instruct en servidores con GPU de 48-80 GB.
- Generacion de resumenes en entornos con restricciones de memoria: las variantes IQ2/IQ3 (19-37 GB) permiten ejecutar el modelo en GPUs de consumo de 24 GB con calidad degradada pero funcional.
- Evaluacion de fidelidad en investigacion: el modelo puede servir como referencia o baseline en experimentos sobre alucinacion y faithfulness en resumen automatico, gracias a su ajuste especifico.
- Procesamiento por lotes de corpus en ingles: la disponibilidad de cuantizaciones de distintos tamanos facilita adaptar el despliegue al presupuesto de VRAM del cluster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 16-18 GB con IQ1_S/IQ1_M (calidad muy baja) hasta 60-64 GB con Q6_K, incluyendo overhead de contexto y KV cache.
- Cuantizaciones recomendadas: Q4_K_M (42,6 GB) para equilibrio calidad/velocidad; Q5_K_M (50,0 GB) para mayor calidad; IQ4_XS (38,0 GB) como alternativa compacta.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para cuantizaciones Q5/Q6; A6000/RTX 6000 Ada (48 GB) para Q4_K_M; RTX 4090 (24 GB) solo con cuantizaciones IQ2/IQ3 o descarga parcial a CPU.
- Cabe en GPU de consumo: si, con cuantizaciones IQ2_XXS a IQ3_M (19-32 GB) en RTX 3090/4090 de 24 GB, con calidad reducida; en GPUs de 16 GB solo mediante offload a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; el modelo base puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.3-70B-Instruct-Faithful-i1-GGUF (este) | 70,6 mil millones | no disponible | Resumen fiel, GGUF cuantizado | llama3.3 | Hugging Face (GGUF) |
| abacusai/Llama-3.3-70B-Instruct-Faithful | 70,6 mil millones | no disponible | Resumen fiel, pesos completos | llama3.3 | Hugging Face (transformers) |
| Llama-3.3-70B-Instruct (Meta) | 70,6 mil millones | no disponible en esta ficha | Instruct generalista | llama3.3 | Hugging Face |
| mradermacher/Llama-3.3-70B-Instruct-Faithful-GGUF | 70,6 mil millones | no disponible | Cuantizaciones estaticas del mismo ajuste | llama3.3 | Hugging Face (GGUF) |

La diferencia clave frente al modelo base de Meta es el ajuste a faithfulness; frente a la version estatica de mradermacher, esta variante i1 emplea imatrix, lo que suele ofrecer mejor calidad por bit en tamanos equivalentes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al derivar de Llama 3.3, hereda los sesgos del modelo original.
- Riesgo de alucinacion: aunque el ajuste busca reducirla, no la elimina; en cuantizaciones muy bajas (IQ1, IQ2) la calidad degrada notablemente y aumenta el riesgo de errores.
- Limitaciones de idioma: el modelo esta etiquetado solo para ingles; su rendimiento en castellano no esta garantizado ni documentado.
- Restricciones de licencia: licencia llama3.3, con las condiciones de uso de la licencia comunitaria de Llama 3.3; revisar clausulas de uso comercial y atribucion antes de produccion.
- Caveats de produccion: las cuantizaciones IQ1_S e IQ1_M estan marcadas por el autor como "for the desperate" y "mostly desperate"; Q2_K_S como "very low quality". Para produccion se recomienda Q4_K_M o superior.
- El repositorio ocupa 753,2 GB por incluir todas las variantes; descargar solo el fichero GGUF necesario.
- No se dispone de datos de contexto maximo, benchmarks ni latencias en la informacion proporcionada.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/mradermacher/Llama-3.3-70B-Instruct-Faithful-i1-GGUF
- Modelo base: https://huggingface.co/abacusai/Llama-3.3-70B-Instruct-Faithful
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Llama-3.3-70B-Instruct-Faithful-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Llama-3.3-70B-Instruct-Faithful-i1-GGUF
- Referencia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
