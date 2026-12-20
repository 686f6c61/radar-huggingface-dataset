# Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-3.12bpw

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-exl3-3.12bpw es una cuantización en formato EXL3 (ExLlamaV3) del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, publicada por Honkware. El modelo base es un MoE de aproximadamente 95.000 millones de parámetros totales con unos 7.000 millones activos por token (de ahí la nomenclatura A7B), orientado a tareas de imagen-texto-a-texto (pipeline image-text-to-text) e inferencia conversacional. Esta variante concreta comprime los pesos a 3,12 bits por peso (bpw), reduciendo el repositorio a 41,5 GB (37,1 GiB de VRAM en inferencia) frente al tamaño original en precisión completa.

La relevancia de esta ficha radica en que permite ejecutar un modelo de escala 95B con capacidades de visión en GPUs de gama alta para consumidor o estaciones de trabajo con 48 GB de VRAM, gracias a la cuantización EXL3 con codebook `mul1` y 4 bits para la cabeza de salida. El modelo base ha sido sometido a un proceso de "abliteration" (eliminación de rechazos) y etiquetado como "uncensored", lo que implica consideraciones éticas y de seguridad importantes para despliegues en producción. La licencia heredada del modelo base es la Mistral 5 Ecosystem Open Weight License.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), según la nomenclatura A7B del modelo base; detalles internos no disponibles |
| Parámetros totales | 20.720.130.783 (metadatos del Hub); el nombre del modelo indica ~95B en el modelo base, discrepancia no aclarada en la información disponible |
| Parámetros activos | ~7B (según nomenclatura A7B; no confirmado en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | EXL3 a 3,12 bpw (codebook `mul1`, head bits 4, vision tower 6 bits, MTP drafter 3 bits); existen variantes hermanas a 1,60, 2,12, 2,60, 3,60 y 4,12 bpw |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (heredada del modelo base) |
| Formato de pesos | safetensors con configuración EXL3 (ExLlamaV3), librería `exllamav3` |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos (MoE) con aproximadamente 95.000 millones de parámetros totales y unos 7.000 millones activos por token, según la nomenclatura "95B-A7B". La información proporcionada no detalla el número de expertos, la estrategia de enrutamiento ni la composición del dataset de entrenamiento. El modelo ha sido sometido a un proceso de abliteration (eliminación de direcciones de rechazo en el espacio de activaciones) para producir la variante "Uncensored", y posteriormente cuantizado por Honkware mediante su herramienta BlockQuant con ExLlamaV3 1.7.4, usando 250 filas de calibración y 2048 columnas.

La cuantización EXL3 emplea un codebook `mul1` con 4 bits para la cabeza de salida, 6 bits para la torre de visión y 3 bits para el drafter MTP (multi-token prediction), lo que sugiere que el modelo base incorpora decodificación especulativa mediante MTP. La pérdida de calidad medida como KL mediana frente al modelo en precisión completa es de 0,0134 para esta variante de 3,12 bpw, un valor bajo que indica una degradación moderada.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión cuantizada a 6 bits.
- Razonamiento y generación de código (capacidades inferidas del tipo de modelo, no confirmadas explícitamente en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo "uncensored"/abliterated: el modelo elimina los mecanismos de rechazo, lo que permite respuestas sin filtros de seguridad.
- Decodificación especulativa mediante drafter MTP (3 bits).

## Casos de uso

- Asistente conversacional local sin filtros de contenido: el modelo puede gestionar diálogos multi-turno en un entorno controlado (por ejemplo, investigación interna o generación creativa sin restricciones), aprovechando su naturaleza abliterated y su despliegue con TabbyAPI o text-generation-webui.
- Análisis de imágenes en estaciones de trabajo: al soportar image-text-to-text, puede describir imágenes, extraer información de capturas o documentos escaneados y responder preguntas sobre ellas, con la torre de visión cuantizada a 6 bits para reducir el consumo de VRAM.
- Generación de código en pipelines de CI/CD: si se confirma el soporte de tool calling, podría integrarse como servicio OpenAI-compatible vía TabbyAPI para autocompletar, revisar o generar pruebas, aunque esta capacidad no está verificada en la información disponible.
- Investigación en seguridad de IA: el modelo es útil para estudiar el efecto de la abliteration y la cuantización agresiva (3,12 bpw) sobre el comportamiento y la calidad de las respuestas, comparando con las variantes de 1,60 a 4,12 bpw del mismo autor.
- Despliegue en GPUs de consumo de gama alta: con 37,1 GiB de VRAM, cabe en una RTX 4090 de 48 GB (modificada) o en una RTX A6000 de 48 GB, permitiendo inferencia local de un modelo de escala 95B para prototipado y experimentación.
- Evaluación de cuantizaciones EXL3: el repositorio incluye métricas de KL mediana por bpw, lo que lo convierte en un caso de estudio para medir el compromiso entre tamaño, VRAM y fidelidad al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la pérdida KL mediana frente al modelo en precisión completa: 0,0134 para esta variante de 3,12 bpw (frente a 0,3011 en 1,60 bpw, 0,0585 en 2,12 bpw, 0,0253 en 2,60 bpw, 0,0080 en 3,60 bpw y 0,0047 en 4,12 bpw).

## Requisitos de hardware

- VRAM estimada para inferencia: 37,1 GiB (41,5 GB en disco) para esta variante de 3,12 bpw.
- GPU recomendadas: RTX A6000 (48 GB), RTX 4090 modificada a 48 GB, A100 40/80 GB, H100; no cabe en GPUs de 24 GB (RTX 3090/4090 estándar) sin offloading.
- Cabe en GPU de consumo solo en modelos con 48 GB de VRAM; en 24 GB requeriría descarga parcial a RAM del sistema.
- Opciones de despliegue: ExLlamaV3 (API Python directa), TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3). No es compatible con llama.cpp, Ollama ni vLLM, ya que el formato EXL3 es específico de ExLlamaV3.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-exl3-3.12bpw | ~95B totales / ~7B activos (según nombre) | No disponible | KL mediana 0,0134 vs. precisión completa | mistral-5-ecosystem-open-weight-license | Hugging Face (Honkware) |
| NemoChonk-Nano-95B-A7B-Uncensored-exl3-4.12bpw | ~95B / ~7B activos | No disponible | KL mediana 0,0047 | mistral-5-ecosystem-open-weight-license | Hugging Face (Honkware) |
| NemoChonk-Nano-95B-A7B-Uncensored (base) | ~95B / ~7B activos | No disponible | Referencia (precisión completa) | mistral-5-ecosystem-open-weight-license | Hugging Face (OpenUncensored) |
| NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.60bpw | ~95B / ~7B activos | No disponible | KL mediana 0,0253 | mistral-5-ecosystem-open-weight-license | Hugging Face (Honkware) |

No se dispone de información sobre modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration ("uncensored"), por lo que no aplica filtros de seguridad y puede generar contenido sensible, ofensivo o peligroso; no es apto para despliegues públicos sin moderación adicional.
- La cuantización a 3,12 bpw introduce una pérdida de calidad medible (KL mediana 0,0134), mayor que en variantes de 3,60 y 4,12 bpw; para aplicaciones sensibles a la fidelidad conviene considerar las variantes superiores.
- Existe una discrepancia entre el nombre del modelo (~95B) y los metadatos del Hub (20.720.130.783 parámetros de pesos completos); no se aclara en la información disponible si se refiere a parámetros totales del MoE, a pesos cuantizados o a un error de nomenclatura.
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni longitud de contexto.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial que deben revisarse en el repositorio del modelo base antes de cualquier despliegue en producción.
- El formato EXL3 solo es compatible con ExLlamaV3 y sus derivados (TabbyAPI, text-generation-webui); no funciona con llama.cpp, Ollama ni vLLM, lo que limita las opciones de despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria.
- El modelo base y esta cuantización se publicaron en diciembre de 2026 según los metadatos, por lo que la información puede ser incompleta o estar sujeta a cambios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-3.12bpw
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Colección de cuantizaciones EXL3: https://huggingface.co/collections/Honkware/nemochonk-nano-95b-a7b-uncensored-exl3-6b264c204f572e3dc363b3f2
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- BlockQuant (herramienta de cuantización): https://github.com/Honkware/blockquant
