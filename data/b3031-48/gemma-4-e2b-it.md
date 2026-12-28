# B3031-48/gemma-4-E2B-it

## Resumen

Gemma 4 E2B-it es la variante instruction-tuned de menor tamano de la familia Gemma 4 de Google DeepMind, publicada en el repositorio de Hugging Face B3031-48/gemma-4-E2B-it como fine-tuning del modelo base google/gemma-4-E2B. Se trata de un modelo multimodal any-to-any que acepta texto, imagen y audio como entrada y genera texto, con una ventana de contexto de 128K tokens y soporte de mas de 140 idiomas.

La arquitectura emplea atencion hibrida que intercala capas de atencion local con ventana deslizante de 512 tokens y capas de atencion global completa, con Keys y Values unificados y Proportional RoPE en las capas globales para reducir el consumo de memoria en contextos largos. El modelo suma 5.123 millones de parametros en disco, aunque su conteo efectivo es de 2.3B gracias al uso de Per-Layer Embeddings (PLE), una tecnica que anade tablas de embedding pequenas por capa en lugar de aumentar el numero de capas o parametros del decodificador.

Su relevancia actual reside en que combina razonamiento con modos de pensamiento configurables, soporte nativo de function calling y system prompt, y una huella de memoria disenada para ejecucion en portatiles y dispositivos moviles, todo bajo licencia Apache 2.0 en el repositorio. El pipeline declarado es any-to-any y el repo ocupa 10.3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador con atencion hibrida (ventana deslizante local de 512 tokens + atencion global), 35 capas, Per-Layer Embeddings (PLE), encoders dedicados de vision (~150M) y audio (~300M) |
| Parametros totales | 2.3B efectivos (5.1B incluyendo embeddings); 5.123.178.051 parametros segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Mas de 140 idiomas (segun model card); lista concreta de idiomas no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google: https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | safetensors (libreria transformers) |
| Vocabulario | 262K tokens |
| Modalidades | Texto, imagen y audio de entrada; texto de salida |
| Tamano del repositorio | 10.3 GB |

## Arquitectura y entrenamiento

Gemma 4 E2B es un transformer decodificador de 35 capas con un vocabulario de 262K tokens. Su mecanismo de atencion es hibrido: alterna capas con atencion local de ventana deslizante de 512 tokens, que acotan el coste de memoria, con capas de atencion global completa, garantizando que la ultima capa sea siempre global. Las capas globales usan Keys y Values unificados y Proportional RoPE (p-RoPE) para optimizar la memoria en contextos largos. La entrada multimodal se procesa mediante encoders dedicados: uno de vision de aproximadamente 150M de parametros y otro de audio de aproximadamente 300M, que proyectan las senales al espacio de embedding del LLM.

La eficiencia en dispositivos se logra con Per-Layer Embeddings (PLE): en lugar de anadir mas capas o parametros al decodificador, cada capa recibe su propia tabla de embedding pequena por token. Estas tablas son de gran tamano pero solo se usan para busquedas rapidas, de ahi que el conteo efectivo (2.3B) sea muy inferior al total con embeddings (5.1B). La model card indica que la familia se entreno para razonamiento con modos de pensamiento configurables, codigo y flujos agenticos, e incluye soporte nativo del rol `system`. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Procesamiento de imagen con soporte de relacion de aspecto y resolucion variables.
- Entrada de audio nativa (el modelo E2B incluye encoder de audio de ~300M de parametros).
- Comprension de video segun la model card de la familia.
- Generacion de codigo con mejoras declaradas en benchmarks de programacion.
- Function calling nativo y soporte para agentes autonomos y razonamiento multi-paso.
- Soporte nativo del rol `system` para conversaciones mas estructuradas y controlables.
- Multilingue: mas de 140 idiomas.
- Salida exclusivamente de texto (entrada any-to-any, salida text-to-text).

## Casos de uso

- Asistente local en portatil o movil: con 2.3B parametros efectivos y PLE, el modelo esta disenado para ejecucion on-device; permitiria transcripcion y respuesta de voz (entrada de audio) en aplicaciones sin conexion.
- Atencion al cliente automatizada: la ventana de 128K tokens y el rol `system` nativo permiten mantener conversaciones multi-turno con historial extenso y politicas de negocio fijadas en el prompt de sistema.
- Agentes autonomos con herramientas: el function calling nativo y el razonamiento multi-paso lo hacen adecuado para orquestar APIs en flujos de varias etapas desde un dispositivo periferico o un servidor pequeno.
- Generacion de codigo asistida en IDE: con 128K de contexto puede cargar varios ficheros de un proyecto pequeno y proponer parches; el soporte de codigo se declara como mejora clave de la familia.
- Analisis de imagenes en movilidad: el encoder de vision (~150M de parametros) permite describir documentos, capturas de pantalla o fotografias en aplicaciones de movil sin enviar datos a la nube.
- Traduccion y procesamiento multilingue edge: con mas de 140 idiomas soportados es viable para normalizacion y traduccion de texto en entornos con conectividad limitada.
- Analisis de audio y video para indexacion ligera: la entrada de audio y video facilita resumenes y etiquetado preliminar en dispositivos con recursos restringidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Como referencia estructural, el repo de pesos en safetensors ocupa 10.3 GB (lo que corresponde aproximadamente a BF16/FP16 del conteo total de 5.1B con embeddings); en cuantizaciones de 4 bits una estimacion razonable estaria en torno a 3-4 GB, pero no esta confirmada por la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada. La model card indica que E2B y E4B estan disenados para ejecucion en telefonos de gama alta y portatiles, y que 12B, 26B A4B y 31B apuntan a GPU de consumo y estaciones de trabajo.
- Cabida en GPU de consumo: la model card afirma que la familia es desplegable en dispositivos moviles y portatiles para los modelos E, pero no se listan modelos concretos de GPU (RTX 4090, etc.).
- Opciones de despliegue: transformers (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma 4 E2B-it (este modelo) | 2.3B efectivos (5.1B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Fine-tuning de google/gemma-4-E2B, disenado para on-device |
| Gemma 4 E4B | 4.5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Misma familia, mayor capacidad; sin datos de benchmarks en la informacion |
| Gemma 4 12B Unified | 11.95B | 256K | Texto, imagen, audio | Apache 2.0 | Arquitectura sin encoders dedicados |
| Gemma 4 26B A4B MoE | 25.2B totales, 3.8B activos | 256K | Texto, imagen | Apache 2.0 | Mixture-of-Experts, 8 expertos activos de 128 totales + 1 compartido |

No se han proporcionado datos de rendimiento comparativo entre estas variantes en la informacion disponible.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos en la informacion proporcionada, pero la model card no incluye una seccion de sesgos que sirva como aval; en produccion conviene realizar evaluaciones propias.
- Alucinacion: riesgo inherente a modelos generativos; no se aportan tasas medidas ni evaluaciones de fidelidad.
- Contexto e idioma: el contexto es de 128K tokens (frente a 256K en las variantes medias); el soporte de mas de 140 idiomas es una declaracion de la model card sin lista ni evaluaciones por idioma.
- Licencia: el repo declara Apache 2.0, pero la model card enlaza explicitamente a la licencia de Gemma 4 de Google (https://ai.google.dev/gemma/docs/gemma_4_license), lo que conviene revisar antes de uso comercial para confirmar los terminos aplicables.
- Repositorio con 0 descargas y 0 likes y creado el mismo dia de la consulta: el fine-tuning concreto de este repositorio no tiene validacion publica; para produccion es preferible contrastar con google/gemma-4-E2B o con el modelo instruction-tuned oficial.
- El conteo de parametros (5.1B con embeddings) implica que la descarga y la carga en memoria pueden superar ampliamente el coste nominal del modelo efectivo si no se usa una implementacion que explote PLE.
- No hay informacion sobre cuantizaciones soportadas, benchmarks, ni requisitos de hardware verificados, lo que limita la planificacion de despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/B3031-48/gemma-4-E2B-it
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina del modelo base google/gemma-4-E2B: https://huggingface.co/google/gemma-4-E2B
