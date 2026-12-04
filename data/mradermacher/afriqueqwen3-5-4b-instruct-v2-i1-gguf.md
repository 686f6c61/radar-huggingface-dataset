# mradermacher/AfriqueQwen3.5-4B-Instruct-v2-i1-GGUF

## Resumen

AfriqueQwen3.5-4B-Instruct-v2-i1-GGUF es una recopilación de cuantizaciones GGUF generadas por mradermacher a partir del modelo McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1, un modelo de instrucciones de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) desarrollado por el grupo McGill-NLP. El modelo base se construye sobre la familia Qwen3.5 y está orientado a tareas conversacionales, con un enfoque declarado hacia el multilingüismo y, por el nombre, hacia lenguas africanas, aunque la model card solo declara inglés como idioma soportado. Este repositorio concreto no contiene los pesos originales en safetensors, sino versiones cuantizadas con imatrix (i1) en formatos que van desde IQ1_S hasta Q6_K.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 4B en hardware de consumo con un equilibrio razonable entre tamaño y calidad. Las cuantizaciones i1 (imatrix) suelen ofrecer mejor calidad por bit que las cuantizaciones estáticas equivalentes, lo que hace que opciones como i1-Q4_K_M (2,8 GB) o i1-IQ4_XS (2,6 GB) sean candidatas prácticas para despliegue local. El modelo base, al ser un fine-tuning de instrucciones, está pensado para diálogo y seguimiento de instrucciones más que para pretraining desde cero.

El repositorio tiene 2.691 descargas y 0 likes, con licencia CC-BY-4.0, lo que permite uso comercial con atribución. La model card es escueta y no aporta detalles sobre arquitectura interna, datos de entrenamiento ni benchmarks; la información disponible se limita a los metadatos de Hugging Face y a la lista de cuantizaciones ofrecidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5; detalles no disponibles) |
| Parametros totales | 4.205.751.296 (aprox. 4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; versión estática en repositorio separado |
| Idiomas soportados | en (según model card) |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. Por el nombre y la familia (Qwen3.5) cabe esperar un transformer decoder-only con atención causal estándar, pero no se confirma en la model card. Tampoco se especifican el número de capas, dimensiones ocultas, número de cabezas de atención ni el tipo de tokenizador. El modelo base es un fine-tuning de instrucciones (sufijo Instruct) sobre una versión previa (v1) del mismo proyecto McGill-NLP, lo que sugiere un pipeline de ajuste supervisado y posiblemente optimización por preferencias, aunque no se documenta.

El repositorio que nos ocupa es una cuantización, no un entrenamiento nuevo. mradermacher aplica cuantización con imatrix (i1), que utiliza una matriz de importancia calculada a partir de datos de calibración para asignar más bits a los pesos más sensibles. La model card incluye una nota que describe el modelo como "vision model" y remite a los ficheros mmproj al repositorio estático; sin embargo, no se aportan detalles sobre el codificador visual ni sobre si el modelo base realmente incorpora capacidades multimodales. Esta discrepancia debe tratarse con cautela: la etiqueta puede ser genérica de la plantilla de mradermacher y no una confirmación de visión.

No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o modos de razonamiento extendido. El tamaño del repo (53,4 GB) corresponde al conjunto completo de cuantizaciones, no a un único fichero.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones, propio de un modelo con sufijo Instruct.
- Razonamiento de propósito general y respuesta a preguntas, sin datos publicados sobre rendimiento específico.
- Capacidades multilingües: la model card solo declara inglés; el nombre del proyecto sugiere interés en lenguas africanas, pero no se confirma cobertura.
- Posible soporte multimodal (visión) según una nota de la model card, no verificable con la información disponible.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su despliegue tras una API compatible con OpenAI.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso agéntico.

## Casos de uso

- Asistente conversacional local: con cuantizaciones i1-Q4_K_M (2,8 GB) el modelo cabe en GPUs de consumo y puede gestionar diálogos multi-turno en inglés con latencia baja, adecuado para prototipos de chatbot en estación de trabajo.
- Generación de texto en aplicaciones de escritorio: al distribuirse en GGUF, se integra en herramientas tipo llama.cpp u Ollama, permitiendo asistentes de redacción sin conexión y sin coste de API.
- Clasificación y extracción de información: un modelo de 4B ajustado a instrucciones puede usarse para etiquetar textos, resumir documentos cortos o extraer entidades en pipelines por lotes donde el coste por token importa.
- Evaluación de cuantizaciones: este repositorio permite comparar la degradación de calidad entre IQ2, Q4 y Q6 sobre el mismo modelo base, útil para investigación en compresión de modelos.
- Despliegue en entornos con recursos limitados: las variantes IQ2 (1,6-1,8 GB) permiten ejecución en CPU o GPUs con 4 GB de VRAM, aunque con pérdida de calidad notable.
- Base para fine-tuning ligero: al ser un modelo pequeño y con licencia permisiva, puede servir como punto de partida para ajustes específicos de dominio en inglés, siempre que se respete la atribución CC-BY-4.0.
- Servicio tras API compatible: gracias al tag endpoints_compatible, puede exponerse mediante servidores tipo vLLM o TGI (con soporte GGUF limitado) para aplicaciones internas de baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K ni comparaciones con otros modelos. Tampoco se aportan métricas de perplejidad por cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin KV cache): IQ1_S/IQ1_M ~1,5 GB; IQ2 ~1,6-1,8 GB; Q3 ~2,0-2,5 GB; IQ4_XS/Q4_K_M ~2,6-2,8 GB; Q5 ~3,1-3,2 GB; Q6_K ~3,6 GB. Añadir entre 0,5 y 2 GB adicionales según longitud de contexto y lote.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB para cuantizaciones Q4-Q6 con contexto amplio; A100/H100 no son necesarias para 4B, pero permiten mayor throughput y concurrencia.
- Cabe en GPU de consumo: sí, desde GPUs de 4-6 GB con cuantizaciones IQ2/Q3; 8 GB es suficiente para Q4_K_M con contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp y servidores compatibles con GGUF; vLLM y TGI tienen soporte GGUF parcial o nulo, por lo que para producción de alta concurrencia conviene usar el modelo base en safetensors.
- Latencia y throughput: no disponibles. Como referencia cualitativa, un 4B en Q4 sobre RTX 4090 suele superar decenas de tokens por segundo, pero no hay medición publicada para este modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AfriqueQwen3.5-4B-Instruct-v2 (este) | 4,2 B | no disponible | CC-BY-4.0 | GGUF (i1 y estático) | Fine-tuning de instrucciones, foco declarado en multilingüismo |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (según familia Qwen2.5) | Apache-2.0 | safetensors, GGUF | Referencia de la familia; datos de contexto de la familia, no de este repo |
| Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens (según familia Llama 3.2) | Llama 3.2 Community License | safetensors, GGUF | Licencia con restricciones de uso comercial para grandes entidades |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens (según familia Phi-3.5) | MIT | safetensors, GGUF | Buen equilibrio tamaño/calidad en inglés |

La comparación es orientativa: no hay benchmarks de este modelo que permitan afirmar superioridad o inferioridad frente a las alternativas. Los datos de contexto de los modelos comparados provienen de sus familias respectivas y no se han verificado en esta búsqueda.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un fine-tuning sobre datos no especificados, puede heredar sesgos del corpus de entrenamiento y del modelo base.
- Riesgo de alucinación: presente como en cualquier modelo de 4B; sin benchmarks ni evaluaciones publicadas no puede cuantificarse.
- Limitaciones de contexto e idioma: la model card solo declara inglés; el contexto máximo no se especifica, lo que impide planificar aplicaciones con documentos largos.
- Discrepancia sobre visión: la nota "this is a vision model" no se acompaña de ficheros mmproj en este repositorio ni de documentación del codificador visual; no debe asumirse capacidad multimodal sin verificación.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor original (McGill-NLP) y al cuantizador (mradermacher).
- Caveat de producción: las cuantizaciones IQ1/IQ2 degradan notablemente la calidad; para producción se recomienda Q4_K_M o superior, y validar con el modelo base en safetensors antes de desplegar GGUF.
- Ausencia de datos de entrenamiento: no se conocen tokens, composición del dataset ni si hubo RLHF/DPO, lo que dificulta evaluar su idoneidad para dominios regulados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/AfriqueQwen3.5-4B-Instruct-v2-i1-GGUF
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/AfriqueQwen3.5-4B-Instruct-v2-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#AfriqueQwen3.5-4B-Instruct-v2-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
