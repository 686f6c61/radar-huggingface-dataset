# luluw/K2-Horizon-7B-80k-trim-GGUF

## Resumen

K2-Horizon-7B-80k-trim-GGUF es una redistribución cuantizada en formato GGUF del modelo denso K2-Horizon-7B, desarrollado originalmente por el Institute for Foundation Models (IFM). La particularidad de esta release no es el modelo en sí, sino el proceso de recorte de vocabulario: reduce el tokenizador original de 250.624 tokens a 81.920 (una reducción del 67,32%) y rebana las filas correspondientes de los tensores de embedding de entrada y proyección de salida, conservando intactos el resto de pesos del transformer y los bloques cuantizados originales sin recuantizar.

El modelo base es un transformer denso de 7.617.155.072 parámetros (7,6B) entrenado con un pipeline extenso que combina 22,9T tokens de preentrenamiento a 8K de secuencia, cuatro etapas de midtraining con extensión de contexto hasta 512K, etapas de reinforcement learning especializadas en matemáticas y código, dos fases de SFT y una etapa final de Final Token Preference Optimization (FTPO) orientada a mitigar la generación repetitiva degenerada en tareas de razonamiento largo y agentes.

La relevancia de esta ficha es doble: por un lado documenta una técnica de compresión poco habitual (recorte de vocabulario sobre GGUF ya cuantizado, sin paso intermedio de dequantización), y por otro advierte de un riesgo operativo crítico, ya que los token IDs difieren del modelo original y es obligatorio usar el tokenizador incluido en cada fichero GGUF. El repositorio ocupa 94,1 GB e incluye 19 variantes de cuantización desde IQ3_XXS hasta Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), detalles internos de capas y cabezas no disponibles |
| Parametros totales | 7.617.155.072 (7,6B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 512K en las etapas finales de entrenamiento del modelo base; contexto efectivo de esta release no verificado |
| Tipos de cuantizacion | IQ3_XXS, IQ3_XS, IQ3_M, IQ4_XS, IQ4_NL, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q4_K_L, Q5_K_S, Q5_K_M, Q6_K_S, Q6_K, Q6_K_L, Q8_0 |
| Idiomas soportados | Ingles (segun metadatos de la model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con tokenizador de 81.920 tokens embebido |
| Vocabulario | 81.920 tokens (recortado desde 250.624, reduccion del 67,32%) |
| Tamano del repo | 94,1 GB (19 variantes + importance matrix) |
| Cuantizacion original | bartowski |
| Recorte de vocabulario | luluw |
| Modelo base | IFM/K2-Horizon-7B |

## Arquitectura y entrenamiento

El modelo base es un transformer denso decoder-only de 7,6B parámetros. La model card no detalla el número de capas, dimensiones ocultas ni configuración de atención, por lo que esos datos figuran como no disponibles. El entrenamiento se estructura en fases claramente diferenciadas: 22,9T tokens de preentrenamiento con secuencias de 8K, seguidos de cuatro etapas de midtraining (1,1T a 32K, 498B a 128K, 110B a 512K y 199B a 512K) que extienden progresivamente la ventana de contexto hasta 512K tokens. Posteriormente se aplican tres etapas de reinforcement learning especializadas (28,9B tokens para matemáticas, 15,5B para código y 1,3B para STEM-código, todas a 64K), dos fases de SFT (199B y 50B tokens a 512K) y una etapa final de anti-doom-loop mediante FTPO con 2,2M tokens a 6K.

La innovación técnica más destacable de esta release concreta es el procedimiento de recorte de vocabulario aplicado directamente sobre los tensores GGUF ya cuantizados. El proceso carga los metadatos y el vocabulario del GGUF original, mapea los 81.920 tokens seleccionados a sus IDs originales, rebana las filas dependientes del vocabulario en los tensores de embedding y proyección de salida, y preserva los bloques cuantizados sin dequantizar ni recuantizar. Esto evita el error de cuantización adicional que introduciría un ciclo completo de dequantización y recuantización, a costa de que los IDs de token ya no coinciden con el modelo original. La importance matrix incluida (K2-Horizon-7B-imatrix.gguf) se copia sin modificar del repositorio de bartowski y es un artefacto auxiliar, no un modelo recortado.

## Capacidades

- Generación de texto conversacional y de propósito general en inglés.
- Razonamiento matemático reforzado mediante una etapa específica de RL con 28,9B tokens.
- Generación de código, con etapas de RL dedicadas a código (15,5B tokens) y STEM-código (1,3B tokens).
- Capacidad de razonamiento largo y tareas agénticas multi-paso, respaldada por el entrenamiento anti-doom-loop con FTPO diseñado para evitar bucles degenerados.
- Manejo de contextos extensos: el modelo base fue entrenado hasta 512K tokens, aunque el contexto efectivo en esta release GGUF depende del runtime y de la memoria disponible.
- Compatibilidad con runtimes basados en llama.cpp y endpoints compatibles (tag endpoints_compatible).
- No se documentan capacidades de visión, audio, tool calling nativo ni modo thinking explícito en la información disponible.

## Casos de uso

- Inferencia local en equipos de consumo: las variantes IQ3_XXS (3,28 GB) y Q4_K_M (4,81 GB) permiten ejecutar el modelo en GPUs de 6-8 GB de VRAM o en CPU con llama.cpp, ideal para prototipado y pruebas sin infraestructura cloud.
- Despliegue en entornos con almacenamiento limitado: el recorte de vocabulario reduce el tamaño de los tensores de embedding y proyección de salida, lo que resulta útil en dispositivos embebidos o contenedores con cuotas de disco estrictas donde cada gigabyte cuenta.
- Generación de código asistida en local: gracias a las etapas de RL específicas de código, puede integrarse en editores o pipelines de CI/CD mediante llama.cpp para autocompletado y revisión de parches, siempre con el tokenizador correcto.
- Razonamiento matemático y resolución de problemas STEM: adecuado para tutores automatizados o validación de soluciones paso a paso, aprovechando el entrenamiento RL en matemáticas.
- Procesamiento de documentos largos: con la ventana de contexto extendida del modelo base, puede emplearse para resumir o extraer información de documentos extensos, aunque en la práctica el contexto estará limitado por la VRAM y la implementación de atención del runtime.
- Experimentación con técnicas de compresión de tokenizadores: este repositorio sirve como caso de estudio reproducible para investigadores que quieran evaluar el impacto del recorte de vocabulario en la calidad de generación sin recuantizar pesos.
- Chat conversacional ligero en inglés: para asistentes de soporte o bots internos donde el coste por token y la latencia importan más que el multilingüismo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero GGUF más overhead de contexto. IQ3_XXS (3,28 GB) requiere unos 4-5 GB; Q4_K_M (4,81 GB) unos 6 GB; Q8_0 (8,10 GB) unos 9-10 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para variantes Q4 a Q8; A100 o H100 para despliegues con contexto largo (512K) o concurrencia alta.
- Cabe en GPU de consumo: sí, desde variantes IQ3 en GPUs de 6 GB hasta Q8_0 en GPUs de 10-12 GB.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, servidores compatibles con endpoints OpenAI mediante llama.cpp server. vLLM y TGI no soportan GGUF de forma nativa, por lo que requerirían los pesos originales en safetensors.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| K2-Horizon-7B-80k-trim-GGUF | 7,6B | Hasta 512K (base) | Apache 2.0 | GGUF | Vocabulario recortado a 81.920 tokens; tokenizador propio obligatorio |
| IFM/K2-Horizon-7B (original) | 7,6B | Hasta 512K | Apache 2.0 | Safetensors | Vocabulario completo de 250.624 tokens; referencia de calidad |
| bartowski/K2-Horizon-7B-GGUF | 7,6B | Hasta 512K | Apache 2.0 | GGUF | Cuantizaciones originales sin recorte de vocabulario |
| luluw/K2-Horizon-3.7B-en-80k-trim | ~3,7B | No disponible | Apache 2.0 | GGUF | Versión menor con el mismo vocabulario de 80K; útil para comparar impacto del tamaño |

## Limitaciones y advertencias

- Los token IDs difieren del modelo original: es imprescindible usar el tokenizador embebido en cada GGUF o los ficheros de tokenizador del repositorio. Usar el tokenizador original de 250.624 tokens produce salidas corruptas.
- El recorte de vocabulario puede degradar la cobertura léxica en dominios especializados o lenguas distintas del inglés, ya que se eliminan 168.704 tokens del vocabulario original.
- El modelo está documentado únicamente para inglés; el rendimiento en castellano u otros idiomas no está verificado y probablemente sea deficiente.
- Riesgo de alucinación inherente a modelos de 7B, especialmente en tareas factuales y contextos muy largos.
- La ventana de 512K del modelo base no garantiza que el runtime GGUF soporte ese contexto de forma eficiente; en la práctica estará limitada por VRAM y por la implementación de atención.
- No se han publicado benchmarks de esta release recortada, por lo que no hay evidencia cuantitativa de la pérdida de calidad frente al original.
- Aunque la licencia es Apache 2.0, conviene verificar los términos del modelo base IFM/K2-Horizon-7B y de las cuantizaciones originales de bartowski antes de uso comercial.
- La etapa FTPO reduce pero no elimina el riesgo de bucles repetitivos en generaciones largas.
- Sesgos conocidos del modelo base no documentados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/luluw/K2-Horizon-7B-80k-trim-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Cuantizaciones originales de bartowski: https://huggingface.co/bartowski/K2-Horizon-7B-GGUF
- Release hermana con vocabulario 80K (3.7B): https://huggingface.co/luluw/K2-Horizon-3.7B-en-80k-trim
- Dataset de preentrenamiento: https://huggingface.co/datasets/IFM/K2-Horizon-Pretrain-Data
- Dataset de midtraining: https://huggingface.co/datasets/IFM/K2-Horizon-Midtrain-Data
