# kingjones777/Ornith-1.5-9B-ROCmFP4-COHERENT-GGUF

## Resumen

Ornith-1.5-9B-ROCmFP4-COHERENT-GGUF es una cuantización comunitaria del modelo multimodal ornith-ai/Ornith-1.5-9B (un modelo de 9.000 millones de parámetros con pipeline image-text-to-text), publicada por el usuario kingjones777. La cuantización se ha realizado con ROCmFP4, un formato de 4 bits nativo para GPU AMD desarrollado en el fork ROCmFPX de llama.cpp, e incluye tipos de tensor propios (Q4_0_ROCMFP4 y variantes ROCmFPX) que no existen en llama.cpp estándar.

Su relevancia radica en el nicho objetivo: equipos AMD Strix Halo (gfx1151, como el Ryzen AI Max+ 395 con 128 GB de memoria unificada) ejecutando ROCm 7.13.0. Ofrece una mezcla de 4 y 6 bits con 4,97 bits por peso de media (5,56 GB en pesos, repositorio de 6,5 GB), con la capa feed-forward, atención y capas recurrentes en ROCmFP4 a 4,5 bpw y el head de salida junto con los embeddings de entrada protegidos a Q6_K.

El artefacto declara soporte de contexto de 131.072 tokens en la configuración de ejecución, capacidades de visión mediante el proyector mmproj en BF16 (0,92 GB), llamadas a herramientas y un modo de razonamiento conmutable mediante etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text; la cuantización menciona capas feed-forward, atención y capas recurrentes, lo que sugiere un híbrido con componentes recurrentes) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (según la orden de ejemplo de Super Roc; no confirmado en la model card del modelo base) |
| Tipos de cuantizacion | ROCmFP4 (4,5 bpw) en feed-forward, atención y capas recurrentes; Q6_K (6,56 bpw) en output head e input embedding; FP32 en capas recurrentes, normas y escalas. Media de 4,97 bpw. Otros ftypes del repositorio: 104 FAST_COHERENT, 106 STRIX_LEAN, 114/111/115 (Q8_0). Proyector de visión mmproj en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere build de llama.cpp compatible con ROCmFPX; no carga en llama.cpp estándar, Ollama ni LM Studio) |

## Arquitectura y entrenamiento

La model card de esta cuantización no aporta información sobre la arquitectura interna del modelo base ornith-ai/Ornith-1.5-9B ni sobre su proceso de entrenamiento (volumen de tokens, composición del dataset, si hubo RLHF o DPO). Los únicos indicios técnicos son los nombres de capas que aparecen en la tabla de precisión: capas feed-forward, atención y capas recurrentes, lo que apunta a una arquitectura híbrida con componentes recurrentes, además de embeddings de entrada y output head como tensores independientes (`tie_word_embeddings` es falso, de modo que `output.weight` es real y se puede tipar por separado).

La innovación técnica destacable está en la cuantización, no en el modelo base: ROCmFP4 es un formato de 4 bits diseñado para GPU AMD que almacena 4,5 bits por peso con dos escalas por cada 32 pesos, implementado en el fork ROCmFPX de llama.cpp. El autor documenta que protegió el output head a Q6_K de forma verificada leyendo la cabecera del archivo con un parser independiente, y advierte que ciertos ftypes (como el 106 STRIX_LEAN) no protegen el head por defecto. También se menciona un modo de razonamiento que se activa por petición mediante `chat_template_kwargs.enable_thinking`, con etiquetas think.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el repositorio).
- Comprensión de imagen y texto (pipeline image-text-to-text), con proyector de visión mmproj en BF16; el autor indica "Vision: pass" en sus pruebas.
- Modo de pensamiento conmutable por petición mediante etiquetas think.
- Llamadas a herramientas (tool calling): la model card reporta 7/8 en modo required y 7/8 en modo auto.
- Caché de prompt eficaz: 6.962 de 6.986 tokens de prompt cacheados en el segundo turno de una conversación en las mediciones del autor.
- Generación de código (se midió una tasa específica de generación de código).
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).

## Casos de uso

- Inferencia local multimodal en equipos Strix Halo: preguntas y respuestas sobre imágenes usando el proyector mmproj en BF16 junto con los pesos ROCmFP4, aprovechando los 128 GB de memoria unificada del Ryzen AI Max+ 395 para cargar el modelo con 131.072 tokens de contexto.
- Asistente de programación en local: el autor mide 40,4 tok/s de generación de código y 7/8 de acierto en tool calls, lo que permite integrarlo en flujos de edición de código con llamadas a herramientas desde un servidor local compatible con la API de Super Roc o Lemonade.
- Atención al cliente con contexto largo: la orden de ejemplo carga 131.072 tokens de contexto y la caché de prompt reutiliza casi todo el prefijo en el segundo turno (6.962/6.986 tokens), lo que reduce el coste de conversaciones multi-turno largas.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, sirve para extraer y resumir información de capturas, diagramas o páginas escaneadas localmente sin depender de servicios en la nube.
- Evaluación e investigación de cuantizaciones en AMD: el repositorio documenta ftypes, bpw y mediciones sospechosamente detalladas (5 ejecuciones, mediana, 300 tokens) que lo convierten en una referencia para comparar ROCmFP4 frente a Q4_0 y Q8_0 en gfx1151.
- Despliegue en estaciones de trabajo con memoria limitada: el formato ROCmFP4 reduce los pesos a 5,19 GiB (más 0,92 GB de proyector), permitiendo ejecutar un modelo de 9B multimodal en GPU AMD con menos de 8 GB de memoria dedicada a pesos.
- Integración con Lemonade: la model card describe comandos concretos (`lemonade pull`, `lemonade chat`) para usar el modelo desde ese cliente con el binario de llama.cpp de Super Roc.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de rendimiento de inferencia medidas por el autor en hardware AMD Ryzen AI Max+ 395 (128 GB, ROCm 7.13.0, Super Roc 0.20.0, una petición a la vez):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 8 s |
| Prompt tok/s (p1k) | 1206,6 |
| Prompt tok/s (p8k) | 1231,5 |
| Generación tok/s (p1k) | 40,11 |
| Generación tok/s (p8k) | 37,21 |
| Generación de código tok/s | 40,4 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Caché de prompt turno 2 (cacheados / total) | 6962 / 6986 |
| Contexto cargado | 131.072 tokens |
| Visión | pass |
| Drafter (decodificación especulativa) | off |

En la tabla de variantes del repositorio también se indica una tasa de decodificación de 36,27 t/s para el archivo COHERENT (ftype 102, 5,19 GiB, 4,98 BPW).

## Requisitos de hardware

- VRAM/memoria estimada: pesos de 5,19 GiB (5,56 GB) más el proyector de visión mmproj en BF16 de 0,92 GB; con la caché KV para 131.072 tokens la huella real depende de la configuración y no se detalla en la model card.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) es el objetivo principal y el único con velocidades publicadas. Hay un preview para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otros RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- Cabe en GPU de consumo: sí, en el sentido de que Strix Halo es un chip con memoria unificada; en GPU dedicadas AMD RDNA 3/4 con al menos ~6-7 GB para pesos más el contexto. En GPU NVIDIA no es utilizable con este formato, porque los tipos de tensor ROCmFP4 son específicos de ROCm/AMD.
- Opciones de despliegue: Super Roc (motor de inferencia del autor para Strix Halo), cliente Lemonade con el binario de llama.cpp de Super Roc, y builds de llama.cpp del fork ROCmFPX. No funciona en llama.cpp estándar, Ollama ni LM Studio.
- Latencia y throughput: 1206,6-1231,5 tok/s de procesamiento de prompt y 37,21-40,11 tok/s de generación en p1k/p8k, con 8 s de carga, medido en una sola petición concurrente. Si la GPU tiene menos memoria que el modelo, algunas capas pueden quedar en memoria del sistema a costa de velocidad (según la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-ROCmFP4-COHERENT-GGUF | 8,95B | 131.072 tokens (según orden de ejemplo) | ROCmFP4 + Q6_K, GGUF | Apache 2.0 | Hugging Face, requiere ROCmFPX/Super Roc |
| ornith-ai/Ornith-1.5-9B (original) | 8,95B | No disponible | BF16 safetensors (inferido por el repo base) | Apache 2.0 | Hugging Face |
| ornith-ai/Ornith-1.5-9B-GGUF (GGUF oficial) | 8,95B | No disponible | GGUF estándar | Apache 2.0 | Hugging Face |
| Variantes FAST_COHERENT (ftype 104) y STRIX_LEAN (ftype 106) del mismo autor | 8,95B | 131.072 tokens | ROCmFP4/ROCmFPX, GGUF | Apache 2.0 | Mismo repositorio (menores, más rápidas; LEAN con embeddings Q5_K) |

No se dispone de datos de modelos comparables de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los archivos no cargan en llama.cpp estándar, Ollama ni LM Studio; requieren un build de llama.cpp con soporte ROCmFPX o el motor Super Roc.
- Hardware objetivo muy específico: las únicas velocidades medidas son para AMD Strix Halo (gfx1151); otros chips AMD están en estado preview y sin métricas publicadas.
- Sin resultados de benchmarks de calidad: no hay MMLU, HumanEval ni similares, de modo que no se puede verificar objetivamente la pérdida de calidad de la cuantización 4-bit más allá del criterio del autor ("COHERENT" es un nombre comercial, no una garantía medida).
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser una cuantización de 4 bits con head en Q6_K, la degradación en tareas de razonamiento largo o matemáticas puede ser mayor que en el modelo base.
- Idiomas soportados: no disponibles; no se puede asumir un buen rendimiento en castellano sin evaluarlo.
- Etiquetas de razonamiento: el modo de pensamiento se controla con etiquetas think mediante `chat_template_kwargs.enable_thinking`; en la orden de ejemplo se desactiva.
- Protección del head no automática: la model card advierte que nombres de ftype como STRIX_LEAN no garantizan la protección del output head por sí solos; hay que solicitarla y verificarla en el archivo.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base pertenece a ornith-ai y conviene revisar su model card para condiciones adicionales no recogidas aquí.
- Repositorio con 686 descargas y 0 likes en el momento de la consulta; es un artefacto comunitario, no oficial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-9B-ROCmFP4-COHERENT-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- GGUF oficial del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentación de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Issues para reportar resultados en otros chips AMD: https://github.com/kingjones30/superroc/issues/4
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
