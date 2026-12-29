# mradermacher/Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated-i1-GGUF

## Resumen
Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated-i1-GGUF es una cuantización en formato GGUF, generada por mradermacher con calibración mediante archivos imatrix, del modelo multimodal master-is-six/Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated. El modelo base se presenta como un VLM de la familia Gemma 4, con 11.907.350.576 parámetros de pesos completos (aproximadamente 12B) según los metadatos del Hub, y ha sido modificado mediante técnicas de abliteration y modulación para reducir los mecanismos de rechazo del modelo original. La versión aquí descrita facilita su ejecución local en una amplia gama de dispositivos: desde GPU consumer con cuantizaciones agresivas hasta estaciones de trabajo con quants de mayor calidad.

El modelo resulta relevante para desarrolladores e investigadores que necesitan desplegar un VLM de ~12B en entornos sin acceso a API y con control total sobre las respuestas, ya que elimina las restricciones de contenido típicas del modelo original. La cuantización i1 (weighted/imatrix) de mradermacher ofrece un rango muy amplio de compresión, desde ficheros de 3,1 GB (IQ1_S) hasta opciones de alta calidad como Q6_K, lo que permite ajustar el equilibrio entre memoria, latencia y fidelidad. El repositorio está publicado bajo licencia Apache-2.0 y registra más de 11.000 descargas.

La ventana de contexto, los idiomas soportados y la ficha técnica detallada del modelo base no están documentados en la información disponible; se recomienda consultar directamente la página del modelo base en el Hub para confirmar estos extremos antes de integrarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM); detalles específicos no disponibles |
| Parametros totales | 11.907.350.576 (~12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con calibración imatrix i1: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, IQ4_XS, Q5_K_S, Q5_K_M, Q6_K, entre otros |
| Idiomas soportados | en (inglés); el resto no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); repo base en transformers |

## Arquitectura y entrenamiento
El modelo base pertenece a la familia Gemma 4, con 12B de parámetros totales y modalidad multimodal (visión-lenguaje), según las etiquetas "gemma-4", "multimodal", "vlm" y "conversational" del repo. La model card de la cuantización no aporta detalles sobre la arquitectura interna (número de capas, dimensión del modelo, tipo de atención) ni sobre el proceso de entrenamiento (tokens de preentrenamiento, composición del dataset, uso de RLHF/DPO o RL). Las etiquetas indican que el modelo ha sido "abliterated" y marcado como "uncensored", lo que implica una intervención deliberada sobre los pesos para suprimir la dirección de rechazo en las respuestas; no se documenta la metodología exacta de abliteration ni el impacto medido sobre benchmarks.

La cuantización i1 de mradermacher se genera a partir del modelo base mediante un fichero imatrix (0,1 GB) que informa al cuantizador de la importancia de cada tensor. Esto permite optimizar la asignación de bits en quants de baja precisión (IQ1-IQ3) y proporciona un catálogo de 25+ variantes de GGUF; el repo ocupa 140,4 GB en total. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información disponible.

## Capacidades
- Generación de texto conversacional en inglés, con etiquetas de rol y contexto multiturno (etiqueta "conversational").
- Procesamiento de imágenes (VLM): el modelo está etiquetado como multimodal y visión-lenguaje, aunque la cuantización no describe el motor de visión.
- Respuestas sin filtros de contenido (uncensored/abliterated): puede responder a peticiones que el Gemma 4 original rechazaría, a costa de un mayor riesgo de alucinación y sesgos.
- Modo de razonamiento y tool calling: no disponible en la información proporcionada.
- Capacidades de agentes o multi-step reasoning: no disponible.
- Multilingüe: solo inglés documentado.
- Capacidades especiales (pensamiento, audio): no disponible; solo se confirma visión y texto.

## Casos de uso
- Inferencia local en GPU consumer: el quant IQ4_XS (6,7 GB) o Q4_K_S (7,1 GB) cabe en tarjetas de 8-12 GB y permite ejecutar un VLM de 12B con calidad razonable en un portátil o estación de trabajo con una sola GPU.
- Generación de descripciones de imágenes en pipelines sin API: al ser un VLM GGUF, se puede usar con llama.cpp para etiquetar, resumir o anotar conjuntos de imágenes locales en tareas de preprocesado de datasets.
- Asistentes conversacionales sin filtros: para investigación sobre seguridad, red-teaming o evaluación de modelos, la versión abliterated elimina los rechazos y permite estudiar respuestas sobre temas sensibles sin moderación.
- Cuantización extrema para IoT/edge: con IQ2_XXS (3,7 GB) o IQ1_M (3,3 GB), el modelo puede ejecutarse en dispositivos con 4-6 GB de VRAM/VRAM compartida, aunque con calidad muy reducida (indicada como "for the desperate" o "mostly desperate" por el autor).
- Evaluación comparativa de cuantizaciones: el catálogo de 25+ quants permite avaluar el impacto de la cuantización en un VLM de 12B, útil para investigación en compresión de modelos.
- Prototipado de aplicaciones multimodal offline: al no depender de servicios en la nube, el modelo puede integrarse en herramientas de escritorio que analicen capturas de pantalla, PDF escaneados o fotos con privacidad total.
- Generación de código o matemáticas: no se documenta soporte específico, por lo que no se recomienda para estas tareas sin validación previa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (según cuantización): IQ1_S ~3,1 GB; IQ2_M ~4,5 GB; IQ3_M ~5,8 GB; IQ4_XS ~6,7 GB; Q4_K_S ~7,1 GB; Q5_K_M ~8-9 GB (no confirmado); Q6_K ~10-11 GB (no confirmado). Añadir ~1-2 GB para el proyector de visión (mmproj) y KV cache, cuyo tamaño depende del contexto, no disponible.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 (16-24 GB) para quants Q4-Q6; A10, L4, A100 o H100 para despliegues de producción con alto throughput.
- ¿Cabe en GPU consumer?: sí, en tarjetas de 8 GB con quants IQ3 o IQ4_XS; en 12 GB, con Q4_K_S o Q4_K_M y contexto moderado; en 16 GB o más, con Q5/Q6.
- Opciones de despliegue: llama.cpp, llama-cpp-python, Ollama (con importación de GGUF), LM Studio, text-generation-webui y servidores compatibles con la librería transformers (para el modelo base en safetensors). vLLM y TGI no soportan GGUF nativamente; para ellos se usaría el modelo base.
- Latencia y throughput estimados: no disponibles; dependen de la GPU, el quant y la longitud de contexto. Los archivos IQ más bajos son más rápidos por menor ancho de banda, pero con peor calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated (este, i1-GGUF) | ~12B | no disponible | Sí (VLM) | Apache-2.0 | GGUF en HF, 25+ quants |
| Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated (base) | ~12B | no disponible | Sí (VLM) | Apache-2.0 | HF (transformers) |
| Gemma 4 12B (modelo original, no cuantizado) | ~12B | no disponible | no confirmado | Gemma Terms (no confirmado) | HF oficial |
| Otros VLM GGUF el mismo tamaño (p. ej. variantes de Qwen2-VL 7B o Llama 3.2 Vision 11B) | 7-11B | no disponible | Sí | variable | HF, GGUF comunitarios |

Nota: la comparación cuantitativa de rendimiento no se puede realizar por falta de benchmarks publicados. La principal diferencia frente al modelo base es la disponibilidad de cuantizaciones GGUF listas para usar y la licencia Apache-2.0 del repo de cuantización; frente a otros VLM de tamaño similar, la característica distintiva es la eliminación de filtros de contenido.

## Limitaciones y advertencias
- Sesgos y alucinaciones: la abliteration elimina los mecanismos de rechazo, lo que aumenta el riesgo de respuestas ofensivas, inseguras o fácticamente incorrectas sin advertencia; no es apto para aplicaciones orientadas al público sin moderación adicional.
- Calidad degradada en quants bajos: el propio autor etiqueta IQ1_S como "for the desperate", Q2_K_S como "very low quality" y IQ2_XXS como "lower quality"; no usar para producción.
- Idioma: solo inglés documentado; el uso en castellano u otros idiomas no está validado y puede degradar el rendimiento.
- Contexto: la longitud de contexto no está documentada; no asumir ventanas largas sin verificar la ficha del modelo base.
- Licencia: el repo de cuantización es Apache-2.0, pero el modelo base puede tener términos adicionales (Gemma Terms) si deriva de pesos oficiales; verificar antes de uso comercial.
- Visión: los archivos mmproj (si existen) no están en este repo, sino en el repositorio estático enlazado; sin ellos no se puede usar la modalidad visual.
- Fecha de publicación reciente (diciembre de 2026): pocas validaciones comunitarias (1 like) y sin benchmarks públicos; tratar como experimental.
- Formato: no apto para vLLM/TGI sin conversión; GGUF limita el batching de alto rendimiento.

## Enlaces
- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated-i1-GGUF
- Repositorio de cuants estáticos (incluye mmproj): https://huggingface.co/mradermacher/Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated-i1-GGUF
