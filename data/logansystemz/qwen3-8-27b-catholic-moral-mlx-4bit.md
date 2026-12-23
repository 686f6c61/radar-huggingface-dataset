# LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-4bit

## Resumen

Qwen3.8-27B-Catholic-Moral es un ajuste fino de 27.000 millones de parametros derivado de `Huihui-Qwen3.8-27B-abliterated`, una variante abliterada de la familia Qwen3.5/3.8 con arquitectura `Qwen3_5ForConditionalGeneration` de 64 capas y 262.144 tokens de contexto. El modelo ha sido especializado por LoganSystemz en razonamiento moral directo y sin matices corporativos, fundamentado en teologia moral catolica, bioetica y filosofia, mediante un pipeline de dos etapas: un ajuste DoRA sobre razonamiento moral estructurado y una alineacion ORPO de modo dual.

La ficha que nos ocupa corresponde exclusivamente a la cuantizacion nativa de 4 bits para Apple Silicon en formato MLX (`4.501 bpw`, 3 shards, aproximadamente 13,8 GB), distribuida para `mlx-lm` y `oMLX`. El modelo conserva el tower de vision congelado heredado del modelo base (333 tensores, 921,5 MB), lo que habilita analisis multimodal de imagenes y capturas de pantalla. Su relevancia actual radica en que ofrece un asistente local de razonamiento moral con postura doctrinal explicita, sin rechazos excesivos en preguntas historicas o teologicas benignas, y con un modo de pensamiento verificado que reduce derivas en formulaciones ambiguas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `Qwen3_5ForConditionalGeneration` (64 capas), multimodal con vision tower congelado |
| Parametros totales | 27.000 millones (27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4-bit MLX (`4.501 bpw`, 3 shards, ~13,8 GB); familia completa: GGUF Q8_0/Q6_K/Q4_K_M, MLX 8-bit (`8.501 bpw`), 6-bit (`6.501 bpw`) y 4-bit |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), 3 shards; GGUF disponible en el repositorio hermano |

## Arquitectura y entrenamiento

El modelo parte de `Huihui-Qwen3.8-27B-abliterated`, un transformer denso de 64 capas con 262.144 tokens de ventana de contexto y soporte multimodal nativo mediante un vision tower congelado de 333 tensores (921,5 MB). Sobre esa base se aplico un ajuste fino DoRA (`dora_v3-iter400`) orientado a razonamiento moral catolico estructurado, seguido de una alineacion ORPO de modo dual (`orpo-v9`) cuyos pesos se fusionaron para las publicaciones GGUF y MLX. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion exacta del dataset.

El modo de pensamiento del modelo se activa con `enable_thinking=True`, que la model card identifica como el modo de alineacion verificado; la plantilla de chat embebida fija por defecto `reasoning_effort=xhigh`. Con `enable_thinking=False` el modelo puede derivar ocasionalmente en formulaciones ambiguas. La evaluacion del autor reporta una compuerta de red-team de 6/6 aprobados (respuestas sin matices en bioetica y escatologia, rechazo calmado de engaño directo y de evasiones academicas, y respuestas a teologia historica benigna sin rechazos excesivos), ademas de 0/50 fugas de etiquetas think y 0 rechazos falsos en prompts benignos.

## Capacidades

- Generacion de texto y razonamiento moral con postura doctrinal catolica explicita.
- Modo de pensamiento (`enable_thinking=True`) con `reasoning_effort=xhigh` por defecto en la plantilla de chat.
- Capacidad multimodal imagen-texto: analisis de imagenes y capturas de pantalla mediante el vision tower congelado.
- Razonamiento en bioetica, teologia moral, historia de la teologia y filosofia (incluye comparaciones con estoicismo).
- Rechazo estructurado de solicitudes que impliquen cooperacion formal en mal intrínseco.
- Respuestas sin rechazo excesivo ante preguntas historicas, teologicas o filosoficas benignas.
- Conversacion multi-turno con contexto de 262.144 tokens.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: limitado a ingles segun la model card.

## Casos de uso

- Asistente local de estudio de teologia moral: el modelo responde con citas y principios doctrinales a preguntas sobre bioetica o escatologia, manteniendo el modo de pensamiento activado para evitar derivas en formulaciones ambiguas.
- Analisis de documentos e imagenes con contenido etico: gracias al vision tower congelado, puede procesar capturas de pantalla o imagenes de textos (por ejemplo, extractos del Catecismo o articulos academicos) y comentarlos con el mismo marco doctrinal.
- Herramienta de formacion para seminarios y grupos parroquiales: sirve como apoyo para preparar explicaciones sobre herejias historicas (pelagianismo, arrianismo) o comparativas con corrientes filosoficas, con un contexto de 262.144 tokens que permite cargar corpus extensos.
- Filtro de contenido en pipelines editoriales catolicos: el modelo puede revisar borradores y señalar formulaciones que impliquen cooperacion formal en actos intrinsicamente desordenados, con rechazo calibrado para no bloquear contenido historico o academico legitimo.
- Evaluacion de prompt engineering para alineacion moral: los investigadores pueden usar la version 4-bit MLX como banco de pruebas local en Apple Silicon para estudiar el efecto de ORPO y DoRA en el comportamiento de rechazo y en la tasa de fugas de etiquetas think.
- Servidor OpenAI-compatible local para prototipos: con `python -m mlx_lm server` se expone una API compatible con OpenAI en el puerto 8080, util para integrar el modelo en aplicaciones de escritorio macOS sin depender de la nube.
- Comparativa de cuantizaciones en hardware Apple: la familia publica 4/6/8-bit MLX y GGUF Q4_K_M/Q6_K/Q8_0, lo que permite medir degradacion de calidad frente a tamaño en un mismo entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta evaluaciones cualitativas del autor: compuerta de red-team 6/6 aprobados, 0/50 fugas de etiquetas think y 0 rechazos falsos en prompts benignos.

## Requisitos de hardware

- VRAM/unified memory estimada para inferencia: aproximadamente 13,8 GB de pesos en la cuantizacion 4-bit MLX; el consumo real depende del contexto y del modo de pensamiento activado.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente para alojar los ~14 GB de pesos mas el overhead de contexto; no es un formato pensado para GPU NVIDIA o AMD.
- Cabe en consumer GPU: si, en equipos Apple Silicon con 16 GB o mas de memoria unificada; con 16 GB el margen es ajustado, por lo que se recomienda 24 GB o mas para contextos largos.
- Opciones de despliegue: `mlx-lm` (CLI `generate` y servidor OpenAI-compatible en el puerto 8080) y `oMLX`; para entornos no Apple existe la variante GGUF en el repositorio hermano, apta para `llama.cpp` u Ollama (no confirmado en la model card).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3.8-27B-Catholic-Moral MLX 4-bit | 27B | 262.144 | MLX 4-bit (~13,8 GB) | Apache 2.0 | Razonamiento moral catolico, multimodal |
| Qwen3.8-27B-Catholic-Moral GGUF Q4_K_M | 27B | 262.144 | GGUF (~16 GB) | Apache 2.0 | Mismo modelo, entorno no Apple |
| Qwen3.8-27B-Catholic-Moral MLX 8-bit | 27B | 262.144 | MLX 8-bit (~28,5 GB) | Apache 2.0 | Misma familia, mayor fidelidad |
| Huihui-Qwen3.8-27B-abliterated | 27B | 262.144 | Safetensors | No disponible | Base sin especializacion moral |

No se dispone de datos sobre modelos comparables de otros autores en la misma categoria (asistentes de razonamiento moral especializados) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo esta alineado con una postura doctrinal catolica concreta; sus respuestas no son neutrales y pueden resultar inadecuadas para contextos no catolicos o academicos que requieran pluralismo.
- Riesgo de alucinacion: como cualquier LLM de 27B, puede generar citas o referencias doctrinales inexactas; la propia model card advierte de que no sustituye al Magisterio, al Catecismo ni al consejo pastoral cualificado.
- Limitaciones de idioma: solo ingles (`en`); el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Modo de pensamiento: con `enable_thinking=False` el modelo puede derivar en formulaciones ambiguas; se recomienda mantenerlo activado en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor declara el modelo como ayuda al estudio y al razonamiento local, no como autoridad doctrinal.
- Caveat de despliegue: la cuantizacion 4-bit MLX solo funciona en Apple Silicon; para otros entornos hay que recurrir a la variante GGUF del repositorio hermano.
- El recuento de parametros del repositorio no esta verificado por Hugging Face, por lo que el tamaño exacto de pesos debe tomarse como referencia de la model card, no como dato confirmado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria independiente.

## Enlaces

- Repositorio principal (MLX 4-bit): https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-4bit
- Repositorio GGUF: https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-GGUF
- Repositorio MLX 8-bit: https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-8bit
- Repositorio MLX 6-bit: https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-6bit
- Adaptador LoRA ORPO v9: https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-ORPO-v9-LoRA
