# mradermacher/Experiment26Neuralsirkrishna_OgnoShadow-GGUF

## Resumen

Experiment26Neuralsirkrishna_OgnoShadow-GGUF es la colección de cuantizaciones GGUF publicada por mradermacher a partir del modelo base MaziyarPanahi/Experiment26Neuralsirkrishna_OgnoShadow, un modelo de generación de texto en inglés con 7.241.732.096 parámetros (aproximadamente 7,2 B) y licencia Apache 2.0. El modelo base se distribuye con etiqueta de tipo merge, lo que indica que procede de la fusión de otros modelos y no de un entrenamiento desde cero documentado.

El repositorio ofrece cuantizaciones estáticas en los formatos Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16, con tamaños de archivo que van de 2,8 GB a 14,6 GB. El tamaño total del repositorio es de 63,9 GB. La relevancia práctica de esta publicación es que permite ejecutar el modelo base en hardware de consumo mediante llama.cpp, Ollama o cualquier runtime compatible con GGUF, algo imposible con el modelo original en precisión completa si no se dispone de una GPU de clase数据中心.

No hay información técnica detallada sobre arquitectura interna, datos de entrenamiento ni benchmarks en la documentación proporcionada. La ficha recoge únicamente los datos verificables de los metadatos de Hugging Face y de la model card.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tipo derivado de la etiqueta "transformers"; detalles internos no disponibles) |
| Parametros totales | 7.241.732.096 (aproximadamente 7,2 B) |
| Parametros activos | no disponible (no es MoE según los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (solo cuantizaciones estáticas, sin weighted/imatrix) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado) y safetensors por herencia del modelo base; también compatible con text-generation-inference |

## Arquitectura y entrenamiento

La documentación disponible no especifica la arquitectura interna del modelo base. Los metadatos indican la etiqueta "merge", lo que sugiere que Experiment26Neuralsirkrishna_OgnoShadow se ha generado fusionando varios modelos existentes, presumiblemente de escala 7 B y familia similar, lo que es coherente con el recuento de 7.241.732.096 parámetros. No se detalla si la arquitectura es decoder-only estándar, si emplea atención con ventana deslizante, GQA o alguna variante específica.

Tampoco se documentan datos de entrenamiento: no hay número de tokens, composición del dataset, ni información sobre si se aplicó RLHF, DPO o etapas de instrucción/alineación. La model card de mradermacher se limita a indicar que son cuantizaciones estáticas del modelo de MaziyarPanahi y no aporta información sobre el proceso de fusión. No consta que existan cuantizaciones con imatrix disponibles para este modelo a fecha de la publicación.

## Capacidades

- Generación de texto en inglés: capacidad básica de modelo decoder-only de aproximadamente 7,2 B.
- Completado y continuación de texto condicionado: uso estándar con la librería transformers o runtimes GGUF.
- Compatibilidad con text-generation-inference (según los tags del repositorio).
- Soporte de agentes y tool calling: no disponible (no documentado).
- Razonamiento multi-paso, matemáticas o código: no disponible (no documentado).
- Capacidades multilingües: únicamente inglés declarado; no hay evidencia de soporte de otros idiomas.
- Capacidad multimodal (visión, audio): no disponible.
- Modo "thinking" o cadenas de razonamiento explícitas: no disponible.

## Casos de uso

- Prototipado local de generación de texto en inglés: el modelo en Q4_K_M (4,5 GB) puede ejecutarse en una GPU de consumo de 8 GB o incluso en CPU con llama.cpp, lo que permite experimentar con un checkpoint de 7 B sin depender de servicios en la nube.
- Evaluación comparativa de fusiones: al ser un modelo de tipo merge y con licencia Apache 2.0, es adecuado para experimentos académicos que comparen el efecto de distintas fusiones sobre benchmarks propios, con la ventaja de que puede ejecutarse en entornos modestos.
- Integración en pipelines de generación con Ollama: el formato GGUF permite cargar el modelo directamente en Ollama o llama.cpp y exponer un endpoint compatible con la API de OpenAI para pruebas de concepto.
- Investigación sobre cuantización: el repositorio incluye 12 niveles de cuantización estática (de Q2_K a f16), lo que lo convierte en un material útil para estudiar el impacto de la cuantización en perplejidad o en calidad de salida en un modelo de 7 B.
- Generación de texto creativo o de relleno controlado en inglés: para tareas como resúmenes, reescritura o generación de descripciones breves en inglés, ejecutables offline en un portátil con 8-16 GB de RAM.
- Banco de pruebas de inferencia con TGI: al estar etiquetado como compatible con text-generation-inference, puede usarse como modelo de pruebas para configurar despliegues TGI con un modelo de 7 B de baja huella.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de mradermacher no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica de evaluación, y los metadatos del Hub tampoco aportan resultados.

## Requisitos de hardware

- VRAM estimada para inferencia (según la cuantización, sin contar overhead de contexto): Q2_K ≈ 2,8 GB; Q3_K_S ≈ 3,3 GB; Q3_K_M ≈ 3,6 GB; Q3_K_L ≈ 3,9 GB; IQ4_XS ≈ 4,0 GB; Q4_K_S ≈ 4,2 GB; Q4_K_M ≈ 4,5 GB; Q5_K_S ≈ 5,1 GB; Q5_K_M ≈ 5,2 GB; Q6_K ≈ 6,0 GB; Q8_0 ≈ 7,8 GB; f16 ≈ 14,6 GB.
- GPU recomendadas: para Q4_K_M y Q5_K_M, una RTX 3060 de 12 GB, RTX 4070 o RTX 4090; para Q8_0, RTX 4080/4090 o A100/H100 si se busca margen de contexto. En entornos de servidor, A100 40 GB, H100 80 GB o L40S son adecuadas.
- Cabe en GPU de consumo: sí, en el rango de 6 a 12 GB para cuantizaciones Q2_K a Q6_K. La versión f16 (14,6 GB) requiere una GPU con al menos 16 GB (RTX 4080/4090, RTX A6000) o descarga a memoria del sistema.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (etiqueta del repositorio), transformers con backend GGUF (por ejemplo, llama-cpp-python). También es posible usar el modelo base en safetensors con vLLM o TGI si se descarga el repositorio original.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones específicas para este repositorio. Como referencia general para un modelo de 7 B en Q4_K_M, la inferencia en una RTX 4090 suele situarse en decenas de tokens por segundo, pero estos datos no proceden de la información proporcionada y deben medirse en el hardware concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Experiment26Neuralsirkrishna_OgnoShadow (este modelo, GGUF) | 7,2 B | no disponible | Apache 2.0 | Hugging Face, GGUF y safetensors | Modelo tipo merge, solo inglés |
| MaziyarPanahi/Experiment26Neuralsirkrishna_OgnoShadow (base) | 7,2 B | no disponible | Apache 2.0 | Hugging Face (safetensors) | Checkpoint original sin cuantizar |
| Mistral-7B-v0.1 | 7,2 B | 32 768 tokens (referencia conocida) | Apache 2.0 | Hugging Face, GGUF, Ollama | Modelo base ampliamente documentado con benchmarks públicos |
| Llama 3.1 8B | 8 B | 131 072 tokens (referencia conocida) | Llama 3.1 Community License | Hugging Face, GGUF, Ollama | Requiere aceptar licencia; benchmarks y contexto publicados |

Nota: los datos de Mistral-7B y Llama 3.1 8B incluidos en la tabla proceden de conocimiento general sobre esos modelos; la información proporcionada para la ficha no los incluye. No hay benchmarks del modelo objeto de esta ficha, por lo que la comparativa de rendimiento no puede establecerse con datos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay evaluación documentada de sesgos para este checkpoint ni para su modelo base.
- Riesgo de alucinación: un modelo de 7,2 B fusionado y sin datos de evaluación no tiene garantías de fiabilidad factual; conviene validar salidas en tareas sensibles.
- Limitaciones de contexto o idioma: solo se declara inglés; no se especifica la longitud de contexto, lo que impide planificar usos con ventanas largas. La ausencia de documentación sobre entrenamiento dificulta estimar el comportamiento en contextos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, siempre que se incluya el aviso de licencia y atribución. Sin embargo, al ser un merge, conviene verificar las licencias de los modelos originales fusionados, que no se detallan en la información disponible.
- Caveats de producción: el repositorio no ofrece cuantizaciones weighted/imatrix, solo estáticas, lo que puede suponer una pérdida de calidad adicional en niveles bajos (Q2_K, Q3_K). El modelo base no está documentado en términos de arquitectura, datos ni benchmarks, lo que lo hace arriesgado para producción sin evaluación previa.
- Tamaño del repositorio: 63,9 GB en total; hay que descargar solo el archivo GGUF correspondiente a la cuantización deseada, no el repositorio completo.
- Estado del proyecto: el modelo tiene 172 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy baja y poca validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Experiment26Neuralsirkrishna_OgnoShadow-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/Experiment26Neuralsirkrishna_OgnoShadow
- Página de descarga/overview de mradermacher: https://hf.tst.eu/model#Experiment26Neuralsirkrishna_OgnoShadow-GGUF
- Guía de uso de GGUF (README de TheBloke citado): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Página de solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafo de perplejidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Web del proveedor de infraestructura: https://www.nethype.de/
