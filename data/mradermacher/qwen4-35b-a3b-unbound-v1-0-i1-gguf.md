# mradermacher/Qwen4-35B-A3B-Unbound-v1.0-i1-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-v1.0-i1-GGUF es una recopilación de cuantizaciones GGUF, generadas con imatrix, del modelo igorls/Qwen4-35B-A3B-Unbound-v1.0. El trabajo de cuantización lo firma mradermacher, un conocido publicador de versiones GGUF en Hugging Face, y se distribuye bajo licencia Apache 2.0. El modelo base es un Mixture of Experts (MoE) de la familia Qwen4 con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones de parámetros activos por token, según se deduce de la nomenclatura A3B.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un MoE de gran tamaño en hardware de consumo mediante cuantizaciones de 2 a 3 bits (i1-Q2_K de 25,7 GB e i1-IQ3_M de 28,2 GB), aunque con pérdida de calidad asociada a esos niveles de compresión. El repositorio incluye únicamente dos cuantizaciones dinámicas (imatrix) y un fichero imatrix auxiliar; las cuantizaciones estáticas se publican en un repositorio hermano.

La model card indica que se trata de un modelo de visión, con ficheros mmproj alojados en el repositorio estático, y etiqueta el modelo como "not-for-all-audiences" y "surgical-alignment", lo que sugiere un ajuste fino orientado a modificar comportamientos concretos del modelo base. Los detalles sobre arquitectura interna, datos de entrenamiento y benchmarks no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, familia Qwen4 (detalles no disponibles) |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base); nominalmente 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (según nomenclatura A3B; no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K (25,7 GB), i1-IQ3_M (28,2 GB); cuantizaciones estáticas adicionales en repositorio hermano (Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero imatrix auxiliar de 0,5 GB) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de la familia Qwen4 con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones activos por token. El dato real de safetensors (56.376.690.560 parámetros) es superior al nominal, lo que puede deberse a la contabilidad de parámetros del enrutador, embeddings o capas compartidas; no se dispone de desglose arquitectónico detallado en la información proporcionada.

El ajuste fino del modelo base (igorls/Qwen4-35B-A3B-Unbound-v1.0) se etiqueta como "surgical-alignment" y "auditable", lo que apunta a una intervención selectiva sobre comportamientos específicos del modelo original más que a un reentrenamiento completo. No se dispone de información sobre volumen de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). La cuantización i1 emplea ficheros imatrix para ponderar la importancia de los tensores durante la compresión, lo que mejora la calidad frente a cuantizaciones estáticas del mismo tamaño.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta "conversational" del repositorio.
- Capacidades de visión: la model card indica explícitamente que es un modelo de visión con ficheros mmproj en el repositorio estático.
- Razonamiento de tipo MoE con activación dispersa (aproximadamente 3B parámetros activos por token).
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo de razonamiento (thinking): no confirmado en la información disponible.

## Casos de uso

- Despliegue local de un MoE de gran tamaño en hardware de consumo: las cuantizaciones i1-Q2_K (25,7 GB) e i1-IQ3_M (28,2 GB) permiten ejecutar el modelo en GPUs con 24-32 GB de VRAM, algo inviable con los pesos completos (54,1 GB en safetensors).
- Experimentación con alineación quirúrgica: investigadores interesados en el efecto de ajustes finos selectivos ("surgical-alignment") pueden comparar este modelo con el Qwen4 base usando las mismas cuantizaciones.
- Análisis de visión en entornos con recursos limitados: al ser un modelo multimodal con mmproj, puede emplearse para tareas de descripción de imágenes o extracción de información visual en inglés, siempre que se descarguen los ficheros mmproj del repositorio estático.
- Evaluación de cuantizaciones de baja precisión: el repositorio permite comparar la degradación de calidad entre i1-Q2_K e i1-IQ3_M frente a los pesos originales, útil para decidir el nivel de compresión aceptable en producción.
- Prototipado de asistentes conversacionales en inglés: el modelo puede integrarse en pipelines de chat mediante llama.cpp u Ollama para pruebas de concepto con contexto conversacional.
- Creación de cuantizaciones propias: el fichero imatrix de 0,5 GB incluido permite generar cuantizaciones personalizadas a partir del modelo base con la herramienta de cuantización de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 26 GB con i1-Q2_K y 28-29 GB con i1-IQ3_M, más overhead de contexto y caché KV (no cuantificado en la información).
- GPU recomendadas: RTX 4090 (24 GB) queda justa para i1-Q2_K con contexto corto; RTX 5090, A6000 (48 GB), A100 (40/80 GB) o H100 ofrecen margen suficiente.
- GPU de consumo: posible en RTX 4090/5090 con i1-Q2_K y contexto reducido; en GPUs de 16 GB no cabe sin offloading a RAM/CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; la etiqueta "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un MoE con ~3B activos, el throughput por token debería ser sustancialmente mayor que el de un modelo denso de 35B, aunque no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-v1.0 (este, cuantizado) | ~35B nominales / ~3B activos | no disponible | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B-Unbound-v1.0 (pesos originales, igorls) | ~35B nominales / ~3B activos | no disponible | Apache 2.0 | safetensors en HF |
| Qwen4-35B-A3B base (familia Qwen) | ~35B nominales / ~3B activos | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado ni de especificaciones de contexto para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El repositorio solo contiene dos cuantizaciones dinámicas (i1-Q2_K e i1-IQ3_M); para otras precisiones hay que acudir al repositorio estático de mradermacher.
- Las cuantizaciones de 2-3 bits implican pérdida de calidad frente a los pesos originales; el propio autor recomienda IQ3_XXS sobre Q2_K en la tabla de cuantizaciones.
- La etiqueta "not-for-all-audiences" indica que el modelo puede generar contenido no apto para todos los públicos; se recomienda filtrado en producción.
- El ajuste "surgical-alignment" puede alterar comportamientos del Qwen4 base de forma no documentada; no hay información sobre qué comportamientos se han modificado.
- Idiomas: solo inglés según la etiqueta, lo que limita su uso en castellano sin evaluación adicional.
- Riesgo de alucinación: no cuantificado en la información; aplicable el riesgo habitual de los modelos generativos.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original de Qwen por si hubiera restricciones adicionales no reflejadas aquí.
- Sin datos de benchmarks ni de contexto máximo, la idoneidad para producción no puede validarse a priori.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-v1.0-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-v1.0-GGUF
- Modelo base: https://huggingface.co/igorls/Qwen4-35B-A3B-Unbound-v1.0
- Página de overview del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Unbound-v1.0-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfica comparativa de perplejidad por cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
