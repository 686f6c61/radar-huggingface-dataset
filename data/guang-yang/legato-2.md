# guang-yang/legato-2

## Resumen

Legato-2 es un modelo de reconocimiento óptico de partituras musicales (Optical Music Recognition, OMR) desarrollado por el usuario guang-yang y publicado en Hugging Face bajo acceso restringido. Su tarea principal es la transcripción de imágenes de partituras a notación ABC, un formato textual compacto que representa notas, figuras rítmicas y otros símbolos musicales. El modelo se distribuye dentro del ecosistema transformers con pesos en safetensors y está etiquetado con el pipeline image-to-text.

Con aproximadamente 950 millones de parámetros (949.954.075 según los metadatos de safetensors) y un repositorio de 2,0 GB, Legato-2 se sitúa en la gama media de modelos multimodales, lo que lo hace viable en hardware de una sola GPU con cuantización. La licencia es una combinación de llama3.2 y AGPL-3.0, un detalle relevante para cualquier uso comercial. El modelo está asociado al preprint arXiv:2607.05769 y su acceso requiere aceptar condiciones en la plataforma.

La relevancia de Legato-2 radica en la digitalización automática de patrimonio musical: convierte imágenes de partituras en representaciones legibles por máquina, lo que facilita la edición, la búsqueda y el análisis computacional de colecciones musicales que hasta ahora solo existían en papel o como imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformers de tipo image-to-text) |
| Parametros totales | 949.954.075 |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la tarea es imagen a notación ABC, no texto libre) |
| Licencia | llama3.2-and-agpl-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en los datos proporcionados. El modelo se enmarca en la categoría image-to-text dentro de transformers, con etiquetas que lo identifican como un sistema de reconocimiento óptico de música orientado a la generación de notación ABC. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal, según las etiquetas del repositorio, es la conversión directa de imágenes de partituras a notación ABC, un formato textual que codifica altura, duración y otros atributos musicales de forma compacta. No hay información pública sobre el codificador visual, el decodificador de lenguaje ni sobre posibles mecanismos de atención lineal o decodificación especulativa.

## Capacidades

- Reconocimiento óptico de partituras musicales: transforma imágenes de pentagramas en notación ABC.
- Generación de texto estructurado en formato ABC, apto para reproducción con herramientas como abc2midi.
- Procesamiento de imágenes como entrada (pipeline image-to-text).
- No se dispone de información sobre soporte de tool calling, function calling ni agentes multi-paso.
- No se dispone de información sobre capacidades multilingües en texto libre.
- No se dispone de información sobre modos de razonamiento, visión general o audio.

## Casos de uso

- Digitalización de archivos musicales: digitalizar colecciones de partituras escaneadas y convertirlas en notación ABC para su edición y preservación. El modelo está diseñado específicamente para esta tarea.
- Investigación musicológica: analizar corpus de partituras históricas de forma computacional tras la transcripción automática a un formato textual.
- Generación de audio a partir de imágenes: combinar la salida ABC con herramientas de síntesis para reproducir la partitura sin intervención manual.
- Sistemas de búsqueda musical: indexar partituras por contenido melódico una vez transcritas a ABC, permitiendo búsquedas por secuencias de notas.
- Aplicaciones educativas: permitir a estudiantes cargar una foto de una partitura y obtener una versión editable o reproducible.
- Integración en pipelines de edición musical: usar la salida ABC como entrada para editores de partituras o herramientas de corrección automática.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 950 millones de parámetros, la inferencia en fp16 requiere aproximadamente 1,9 GB solo para los pesos; en fp32, unos 3,8 GB. La VRAM total dependerá del tamaño de las imágenes de entrada y de la implementación.
- GPU recomendadas: tarjetas con al menos 8 GB de VRAM para fp16, como RTX 3060, RTX 4060 o superiores; A100 o H100 para despliegues de alto rendimiento.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM en fp16; en cuantización de 8 bits o 4 bits podría caber en GPUs con 4-6 GB.
- Opciones de despliegue: transformers con PyTorch; no se dispone de información sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Legato-2 | 949.954.075 | no disponible | OMR (imagen a ABC) | llama3.2-and-agpl-3.0 | Gated en Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el modelo requiere aceptar condiciones en Hugging Face antes de su descarga.
- Licencia dual llama3.2 y AGPL-3.0: la AGPL-3.0 impone obligaciones de copyleft para uso en red, lo que puede limitar su integración en productos comerciales cerrados. Es necesario revisar los términos completos.
- No se dispone de información sobre sesgos del modelo.
- Riesgo de alucinación: como modelo generativo, puede producir notación ABC incorrecta o inventada, especialmente en partituras complejas o de baja calidad.
- No se dispone de información sobre limitaciones de contexto o de idioma.
- No se dispone de información sobre el rendimiento en partituras manuscritas, impresas o de diferentes épocas.
- La licencia llama3.2 puede imponer restricciones adicionales sobre el uso comercial; se recomienda consultar los términos de Meta.

## Enlaces

- Hugging Face: https://huggingface.co/guang-yang/legato-2
- Preprint: arXiv:2607.05769 (referenciado en las etiquetas del repositorio, sin URL directa disponible en la información proporcionada)
