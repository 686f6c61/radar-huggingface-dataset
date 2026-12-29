# Abraao-SPX/humanizador-ptbr-qwen3-8b-gguf

## Resumen

Humanizador PT-BR es un ajuste fino del modelo Qwen3-8B de Alibaba, desarrollado por Abraao-SPX y publicado en formato GGUF. Su propósito es reescribir textos generados por inteligencia artificial en portugués de Brasil para que suenen naturales, fluidos y directos, preservando de forma íntegra los datos factuales: cifras, fechas, siglas, negaciones y terminología técnica. El modelo se distribuye en dos variantes cuantizadas: v4 en Q4_K_M (4,68 GiB) y v6 en Q8_0 (8,11 GiB).

El ajuste se realizó mediante SFT y DPO con la librería Unsloth sobre el modelo base Qwen3-8B, que cuenta con 8.190.735.360 parámetros. Está orientado a un modo de operación sin razonamiento explícito (etiquetas think desactivadas), de modo que devuelve respuestas directas sin bloques de razonamiento intermedios. El repositorio tiene un tamaño de 13,7 GB e incluye los dos archivos GGUF mencionados.

Su relevancia actual radica en un caso de uso muy concreto y creciente: la detección y eliminación de marcas estilísticas típicas de texto generado por IA en portugués brasileño, un nicho poco cubierto por los modelos generalistas. La licencia Apache 2.0 permite uso comercial sin restricciones significativas, y el formato GGUF facilita su despliegue local con Ollama, llama.cpp o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 8.190.735.360 (8,19 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (4 bits, 4,68 GiB) y Q8_0 (8 bits, 8,11 GiB) |
| Idiomas soportados | Portugues (pt), con enfasis en portugues de Brasil (pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con Ollama, llama.cpp, LM Studio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only denso de 8.190.735.360 parámetros. Sobre esa base se aplicó un ajuste fino en dos fases: supervisado (SFT) y optimización directa de preferencias (DPO), ambas ejecutadas con Unsloth. El autor describe el DPO de la generación v6 como híbrido, combinando muestras on-policy con negativos difíciles de naturaleza factual, lo que según la model card corrige el sesgo de longitud y de resumen observado en versiones anteriores.

Los datos de entrenamiento citados en la model card proceden de tres fuentes: kamel-usp/aes_enem_dataset (textos de redacción del examen ENEM), iara-project/news-articles-ptbr-dataset (artículos periodísticos en portugués de Brasil) y wikimedia/wikipedia. No se especifica el número total de tokens empleados ni la composición porcentual del dataset. La variante Q4_K_M se mantiene en la generación v4, mientras que Q8_0 incorpora la generación v6 con el DPO híbrido, según indica el autor.

## Capacidades

- Reescritura de texto en portugués de Brasil para eliminar clichés y marcas estilísticas asociadas a texto generado por IA.
- Parafraseo y mejora de fluidez, ritmo y naturalidad discursiva.
- Preservación íntegra de datos factuales: números, fechas, porcentajes, siglas, negaciones y términos técnicos.
- Generación de texto conversacional en modo non-thinking (sin etiquetas think activas), con respuestas directas.
- Procesamiento de textos largos mediante troceado automático de 550 palabras por bloque, gestionado en el notebook proporcionado por el autor.
- Compatible con interfaces de inferencia estándar: Ollama, llama.cpp, LM Studio y endpoints compatibles.
- Uso de DPO para alinear el estilo de salida con preferencias humanas de naturalidad.

## Casos de uso

- Humanización de artículos periodísticos o de blog generados por IA: el modelo reescribe el texto manteniendo las cifras y citas originales, apto para redacciones que publican contenido asistido por modelos generativos.
- Revisión de contenidos editoriales en portugués de Brasil: periodistas y editores pueden pasar borradores con tono robótico y obtener versiones con ritmo más natural antes de publicar.
- Generación asistida de textos académicos o periodísticos: como redactor de segundo paso, un modelo grande produce el borrador y Humanizador PT-BR lo adapta a un registro natural, útil en pipelines con restricciones de estilo.
- Moderación de contenido y mejora de respuestas en chatbots en portugués: el modelo puede reformular las salidas de asistentes conversacionales para reducir las construcciones repetitivas y acartonadas típicas de los LLM generalistas.
- Localización de contenidos multilingües: si un texto se generó en inglés y se tradujo al portugués con un modelo genérico, este ajuste elimina el sesgo de traducción y lo naturaliza.
- Investigación sobre detección de texto IA: el modelo permite generar pares de textos antes y después, útiles para entrenar o validar clasificadores de detección de contenido generado.
- Redacción de descripciones de producto y fichas técnicas en portugués: mantiene las especificaciones técnicas intactas mientras elimina fórmulas publicitarias repetitivas.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandarizados como MMLU, HumanEval o GSM8K. El autor sí reporta métricas internas propias para la variante v6 Q8_0:

| Metrica interna (v6 Q8_0) | Valor reportado |
|---|---|
| Pass rate raw | 80% |
| Preservacion de extension | 97,9% |
| Clichés detectados | 0 |
| Reduccion de deteccion frente a 4-bit | -26,6 puntos porcentuales |

No se han publicado resultados de benchmarks en la informacion disponible para comparar con modelos similares.

## Requisitos de hardware

- VRAM recomendada para Q4_K_M (4,68 GiB): 6-8 GB en GPU; 8-12 GB de RAM si se ejecuta en CPU.
- VRAM recomendada para Q8_0 (8,11 GiB): 10-12 GB en GPU; 16 GB de RAM si se ejecuta en CPU.
- Cabe en tarjetas de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y, para la variante 4-bit, también en GPUs de 8 GB como RTX 3060 Ti o 4060.
- El autor indica que el Q8_0 se puede ejecutar en la GPU T4 de 15 GB disponible en Google Colab gratuito.
- Opciones de despliegue: Ollama (un comando, según la model card), llama.cpp, LM Studio y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor advierte que la inferencia en CPU es "muy lenta" y recomienda GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Humanizador PT-BR (Qwen3-8B fine-tune) | 8,19 mil millones | No disponible | Reescritura PT-BR, estilo natural | Apache 2.0 | GGUF en Hugging Face, Ollama |
| Qwen3-8B (base) | 8,19 mil millones | No disponible en esta ficha | Modelo generalista multilingüe | Apache 2.0 | Múltiples formatos (safetensors, GGUF, MLX) |
| Llama 3.1 8B Instruct | 8 mil millones | 128.000 tokens | Generalista multilingüe | Llama 3.1 Community | safetensors y GGUF |
| Mistral 7B Instruct | 7,3 mil millones | 32.000 tokens | Generalista | Apache 2.0 | safetensors y GGUF |

La comparación relevante es con el propio Qwen3-8B base: Humanizador PT-BR no pretende superar al base en razonamiento o conocimiento general, sino especializarse en reescritura estilística de portugués de Brasil. No se dispone de datos cuantitativos de comparación con otros modelos humanizadores en portugués, ya que no se han encontrado en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3-8B y entrenarse con datos de noticias y enciclopedia en portugués, puede heredar sesgos del modelo base y de esas fuentes.
- Riesgo de alucinación: el modelo está optimizado para preservar hechos, pero no existe garantía absoluta; conviene validar cifras y fechas en contextos críticos.
- Limitaciones de idioma: el ajuste está orientado al portugués de Brasil; su comportamiento fuera de ese idioma o incluso en portugués europeo no se ha documentado.
- Limitación de contexto: la model card no publica la ventana de contexto soportada; el notebook del autor recurre a troceado de 550 palabras por bloque, lo que sugiere que los textos largos se procesan por partes.
- Restricciones de licencia: Apache 2.0 permite uso comercial y derivados, pero exige conservar la atribución correspondiente.
- Caveat de producción: el modo de operación recomendado es non-thinking (etiquetas think desactivadas); activar el razonamiento explícito con el modelo base original degradaría el propósito del ajuste.
- Diferencia de calidad entre variantes: el autor reporta 80% de pass rate en Q8_0 frente a una detección 26,6 puntos porcentuales mayor en 4 bits, por lo que conviene priorizar Q8_0 cuando la fidelidad importe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abraao-SPX/humanizador-ptbr-qwen3-8b-gguf
- Repositorio de código, pipeline, tests y notebooks: https://github.com/Abraao-SPX/humanizador-ptbr-ml
- Notebook para probar en Google Colab: https://colab.research.google.com/github/Abraao-SPX/humanizador-ptbr-ml/blob/main/notebooks/03_testar_modelo_colab.ipynb
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset kamel-usp/aes_enem_dataset: https://huggingface.co/datasets/kamel-usp/aes_enem_dataset
- Dataset iara-project/news-articles-ptbr-dataset: https://huggingface.co/datasets/iara-project/news-articles-ptbr-dataset
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
