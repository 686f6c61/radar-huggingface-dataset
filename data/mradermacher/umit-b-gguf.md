# mradermacher/UMIT-B-GGUF

## Resumen

UMIT-B es un modelo de lenguaje de 1.777.088.000 parámetros (aproximadamente 1,78 mil millones) desarrollado originalmente por dz-osamu bajo el identificador dz-osamu/UMIT-B. La versión aquí descrita es una cuantización GGUF publicada por mradermacher, un conocido creador de cuantizaciones estáticas para la comunidad de llama.cpp y Ollama. El modelo base está etiquetado como conversacional y multimodal (incluye un archivo mmproj-fp16 para el proyector visual), lo que sugiere capacidades de visión además de generación de texto.

La relevancia de esta ficha radica en que ofrece un conjunto de cuantizaciones listas para usar en entornos con recursos limitados: la variante Q4_K_M ocupa solo 1,2 GB, lo que permite ejecutarlo en GPUs de consumo e incluso en CPU. El modelo está orientado al inglés y su licencia no está especificada en la información disponible, lo que es un factor crítico a considerar antes de un uso comercial.

No se dispone de información detallada sobre la arquitectura interna, el dataset de entrenamiento ni los benchmarks del modelo base, por lo que esta ficha se centra en los datos verificables de la cuantización y en las características inferibles del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, multimodal por presencia de mmproj) |
| Parámetros totales | 1.777.088.000 (≈1,78 B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-fp16 |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |
| Tamaño del repo | 17,5 GB |
| Descargas | 298 |
| Librería | transformers |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base dz-osamu/UMIT-B en la documentación proporcionada. El recuento de parámetros (1,78 B) y la presencia de un archivo mmproj-fp16 en el repositorio de cuantizaciones indican que se trata de un modelo multimodal con proyector visual, probablemente un transformer con un adaptador de visión. El tag "conversational" sugiere que ha sido ajustado para diálogo.

No hay datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. Las cuantizaciones son estáticas (quantize_version 2, output_tensor_quantised 1), sin variantes imatrix ponderadas disponibles según el autor.

## Capacidades

- Generación de texto conversacional en inglés, según el tag "conversational".
- Procesamiento multimodal: la inclusión del archivo mmproj-fp16 indica soporte de entrada de imágenes (visión).
- Razonamiento y diálogo multi-turno: inferido de la naturaleza conversacional del modelo base.
- No se documenta soporte explícito de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Asistente conversacional ligero en local: el modelo puede gestionar diálogos multi-turno en inglés ejecutándose en una GPU de consumo con la cuantización Q4_K_M (1,2 GB), adecuado para prototipos y demos sin conexión.
- Procesamiento de imágenes con descripción textual: gracias al proyector visual (mmproj-fp16), puede emplearse para tareas de captioning o respuesta a preguntas sobre imágenes en entornos con recursos limitados.
- Despliegue en dispositivos de borde: con Q2_K (0,9 GB) o Q3_K_S (1,0 GB) cabe en dispositivos con poca memoria, útil para aplicaciones embebidas o Raspberry Pi con llama.cpp.
- Clasificación y extracción de información en inglés: para pipelines de procesamiento de texto donde se requiera un modelo pequeño y rápido, con la ventaja de bajo coste de inferencia.
- Experimentación e investigación: como modelo base de 1,78 B para estudiar el comportamiento de modelos multimodales pequeños o para fine-tuning con LoRA en GPUs de 8-16 GB.
- Chatbot de soporte en inglés para entornos aislados: al poder ejecutarse íntegramente en local, es apto para escenarios con requisitos de privacidad donde no se permite enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~1 GB (Q2_K) hasta ~2 GB (Q8_0); la variante f16 requiere ~3,7 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son más que suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput: no disponibles, pero por el tamaño (1,78 B) se espera alta velocidad en GPU de consumo, del orden de decenas de tokens por segundo en Q4_K_M.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| UMIT-B (esta ficha) | 1,78 B | no disponible | no disponible | GGUF | Multimodal (mmproj), solo inglés |
| Qwen2.5-1.5B | 1,5 B | 32 K | Apache 2.0 | safetensors, GGUF | Multilingüe, sin visión |
| SmolLM2-1.7B | 1,7 B | 8 K | Apache 2.0 | safetensors, GGUF | Solo texto, inglés |
| Gemma-2-2B | 2,6 B | 8 K | Gemma license | safetensors, GGUF | Multilingüe, sin visión |

La comparativa es orientativa: no se dispone de datos de rendimiento de UMIT-B para contrastar con estas alternativas, y su licencia sin especificar limita la comparación en términos de uso comercial.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es un riesgo importante para producción.
- Solo inglés: no hay soporte documentado de otros idiomas, incluido el castellano.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no se pueden evaluar sesgos de género, raza o ideológicos.
- Riesgo de alucinación: inherente a modelos de este tamaño, probablemente acentuado por la baja capacidad paramétrica.
- Contexto desconocido: se desconoce la ventana de contexto, lo que dificulta planificar aplicaciones con documentos largos.
- Cuantizaciones estáticas: no hay variantes imatrix ponderadas, lo que puede reducir la calidad en cuantizaciones bajas (Q2_K, Q3_K).
- Modelo pequeño: 1,78 B de parámetros limita el razonamiento complejo, las matemáticas avanzadas y la generación de código de calidad.
- Sin benchmarks: no hay evidencia publicada de su rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/mradermacher/UMIT-B-GGUF
- Modelo base: https://huggingface.co/dz-osamu/UMIT-B
- Página de descargas del autor: https://hf.tst.eu/model#UMIT-B-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Análisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
