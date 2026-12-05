# mradermacher/Eduardo-4b-i1-GGUF

## Resumen

Eduardo-4b-i1-GGUF es una colección de cuantizaciones en formato GGUF del modelo base Eduardo-4b, publicado por el usuario mradermacher en Hugging Face. Se trata de un artefacto derivado: el autor original del modelo es eth-nlped (grupo de procesamiento de lenguaje natural de la ETH), y mradermacher se limita a generar versiones cuantizadas con diferentes niveles de precisión para facilitar su ejecución en hardware con recursos limitados. El modelo base no está documentado en la información disponible más allá de su identificador.

La relevancia de esta ficha es limitada y conviene señalarlo con claridad: el repositorio no incluye model card descriptiva, no declara licencia, no especifica idiomas ni pipeline, y el número de parámetros reportado en los metadatos (1.550.888) resulta inconsistente con el nombre "4b", que sugiere aproximadamente 4.000 millones de parámetros. Esta discrepancia impide confirmar el tamaño real del modelo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB, lo que sugiere que los pesos podrían no estar efectivamente alojados o que el dato no está actualizado.

En resumen, nos encontramos ante un artefacto de cuantización sin documentación técnica asociada en la información proporcionada. Cualquier evaluación de capacidades, rendimiento o idoneidad para producción resulta imposible sin consultar el repositorio del modelo base (eth-nlped/Eduardo-4b), que no forma parte de los datos disponibles para esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 1.550.888 (según metadatos safetensors; inconsistente con el nombre "4b") |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones derivadas de safetensors del modelo base) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Eduardo-4b en los datos proporcionados. El repositorio es un artefacto de cuantización generado con herramientas tipo llama.cpp a partir de los pesos originales en safetensors, tal como indican los metadatos internos (`convert_type: hf`, `output_tensor_quantised: 1`, `quantize_version: 2`). Las cuantizaciones incluyen variantes ponderadas con importance matrix (imatrix), lo que típicamente mejora la calidad de los niveles de cuantización bajos (Q2, Q3, IQ2, IQ3) al calibrar la pérdida de precisión según la importancia de cada tensor.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones arquitectónicas (atención lineal, decodificación especulativa, arquitecturas híbridas, etc.). El tag `nicoboss` en los metadatos podría indicar la herramienta o el flujo de cuantización empleado, pero no aporta información sobre el modelo en sí.

## Capacidades

- No se dispone de información verificable sobre las capacidades del modelo en la documentación proporcionada.
- No se confirma soporte de generación de código, matemáticas, razonamiento o visión.
- No se confirma soporte de tool calling ni function calling.
- No se confirma capacidad de agentes o razonamiento multi-paso.
- No se confirma soporte multilingüe ni el conjunto de idiomas cubiertos.
- No se confirma la existencia de modo de razonamiento (etiquetas think) ni otras capacidades especiales.

La única capacidad inferible es la ejecución mediante runtimes compatibles con GGUF (llama.cpp y derivados), derivada del formato de los pesos y no de documentación del modelo.

## Casos de uso

No es posible enumerar casos de uso concretos y realistas sin información sobre las capacidades del modelo base. Cualquier aplicación propuesta sería especulativa. Se recomienda consultar el repositorio del modelo original (eth-nlped/Eduardo-4b) para obtener la model card, los idiomas soportados y las tareas para las que fue entrenado antes de plantear un despliegue.

Los únicos escenarios que pueden describirse con rigor son de carácter infraestructural:

- Evaluación en local de modelos GGUF: las cuantizaciones Q4_K_M o Q5_K_M permiten probar el modelo en estaciones de trabajo sin GPU dedicada mediante llama.cpp u Ollama, siempre que se confirme el tamaño real del modelo.
- Despliegue en entornos con memoria limitada: las variantes IQ2 e IQ3 reducen el peso del modelo a costa de calidad, útiles para pruebas rápidas de viabilidad.
- Integración en pipelines de inferencia CPU: al ser GGUF, puede servirse con llama.cpp server o con bindings específicos, aunque sin datos de latencia o throughput no puede dimensionarse.
- Comparación de niveles de cuantización: el repositorio ofrece una matriz amplia de cuantizaciones que permite medir la degradación de calidad entre Q2 y Q6 sobre una misma tarea.
- Archivado y reproducibilidad: al ser un artefacto derivado, sirve para fijar una versión concreta de pesos cuantizados en un experimento.
- Fine-tuning ligero sobre cuantizaciones: algunas variantes permiten adaptación con técnicas compatibles con GGUF, aunque sin conocer la arquitectura no puede confirmarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con rigor, dado que el número de parámetros reportado (1,55 M) es incompatible con el nombre "4b". Si el modelo tuviera ~4.000 millones de parámetros, una cuantización Q4_K_M ocuparía aproximadamente 2,5 GB y Q6_K alrededor de 3,3 GB, pero esta estimación es especulativa.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no confirmable sin conocer el tamaño real; si se trata de un modelo de ~4B, cabría en GPUs con 6-8 GB de VRAM en cuantizaciones Q4.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (llama.cpp server, text-generation-webui, LM Studio). vLLM y TGI no soportan GGUF de forma nativa generalizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de forma fiable porque se desconoce la arquitectura, el tamaño real y la licencia del modelo base. Cualquier comparación con modelos de ~4B (por ejemplo, familias tipo Llama 3.2 3B, Qwen2.5 3B o Phi-3.5-mini) sería especulativa y potencialmente engañosa.

## Limitaciones y advertencias

- Inconsistencia crítica en los metadatos: el campo de parámetros totales (1.550.888) no concuerda con el nombre "4b"; verificar el tamaño real antes de cualquier uso.
- Ausencia de model card: no hay descripción de arquitectura, entrenamiento, idiomas ni licencia.
- Licencia no declarada: no puede asumirse uso comercial; consultar el repositorio del modelo base.
- Riesgo de alucinación: desconocido, al no haber documentación ni evaluaciones.
- Sesgos: no documentados.
- Idiomas: no confirmados; no puede garantizarse calidad en castellano ni en ningún otro idioma.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación por terceros.
- Tamaño del repo reportado como 0.0 GB: posiblemente los pesos no estén realmente alojados o el dato esté desactualizado; verificar antes de descargar.
- Las cuantizaciones IQ1 e IQ2 pueden degradar sustancialmente la calidad; no se han publicado evaluaciones de perplejidad en este repositorio.
- No usar en producción sin validar el modelo base, la licencia y el comportamiento en las tareas objetivo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Eduardo-4b-i1-GGUF
- Modelo base: https://huggingface.co/eth-nlped/Eduardo-4b
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
