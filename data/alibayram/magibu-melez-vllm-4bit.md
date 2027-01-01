# alibayram/magibu-melez-vllm-4bit

## Resumen

Magibu Melez es un modelo multimodal de arquitectura híbrida Mamba-3 y transformer, distribuido por el usuario alibayram en Hugging Face. Esta variante concreta, `magibu-melez-vllm-4bit`, es una cuantización de 4 bits (formato w4a16, comprimida con compressed-tensors) pensada para servirse con vLLM sobre el modelo base `alibayram/magibu-melez`. El modelo resuelve tareas de imagen-texto-a-texto (image-text-to-text) y conversación multi-turno, con soporte declarado para turco e inglés.

Su relevancia actual radica en combinar una arquitectura híbrida basada en Mamba-3 con estándares de despliegue en producción ya puestos a punto en vLLM: pesos en safetensors, cuantización comprimida de 4 bits y una licencia permisiva Apache 2.0. La ficha se basa únicamente en los metadatos públicos de la model card; el tamaño del repo (21,7 GB) se indica como dato del repositorio, sin inferir de él el número de parámetros ni los requisitos de memoria, tal como advierte la propia fuente.

El acceso al modelo está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-3 / transformer (tag `mamba`, `mamba-3`, `hybrid`) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits, w4a16 (compressed-tensors) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizado con compressed-tensors; librería vLLM) |

Datos adicionales del repositorio: pipeline `image-text-to-text`, multimodal, conversacional, `custom_code`, modelo base `alibayram/magibu-melez`, tamaño del repo 21,7 GB, descargas 55, likes 2, creado el 15-12-2026 y actualizado el 27-12-2026.

## Arquitectura y entrenamiento

Los tags indican una arquitectura híbrida que combina bloques Mamba-3 (SSM) con atención de tipo transformer, orientada a tareas multimodales de imagen y texto. Esta combinación busca reducir el coste cuadrático habitual de la atención completa en secuencias largas, manteniendo la capacidad de modelado de un transformer convencional. El modelo se distribuye como un modelo cuantizado de 4 bits con esquema w4a16, lo que indica pesos en 4 bits y activaciones en 16 bits, típico de despliegues en vLLM con kernels optimizados.

No se dispone de datos sobre corpus de entrenamiento, número de tokens, composición del dataset, ni uso de RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales como decodificación especulativa o attention lineal, más allá del propio diseño híbrido Mamba-3. La variante presentada requiere `custom_code`, por lo que su carga en vLLM depende de código personalizado.

## Capacidades

- Generación multimodal imagen-texto-a-texto: acepta imágenes y texto de entrada para producir respuestas textuales.
- Conversación multi-turno con historial (pipeline `conversational`).
- Soporte multilingüe declarado para turco e inglés.
- Integración nativa con vLLM mediante cuantización compressed-tensors de 4 bits.
- No se han publicado detalles sobre tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, generación de código ni modo de razonamiento extendido; considérense no disponibles.
- No se declaran capacidades de audio, vídeo ni otras modalidades distintas de la imagen.

## Casos de uso

- Asistencia multimodal en turco: atención al cliente que recibe capturas de pantalla, facturas o imágenes de productos y responde en turco o inglés. Encaja con un modelo image-text-to-text conversacional.
- Análisis documental con imágenes: extracción de información de recibos, etiquetas o formularios fotografiados, usando la entrada multimodal y la salida de texto.
- Servicio de inferencia en producción con vLLM: la variante 4-bit está preparada para despliegues con alta concurrencia y menor huella de memoria que el modelo base en precisión completa.
- Aplicaciones bilingües turco-inglés: asistentes de traducción o atención para usuarios turcos con soporte de imágenes adjuntas.
- Prototipado en investigación: evaluación del rendimiento de una arquitectura híbrida Mamba-3 en tareas VL bajo licencia Apache 2.0, con la posibilidad de reproducir el modelo base en precisión completa.
- Sistemas de moderación o clasificación de contenido visual-textual: etiquetado de publicaciones con imágenes y descripción en turco o inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo (21,7 GB) no debe usarse para inferir requisitos de memoria, según la advertencia de la fuente.
- GPU recomendadas: no disponible. No hay datos sobre qué GPU (A100, H100, RTX 4090, etc.) han sido probadas.
- Aptitud para GPU de consumo: no disponible por falta de datos de tamaño de modelo y VRAM.
- Opciones de despliegue: vLLM es la ruta principal indicada por los tags (`vllm`) y la cuantización compressed-tensors. No se documentan opciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Modalidad | Disponibilidad |
|---|---|---|---|---|---|
| magibu-melez-vllm-4bit | Híbrida Mamba-3 / transformer, 4 bits w4a16 | No disponible | Apache 2.0 | Multimodal imagen-texto | Gated en Hugging Face |
| alibayram/magibu-melez | Base del mismo proyecto, precisión original | No disponible | No disponible en esta ficha | Multimodal imagen-texto | No gated según los datos de la ficha |

No se dispone de información sobre modelos comparables de la misma categoría (híbridos Mamba-3 multimodales cuantizados a 4 bits) en la documentación proporcionada.

## Limitaciones y advertencias

- Acceso restringido: es necesario solicitar y aceptar las condiciones en Hugging Face antes de usar el modelo.
- Cuantización de 4 bits: puede degradar la calidad respecto al modelo base `alibayram/magibu-melez`, especialmente en tareas sensibles al detalle numérico o de OCR fino.
- Requiere `custom_code` para cargarse en vLLM, lo que implica revisar y confiar en el código remoto asociado.
- Idiomas limitados: solo se declara soporte de turco e inglés; el rendimiento en castellano u otros idiomas no está verificado.
- No se han publicado resultados de benchmarks, por lo que el rendimiento real en tareas estándar no está contrastado.
- La información publicada es escasa y no incluye número de parámetros, contexto ni datos de entrenamiento, lo que dificulta planificar requisitos de despliegue.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de acceso de la plataforma.

## Enlaces

- Hugging Face: https://huggingface.co/alibayram/magibu-melez-vllm-4bit
- Modelo base: https://huggingface.co/alibayram/magibu-melez
