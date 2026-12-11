# AxodusDAO/gemma3-4B-AxodusFT-JSON

## Resumen

gemma3-4B-AxodusFT-JSON es un modelo derivado de la familia Gemma 3 de Google, concretamente sobre la variante de 4B parámetros (3.880.263.168 parámetros reales según los pesos en safetensors). Lo publica el usuario AxodusDAO en Hugging Face y se distribuye empaquetado en formato GGUF para su uso con llama.cpp, con el objetivo declarado de servir como modelo conversacional con capacidades de visión y lenguaje. El nombre "JSON" en el identificador sugiere un ajuste fino orientado a la generación estructurada, aunque la model card no lo confirma explícitamente.

El modelo parte de la arquitectura transformer multimodal de Gemma 3, que combina un decodificador de texto con un codificador visual, y se ha reconvertido a GGUF mediante las herramientas de Unsloth. La publicación incluye dos ficheros: una proyección multimodal en F16 y una cuantización Q4_K_M, lo que permite desplegarlo tanto en entornos con GPU como en CPU.

La relevancia de esta ficha es limitada por la escasez de información publicada: no hay datos de licencia, idiomas, benchmarks ni detalles del dataset de ajuste. Se trata de una variante comunitaria de bajo perfil (0 descargas, 0 likes en el momento de la consulta) que debe evaluarse con cautela antes de usarla en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión), base Gemma 3 |
| Parámetros totales | 3.880.263.168 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16 (proyección multimodal) y Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); repo de 3,3 GB |
| Tamaño del repositorio | 3,3 GB |
| Fecha de creación | 2026-12-11 |
| Fecha de actualización | 2026-12-11 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 3 en su variante de 4B parámetros: un transformer decodificador para texto acoplado a un codificador de visión que permite el procesamiento de imágenes. El modelo se ha convertido a GGUF con Unsloth y se ofrece en dos ficheros, uno con la proyección multimodal en F16 y otro cuantizado en Q4_K_M para inferencia ligera.

No se dispone de información sobre el dataset de ajuste fino, el número de tokens de entrenamiento, la composición de los datos ni si se aplicaron técnicas de RLHF o DPO. El sufijo "JSON" del nombre apunta a un ajuste orientado a salidas estructuradas, pero la model card no lo documenta. Tampoco se detallan innovaciones técnicas adicionales más allá de las propias de la familia Gemma 3.

## Capacidades

- Generación de texto conversacional en formato multi-turno.
- Procesamiento de imágenes (vision-language model), según la etiqueta de la model card y la presencia del fichero mmproj.
- Generación de salidas en formato JSON, presumiblemente reforzada por el ajuste fino (no confirmado en la documentación).
- Compatibilidad con llama.cpp mediante `llama-cli` y `llama-mtmd-cli` con la opción `--jinja`.
- Soporte de plantillas de chat Jinja para formateo de conversaciones.
- Capacidades multilingües: no disponible.
- Tool calling y function calling: no disponible.
- Modo de razonamiento explícito (thinking): no disponible.

## Casos de uso

- Extracción de datos estructurados: el ajuste orientado a JSON permitiría convertir texto libre o imágenes en objetos JSON validados, útil para pipelines de ingestión de datos.
- Procesamiento de documentos con imágenes: gracias al codificador visual, podría extraer información de facturas, tickets o formularios escaneados y devolverla en formato estructurado.
- Prototipado local en CPU: la cuantización Q4_K_M y el formato GGUF permiten ejecutar el modelo en portátiles sin GPU dedicada mediante llama.cpp.
- Asistentes conversacionales de bajo coste: el tamaño de 4B parámetros facilita despliegues en hardware modesto para chatbots internos.
- Automatización de respuestas con formato fijo: integrable en scripts que requieran salidas JSON para APIs o bases de datos.
- Experimentación académica con modelos multimodales: sirve como base para estudiar ajustes finos sobre Gemma 3 en entornos con recursos limitados.
- Generación de descripciones de imágenes: el componente de visión permitiría etiquetar o describir contenido visual en lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: en Q4_K_M, aproximadamente 2,5-3 GB para los pesos; en F16, en torno a 7,8 GB solo para el modelo de texto, más la proyección multimodal.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para F16; A100 o H100 para despliegues concurrentes.
- Cabe en GPU de consumo: sí, en Q4_K_M incluso en GPUs de 4-6 GB; en F16 requiere al menos 8-10 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), Ollama (previa importación del GGUF), y servidores compatibles con la API de llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| gemma3-4B-AxodusFT-JSON | 3,88B | no disponible | no disponible | GGUF | Hugging Face (AxodusDAO) |
| Gemma 3 4B (original, Google) | ~4B | 128K (según documentación oficial de Gemma 3) | Gemma Terms of Use | safetensors, GGUF | Hugging Face (google) |
| Qwen2.5-VL 3B | ~3B | 32K (según documentación oficial) | Apache 2.0 | safetensors, GGUF | Hugging Face (Qwen) |
| Llama 3.2 3B | ~3B | 128K (según documentación oficial) | Llama 3.2 Community License | safetensors, GGUF | Hugging Face (Meta) |

Nota: los datos de contexto y licencia de los modelos comparables provienen de sus documentaciones oficiales; los del modelo de esta ficha no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada, lo que impide confirmar si se permite uso comercial; debe verificarse con el autor antes de cualquier despliegue productivo.
- No hay información sobre los idiomas soportados ni sobre el dataset de ajuste, lo que dificulta evaluar sesgos.
- Riesgo de alucinación inherente a los modelos de 4B parámetros, especialmente en tareas de razonamiento complejo.
- El ajuste fino comunitario puede degradar capacidades del modelo base si el dataset era limitado o poco diverso.
- Ausencia total de benchmarks publicados: no hay evidencia objetiva de rendimiento frente al Gemma 3 4B original.
- El repositorio tiene 0 descargas y 0 likes, sin validación por parte de la comunidad.
- La fecha de creación (2026-12-11) es futura respecto a la mayoría de referencias, lo que puede indicar metadatos inconsistentes.
- No se documenta el contexto máximo real tras el ajuste; asumir el del modelo base sin verificación es arriesgado.

## Enlaces

- Hugging Face: https://huggingface.co/AxodusDAO/gemma3-4B-AxodusFT-JSON
- Unsloth (herramienta de conversión): https://github.com/unslothai/unsloth
- llama.cpp (runtime): https://github.com/ggml-org/llama.cpp
- Gemma 3 (modelo base, referencia): https://huggingface.co/google/gemma-3-4b-it
