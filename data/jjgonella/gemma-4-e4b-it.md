# jjgonella/gemma-4-E4B-it

## Resumen

Gemma 4 E4B-it es la variante de instrucciones del modelo E4B de la familia Gemma 4, desarrollada por Google DeepMind y publicada como pesos abiertos. Este repositorio concreto (`jjgonella/gemma-4-E4B-it`) es una redistribucion del modelo base `google/gemma-4-E4B`, orientada a tareas any-to-any: acepta texto, imagen y audio como entrada y genera texto. Con 4.500 millones de parametros efectivos (8.000 millones contando las tablas de embeddings Per-Layer Embeddings), esta pensado para ejecucion en dispositivo, desde moviles de gama alta hasta portatiles.

El modelo emplea una arquitectura transformer densa con atencion hibrida: intercala ventanas deslizantes locales de 512 tokens con capas de atencion global, garantizando que la ultima capa sea siempre global. Incorpora Proportional RoPE (p-RoPE) y claves y valores unificados en las capas globales para reducir el coste de memoria en contextos largos, que llegan hasta 128.000 tokens. Su vocabulario es de 262.144 tokens y mantiene soporte multilingue en mas de 140 idiomas.

La relevancia de esta ficha radica en que E4B representa el punto de entrada multimodal de la familia Gemma 4: ofrece razonamiento con modos de pensamiento configurables, soporte nativo de function calling y una ventana de contexto de 128K en un formato que cabe en hardware de consumo. La licencia declarada es Apache 2.0, aunque el enlace de licencia de la model card apunta a la licencia especifica de Gemma 4, lo que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (sliding window local + global), p-RoPE, Per-Layer Embeddings (PLE) |
| Parametros totales | 7.996.156.490 (~8B con embeddings); 4.5B efectivos |
| Parametros activos | No aplica (modelo denso; la variante MoE es 26B A4B) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Mas de 140 idiomas (segun model card de la familia) |
| Licencia | Apache 2.0 (con enlace a la licencia especifica de Gemma 4) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 42 capas con ventana deslizante de 512 tokens y atencion global intercalada, terminando siempre en una capa global. Las capas globales usan claves y valores unificados y Proportional RoPE para contener el coste de memoria en contextos largos. La innovacion clave de las variantes E es el uso de Per-Layer Embeddings (PLE): cada capa del decoder dispone de su propia tabla de embeddings por token, lo que eleva el recuento total de parametros a ~8B pero mantiene el coste computacional en 4.5B efectivos, ya que esas tablas solo se consultan.

El modelo integra un encoder de vision de aproximadamente 150 millones de parametros y un encoder de audio de aproximadamente 300 millones, lo que habilita la entrada multimodal (texto, imagen y audio) con salida exclusivamente de texto. La model card de la familia menciona variantes preentrenadas e instruction-tuned, pero no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en esta variante concreta; esos datos no estan disponibles en la informacion proporcionada. Si se documenta soporte nativo del rol `system` y modos de pensamiento configurables (etiquetas think).

## Capacidades

- Generacion de texto con razonamiento configurable mediante modos de pensamiento (etiquetas think).
- Comprension de imagenes con soporte de relacion de aspecto y resolucion variables.
- Comprension de audio nativa (entrada de audio a texto).
- Generacion de codigo y tareas de programacion, con mejoras declaradas en benchmarks de coding.
- Soporte nativo de function calling / tool calling.
- Capacidad agentica: razonamiento multi-paso y flujos autonomos.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilingue en mas de 140 idiomas.
- Ventana de contexto de 128K tokens para documentos largos y conversaciones multi-turno extensas.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas de pantalla o notas de voz del usuario junto con texto y responder en el mismo hilo, aprovechando los 128K tokens de contexto para mantener historiales largos sin truncar.
- Transcripcion y analisis de audio en movil: al incluir encoder de audio nativo y disenarse para ejecucion en dispositivo, permite procesar notas de voz localmente sin enviar datos a la nube.
- Asistente de codigo en IDE: el soporte de function calling y su tamano efectivo de 4.5B lo hacen viable en portatiles para autocompletado, explicacion de errores y generacion de tests dentro de un flujo de desarrollo.
- Agentes automatizados de extraccion de datos: con tool calling y razonamiento multi-paso puede orquestar llamadas a APIs (por ejemplo, consultar un CRM y redactar un resumen) manteniendo el contexto de la tarea.
- Analisis de documentos con imagenes: facturas, tickets o formularios escaneados pueden procesarse combinando vision y texto en una sola pasada, util para back-office y digitalizacion.
- Accesibilidad: descripcion de imagenes y transcripcion de audio para usuarios con discapacidad visual o auditiva, desplegable en dispositivos de consumo.
- Clasificacion y enrutado de soporte tecnico: con contexto largo puede leer hilos completos de incidencias y decidir la categoria o el equipo adecuado mediante salida estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, los pesos en safetensors ocupan unos 16 GB en el repositorio; en cuantizacion de 8 bits cabria en GPUs de 16-24 GB y en 4 bits en GPUs de 8-12 GB, aunque estas cifras no estan confirmadas en la informacion proporcionada.
- GPU recomendadas: no especificadas en la model card. Por tamano efectivo (4.5B) y orientacion on-device, es plausible en GPUs de consumo como RTX 4060/4070/4090, pero no hay datos oficiales.
- Cabe en GPU de consumo: si, segun el diseno on-device declarado para las variantes E; modelos concretos no confirmados.
- Opciones de despliegue: transformers (libreria declarada). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia |
|---|---|---|---|---|
| Gemma 4 E4B-it (este) | 4.5B efectivos / ~8B totales | 128K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 E2B | 2.3B efectivos / 5.1B totales | 128K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 12B Unified | 11.95B | 256K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 26B A4B (MoE) | 25.2B totales / 3.8B activos | 256K | Texto, imagen | Apache 2.0 |

La comparativa se limita a la propia familia Gemma 4, ya que la informacion proporcionada no incluye datos de rendimiento frente a modelos de otros fabricantes. No disponible para alternativas externas.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos ni evaluaciones de seguridad especificas para esta variante; deben asumirse los riesgos habituales de los LLM.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de razonamiento largo y sin verificacion externa.
- El modelo genera unicamente texto: no produce imagenes ni audio de salida.
- La licencia declarada es Apache 2.0, pero el enlace apunta a la licencia especifica de Gemma 4; conviene revisar los terminos exactos antes de uso comercial.
- Este repositorio es una redistribucion de terceros (autor `jjgonella`) del modelo `google/gemma-4-E4B`; no es el repositorio oficial de Google DeepMind y no cuenta con descargas ni validacion de la comunidad.
- No se documentan tipos de cuantizacion oficiales ni rendimiento medido, por lo que las estimaciones de hardware son orientativas.
- El soporte de audio y vision depende de los encoders incluidos; no se detalla el comportamiento en idiomas de bajos recursos dentro de los 140 declarados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jjgonella/gemma-4-E4B-it
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de modelos Gemma de Google DeepMind: https://deepmind.google/models/gemma/
