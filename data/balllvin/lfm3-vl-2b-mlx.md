# balllvin/LFM3-VL-2B-MLX

## Resumen

LFM3-VL-2B-MLX es una conversión al formato MLX del modelo multimodal LiquidAI/LFM3-VL-2B, desarrollada por el usuario balllvin y publicada en Hugging Face. Se trata de un modelo de imagen-a-texto (image-text-to-text) que combina un codificador visual con un backbone de lenguaje de la familia LFM3 de Liquid AI, pensado para ejecutarse de forma eficiente en hardware Apple Silicon gracias al framework MLX. El repositorio incluye pesos en safetensors cuantizados a 8 bits y requiere código personalizado (custom_code) para su carga.

El modelo base, LFM3-VL-2B, pertenece a la tercera generación de modelos de lenguaje de Liquid AI, una empresa conocida por sus arquitecturas híbridas basadas en capas convolucionales y de atención lineal. La variante VL añade capacidades de visión para tareas de descripción de imágenes, respuesta a preguntas visuales y conversación multimodal. Con aproximadamente 1.920 millones de parámetros, se sitúa en la gama de modelos pequeños optimizados para despliegue en dispositivos.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de ~2B en Macs con memoria unificada, algo poco habitual en el ecosistema de modelos visuales. No obstante, conviene señalar que se trata de una conversión de terceros (no oficial de Liquid AI), con muy poca tracción (3 descargas, 0 likes) y acceso restringido, lo que limita su validación comunitaria. La licencia lfm1.0 impone condiciones específicas que deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (hibrida, familia Liquid AI) con adaptador visual; formato MLX |
| Parametros totales | 1.918.181.888 (~1,92 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (unica variante publicada en este repo) |
| Idiomas soportados | en (ingles; el resto no disponible) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | safetensors con custom_code, libreria mlx |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su pertenencia a la familia LFM3 de Liquid AI, caracterizada por combinar capas de atencion con capas convolucionales y mecanismos de atencion lineal para reducir el coste computacional en contextos largos. La variante VL incorpora un codificador de imagenes que proyecta representaciones visuales al espacio del modelo de lenguaje, habilitando el pipeline image-text-to-text. Esta conversion concreta aplica cuantizacion a 8 bits y reempaqueta los pesos para MLX, lo que exige cargar codigo personalizado (custom_code) para reconstruir el grafo de computo.

No se han proporcionado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones especificas de decodificacion (como decodificacion especulativa) en la informacion disponible. Se recomienda consultar la model card oficial de LiquidAI/LFM3-VL-2B para obtener estos detalles.

## Capacidades

- Generacion de texto a partir de imagenes (image-text-to-text): descripcion de contenido visual, respuesta a preguntas sobre imagenes y conversacion multimodal.
- Conversacion multi-turno (tag conversational) con entrada intercalada de texto e imagenes.
- Comprension visual basica: objetos, escenas, texto en imagenes (OCR ligero, segun capacidades del modelo base, no confirmado en esta conversion).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los tags; el resto no disponible.
- Capacidades especiales (thinking mode, audio): no disponible.
- Ejecucion en Apple Silicon mediante MLX con pesos en 8 bits.

## Casos de uso

- Descripcion automatica de imagenes en aplicaciones de accesibilidad: el modelo puede generar texto alternativo para imagenes en catalogo o interfaces, ejecutandose localmente en un Mac sin enviar datos a la nube.
- Asistente de analisis de capturas y documentos escaneados: dado el pipeline image-text-to-text, permite extraer y resumir informacion de capturas de pantalla o fotos de documentos en flujos de trabajo de escritorio.
- Prototipado rapido de aplicaciones multimodales en macOS: gracias a MLX y a los 8 bits, un desarrollador puede integrar el modelo en una app de escritorio con memoria unificada limitada (16-32 GB) sin GPU dedicada.
- Moderacion de contenido visual en entornos de desarrollo: clasificacion y descripcion de imagenes subidas por usuarios en un pipeline de preproduccion, con la ventaja de que el modelo corre en local y evita dependencias de API.
- Investigacion en eficiencia de modelos multimodales: sirve como banco de pruebas para comparar la calidad de un modelo VL de ~2B cuantizado frente a su version original en FP16.
- Educacion y demos interactivas: aplicaciones de demostracion que responden preguntas sobre imagenes en tiempo real en portatiles Apple, utiles para talleres y clases.
- Automatizacion de catalogos de producto: generacion de descripciones y etiquetas a partir de fotos de producto en pequenos comercios que trabajan con hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales (como MMMU o DocVQA), ni comparaciones con el modelo base en FP16. Tampoco se documentan latencias o throughput medidos en MLX.

## Requisitos de hardware

- VRAM/memoria estimada: con ~1,92 B de parametros en 8 bits, el peso ronda los 2 GB; sumando overhead de activaciones y codificador visual, se estima un consumo de memoria unificado de 3-5 GB en inferencia, aunque no hay mediciones publicadas.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4) con memoria unificada de al menos 8 GB; el modelo esta pensado para MLX, no para CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con 8 GB o mas de memoria unificada; no esta orientado a GPUs NVIDIA/AMD de consumo.
- Opciones de despliegue: MLX (libreria nativa); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-VL-2B-MLX (esta ficha) | ~1,92 B | no disponible | lfm1.0 | MLX, acceso restringido, conversion de terceros |
| LiquidAI/LFM3-VL-2B (base) | ~1,92 B | no disponible | lfm1.0 | Pesos originales en Hugging Face, acceso segun condiciones de Liquid AI |
| SmolVLM-2B (familia SmolVLM) | ~2 B | no disponible en esta ficha | Apache 2.0 (segun su card) | Amplia, soporte en transformers y llama.cpp |
| Qwen2-VL-2B | ~2 B | no disponible en esta ficha | Apache 2.0 (segun su card) | Amplia, soporte en transformers, vLLM y llama.cpp |

La comparativa se limita a la categoria de modelos visuales de ~2B. Los datos de contexto y rendimiento de los alternativos deben verificarse en sus respectivas model cards, ya que no se han incluido en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: realizada por un tercero (balllvin), no por Liquid AI; no hay garantia de equivalencia numerica con el modelo base.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede retrasar o impedir el uso en entornos automatizados.
- Licencia lfm1.0: impone condiciones especificas para uso comercial; es obligatorio revisar los terminos antes de desplegar en produccion.
- Idiomas: los tags solo declaran ingles; el rendimiento en castellano no esta verificado y probablemente sea limitado.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar detalles en la descripcion de imagenes, especialmente con texto pequeno o escenas ambiguas.
- Requiere custom_code: la carga exige confiar en el codigo del repositorio, lo que anade superficie de riesgo de seguridad.
- Traccion minima: 3 descargas y 0 likes; no hay validacion comunitaria ni informes de errores.
- Sesgos: no documentados en la informacion disponible; se heredan los del modelo base y su dataset de entrenamiento.
- Sin benchmarks: imposible estimar su calidad relativa frente al modelo original o a alternativas.
- Limitaciones de contexto: longitud de contexto no disponible, lo que dificulta planificar conversaciones largas o documentos extensos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/balllvin/LFM3-VL-2B-MLX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Framework MLX: https://github.com/ml-explore/mlx
- Documentacion de MLX: https://ml-explore.github.io/mlx/
- Liquid AI: https://www.liquid.ai/
