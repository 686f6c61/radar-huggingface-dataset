# mradermacher/OCC-4B-i1-GGUF

## Resumen

OCC-4B-i1-GGUF es una compilación de cuantizaciones en formato GGUF del modelo occ-ai/OCC-4B, publicada por el cuantizador mradermacher. Se trata de un modelo de 4.326.350.848 parámetros (aproximadamente 4,3 mil millones) orientado a tareas conversacionales y con capacidad de visión, según indica el autor en la model card. La compilación incluye cuantizaciones con imatrix (importancia matrix) que mejoran la calidad respecto a cuantizaciones estáticas del mismo tamaño.

El modelo base, occ-ai/OCC-4B, está publicado bajo licencia Apache 2.0 y declara únicamente el idioma inglés. Esta versión GGUF tiene como objetivo facilitar el despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles, ofreciendo un abanico de cuantizaciones desde 2,1 GB (i1-Q2_K) hasta 3,7 GB (i1-Q6_K). El repositorio completo ocupa 39,6 GB e incluye 21 variantes de cuantización más el fichero imatrix.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 4B con capacidades multimodales en hardware de consumo, aunque la información pública disponible sobre arquitectura, entrenamiento y benchmarks es muy escasa. La model card del cuantizador no documenta detalles técnicos del modelo base, y no se han proporcionado resultados de evaluación en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 4.326.350.848 (≈4,3 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-Q4_0, i1-IQ4_XS, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (además de fichero imatrix) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en transformers/safetensors |
| Tamaño del repositorio | 39,6 GB (incluye todas las cuantizaciones) |
| Rango de tamaño por cuantización | 2,1 GB (Q2_K) a 3,7 GB (Q6_K) |
| Modelo base | occ-ai/OCC-4B |
| Capacidad multimodal | sí (modelo de visión; mmproj en repositorio estático) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base occ-ai/OCC-4B en la documentación proporcionada. La model card del cuantizador no incluye datos sobre el tipo de transformer, número de capas, dimensión de los embeddings, mecanismo de atención ni innovaciones técnicas como decodificación especulativa o atención linear. El recuento de parámetros (4.326.350.848) corresponde a los pesos en safetensors del modelo base.

Respecto al entrenamiento, no se han publicado en la información disponible datos sobre el número de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o instrucción tuning. La model card únicamente declara el idioma inglés y la licencia Apache 2.0. La etiqueta "conversational" en los metadatos sugiere un ajuste para diálogo, pero no se especifica el proceso. El autor del cuantizador indica que se trata de un modelo de visión, lo que implica la existencia de un componente multimodal, aunque no se detalla su arquitectura.

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como "conversational" y orientado a diálogo multi-turno.
- Capacidad de visión: la model card del cuantizador indica explícitamente "This is a vision model", con ficheros mmproj disponibles en el repositorio estático (mradermacher/OCC-4B-GGUF).
- Soporte multilingüe: limitado al inglés según la declaración de idiomas del modelo base.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking o razonamiento explícito: no disponible en la información proporcionada.
- Capacidades de código y matemáticas: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional en local: el modelo puede desplegarse en un portátil o estación de trabajo con GPU de consumo usando las cuantizaciones i1-Q4_K_M (2,9 GB) o i1-Q5_K_M (3,3 GB), permitiendo diálogos multi-turno sin conexión a servicios en la nube.
- Procesamiento de imágenes con descripción textual: al ser un modelo de visión, puede emplearse para tareas de image captioning o respuesta a preguntas sobre imágenes, cargando el fichero mmproj junto con la cuantización GGUF en llama.cpp.
- Prototipado rápido de aplicaciones de IA: gracias al tamaño reducido de las cuantizaciones (2,1-3,7 GB), es adecuado para entornos de desarrollo con recursos limitados y para pruebas de concepto antes de escalar a modelos mayores.
- Educación e investigación: permite a estudiantes e investigadores experimentar con un modelo de 4B multimodal en hardware asequible, sin necesidad de infraestructura de datacenter.
- Despliegue en dispositivos edge: las cuantizaciones más pequeñas (i1-Q2_K, i1-IQ3_S) caben en GPUs integradas o sistemas con poca VRAM, habilitando aplicaciones de inferencia en el borde.
- Generación de contenido asistida por imagen: integrable en flujos de trabajo donde se requiera describir, clasificar o resumir imágenes junto con texto, siempre que el caso de uso sea en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,5 GB y 4,5 GB aproximadamente, dependiendo de la cuantización elegida (el tamaño del fichero GGUF es 2,1-3,7 GB, más overhead de contexto y del proyector multimodal mmproj).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para las cuantizaciones pequeñas; RTX 3060, RTX 4060, RTX 4090 para mayor velocidad; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 6 GB o más de VRAM (RTX 3060 6GB, RTX 4060 8GB, RTX 4090 24GB, etc.).
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; los tags indican "endpoints_compatible". Para visión se requiere cargar el mmproj del repositorio estático.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Visión | Disponibilidad |
|---|---|---|---|---|---|---|
| OCC-4B-i1-GGUF | 4,3 B | no disponible | Apache 2.0 | GGUF | sí | Hugging Face |
| Alternativas de 4B (p. ej. Qwen2.5-VL-3B, Phi-3.5-vision) | ~3-4 B | no disponible en esta ficha | variable | safetensors/GGUF | sí | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks) en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad. No se conocen resultados que permitan afirmar superioridad o inferioridad frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Idiomas: el modelo declara únicamente inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Sesgos: no se han documentado en la información disponible; al ser un modelo entrenado con datos no especificados, es probable que herede sesgos de su corpus, pero no se puede confirmar.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede producir contenido factualmente incorrecto.
- Limitaciones de contexto: la longitud de contexto no está documentada, lo que impide planificar su uso en tareas que requieran ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base occ-ai/OCC-4B (enlazada en la model card) por si hubiera condiciones adicionales.
- Caveat para producción: la ausencia de benchmarks y de documentación técnica del modelo base dificulta la evaluación objetiva de su calidad; se recomienda realizar pruebas propias antes de desplegarlo en entornos críticos.
- La información sobre tool calling, agentes y razonamiento multi-paso no está disponible, por lo que no se debe asumir su soporte.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/mradermacher/OCC-4B-i1-GGUF
- Modelo base: https://huggingface.co/occ-ai/OCC-4B
- Licencia del modelo base: https://huggingface.co/occ-ai/OCC-4B/blob/main/LICENSE
- Repositorio de cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/OCC-4B-GGUF
- Página de descargas del cuantizador para este modelo: https://hf.tst.eu/model#OCC-4B-i1-GGUF
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
