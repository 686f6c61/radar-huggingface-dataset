# GlobalCybersecurityAlliance/Qwen3.8-27B-Abliterated-MLX

## Resumen

Qwen3.8-27B-Abliterated-MLX es un derivado comunitario no oficial de Qwen/Qwen3.8-27B, publicado por GCSA-AiLab bajo el espacio GlobalCybersecurityAlliance. Se trata de un modelo denso multimodal de 27.000 millones de parametros, orientado a tareas de image-text-to-text, que conserva la arquitectura del modelo original (64 capas con mezcla de Gated DeltaNet y atencion con puertas) e incorpora una modificacion conocida como "abliteration", orientada a alterar el comportamiento de rechazo (refusal) del modelo original. Ademas, incluye pesos MTP (multi-token prediction) para decodificacion especulativa.

El modelo mantiene las especificaciones upstream: ventana de contexto nativa de 262.144 tokens, extensible hasta 1.000.000 con YaRN, y capacidad de procesar texto, imagenes y video para producir texto, codigo o llamadas a herramientas. Su relevancia radica en que ofrece una variante cuantizada y adaptada al runtime MLX de Apple, lo que permite ejecucion en hardware Apple Silicon, algo poco comun para modelos de 27B multimodales.

El repositorio tiene 69,4 GB, esta distribuido como un archivo publico con tres variantes cuantizadas (4bit, 6bit y 8bit), cada una con sus pesos MTP, y se publica bajo licencia Apache-2.0 heredada del modelo base. El pipeline declarado es image-text-to-text y la libreria MLX. No dispone de descargas ni likes, lo que indica un lanzamiento reciente y poco adoptado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa, 64 capas, grupos de 3 Gated DeltaNet + 1 capa de atencion con puertas; MTP opcional |
| Parametros totales | 27B |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | 4-bit, 6-bit, 8-bit (MLX) |
| Idiomas soportados | No disponible (etiqueta generica "multilingual") |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), variantes 4bit/6bit/8bit |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura densa de Qwen3.8-27B: 64 capas organizadas en grupos que combinan tres capas Gated DeltaNet con una capa de atencion con puertas (gated attention), un diseno hibrido entre mecanismos lineales de estado y atencion clasica. Incluye soporte para multi-token prediction (MTP), utilizado para decodificacion especulativa y aceleracion de la inferencia.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base, y la model card no detalla el proceso de "abliteration" aplicado. La informacion disponible indica que se trata de una variante experimental de rechazo (refusal) cuyas salvaguardas pueden verse alteradas respecto al modelo original. El modelo base es multimodales nativo, con comprension de imagen y video.

## Capacidades

- Generacion de texto, razonamiento y codigo.
- Comprension de imagenes y video (entrada image-text-to-text): lectura de diagramas tecnicos, documentos y preguntas sobre videos.
- Llamadas a herramientas (tool calling / function calling) como salida del modelo.
- Planificacion multi-paso y revision de pasos siguientes a partir de resultados de herramientas.
- Ajuste del esfuerzo de razonamiento por peticion (reasoning effort configurable).
- Capacidades multilingues (etiquetadas como "multilingual", sin listado concreto).
- Decodificacion especulativa via pesos MTP incluidos.
- Etiquetas de razonamiento (think) propias de la familia Qwen.

## Casos de uso

- Analisis de documentacion tecnica con diagramas: el modelo puede recibir una imagen de un esquema o manual y responder preguntas sobre el contenido; su ventana de 262.144 tokens permite procesar documentos extensos con multiples imagenes en una sola sesion.
- Asistencia a desarrolladores en macOS: al estar cuantizado en MLX, puede ejecutarse localmente en Apple Silicon para generacion de codigo y revision de fragmentos sin salir del equipo.
- Agentes con tool calling: su soporte de llamadas a herramientas y planificacion multi-paso permite construir agentes que consulten APIs y revisen su estrategia segun los resultados obtenidos.
- Analisis de videos: la capacidad nativa de entrada de video sirve para resumir grabaciones, extraer acciones o responder preguntas sobre segmentos concretos.
- Extraccion estructurada de informacion de capturas de pantalla y formularios: el pipeline image-text-to-text permite convertir imagenes de documentos en datos estructurados o codigo de parseo.
- Prototipado de asistentes multimodales con contexto largo: con hasta 1.000.000 tokens via YaRN, es util para conversaciones multi-turno con historial extenso y material visual adjunto.
- Investigacion en seguridad de modelos: siendo una variante con comportamiento de rechazo alterado, puede usarse para estudiar jailbreaks, evaluar sesgos de refusal y comparar comportamiento frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; en funcion del tamano (27B) y las cuantizaciones ofrecidas, las variantes 4bit, 6bit y 8bit reducen el peso respecto a los pesos completos, aunque no se precisa el consumo exacto.
- GPU recomendadas: no se especifican; al ser un formato MLX, el uso previsto es hardware Apple Silicon (MLX). La informacion no detalla modelos concretos de GPU NVIDIA.
- Cabe en consumer GPU: no disponible de forma explicita; el runtime MLX orienta a equipos Apple Silicon con memoria unificada.
- Opciones de despliegue: libreria MLX (mlx, mlx-vlm segun las etiquetas); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la presencia de pesos MTP habilita decodificacion especulativa, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MLX (este) | 27B densos | 262.144 (1.000.000 con YaRN) | Apache-2.0 | Hugging Face, MLX, cuantizado 4/6/8-bit |
| Qwen/Qwen3.8-27B (upstream) | 27B densos | 262.144 (1.000.000 con YaRN) | Apache-2.0 | Hugging Face, pesos originales |
| Variantes 4bit/6bit/8bit de GCSA-AiLab | 27B densos | Igual que upstream | Apache-2.0 | Hugging Face, MLX independiente |

No hay datos de rendimiento comparado disponibles en la informacion proporcionada; la comparativa se limita a parametros, contexto, licencia y forma de distribucion.

## Limitaciones y advertencias

- La "abliteration" modifica experimentalmente el comportamiento de rechazo, lo que puede reducir salvaguardas de seguridad; la propia model card advierte de validar las salidas y las medidas de seguridad antes de usar el modelo.
- Riesgo de alucinacion: no se documenta una evaluacion; al ser un derivado comunitario no oficial, no hay garantia de comportamiento equivalente al modelo original.
- Contexto e idiomas: el contexto efectivo depende de los ficheros, el runtime y la memoria disponible; el listado concreto de idiomas no esta publicado (solo la etiqueta "multilingual").
- Licencia: Apache-2.0 permite uso comercial, pero la variante no oficial no cuenta con soporte ni garantia del autor original.
- Repositorio con 69,4 GB y sin descargas ni likes: la adopcion es escasa y el mantenimiento futuro no esta garantizado.
- Requiere runtime MLX; no se documentan alternativas de despliegue para otros entornos.
- Al ser un derivado no oficial, conviene verificar redundancias de seguridad y cumplimiento legal en entornos productivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlobalCybersecurityAlliance/Qwen3.8-27B-Abliterated-MLX
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion upstream: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Licencia upstream: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Variantes citadas en la model card:
  - 4bit: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-4bit
  - 6bit: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-6bit
  - 8bit: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-8bit
- Documentacion tecnica (en): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/blob/main/docs/technical-en.md
- Documentacion tecnica (zh-CN): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/blob/main/docs/technical-zh-CN.md
- Guias en varios idiomas: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/tree/main/docs
