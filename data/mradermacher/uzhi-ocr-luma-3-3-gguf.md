# mradermacher/Uzhi-OCR-Luma-3.3-GGUF

## Resumen

Uzhi-OCR-Luma-3.3 es un modelo de visión-lenguaje especializado en OCR y parseo de documentos, desarrollado por Uzhi-AI. Esta ficha corresponde a la versión cuantizada en GGUF publicada por mradermacher a partir del modelo base `Uzhi-AI/Uzhi-OCR-Luma-3.3`. El modelo está orientado a tareas de extracción de texto, conversión de PDF a Markdown y reconocimiento de estructura de tablas, con soporte para inglés y chino.

Con aproximadamente 752 millones de parámetros, es un modelo compacto que puede ejecutarse en hardware de consumo. La cuantización GGUF facilita su despliegue en entornos locales mediante herramientas como llama.cpp u Ollama, lo que lo hace relevante para pipelines de procesamiento documental donde la privacidad y el coste de inferencia son factores críticos. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (adaptive-hybrid, según tags del repositorio) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un modelo de visión-lenguaje con arquitectura descrita en los tags como "adaptive-hybrid". No se dispone de detalles sobre la composición interna de la arquitectura (número de capas, dimensiones de atención, mecanismo de visión, etc.) ni sobre el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO).

Los tags del repositorio mencionan capacidades específicas de parseo documental: `pdf-to-markdown`, `table-structure`, `document-parsing` y evaluación sobre `real5-omnidocbench` y `omnidocbench`. Esto sugiere que el modelo fue entrenado o ajustado específicamente para tareas de extracción estructurada de documentos. No se dispone de información adicional sobre innovaciones técnicas concretas.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos.
- Parseo de documentos y conversión de PDF a Markdown.
- Reconocimiento de estructura de tablas.
- Procesamiento de documentos en inglés y chino.
- Modelo de visión-lenguaje con capacidad conversacional (tag `conversational`).
- Compatible con endpoints y con vLLM según los tags del repositorio.
- No se dispone de información sobre soporte de tool calling, agentes o modos de razonamiento extendido.

## Casos de uso

- Digitalización de archivos administrativos: el modelo puede extraer texto de escaneos y convertirlo a Markdown estructurado, facilitando la indexación posterior en sistemas de gestión documental.
- Extracción de tablas de informes financieros: gracias a su capacidad de reconocimiento de estructura de tablas, puede convertir tablas de PDFs en formato tabular procesable para análisis con hojas de cálculo o bases de datos.
- Pipeline de ingesta documental en empresas: al ser un modelo de 752M parámetros con cuantización GGUF, puede ejecutarse en servidores modestos o incluso en equipos locales, reduciendo costes de API y manteniendo la confidencialidad de los documentos.
- Procesamiento de documentos en entornos sin conexión: su despliegue con llama.cpp u Ollama permite ejecutar OCR en máquinas sin acceso a internet, útil en entornos con requisitos de seguridad elevados.
- Conversión masiva de PDFs a Markdown para bases de conocimiento: el modelo puede integrarse en pipelines de RAG (retrieval-augmented generation) para preparar corpus documentales antes de la indexación vectorial.
- Atención al cliente con documentos adjuntos: el modelo puede extraer información de facturas, contratos o formularios enviados por usuarios en inglés o chino, alimentando sistemas de respuesta automatizada.
- Evaluación y control de calidad documental: su entrenamiento orientado a benchmarks como OmniDocBench sugiere que puede usarse para verificar la fidelidad de conversiones documentales en procesos de auditoría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los tags del repositorio mencionan `real5-omnidocbench` y `omnidocbench`, lo que indica que el modelo ha sido evaluado sobre estos conjuntos, pero no se proporcionan puntuaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (Q2_K) y 1,6 GB (f16) para los pesos del modelo, más 0,2-0,3 GB adicionales para el proyector multimodal (mmproj). En la práctica, con overhead de contexto y KV cache, se recomienda al menos 2-4 GB de VRAM para las cuantizaciones más pequeñas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para las cuantizaciones Q4_K_M o Q5_K_M. Una RTX 3060, RTX 4060 o superior funcionaría con holgura. Para despliegue en servidor, una A100 o H100 no es necesaria dado el tamaño del modelo; una T4 o L4 sería más que suficiente.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1060 6GB en adelante) usando cuantizaciones Q4 o Q5.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (según tags), y cualquier runtime compatible con GGUF. El modelo base también puede ejecutarse con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Uzhi-OCR-Luma-3.3 (GGUF) | 752M | no disponible | Apache 2.0 | GGUF | OCR y parseo documental, en/zh |
| no disponible | - | - | - | - | - |

No se dispone de información suficiente sobre modelos comparables en la documentación proporcionada para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay evidencia de soporte para español u otros idiomas.
- No se dispone de información sobre sesgos conocidos del modelo.
- Riesgo de alucinación: como todo modelo de visión-lenguaje, puede generar texto incorrecto o inventado al interpretar documentos de baja calidad o con caligrafía compleja; no se han publicado tasas de error.
- La longitud de contexto no está documentada, lo que limita la planificación de despliegues con documentos extensos.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad del OCR; se recomienda Q4_K_M o superior para producción.
- No se dispone de información sobre restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- Los archivos mmproj son necesarios para el funcionamiento multimodal; deben descargarse junto con el archivo GGUF principal.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente sin validación comunitaria extensa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Uzhi-OCR-Luma-3.3-GGUF
- Modelo base: https://huggingface.co/Uzhi-AI/Uzhi-OCR-Luma-3.3
- Página de descargas del cuantizador: https://hf.tst.eu/model#Uzhi-OCR-Luma-3.3-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
