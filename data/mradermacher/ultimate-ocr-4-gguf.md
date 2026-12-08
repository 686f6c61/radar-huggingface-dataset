# mradermacher/Ultimate-OCR-4-GGUF

## Resumen

Ultimate-OCR-4 es un modelo especializado en reconocimiento óptico de caracteres (OCR) y reconocimiento de escritura manuscrita (HTR, por sus siglas en inglés), desarrollado originalmente por el usuario Lucasgitguy-co. La versión aquí descrita es una cuantización GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y otras herramientas compatibles con el formato GGUF.

El modelo se construye sobre una arquitectura derivada de Qwen 3.5 (según la etiqueta qwen3.5 de la model card) y cuenta con aproximadamente 752 millones de parámetros totales en sus pesos safetensors. Está diseñado específicamente para tareas de extracción de texto a partir de imágenes, incluyendo documentos escaneados, formularios y manuscritos, lo que lo hace relevante para pipelines de digitalización documental y automatización de procesos de extracción de información.

La relevancia de esta publicación radica en que ofrece cuantizaciones estáticas en múltiples niveles de precisión (desde Q2_K hasta f16), lo que permite desplegar un modelo multimodal de OCR en GPUs de consumo con requisitos de VRAM muy reducidos. El modelo está licenciado bajo Apache 2.0 y soporta únicamente el idioma inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen 3.5 (según etiqueta de la model card) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Ultimate-OCR-4 se fundamenta en una arquitectura transformer multimodal, con un componente de visión (proyector multimodal o mmproj) que permite procesar imágenes y generar texto. La etiqueta qwen3.5 sugiere que deriva de la familia Qwen 3.5, aunque no se dispone de detalles técnicos precisos sobre la configuración de capas, dimensiones ocultas o mecanismo de atención en la información proporcionada.

En cuanto a los datos de entrenamiento, la model card referencia tres conjuntos de datos: Teklia/IAM-line (líneas de escritura manuscrita), radhakrishnadeshpande/gnhk-pagelevel (páginas de escritura manuscrita) y nielsr/funsd (formularios escaneados). No se especifica el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización realizada por mradermacher es estática (quantize_version 2, output_tensor_quantised 1) y no incluye versiones ponderadas con imatrix en el momento de la publicación.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre documentos escaneados e imágenes.
- Reconocimiento de escritura manuscrita (HTR) a nivel de línea y página.
- Extracción de texto estructurado a partir de formularios (dataset FUNSD).
- Procesamiento multimodal: acepta imágenes como entrada y genera texto.
- Generación de texto conversacional (etiqueta conversational en Hugging Face).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de archivos manuscritos: el modelo puede transcribir líneas y páginas de escritura manual (entrenado con IAM-line y gnhk-pagelevel), lo que resulta adecuado para archivos históricos o documentos personales que no pueden procesarse con OCR tradicional.
- Extracción de datos de formularios: gracias al entrenamiento con el dataset FUNSD, puede identificar y extraer campos de texto de formularios escaneados, integrándose en flujos de automatización de procesamiento de documentos.
- Automatización de entrada de datos: en entornos administrativos, el modelo puede convertir imágenes de documentos en texto editable, reduciendo la introducción manual de datos.
- Procesamiento por lotes en CPU o GPU de consumo: las cuantizaciones Q4_K_M y Q8_0 (0,6-0,9 GB) permiten ejecutar el modelo en equipos sin GPU dedicada mediante llama.cpp, lo que facilita el despliegue en entornos con recursos limitados.
- Digitalización de recibos y facturas: el modelo puede extraer texto de imágenes de documentos comerciales, integrándose en sistemas de contabilidad o gestión de gastos.
- Preprocesamiento para pipelines de NLP: el texto extraído por el modelo puede alimentar etapas posteriores de análisis (clasificación, extracción de entidades, resumen) en sistemas de gestión documental.
- Prototipado rápido en investigación: al ser un modelo pequeño (752M parámetros) con cuantizaciones ligeras, es adecuado para experimentar con técnicas de OCR/HTR sin requerir infraestructura costosa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,6 GB para cuantizaciones Q2_K a Q4_K_M; 0,7 GB para Q5_K_M y Q6_K; 0,9 GB para Q8_0; 1,6 GB para f16. El proyector multimodal añade 0,2-0,3 GB adicionales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para las cuantizaciones más ligeras; RTX 3060, RTX 4060 o superiores para mayor comodidad; A100/H100 no son necesarias dado el reducido tamaño del modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650, RTX 3050, RTX 4060, etc.) e incluso en sistemas integrados con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; también es posible usar transformers con el modelo base en safetensors.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Ultimate-OCR-4 (este) | 752M | no disponible | en | Apache 2.0 | GGUF, safetensors |
| Donut (base) | ~200M | no disponible | en | MIT | safetensors |
| TrOCR (base) | ~334M | no disponible | en | MIT | safetensors |
| Qwen2.5-VL-3B | 3B | 32K (típico) | multilingüe | Apache 2.0 | safetensors, GGUF |

La comparativa se basa en categorías generales de modelos OCR/HTR y multimodalidad; no se dispone de datos de rendimiento comparativo verificados en la información proporcionada. Ultimate-OCR-4 se posiciona como una opción intermedia en tamaño, especializada en OCR/HTR y con cuantizaciones GGUF listas para usar, lo que facilita su despliegue frente a alternativas que requieren conversión manual.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos, pero al entrenarse principalmente con datasets de escritura manuscrita en inglés (IAM, GNHK) y formularios (FUNSD), puede tener un rendimiento inferior en otros dominios o estilos de escritura.
- Riesgo de alucinación: como todo modelo generativo, puede producir texto que no aparece en la imagen, especialmente en cuantizaciones de baja precisión (Q2_K, Q3_K_S).
- Limitaciones de contexto o idioma: el modelo solo soporta inglés según la model card; no se especifica la longitud de contexto, lo que limita el procesamiento de documentos muy largos en una sola pasada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base (Lucasgitguy-co/Ultimate-OCR-4) por si hubiera restricciones adicionales no reflejadas en la model card.
- Caveats para producción: las cuantizaciones estáticas sin imatrix pueden degradar la calidad en comparación con el modelo original en f16; se recomienda validar la precisión en el dominio específico antes de desplegar en producción. Además, el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.

## Enlaces

- [Hugging Face: mradermacher/Ultimate-OCR-4-GGUF](https://huggingface.co/mradermacher/Ultimate-OCR-4-GGUF)
- [Modelo base: Lucasgitguy-co/Ultimate-OCR-4](https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4)
- [Página de descargas convenientes de mradermacher](https://hf.tst.eu/model#Ultimate-OCR-4-GGUF)
- [FAQ y solicitudes de modelos de mradermacher](https://huggingface.co/mradermacher/model_requests)
- [Dataset Teklia/IAM-line](https://huggingface.co/datasets/Teklia/IAM-line)
- [Dataset radhakrishnadeshpande/gnhk-pagelevel](https://huggingface.co/datasets/radhakrishnadeshpande/gnhk-pagelevel)
- [Dataset nielsr/funsd](https://huggingface.co/datasets/nielsr/funsd)
- [Ejemplo de uso de GGUF (README de TheBloke)](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
- [Gráfico comparativo de cuantizaciones de ikawrakow](https://www.nethype.de/huggingface_embed/quantpplgraph.png)
- [Notas de Artefact2 sobre cuantizaciones](https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9)
- [nethype GmbH](https://www.nethype.de/)
