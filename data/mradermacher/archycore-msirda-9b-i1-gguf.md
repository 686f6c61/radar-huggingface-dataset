# mradermacher/ArchyCore-Msirda-9B-i1-GGUF

## Resumen

ArchyCore-Msirda-9B es un modelo de lenguaje multimodal de aproximadamente 9.200 millones de parámetros (9.197.093.888 según los pesos safetensors) desarrollado por el usuario medismera y publicado en Hugging Face. Se trata de un ajuste fino del linaje Qwen3.5, orientado explícitamente a casos de uso de agente autónomo, tool calling, ciberseguridad ofensiva (red team) y razonamiento multilingüe en inglés y árabe. La model card lo etiqueta como "abliterated" y "zero-refusal", lo que indica que se han eliminado las capas de rechazo del modelo base.

La versión aquí descrita es la cuantización GGUF realizada por mradermacher (identificador i1-GGUF), que emplea cuantización con matriz de importancia (imatrix) y ofrece un espectro amplio de niveles, desde IQ1_S de 3,3 GB hasta Q6_K de 7,7 GB. El modelo original en safetensors se distribuye en bfloat16 y admite despliegue mediante transformers, vLLM, SGLang, Ollama y llama.cpp.

Su relevancia actual radica en la combinación de tres factores poco habituales en un modelo de este tamaño: capacidades de visión (pipeline image-text-to-text, con soporte declarado de OCR y GUI grounding), un perfil de "sovereign AI" sin restricciones de rechazo, y un enfoque declarado hacia flujos agénticos con function calling. No obstante, la ausencia de licencia declarada y de benchmarks publicados condiciona seriamente su evaluación para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (linaje Qwen3.5), no disponible el detalle exacto de capas y atención |
| Parámetros totales | 9.197.093.888 (aproximadamente 9,2 B) |
| Parámetros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_M, IQ3_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_0, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (i1/imatrix); también existen cuantizaciones estáticas en el repositorio hermano |
| Idiomas soportados | inglés (en), árabe (ar) |
| Licencia | no disponible |
| Formato de pesos | GGUF (esta versión); safetensors y bfloat16 en el modelo base |
| Precisión original | bfloat16 |
| Modalidad | image-text-to-text (visión y lenguaje) |
| Tamaño del repositorio | 117,7 GB (incluye todos los cuantizados) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de su pertenencia al linaje Qwen3.5 y su naturaleza multimodal. Los tags indican soporte de visión (VLM), OCR y GUI grounding, lo que implica un codificador visual acoplado a un decoder de lenguaje, presumiblemente mediante proyección de embeddings visuales al espacio del modelo, aunque no se especifica el mecanismo exacto ni el número de tokens visuales por imagen. El modelo base se distribuye en bfloat16 y el proceso de cuantización i1 de mradermacher emplea una matriz de importancia (imatrix) para ponderar la pérdida de precisión por tensor.

No se han publicado datos sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o similares. La model card únicamente declara el ajuste fino sobre el modelo base medismera/ArchyCore-Msirda-9B y el carácter "abliterated" del resultado, es decir, la supresión de direcciones de rechazo en el espacio de activaciones. Tampoco se documenta ninguna innovación técnica adicional como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y árabe.
- Razonamiento y resolución de problemas, con etiquetas think según la model card del linaje.
- Generación y asistencia en código, incluyendo tareas de desarrollo.
- Tool calling y function calling, orientado a integración con frameworks de agentes.
- Razonamiento agéntico multi-paso y ejecución autónoma de tareas.
- Capacidades de ciberseguridad y red team, declaradas explícitamente en los tags.
- Procesamiento de imagen y texto (VLM): descripción de imágenes, OCR y GUI grounding para agentes visuales.
- Multilingüismo limitado a inglés y árabe según la metadata declarada.
- Perfil "zero-refusal" o sin rechazo, derivado del proceso de abliteration.

## Casos de uso

- Automatización de agentes de navegación GUI: el modelo puede interpretar capturas de pantalla y localizar elementos de interfaz (GUI grounding) para pilotar aplicaciones de escritorio o web en pruebas automatizadas y RPA.
- Extracción de datos de documentos escaneados: combinando OCR y comprensión de imagen, resulta adecuado para digitalizar facturas, formularios y documentos en árabe e inglés dentro de pipelines de back office.
- Asistencia en ciberseguridad ofensiva: para equipos de red team que necesitan generar y analizar payloads, revisar configuraciones o redactar informes de vulnerabilidades en entornos controlados y con autorización expresa.
- Agente de soporte técnico con tool calling: integrado en un orquestador que exponga funciones (consulta de estado, apertura de tickets), el modelo puede encadenar llamadas a herramientas y mantener contexto conversacional.
- Generación de código en pipelines de CI/CD: asistencia en revisión de parches y generación de tests, con la salvedad de que su naturaleza sin rechazo exige filtros de seguridad externos antes de ejecutar código generado.
- Atención al cliente bilingüe árabe-inglés: despliegue en llama.cpp u Ollama para responder consultas en ambos idiomas en entornos con requisitos de soberanía de datos (on-premise).
- Investigación sobre alineación y robustez: su condición de modelo abliterated lo convierte en un sujeto de estudio útil para medir la eficacia de las técnicas de supresión de rechazo y sus efectos colaterales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K, MMMU ni de ninguna otra evaluación estándar, ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin caché KV): aproximadamente 3,3 GB con IQ1_S, 4,1 GB con IQ2_M, 4,8 GB con IQ3_S, 6,0 GB con Q4_K_M, 6,9 GB con Q5_K_M y 7,7 GB con Q6_K.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más para cuantizaciones Q4 y superiores; las variantes IQ2 e IQ3 caben en 6 GB con margen ajustado. El modelo base en bfloat16 requeriría aproximadamente 18-20 GB, por lo que necesitaría una RTX 4090 (24 GB) o superior.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4090 y RTX 5090 para cuantizaciones medias y altas; A100 40/80 GB y H100 para el modelo completo en bfloat16 con concurrencia.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y SGLang para el modelo en safetensors; transformers como vía de referencia. Para la parte visual, los ficheros mmproj se alojan en el repositorio estático hermano.
- Latencia y throughput: no disponibles. No se han publicado mediciones de tokens por segundo ni de latencia por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArchyCore-Msirda-9B | 9,2 B | no disponible | Texto e imagen | no disponible | Hugging Face (GGUF y safetensors) |
| Qwen2.5-VL-7B | 7 B | 128 K (según documentación pública del linaje) | Texto e imagen | Apache 2.0 | Hugging Face, vLLM, Ollama |
| Llama 3.1 8B | 8 B | 128 K | Texto | Llama Community License | Hugging Face, amplio ecosistema |
| Gemma 3 12B | 12 B | 128 K | Texto e imagen | Gemma Terms of Use | Hugging Face, Ollama |

La comparación es aproximada: no hay benchmarks publicados de ArchyCore-Msirda-9B que permitan contrastar calidad. Frente a alternativas como Qwen2.5-VL-7B o Gemma 3 12B, la principal diferencia es la ausencia de licencia declarada y el perfil sin rechazo, que lo aleja de los casos de uso corporativos estándar. La ventaja práctica es la disponibilidad de cuantizaciones GGUF con imatrix en un rango de tamaños muy granular y el soporte declarado de árabe junto con inglés.

## Limitaciones y advertencias

- Licencia no disponible: sin términos explícitos, el uso comercial queda en un limbo legal y no puede recomendarse en producción sin aclaración previa del autor.
- Modelo abliterated y zero-refusal: no incorpora capas de rechazo, por lo que puede generar contenido dañino, ilegal o inseguro; requiere moderación externa obligatoria.
- Riesgo elevado de alucinación: no hay benchmarks que cuantifiquen su fiabilidad y el ajuste fino sobre un modelo pequeño incrementa el riesgo en dominios especializados.
- Idiomas limitados a inglés y árabe según la metadata; el rendimiento en castellano no está documentado ni garantizado.
- Longitud de contexto no declarada: impide planificar casos de uso con documentos largos o conversaciones extensas.
- Sin resultados de benchmarks: no es posible comparar su calidad objetivamente con alternativas consolidadas.
- La parte visual requiere ficheros mmproj separados alojados en el repositorio estático; un despliegue incompleto degrada las capacidades multimodales.
- Las cuantizaciones IQ1 e IQ2 sacrifican calidad de forma significativa; la propia model card advierte de que IQ1_S es "for the desperate" y Q2_K_S es de "very low quality".
- El origen del modelo base (usuario medismera) y su linaje Qwen3.5 no están documentados con detalle, lo que dificulta auditar el proceso de entrenamiento y los datos utilizados.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/ArchyCore-Msirda-9B-i1-GGUF
- Repositorio GGUF estático: https://huggingface.co/mradermacher/ArchyCore-Msirda-9B-GGUF
- Modelo base: https://huggingface.co/medismera/ArchyCore-Msirda-9B
- Página de descargas del cuantizador: https://hf.tst.eu/model#ArchyCore-Msirda-9B-i1-GGUF
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de perplejidad por tipo de cuantización (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
