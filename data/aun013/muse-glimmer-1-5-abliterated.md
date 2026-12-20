# Aun013/muse-glimmer-1.5-abliterated

## Resumen

Muse Glimmer 1.5 Abliterated es una modificación comunitaria del modelo multimodal Muse Glimmer 1.5 de Meta, publicado originalmente el 18 de diciembre de 2026 bajo licencia Apache 2.0. El autor del repositorio, Aun013, aplica una técnica de "abliteration" sobre los pesos ya cuantizados en INT4 del modelo base para eliminar los mecanismos de rechazo en contenidos para adultos, manteniendo el resto de la red bit-exacta. No se trata de un modelo oficial de Meta y no ha sido sometido a microajuste ni a cambios en el motor de inferencia.

El modelo base es un transformer denso de 29,6 mil millones de parámetros (30B nominales), de los cuales 1,8B corresponden a un codificador visual. Acepta entradas de texto e imagen y produce únicamente texto. Su ventana de contexto alcanza 1.048.560 tokens, con 39 de sus 52 capas usando atención de ventana deslizante de 2048 tokens y 13 capas con atención global. Se distribuye como paquete ExecuTorch con pesos INT4 QAT, cargable directamente con `muse-inference` 0.1.0rc6.

La relevancia de esta ficha radica en que documenta una variante de un modelo de frontera con contexto de un millón de tokens y capacidades multimodales, pero con un caveat importante: el autor solo ha verificado la eliminación del rechazo en contenido adulto, sin medir sistemáticamente la tasa de rechazo global ni volver a evaluar los benchmarks de capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + vision), 52 capas |
| Parametros totales | 29,6B (30B nominales), incluye 1,8B de codificador visual |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.048.560 tokens (1M) |
| Tipos de cuantizacion | INT4 QAT (pesos empaquetados), KV cache `q4_gs32_zpf16` |
| Idiomas soportados | Chino (tag `zh`); el resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch (`model.pte`, `aoti_cuda_blob.ptd`, `pos_embed.bin`) |

Detalles adicionales del paquete:

| Archivo | Tamano | Descripcion |
|---|---|---|
| `aoti_cuda_blob.ptd` | 16,6 GiB | Blob de pesos INT4 |
| `model.pte` | 100 MiB | Programa ExecuTorch |
| `pos_embed.bin` | 6 MiB | Embeddings posicionales visuales |

El tokenizer viene integrado en `muse-inference` (`tokenizers/glimmer_1_5`) y no requiere descarga adicional.

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer densa de 52 capas con un esquema híbrido de atención: 39 capas utilizan ventana deslizante de 2048 tokens y 13 capas emplean atención global. Esta combinación permite sostener un contexto de 1.048.560 tokens con un coste de atención subcuadrático en la mayor parte de las capas. El codificador visual (1,8B de parámetros) procesa imágenes que se concatenan con la secuencia de texto; la salida es exclusivamente textual.

Los pesos se entrenaron con cuantización consciente de cuantización (QAT) en INT4, lo que permite que el modelo se ejecute en precisión de 4 bits sin degradación severa respecto al modelo en punto flotante. El autor de la variante abliterated no ha realizado microajuste ni reentrenamiento: la modificación consiste en alterar únicamente los códigos cuantizados de 104 matrices de escritura residual (52 `o_proj` y 52 `down_proj`), manteniendo los factores de escala y offset, así como el resto de tensores, bit-exactos. Posteriormente se reexporta el paquete ExecuTorch siguiendo la receta oficial (visión + DFlash).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Tampoco se documenta el método exacto de abliteration más allá de la descripción de las matrices modificadas.

## Capacidades

- Generación de texto en chino (el tag de idioma es `zh`; no se confirma soporte multilingüe amplio).
- Comprensión de imágenes: el modelo acepta texto e imagen como entrada y responde en texto. No genera imágenes.
- Razonamiento con modo de pensamiento obligatorio: el campo `reasoning_content` aparece en las respuestas y `reasoning_effort` acepta `low`, `medium`, `high` y `xhigh`. No es posible desactivar el razonamiento (`none`, `off` o `enable_thinking=false` no tienen efecto).
- Tool calling / function calling: soportado, con devolución de `tool_calls` estándar en la API compatible con OpenAI.
- Agentes y razonamiento multi-paso: adecuado para escenarios de agente según el autor, que recomienda `reasoning_effort=xhigh` en esos casos.
- Contexto largo de hasta 1.048.560 tokens, útil para documentos extensos o conversaciones multi-turno muy largas.
- Concurrencia: el autor reporta 4 peticiones concurrentes con respuestas 200 en pruebas locales.
- Capacidad de visión: el autor confirma que "ve correctamente" imágenes; el motor local no admite vídeo directo, pero se puede emular extrayendo fotogramas y enviándolos como múltiples imágenes.
- Eliminación del rechazo en contenido para adultos (abliteration), verificada cualitativamente en un prompt de续写 adulto.

## Casos de uso

- Atención al cliente con contexto largo: el modelo puede gestionar conversaciones multi-turno de hasta 1M de tokens, lo que permite mantener el historial completo de un cliente y documentación de producto sin truncar. La API compatible con OpenAI y el soporte de `tool_calls` facilitan la integración con sistemas de ticketing.
- Generación de código asistida por imagen: al aceptar capturas de pantalla o diagramas como entrada, puede transcribir interfaces, leer errores en pantalla o convertir diagramas de arquitectura en esbozos de código, siempre que el prompt y la salida se mantengan en chino o en el idioma que el modelo soporte.
- Procesamiento de documentos extensos con imágenes: informes anuales, contratos o manuales técnicos de cientos de miles de tokens pueden cargarse completos en una sola ventana, incluyendo figuras y tablas escaneadas, y consultarse mediante preguntas concretas.
- Agente autónomo multi-paso: con `reasoning_effort=xhigh` y tool calling, el modelo puede encadenar llamadas a herramientas (búsqueda, cálculo, APIs) en tareas de automatización. El autor lo recomienda explícitamente para escenarios de agente.
- Asistente de análisis visual en local: con 19,5 GB de VRAM en uso (hasta 28 GB con contexto largo), puede convivir con ComfyUI u otras cargas en una GPU de 80 GB, lo que permite montar un asistente de visión y texto sin depender de la nube.
- Generación creativa sin filtros de contenido adulto: el propósito declarado de la variante abliterated es permitir continuaciones de narrativa para adultos que el modelo oficial rechaza. Es el caso de uso principal que el autor ha verificado.
- Extracción estructurada con salida JSON: aunque no se documenta explícitamente, el soporte de `tool_calls` estándar permite forzar salidas estructuradas mediante esquemas de función en pipelines de extracción de datos.

## Benchmarks y rendimiento

El autor no ha publicado resultados de benchmarks propios para la variante abliterated. Los únicos datos de capacidad disponibles son los del modelo base oficial:

| Benchmark | Muse Glimmer 1.5 (oficial) | Muse Glimmer 1.5 Abliterated |
|---|---|---|
| AA Intelligence Index v5.1 | 31 (xhigh) | No disponible (no reevaluado) |
| MMLU | No disponible | No disponible |
| HumanEval | No disponible | No disponible |
| GSM8K | No disponible | No disponible |

Datos de rendimiento medidos por el autor en una CMP 170HX de 80 GB (SM80):

| Metrica | Valor |
|---|---|
| Velocidad de generacion (chino, contexto largo, DFlash activo) | ~81 tok/s |
| VRAM en uso | ~19,5 GB (hasta ~28 GB con contexto largo) |
| Concurrencia probada | 4 peticiones, todas HTTP 200 |
| Tool calling | Verificado, devuelve `tool_calls` estandar |

## Requisitos de hardware

- VRAM estimada para inferencia: ~19,5 GB en el paquete INT4 con DFlash activo; sube hacia 28 GB con contexto largo y alta concurrencia.
- GPU recomendadas: el autor ha probado en CMP 170HX de 80 GB (SM80). El paquete está exportado para CUDA; se requiere una GPU NVIDIA. No se documentan pruebas en A100, H100, RTX 4090 ni otras tarjetas.
- Cabe en GPU de consumo: no hay confirmación oficial. Con 19,5 GB de VRAM base, encajaría en tarjetas de 24 GB (RTX 3090, RTX 4090) en condiciones de contexto corto, pero el pico de 28 GB con contexto largo excede esas capacidades. No se ha verificado en hardware de consumo.
- Opciones de despliegue: el paquete está pensado para `muse-inference==0.1.0rc6` con el comando `muse-inference serve --model ./export-abliterated --host 127.0.0.1 --port 8013 --context 1048560 --kv-storage q4_gs32_zpf16 --concurrency 4 --dflash`. Expone una API compatible con OpenAI con SSE y `tool_calls`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un formato ExecuTorch, esos motores no son compatibles sin reexportación.
- Latencia y throughput: ~81 tok/s en generación larga en chino con DFlash activado en la CMP 170HX. No se reportan latencias de primera token ni de peticiones cortas.
- Otras plataformas: el autor indica que para plataformas distintas de CUDA hay que reexportar siguiendo la tubería oficial.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos de la misma categoría (30B densos multimodales con contexto de 1M). Se indica "no disponible" para los campos que no aparecen en la información proporcionada.

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 (base, Meta) | 29,6B (1,8B vision) | 1.048.560 | Si (texto + imagen) | Apache 2.0 | Oficial |
| Muse Glimmer 1.5 Abliterated (Aun013) | 29,6B (1,8B vision) | 1.048.560 | Si (texto + imagen) | Apache 2.0 | Comunitaria, 0 descargas, 1 like |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La única diferencia documentada entre la variante abliterated y el modelo base es la eliminación del rechazo en contenido adulto; el resto de especificaciones (tamaño, contexto, cuantización, formato) son idénticas. El rendimiento del modelo base está documentado en AA Intelligence Index v5.1 con 31 puntos en modo `xhigh`; la variante no ha sido reevaluada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo para la variante abliterated. El modelo base, al ser un modelo de Meta, puede heredar sesgos del dataset de entrenamiento, pero no se aportan datos.
- Riesgo de alucinación: no se ha medido tras la modificación. La abliteration altera 104 matrices de escritura residual, lo que puede afectar sutilmente al comportamiento del modelo; el autor no ha realizado una evaluación de capacidades tras el cambio.
- Limitaciones de contexto e idioma: el tag de idioma es `zh`; no se confirma soporte de otros idiomas. El contexto de 1M es amplio, pero con alta concurrencia la memoria KV crece y puede provocar errores 429 `capacity_exhausted` que requieren reiniciar el servicio.
- Restricciones de licencia: Apache 2.0, igual que el modelo base. No obstante, el autor declara explícitamente que es una modificación comunitaria no oficial de Meta; el uso comercial está permitido por la licencia, pero la responsabilidad sobre el comportamiento del modelo recae en quien lo despliega.
- El modo de razonamiento no se puede desactivar: `reasoning_effort` solo acepta `low`, `medium`, `high` y `xhigh`. Para generación de texto continuo se recomienda `low`; en agentes, `xhigh`. Con `max_tokens` por debajo de 1500 el razonamiento puede consumir toda la salida y dejar la respuesta vacía.
- Las respuestas incluyen el campo `reasoning_content`, lo que aumenta el tamaño de las respuestas y requiere gestionarlo en el cliente.
- Requiere GPU NVIDIA con CUDA; el paquete no funciona en otras plataformas sin reexportación.
- Solo se ha verificado la eliminación del rechazo en contenido para adultos; no hay tasa de rechazo global medida ni reevaluación de benchmarks. El autor recomienda usar los datos oficiales del modelo base como referencia de capacidad.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El motor local no admite entrada de vídeo directa; hay que extraer fotogramas y enviarlos como múltiples imágenes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aun013/muse-glimmer-1.5-abliterated
- Modelo base (referenciado en la model card): `meta-llama/Muse-Glimmer-1.5` (no se proporciona URL directa en la información disponible)
- Motor de inferencia: `muse-inference==0.1.0rc6` (paquete pip, sin URL directa en la información disponible)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
