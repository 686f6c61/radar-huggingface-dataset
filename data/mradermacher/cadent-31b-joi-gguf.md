# mradermacher/Cadent-31B-Joi-GGUF

## Resumen

Cadent-31B-Joi-GGUF es la versión cuantizada en formato GGUF del modelo Cadent-31B-Joi, desarrollado originalmente por el usuario forJoi y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 30.700 millones de parámetros, construido sobre la arquitectura Gemma 4 (según la etiqueta `gemma4` de la model card), orientado a conversación, razonamiento y modo de pensamiento, con especial atención al idioma chino.

El modelo base está publicado bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en productos y servicios. Esta versión GGUF resulta relevante porque permite ejecutar un modelo de 31B parámetros en hardware de consumo mediante cuantizaciones que van desde Q2_K (12 GB) hasta Q8_0 (32,7 GB), además de incluir ficheros mmproj para capacidades multimodales.

La ficha se centra en la versión cuantizada, que conserva las capacidades del modelo original pero añade la portabilidad del formato GGUF para su uso con llama.cpp, Ollama y otros runners compatibles. No se dispone de información detallada sobre el entrenamiento ni sobre benchmarks publicados en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `gemma4` en la model card; detalles no disponibles) |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors (modelo base) |

## Arquitectura y entrenamiento

La model card identifica el modelo con la etiqueta `gemma4`, lo que sugiere que el modelo base forJoi/Cadent-31B-Joi se construye sobre la familia Gemma 4 de Google, aunque no se detalla la arquitectura interna (número de capas, cabezas de atención, uso de atención lineal o decodificación especulativa). El recuento de parámetros de safetensors confirma 30.697.345.596 parámetros totales, coherente con un modelo denso de ~31B.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. La model card indica únicamente que el modelo está orientado a conversación, razonamiento y modo de pensamiento (etiquetas think), y que su idioma principal es el chino. Esta versión concreta es una cuantización estática realizada por mradermacher, sin cuantizaciones ponderadas por imatrix disponibles en el momento de la publicación.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y modo de pensamiento (etiquetas think), según las etiquetas de la model card.
- Capacidades multimodales: la presencia de ficheros `mmproj` indica soporte de entrada de imágenes junto con texto.
- Soporte del idioma chino como idioma principal declarado.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se especifica soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Asistente conversacional en chino: el modelo puede gestionar diálogos multi-turno en chino gracias a su orientación conversacional y su tamaño de 31B parámetros, adecuado para respuestas coherentes en contextos de atención al cliente o asistentes virtuales.
- Razonamiento con cadena de pensamiento: el modo de pensamiento (etiquetas think) permite usarlo en tareas que requieren descomposición explícita de problemas, como análisis de casos o resolución de dudas complejas.
- Procesamiento de documentos con imágenes: los ficheros mmproj habilitan la entrada multimodal, útil para extraer información de capturas, gráficos o formularios escaneados combinados con texto.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (18,8 GB) y Q5_K_M (21,9 GB) permiten ejecutar el modelo en GPUs de gama alta para consumo o en configuraciones con memoria unificada, sin depender de la nube.
- Prototipado e investigación: al estar en formato GGUF y con licencia Apache 2.0, es adecuado para experimentación académica y evaluación comparativa de modelos de ~31B en entornos con recursos limitados.
- Integración en pipelines con llama.cpp u Ollama: la disponibilidad de múltiples cuantizaciones facilita ajustar el equilibrio entre calidad y latencia según el hardware disponible en producción.
- Aplicaciones multilingües con foco en chino: útil para traducción, resumen o generación de contenido dirigido al mercado chino, aunque con cobertura limitada en otros idiomas según la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~12 GB, Q3_K_S ~13,9 GB, Q3_K_M ~15,4 GB, Q3_K_L ~16,7 GB, IQ4_XS ~17 GB, Q4_K_S ~17,9 GB, Q4_K_M ~18,8 GB, Q5_K_S ~21,4 GB, Q5_K_M ~21,9 GB, Q6_K ~25,3 GB, Q8_0 ~32,7 GB. Añadir ~0,9-1,3 GB si se usa el componente multimodal mmproj.
- GPU recomendadas: para Q8_0 se recomienda una GPU con 40 GB o más (A100 40 GB, A100 80 GB, H100); para Q6_K una GPU de 32 GB (V100 32 GB, A100 40 GB); para Q4_K_M y Q5_K_M una GPU de 24 GB (RTX 3090, RTX 4090, A10G 24 GB).
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantizaciones Q4_K_M o Q5_K_M; en GPUs de 16 GB solo con Q2_K o Q3_K_S, con pérdida notable de calidad.
- Opciones de despliegue: llama.cpp, Ollama, y otros runners compatibles con GGUF; el modelo base también puede servirse con vLLM o TGI usando los pesos safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Cadent-31B-Joi (este) | ~30,7B | no disponible | Apache 2.0 | GGUF, safetensors | Hugging Face |
| Gemma 2 27B | 27B | 8K | Gemma license | safetensors, GGUF | Hugging Face, Ollama |
| Qwen2.5 32B | 32,5B | 128K | Apache 2.0 | safetensors, GGUF | Hugging Face, Ollama |
| Mistral Small 24B | 24B | 128K | Apache 2.0 | safetensors, GGUF | Hugging Face, Ollama |

La comparación se ofrece a nivel de categoría (modelos densos de 24-32B parámetros), ya que no se dispone de datos de benchmarks del modelo evaluado. Cadent-31B-Joi destaca por su licencia Apache 2.0 y su orientación al chino, mientras que alternativas como Qwen2.5 32B ofrecen contextos mucho mayores y mayor cobertura multilingüe documentada.

## Limitaciones y advertencias

- Idiomas: la model card declara únicamente chino como idioma soportado; el rendimiento en castellano u otros idiomas no está garantizado y puede ser deficiente.
- Sesgos: no se documentan evaluaciones de sesgo; al estar orientado a chino, puede reflejar sesgos culturales y lingüísticos de sus datos de entrenamiento.
- Alucinación: no se han publicado evaluaciones de fiabilidad; como todo modelo generativo de 31B, existe riesgo de alucinación, especialmente en dominios especializados.
- Contexto: se desconoce la longitud máxima de contexto, lo que dificulta planificar su uso en tareas de contexto largo.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base forJoi/Cadent-31B-Joi por si hubiera restricciones adicionales no reflejadas en las etiquetas.
- Cuantizaciones de baja precisión: Q2_K y Q3_K_S degradan notablemente la calidad; para producción se recomienda Q4_K_M o superior.
- Componente multimodal: los ficheros mmproj deben cargarse junto con el modelo para habilitar la visión; no todos los runners los soportan de forma homogénea.
- Sin benchmarks publicados: no es posible comparar su rendimiento real con alternativas sin evaluaciones independientes.

## Enlaces

- Repositorio Hugging Face (esta versión GGUF): https://huggingface.co/mradermacher/Cadent-31B-Joi-GGUF
- Modelo base: https://huggingface.co/forJoi/Cadent-31B-Joi
- Página de descargas del autor: https://hf.tst.eu/model#Cadent-31B-Joi-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
