# aitf-komdigi/VLM-tim-A-UGM-Qwen3-VL-2B

## Resumen
VLM-tim-A-UGM-Qwen3-VL-2B es un repositorio de pesos derivado de Qwen3-VL-2B-Instruct, un modelo de vision-lenguaje (VLM) de la serie Qwen3-VL desarrollada por el Qwen Team de Alibaba. El modelo resuelve tareas de comprension conjunta de imagen y texto: descripcion de imagenes, OCR multilingue, razonamiento visual, comprension de video y generacion de codigo a partir de capturas o diagramas. La variante de 2B parametros esta pensada para despliegue en el borde (edge) y en GPU de consumo, manteniendo capacidades de agente visual y contexto largo.

El repositorio corresponde a una adaptacion o fine-tuning publicado por el usuario aitf-komdigi, que conserva la arquitectura Qwen3-VL-2B-Instruct y la licencia Apache 2.0. La relevancia actual radica en que Qwen3-VL introduce mejoras sustanciales frente a Qwen2.5-VL: contexto nativo de 256K ampliable a 1M, OCR en 32 idiomas, grounding 2D/3D y alineacion texto-marca temporal para video. Al ser un modelo de 2B, es una opcion viable para inferencia local sin infraestructura de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL, vision-language) con Interleaved-MRoPE, DeepStack y Text-Timestamp Alignment |
| Parametros totales | 2B (segun denominacion del modelo; recuento no verificado en el repo) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 256K nativo, ampliable a 1M |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponibles (OCR soporta 32 idiomas segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Qwen3-VL, una familia multimodal que combina un codificador de vision (ViT) con un LLM base. La model card destaca tres innovaciones tecnicas: Interleaved-MRoPE, que asigna frecuencias posicionales sobre tiempo, ancho y altura para mejorar el razonamiento en video de largo horizonte; DeepStack, que fusiona caracteristicas ViT de multiples niveles para alinear con precision imagen y texto; y Text-Timestamp Alignment, que sustituye a T-RoPE para localizacion temporal de eventos en video.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en esta variante concreta. El repositorio es una adaptacion de aitf-komdigi sobre los pesos de Qwen3-VL-2B-Instruct; no se especifica el procedimiento de fine-tuning ni los datos adicionales empleados.

## Capacidades
- Generacion de texto y comprension de imagen (image-text-to-text).
- Razonamiento visual y multimodal, con enfasis en STEM y matematicas.
- OCR en 32 idiomas, robusto ante baja luz, desenfoque e inclinacion.
- Comprension de video de larga duracion con indexacion a nivel de segundo.
- Grounding 2D y 3D para percepcion espacial y IA encarnada.
- Agente visual: reconocimiento de elementos en GUI de PC y movil, invocacion de herramientas y ejecucion de tareas.
- Generacion de codigo visual (Draw.io, HTML, CSS, JS) a partir de imagenes o video.
- Comprension de texto equiparable a LLM puros, con fusion texto-vision.
- Capacidades multilingues (idiomas exactos no disponibles).

## Casos de uso
- Digitalizacion de documentos con OCR multilingue: el modelo procesa imagenes de documentos en 32 idiomas y extrae texto estructurado, adecuado para digitalizar archivos historicos o formularios con baja calidad de escaneo.
- Automatizacion de agentes GUI: reconoce elementos de interfaz en capturas de PC o movil e invoca acciones, util para RPA y testing de aplicaciones.
- Analisis de video de vigilancia o grabaciones largas: con contexto de 256K y alineacion temporal, localiza eventos a nivel de segundo en videos de horas.
- Generacion de diagramas y codigo frontend: convierte capturas o wireframes en Draw.io, HTML/CSS/JS, util para prototipado rapido.
- Asistencia en razonamiento STEM: analiza figuras, graficos y ecuaciones para resolver problemas de matematicas o ciencias con justificacion causal.
- Percepcion espacial para robotica: el grounding 2D/3D permite juzgar posiciones, oclusiones y puntos de vista en tareas de IA encarnada.
- Descripcion y etiquetado de imagenes a escala: clasificacion y descripcion automatica de productos, flora, fauna o monumentos gracias al reconocimiento visual ampliado.

## Benchmarks y rendimiento
La model card enlaza imagenes con resultados de rendimiento multimodal y de texto puro para los modelos Qwen3-VL-2B y 32B, pero los valores numericos no estan disponibles en la informacion proporcionada. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma verificada; el repositorio ocupa 12.3 GB, lo que sugiere pesos en bfloat16 o similar, pero el recuento de parametros no esta verificado.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; con 2B parametros es plausible en RTX 3090/4090, pero no hay dato verificado.
- Opciones de despliegue: transformers (libreria indicada); se recomienda flash_attention_2 para aceleracion y ahorro de memoria en escenarios multi-imagen y video. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VLM-tim-A-UGM-Qwen3-VL-2B | 2B (no verificado) | 256K (ampliable a 1M) | Apache 2.0 | Hugging Face (repo aitf-komdigi) |
| Qwen3-VL-2B-Instruct | 2B | 256K (ampliable a 1M) | Apache 2.0 | Hugging Face (Qwen/Qwen3-VL-2B-Instruct) |
| Qwen2.5-VL | No disponible | No disponible | Apache 2.0 (segun reporte tecnico) | Hugging Face |
| Qwen3-VL-32B-Instruct | 32B | 256K (ampliable a 1M) | Apache 2.0 | Hugging Face |

El modelo es esencialmente una variante de Qwen3-VL-2B-Instruct; la comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validacion comunitaria ni de evaluaciones independientes.
- El recuento de parametros no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir del tamano del repo (12.3 GB).
- No se detalla el proceso de fine-tuning ni los datos adicionales usados por aitf-komdigi, por lo que el comportamiento puede diferir del Qwen3-VL-2B-Instruct original.
- Riesgo de alucinacion inherente a modelos de 2B en tareas de razonamiento complejo y OCR con caracteres raros.
- Idiomas soportados no disponibles; el OCR cubre 32 idiomas segun la model card, pero la cobertura del LLM base no se especifica.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia de los pesos adaptados.
- La model card recomienda instalar transformers desde el repositorio git (la version 4.57.0 no estaba publicada en el momento de la card), lo que implica dependencias no estables.

## Enlaces
- Hugging Face: https://huggingface.co/aitf-komdigi/VLM-tim-A-UGM-Qwen3-VL-2B
- Repositorio original Qwen3-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Demo (Space): https://huggingface.co/spaces/akhaliq/Qwen3-VL-2B-Instruct
- Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
- Qwen2.5-VL Technical Report: https://arxiv.org/abs/2502.13923
- Referencia adicional (arxiv:2409.12191): https://arxiv.org/abs/2409.12191
- Referencia adicional (arxiv:2308.12966): https://arxiv.org/abs/2308.12966
- Transformers (instalacion desde git): https://github.com/huggingface/transformers
