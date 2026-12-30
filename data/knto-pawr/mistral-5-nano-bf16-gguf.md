# KNTO-PAWR/Mistral-5-Nano-BF16-GGUF

## Resumen

Mistral-5-Nano-BF16-GGUF es una conversión a formato GGUF en precisión BF16 del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario KNTO-PAWR el 26 de diciembre de 2026. El modelo base es un modelo multimodal de tipo image-text-to-text con 95.192.439.439 parámetros totales según los metadatos del Hub, y el repositorio ocupa 66,5 GB. La conversión llama al modelo "Mistral 5 Nano" en la model card, aunque el identificador del modelo base no coincide literalmente con esa denominación.

El problema que resuelve esta publicación es de disponibilidad y despliegue: ofrece los pesos originales en un formato consumible por llama.cpp (GGUF, BF16) y separa el conversor multimodal y la parte MTP en ficheros independientes. Es relevante para desarrolladores que quieren ejecutar el modelo base fuera del ecosistema Hugging Face Transformers, con llama.cpp, y con soporte de entrada de imagen.

La model card documenta únicamente el procedimiento de conversión (clonado del modelo base, descarga de llama.cpp tag b13721 y tres invocaciones de convert_hf_to_gguf.py con los flags --mistral-format, --no-mtp, --mtp y --mmproj). No incluye datos de entrenamiento, capacidades declaradas ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; conversión con --mistral-format y ficheros separados de MTP y mmproj) |
| Parametros totales | 95.192.439.439 (metadatos del Hub) |
| Parametros activos | no disponible (el nombre del modelo base sugiere A7B, pero no se confirma en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (único tipo publicado en este repositorio) |
| Idiomas soportados | ja, en (según los tags y la model card) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" con nombre propio) |
| Formato de pesos | GGUF (M5N-BF16.gguf, mtp-M5N-BF16.gguf, mmproj-M5N-BF16.gguf) |

Otros datos del repositorio: pipeline image-text-to-text, tags gguf, KNTO, 関東機関, endpoints_compatible, conversational, region us; 2.162 descargas y 0 likes en el momento de la consulta; creado el 2026-12-26 y actualizado el 2026-12-27.

## Arquitectura y entrenamiento

No hay información disponible sobre la arquitectura interna del modelo base ni sobre su proceso de entrenamiento (número de tokens, composición del dataset, RLHF/DPO, innovaciones técnicas). La model card solo describe la conversión: se clona mistralai/NemoChonk-Nano-95B-A7B-Preview, se descarga llama.cpp b13721 y se ejecutan tres conversiones con convert_hf_to_gguf.py: el modelo principal con --no-mtp, la parte MTP con --mtp y el proyector multimodal con --mmproj, todas con --outtype bf16 y --mistral-format.

El uso del flag --mistral-format indica que la conversión espera el formato de tokenizador y configuración de Mistral, pero no aporta detalles sobre el tipo de bloque (transformer denso, MoE, híbrido) ni sobre el mecanismo de atención. Tampoco se documenta si existe decodificación especulativa asociada al fichero MTP.

## Capacidades

- Generación de texto conversacional (tag conversational; pipeline image-text-to-text).
- Procesamiento de imagen y texto combinados: el repositorio incluye un fichero mmproj-M5N-BF16.gguf, necesario para la entrada multimodal en llama.cpp.
- Idiomas: japonés (ja) e inglés (en) según los metadatos de la model card.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No hay información disponible sobre tool calling, function calling, razonamiento multi-paso, modo de pensamiento, audio, matemáticas o generación de código.

## Casos de uso

- Inferencia local con llama.cpp sobre el modelo multimodal: cargar M5N-BF16.gguf junto con mmproj-M5N-BF16.gguf permite pasar imágenes y texto por la CLI o el servidor de llama.cpp sin depender de Transformers.
- Evaluación de precisión de referencia: al estar en BF16, sirve como línea base antes de cuantizar a Q8_0, Q4_K_M u otros formatos y comparar pérdida de calidad.
- Despliegue en servidor compatible con la API de OpenAI: con llama-server y los tres ficheros GGUF se puede exponer un endpoint conversacional multimodal.
- Pruebas de conversión y reproducibilidad: el repositorio documenta el procedimiento exacto (versión de llama.cpp, flags), lo que permite reproducir la conversión o adaptarla a otra revisión del conversor.
- Investigación sobre la parte MTP: el fichero mtp-M5N-BF16.gguf separado permite estudiar o probar la decodificación especulativa del modelo sin convertir de nuevo los pesos principales.
- Integración en aplicaciones con entrada de imagen y conversación en japonés o inglés: por ejemplo, asistentes que describen o responden preguntas sobre imágenes, siempre que los requisitos de memoria lo permitan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 95.192.439.439 parámetros en BF16 (2 bytes por parámetro) los pesos principales rondan los 190 GB, más el fichero mmproj y los buffers de contexto. El tamaño del repo (66,5 GB) no equivale al peso en memoria tras la expansión; los pesos reales en BF16 deben calcularse a partir del número de parámetros indicado.
- GPU recomendadas: no es viable en GPUs de consumo. Requiere un entorno con varios aceleradores de 80-96 GB (A100 80 GB, H100 80 GB, H200) o descarga a CPU/NVMe con llama.cpp.
- GPU de consumo: no cabe en RTX 4090 (24 GB), RTX 3090 (24 GB) ni similares en BF16 con este número de parámetros.
- Opciones de despliegue: llama.cpp (esta conversión está hecha con convert_hf_to_gguf.py y llama.cpp b13721), llama-server para exponer la API; vLLM, TGI u Ollama no están documentados para este repositorio.
- Latencia y throughput: no disponibles. El repositorio no publica mediciones.

## Comparativa con modelos similares

No hay información suficiente para comparar con alternativas verificables: la información disponible no incluye el modelo original en formato Safetensors, ni variantes cuantizadas del mismo, ni descripciones de modelos de la misma familia.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| KNTO-PAWR/Mistral-5-Nano-BF16-GGUF | 95.192.439.439 | no disponible | mistral-5-ecosystem-open-weight-license | GGUF (BF16) | Hugging Face, 2.162 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95.192.439.439 (según metadatos) | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otras variantes del modelo base | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay datos sobre sesgos, alucinación ni evaluación de calidad del modelo base o de esta conversión.
- Idiomas limitados a japonés e inglés según la model card; el resto de idiomas no está declarado.
- Licencia "other" con nombre propio (mistral-5-ecosystem-open-weight-license) y enlace a un tarball de mistral-common en lugar de a un texto de licencia: es necesario localizar y leer los términos reales antes de cualquier uso comercial.
- El modelo es de 95.192.439.439 parámetros, por lo que no es desplegable en hardware de consumo en BF16; no hay variantes cuantizadas en este repositorio.
- El repositorio no publica benchmarks, contexto, arquitectura ni instrucciones de uso más allá del script de conversión.
- Los metadatos del Hub no aclaran si el sufijo A7B implica parámetros activos; no debe asumirse MoE sin confirmación.
- Es una conversión comunitaria; la precisión y el comportamiento de los ficheros GGUF dependen de la versión b13721 de llama.cpp y no de un proceso oficial del desarrollador del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KNTO-PAWR/Mistral-5-Nano-BF16-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- llama.cpp (tag b13721): https://github.com/ggml-org/llama.cpp/archive/refs/tags/b13721.tar.gz
- Enlace de licencia indicado en la model card: https://files.pythonhosted.org/packages/source/m/mistral-common/mistral_common-${pkgver}.tar.gz
