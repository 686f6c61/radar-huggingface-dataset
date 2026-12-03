# mradermacher/Pictor-9B-GGUF

## Resumen

Pictor-9B es un modelo de generación de imágenes basado en código, desarrollado originalmente por CodeImageGen y cuantizado a formato GGUF por mradermacher. A diferencia de los modelos de difusión convencionales, Pictor-9B genera imágenes produciendo código JavaScript, un enfoque que permite una representación programática y editable de la salida visual. El modelo cuenta con 9.197.093.888 parámetros (aproximadamente 9,2 mil millones) y está construido sobre una arquitectura transformer adaptada a la tarea text-to-image mediante generación de código.

Esta ficha documenta específicamente la versión cuantizada publicada por mradermacher, que ofrece el modelo en múltiples niveles de cuantización GGUF (desde Q2_K hasta f16), facilitando su despliegue en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo base es CodeImageGen/Pictor-9B y la licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales significativas.

La relevancia de esta publicación radica en la disponibilidad de cuantizaciones estáticas que reducen el peso del modelo desde 18,5 GB en f16 hasta 4,1 GB en Q2_K, haciendo accesible un modelo de casi 9,2 mil millones de parámetros en GPUs de consumo. El modelo está orientado exclusivamente al idioma inglés y su pipeline es text-to-image con un enfoque poco habitual de generación basada en código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptado a generación de imágenes basada en código); detalles específicos no disponibles |
| Parametros totales | 9.197.093.888 (aproximadamente 9,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un transformer con 9.197.093.888 parámetros y que su tarea es la generación de imágenes basada en código (code-based-image-generation). El modelo base, CodeImageGen/Pictor-9B, se distribuye a través de la librería transformers y produce código JavaScript como representación intermedia de la imagen generada. No se especifican en la documentación proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO.

La versión documentada aquí es una cuantización estática realizada por mradermacher, con metadatos que indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`. Adicionalmente, el autor publica cuantizaciones con imatrix (weighted) en un repositorio separado (Pictor-9B-i1-GGUF). No se describen innovaciones técnicas específicas como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de imágenes a partir de descripciones textuales mediante la producción de código JavaScript (enfoque code-based-image-generation).
- Generación de código JavaScript como representación programática de la imagen.
- Procesamiento de prompts en inglés (único idioma declarado).
- Capacidad conversacional (etiqueta `conversational` en los metadatos).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión de entrada, audio ni modo thinking en la información disponible.

## Casos de uso

- Generación programática de gráficos vectoriales y visualizaciones: el modelo produce código JavaScript que puede renderizarse en un canvas o motor gráfico, lo que permite generar diagramas, iconos y elementos visuales editables y reproducibles en lugar de imágenes rasterizadas opacas.
- Prototipado rápido de interfaces y assets web: al generar código JavaScript directamente, los desarrolladores pueden integrar la salida en aplicaciones web sin pasos intermedios de conversión, facilitando la iteración sobre elementos visuales.
- Automatización de contenido visual en pipelines de CI/CD: la salida en código es versionable y auditable, lo que permite integrar la generación de imágenes en flujos de integración continua con control de cambios.
- Generación de visualizaciones de datos bajo demanda: el modelo puede producir código que dibuje gráficos a partir de especificaciones textuales, útil en herramientas de business intelligence o dashboards dinámicos.
- Creación de contenido educativo e ilustraciones parametrizadas: al ser código, las imágenes generadas pueden modificarse programáticamente (colores, tamaños, posiciones) sin regenerar desde cero.
- Despliegue local en hardware de consumo: gracias a las cuantizaciones GGUF desde 4,1 GB (Q2_K) hasta 9,9 GB (Q8_0), el modelo puede ejecutarse en estaciones de trabajo con GPU de gama media para experimentación e investigación sin depender de servicios en la nube.
- Investigación en generación de imágenes basada en código: sirve como base para estudiar enfoques alternativos a la difusión, donde la imagen es un programa ejecutable y por tanto inspeccionable y editable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: aproximadamente 4,1 GB (Q2_K), 4,5 GB (Q3_K_S), 4,9 GB (Q3_K_M), 5,3 GB (Q3_K_L), 5,5 GB (IQ4_XS), 5,6 GB (Q4_K_S), 5,9 GB (Q4_K_M), 6,6 GB (Q5_K_S), 6,8 GB (Q5_K_M), 7,7 GB (Q6_K), 9,9 GB (Q8_0) y 18,5 GB (f16). A estas cifras conviene añadir overhead de contexto y del runtime.
- GPU recomendadas: para las cuantizaciones Q4 y Q5, GPUs de consumo con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 3070). Para Q6_K y Q8_0, GPUs con 10-12 GB o más (RTX 3080, RTX 4070, RTX 4080). Para f16, GPUs de 24 GB o más (RTX 3090, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en cuantizaciones Q2_K a Q5_K_M con GPUs de 6-8 GB; Q6_K y Q8_0 requieren 10-12 GB.
- Opciones de despliegue: llama.cpp y herramientas basadas en GGUF (Ollama, LM Studio, entre otras). El modelo base es compatible con transformers. No se confirma soporte de vLLM o TGI para el formato GGUF en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones detalladas de modelos comparables de generación de imágenes basada en código. Se indica "no disponible" para una comparativa cuantitativa rigurosa. Como referencia estructural, el modelo se posiciona en la categoría de ~9 mil millones de parámetros con licencia Apache 2.0 y distribución en GGUF, pero no se aportan métricas que permitan una comparación objetiva con alternativas.

## Limitaciones y advertencias

- El modelo solo declara soporte para inglés; los prompts en otros idiomas pueden degradar la calidad de la salida.
- La generación de imágenes mediante código JavaScript implica que la calidad visual depende de la corrección y capacidad expresiva del código producido; errores en el código pueden traducirse en imágenes incorrectas o vacías.
- No se documentan evaluaciones de sesgo; cabe esperar sesgos presentes en los datos de entrenamiento del modelo base, no especificados.
- Riesgo de alucinación: al ser un modelo generativo de código, puede producir JavaScript sintácticamente válido pero semánticamente incorrecto o no ejecutable.
- No se especifica la longitud de contexto, lo que limita la planificación de prompts largos o conversaciones multi-turno extensas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base CodeImageGen/Pictor-9B y de cualquier componente de terceros.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad de la salida; el autor recomienda Q4_K_S o Q4_K_M para un equilibrio entre velocidad y calidad.
- El repositorio tiene 0 likes y un volumen de descargas moderado (2.815), lo que sugiere una validación comunitaria limitada; conviene evaluar el modelo en el caso de uso concreto antes de llevarlo a producción.
- No se dispone de información sobre latencia, throughput ni benchmarks, lo que dificulta estimar el rendimiento en producción.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Pictor-9B-GGUF
- Modelo base: https://huggingface.co/CodeImageGen/Pictor-9B
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Pictor-9B-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Pictor-9B-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
