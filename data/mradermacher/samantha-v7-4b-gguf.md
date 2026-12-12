# mradermacher/Samantha-v7-4b-GGUF

## Resumen

Samantha-v7-4b-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo base Guilherme34/Samantha-v7-4b, publicada por el usuario mradermacher el 31 de marzo de 2025. El modelo original tiene 3.880.263.168 parámetros (aproximadamente 3,9 mil millones) y está etiquetado como un modelo conversacional en inglés. Esta versión GGUF no introduce cambios arquitectónicos ni de entrenamiento: se limita a ofrecer los pesos del modelo base en distintos niveles de cuantización para facilitar su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

El repositorio incluye tanto cuantizaciones estáticas (Q2_K hasta Q8_0, además de f16) como ficheros mmproj en Q8_0 y f16, lo que indica que el modelo base incorpora capacidad multimodal (visión). El tamaño total del repositorio es de 37,3 GB, aunque cada cuantización individual ocupa entre 1,8 GB (Q2_K) y 7,9 GB (f16). La licencia no está especificada en la información disponible, lo que constituye una limitación relevante para uso comercial.

La relevancia de esta ficha radica en que permite evaluar rápidamente si el modelo es adecuado para despliegues locales: con menos de 4 mil millones de parámetros y cuantizaciones de 2-3 GB, cabe en GPUs de consumo, aunque la información pública sobre contexto, entrenamiento y benchmarks es muy escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformers; probablemente transformer decoder-only, sin confirmar) |
| Parametros totales | 3.880.263.168 (3,9 B) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en transformers/safetensors |
| Tamano del repo | 37,3 GB (todas las cuantizaciones) |
| Tamano por cuantizacion | 1,8 GB (Q2_K) a 7,9 GB (f16) |
| Modelo base | Guilherme34/Samantha-v7-4b |
| Autor de la cuantizacion | mradermacher |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base en la documentación proporcionada. Por el nombre y el pipeline (transformers, conversacional), se trata presumiblemente de un transformer decoder-only de aproximadamente 3,9 mil millones de parámetros, pero no se confirma en la información disponible. La presencia de ficheros mmproj (multi-modal supplement) en el repositorio sugiere que el modelo base tiene capacidad de procesamiento visual, aunque no se detalla qué codificador visual utiliza ni cómo se integra.

Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste fino supervisado. La model card del repositorio de cuantización es puramente técnica y se limita a listar los ficheros GGUF y a remitir a la página del modelo base para más detalles. No se documenta ninguna innovación técnica específica (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta `conversational` del repositorio.
- Procesamiento multimodal: la presencia de ficheros mmproj indica soporte de entrada visual (imágenes), aunque no se detalla el alcance.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés según la etiqueta `language: en`.
- No se documenta modo de razonamiento (thinking mode) ni etiquetas think.
- No se documentan capacidades de audio.

## Casos de uso

- Asistente conversacional local en inglés: el modelo puede desplegarse en un portátil con GPU de consumo usando la cuantización Q4_K_M (2,6 GB), lo que permite mantener conversaciones multi-turno sin conexión a internet ni costes de API.
- Prototipado rápido de chatbots: gracias a su tamaño reducido y a la disponibilidad de cuantizaciones ligeras (Q2_K, Q3_K), es adecuado para iterar sobre prompts y flujos conversacionales en entornos de desarrollo con recursos limitados.
- Procesamiento de imágenes en local: los ficheros mmproj permiten añadir entrada visual al modelo, útil para tareas de descripción de imágenes o respuesta a preguntas visuales sencillas en inglés, siempre que se valide la calidad del modelo base.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantización, lo que permite medir el impacto de la compresión en la perplejidad y la calidad de las respuestas para un modelo de 3,9 B, un caso de uso típico en investigación de eficiencia.
- Despliegue en dispositivos edge: con cuantizaciones de 1,8-2,5 GB, puede ejecutarse en mini-PCs, Raspberry Pi con suficiente RAM o GPUs integradas, para tareas de asistencia textual de baja latencia.
- Base para ajuste fino o experimentación académica: al ser un modelo pequeño y disponible en GGUF, sirve como punto de partida para investigaciones sobre cuantización, destilación o evaluación de modelos conversacionales en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB (Q2_K), 2,6 GB (Q4_K_M), 3,3 GB (Q6_K) y 4,2 GB (Q8_0), sin contar el espacio adicional para el contexto y el codificador multimodal (mmproj Q8_0: 0,7 GB; f16: 1,0 GB).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4-Q8; RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema. Para f16 se recomiendan 8-10 GB de VRAM.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 6 GB o más, e incluso en GPUs integradas con RAM compartida usando cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en transformers, vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Samantha-v7-4b-GGUF | 3,9 B | no disponible | no disponible | GGUF | Cuantizaciones estáticas de un modelo conversacional multimodal en inglés |
| Qwen3-30B-A3B-abliterated-GGUF (mradermacher) | 30 B (MoE, 3 B activos) | no disponible | no disponible | GGUF | Mayor capacidad, pero requiere más VRAM; misma familia de cuantizador |
| Modelos de ~4 B tipo Llama 3.2 3B o Phi-3-mini | 3-4 B | 128 K (Phi-3-mini) / 128 K (Llama 3.2) | licencias específicas | GGUF, safetensors | Alternativas consolidadas con documentación y benchmarks públicos; no se dispone de comparación directa de rendimiento con Samantha-v7-4b |

No se dispone de datos de rendimiento comparativo entre Samantha-v7-4b y estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está especificada, lo que impide confirmar si se permite uso comercial; es imprescindible consultar el repositorio del modelo base antes de cualquier despliegue en producción.
- El modelo solo está etiquetado para inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- No hay información sobre sesgos conocidos, pero al ser un modelo conversacional sin documentación de alineamiento, es probable que presente sesgos similares a los de sus datos de entrenamiento.
- Riesgo de alucinación inherente a los modelos generativos de este tamaño; no se han publicado evaluaciones de fidelidad.
- La longitud de contexto no está documentada, lo que dificulta planificar casos de uso con conversaciones largas o documentos extensos.
- La cuantización introduce pérdida de calidad; las variantes Q2_K y Q3_K_M están marcadas por el autor como de menor calidad.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse para integraciones complejas.
- El repositorio tiene muy poca tracción (124 descargas, 1 like), lo que reduce la validación comunitaria y el soporte disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Samantha-v7-4b-GGUF
- Modelo base: https://huggingface.co/Guilherme34/Samantha-v7-4b
- Cuantizaciones con imatrix (weighted): https://huggingface.co/mradermacher/Samantha-v7-4b-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Samantha-v7-4b-GGUF
- Solicitudes de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
