# ihihihahai2/gemma-4-E4B-Q4-K-M-merged

## Resumen

`ihihihahai2/gemma-4-E4B-Q4-K-M-merged` es una conversión a formato GGUF de un modelo de la familia Gemma 4, en su variante E4B (presumiblemente "effective 4B", aunque el recuento real de parámetros en safetensors es de 7.518.069.290, es decir, unos 7,5 mil millones). El autor del repositorio es el usuario `ihihihahai2`, que se limita a publicar los pesos convertidos mediante la herramienta Unsloth; no se trata de un modelo entrenado por él.

El modelo se distribuye como vision-language model (VLM), con un fichero principal en cuantización Q4_K_M y un proyector multimodal separado en BF16 (`mmproj`). Está pensado para su uso con llama.cpp y sus derivados (`llama-cli`, `llama-mtmd-cli`), lo que lo hace desplegable en hardware de consumo sin necesidad de GPUs de datacenter.

La relevancia de esta ficha es limitada: el repositorio no incluye model card detallada, licencia declarada, idiomas soportados ni resultados de benchmarks. Toda la información técnica disponible proviene del nombre de los ficheros, de los tags y del recuento de parámetros en safetensors. Cualquier dato no listado aquí debe considerarse no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4, transformer multimodal) |
| Parametros totales | 7.518.069.290 (~7,5 B) |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (principal) y BF16 (proyector multimodal mmproj) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el recuento original) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna más allá de lo que sugiere el nombre: un modelo de la familia Gemma 4 en variante E4B, con capacidades de visión (el tag `vision-language-model` y la presencia de un fichero `mmproj` confirman un componente visual acoplado al modelo de lenguaje). El sufijo `-it` en los nombres de fichero indica que se trata de la versión instruida (instruction-tuned) del modelo base.

Tampoco hay datos sobre el corpus de entrenamiento, el número de tokens procesados, ni si se aplicaron técnicas de RLHF, DPO o similares. La conversión a GGUF se realizó con Unsloth, según declara la model card, y se empleó una imatrix (tag `imatrix`) para la cuantización, lo que suele mejorar la calidad de los cuantizados de baja precisión. No hay información sobre innovaciones técnicas adicionales.

## Capacidades

- Generación de texto conversacional en formato instruido (`-it`).
- Procesamiento de imágenes: el repositorio incluye un proyector multimodal (`gemma-4-E4B-it.BF16-mmproj.gguf`) que habilita entrada visual junto con texto.
- Compatibilidad con llama.cpp y llama-cpp, incluyendo el binario multimodal `llama-mtmd-cli`.
- Soporte de plantillas de chat mediante la opción `--jinja`.
- Tool calling / function calling: no confirmado en la información disponible.
- Razonamiento multi-paso y modo agente: no confirmado.
- Capacidades multilingües: no disponibles.
- Modo thinking explícito: no confirmado.

## Casos de uso

- Asistente conversacional local: al ser un GGUF Q4_K_M de ~7,5 B, puede ejecutarse en un portátil con GPU de consumo y ofrecer respuestas multi-turno sin conexión a la nube, útil para entornos con requisitos de privacidad.
- Descripción y análisis de imágenes: mediante `llama-mtmd-cli` y el proyector mmproj, se puede usar para generar descripciones de capturas, diagramas o fotografías en flujos de trabajo offline.
- Prototipado rápido con llama.cpp: sirve para validar pipelines de inferencia antes de migrar a un despliegue con mayor throughput (vLLM, TGI) o a una versión de mayor tamaño.
- Educación e investigación: permite estudiar el comportamiento de un VLM cuantizado en hardware asequible, comparando la degradación respecto al BF16.
- Automatización de tareas de extracción de información a partir de documentos escaneados, combinando OCR externo con el modelo para interpretar el contenido visual y textual.
- Integración en aplicaciones de escritorio o embebidas que requieran un modelo pequeño y autónomo, sin dependencia de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa aproximadamente 4,5-5 GB (el repo completo son 6,3 GB incluyendo el mmproj en BF16, que añade varios cientos de MB). Se recomienda al menos 6-8 GB de VRAM para inferencia cómoda con contexto moderado.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090; en datacenter, A100 o H100 si se busca throughput alto o contexto largo.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más, especialmente en Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), y por extensión Ollama o servidores compatibles con llama-cpp. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables, y la escasez de metadatos (sin contexto, sin licencia, sin benchmarks) impide una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La licencia no está declarada en el repositorio; no se puede asumir uso comercial sin verificar la licencia original de Gemma 4.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado con un minuto de diferencia: no hay evidencia de validación por parte de la comunidad.
- No hay model card detallada, ni información sobre sesgos, alucinación o idiomas.
- La cuantización Q4_K_M introduce degradación respecto al BF16, especialmente en tareas de razonamiento y en el componente visual.
- El autor no es el desarrollador original del modelo; es una conversión de terceros, por lo que la trazabilidad del entrenamiento no está garantizada.
- El nombre "E4B" sugiere parámetros efectivos de 4B, pero el recuento real en safetensors es de ~7,5 B: conviene verificar la arquitectura antes de asumir requisitos de memoria.
- No se confirma soporte de tool calling ni de agentes; no debe asumirse en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ihihihahai2/gemma-4-E4B-Q4-K-M-merged
- Unsloth (herramienta de conversión): https://github.com/unslothai/unsloth
