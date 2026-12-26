# mradermacher/Barcenas-4b-GGUF

## Resumen

Barcenas-4b-GGUF es la colección de cuantizaciones en formato GGUF del modelo Barcenas-4b, publicada por mradermacher a partir del checkpoint original de Danielbrdz. El modelo base es un transformer denso de 3.880.263.168 parámetros (aproximadamente 3,9 mil millones), derivado de la familia Gemma según su licencia, y afinado sobre el conjunto de datos mlabonne/OpenThoughts-79k-filtered, orientado a datos de razonamiento destilados.

La relevancia de esta publicación es práctica: ofrece versiones ejecutables en CPU y GPU de consumo mediante llama.cpp y Ollama, desde Q2_K (1,8 GB) hasta f16 (7,9 GB), además de dos suplementos multimodales mmproj (proyección de visión) que indican que el modelo base incorpora capacidad de procesamiento de imagen. El repositorio ocupa 37,3 GB en total por la suma de todos los archivos de cuantización.

La información disponible sobre el entrenamiento, la ventana de contexto y los benchmarks es muy limitada: la model card solo documenta el proceso de cuantización, no las características del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de la familia Gemma, segun la licencia); detalles no disponibles |
| Parametros totales | 3.880.263.168 (aproximadamente 3,9 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mas mmproj-Q8_0 y mmproj-f16 para vision |
| Idiomas soportados | Ingles (`language: en`) |
| Licencia | Gemma |
| Formato de pesos | GGUF (cuantizado); el modelo base esta en safetensors/transformers |

## Arquitectura y entrenamiento

El repositorio contiene únicamente cuantizaciones estáticas generadas con la herramienta de mradermacher (quantize_version 2, conversión desde HF). No se documenta en la información disponible la arquitectura interna más allá de la indicación de que el modelo base en `Danielbrdz/Barcenas-4b` es un transformer de 3,9 mil millones de parámetros compatible con `transformers` y clasificado con licencia Gemma. La presencia de archivos `mmproj` (proyección multimodal) sugiere una arquitectura tipo Gemma con torre de visión.

El único dato de entrenamiento disponible es el dataset de ajuste: `mlabonne/OpenThoughts-79k-filtered`, un conjunto filtrado de 79.000 ejemplos de cadenas de pensamiento destiladas, lo que apunta a un fine-tuning orientado a razonamiento paso a paso y a cadenas de pensamiento. No hay información sobre el número de tokens totales, la composición del corpus, ni sobre si se empleó RLHF o DPO. El etiquetado indica que el modelo base proviene de Gemma, por lo que hereda la arquitectura de la familia Gemma original.

## Capacidades

- Generación de texto conversacional en inglés (`conversational` en los tags).
- Razonamiento paso a paso, presumiblemente reforzado por el ajuste sobre OpenThoughts-79k-filtered; puede generar cadenas de pensamiento si el prompt lo induce, aunque no se documenta un modo de razonamiento explícito.
- Procesamiento de imagen: la presencia de archivos mmproj-Q8_0 y mmproj-f16 indica capacidad multimodal (visión) en el modelo base.
- Compatibilidad con endpoints (`endpoints_compatible`) en el Hub, lo que permite servir el modelo vía la infraestructura de Hugging Face.
- Ejecución en llama.cpp, llama-cpp-python, Ollama y otros runtimes GGUF.
- No se documenta soporte de tool calling, function calling, agentes ni capacidades de audio.

## Casos de uso

- Inferencia local en portátiles y equipos de escritorio: con un archivo Q4_K_M de 2,6 GB, el modelo se ejecuta íntegramente en VRAM de GPUs de consumo (8 GB o menos) o en CPU con llama.cpp, lo que permite asistentes privados sin conexión a internet.
- Prototipado rápido de aplicaciones RAG ligeras: usar la cuantización Q8_0 (4,2 GB) como generador en pipelines de recuperación en inglés, con baja latencia y sin necesidad de GPU de datacenter.
- Asistentes de razonamiento de bolsillo: el ajuste sobre cadenas de pensamiento destiladas permite usar el modelo para tareas de razonamiento matemático y lógico en entornos educativos o de investigación, con un coste de cómputo mínimo comparado con modelos de 70 B.
- Aplicaciones multimodales ligeras: cargando el modelo junto con mmproj-f16 (1,0 GB) en llama.cpp o un runtime compatible, se puede construir un asistente que describa imágenes o responda preguntas visuales en local.
- Integración en entornos de desarrollo: el tamaño reducido y la licencia Gemma permiten empaquetar el modelo en plugins de IDE o herramientas de línea de comandos para autocompletado y generación de código en inglés, siempre que se cumplan los términos de la licencia.
- Generación de contenido conversacional offline: para sistemas embebidos de alta capacidad o para entornos sin acceso a APIs, las cuantizaciones Q2_K (1,8 GB) y Q3_K_S (2,0 GB) permiten desplegar un chatbot en hardware muy limitado con calidad reducida pero funcional.
- Evaluación y comparación de cuantizaciones: los 12 formatos GGUF publicados permiten a desarrolladores e investigadores medir el impacto de la cuantización en perplejidad y calidad de razonamiento sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta los tamaños de las cuantizaciones y enlaces a comparativas de perplejidad por tipo de cuantización (gráfico de ikawrakow y análisis de Artefact2), pero no se incluyen métricas del modelo base (MMLU, HumanEval, GSM8K, etc.) ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (peso en memoria, más el espacio del KV cache según contexto, no disponible): Q2_K ~1,8 GB; Q3_K_S ~2,0 GB; Q4_K_M ~2,6 GB; Q5_K_M ~2,9 GB; Q6_K ~3,3 GB; Q8_0 ~4,2 GB; f16 ~7,9 GB.
- Con los proyecciones mmproj para visión hay que añadir 0,7 GB (Q8_0) o 1,0 GB (f16) adicionales.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM puede ejecutar Q4_K_M o Q5_K_M; RTX 3060 6 GB, RTX 4070 12 GB, RTX 4090 24 GB sobran para todas las cuantizaciones, incluida f16. Para cuantizaciones de baja precisión (Q2_K, Q3_K_S) es suficiente una GPU de 2-3 GB o incluso CPU.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones Q2_K a Q8_0; f16 requiere 8 GB de VRAM libre.
- Opciones de despliegue: llama.cpp, llama-cpp-python, Ollama (importando el GGUF), llama-cpp, LM Studio, así como el endpoint de Hugging Face marcado como `endpoints_compatible`. No hay soporte documentado de vLLM directamente para GGUF.
- Latencia y throughput: no disponibles (no se publican tasas de tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| Barcenas-4b-GGUF (este) | 3,9 B | no disponible | Gemma | GGUF | Fine-tune de razonamiento sobre OpenThoughts; quants de 1,8 GB a 7,9 GB |
| Gemma 2 2B (GGUF de mradermacher) | 2,6 B | hasta 8k (según versión) | Gemma | GGUF | Más pequeño, base oficial de Google; contexto variable según versión |
| Qwen2.5 3B (GGUF) | 3,1 B | hasta 32k | Apache 2.0 | GGUF | Multilingüe, más permisivo en licencia; orientado a código |
| Llama 3.2 3B (GGUF) | 3,2 B | hasta 128k | Llama 3.2 Community | GGUF | Contexto muy largo, licencia restrictiva con cláusulas de uso aceptable |

No hay datos de benchmarks del modelo para comparar numéricamente; la tabla compara solo parámetros, contexto y licencia a partir de datos públicos conocidos de dichas familias.

## Limitaciones y advertencias

- Licencia Gemma: no es de código abierto en sentido estricto; incluye cláusulas de uso aceptable y restricciones de uso comercial que deben revisarse antes de desplegar en producción.
- Solo inglés: el modelo no está entrenado ni evaluado en castellano u otros idiomas, por lo que el rendimiento multilingüe será deficiente.
- Sesgos y alucinaciones: no hay documentación de mitigación de sesgos ni de evaluación de hallucination rate; el fine-tuning sobre OpenThoughts filtrado puede amplificar el sesgo de los datasets destilados.
- Ventana de contexto no disponible: no se puede garantizar un manejo fiable de conversaciones largas ni de documentos extensos.
- Modelo de autor individual (Danielbrdz) sin paper ni evaluación independiente: la calidad real del fine-tuning no está verificada por terceros más allá de las descargas (316) y likes (0) del repositorio.
- Las cuantizaciones Q2_K y Q3_K_S reducen notablemente la calidad y pueden degradar el razonamiento coherente; para uso serio se recomienda Q4_K_M o superior.
- No se documenta soporte de tool calling ni de agentes, por lo que no deben asumirse flujos de function calling en producción.
- Aunque el repositorio es de cuantización, la fecha de actualización (2026-12-25) indica un mantenimiento continuo, pero no garantiza correcciones del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Barcenas-4b-GGUF
- Repositorio de cuantizaciones imatrix: https://huggingface.co/mradermacher/Barcenas-4b-i1-GGUF
- Modelo base: https://huggingface.co/Danielbrdz/Barcenas-4b
- Dataset de ajuste: https://huggingface.co/datasets/mlabonne/OpenThoughts-79k-filtered
- Página de resumen de mradermacher: https://hf.tst.eu/model#Barcenas-4b-GGUF
- README de referencia de TheBloke sobre GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Análisis de Artefact2 sobre cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ de mradermacher: https://huggingface.co/mradermacher/model_requests
