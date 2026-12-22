# kingjones777/Qwen3.5-27B-Post-Reasoning-SuperRoc-GGUF

## Resumen

Qwen3.5-27B-Post-Reasoning-SuperRoc-GGUF es una cuantización GGUF en formato ROCm-FP4 del modelo richmondsin/Qwen3.5-27B-Post-Reasoning, publicada por el usuario kingjones777 para el motor de inferencia local Super Roc. El paquete incluye dos ficheros: el peso principal en Q4_0-ROCmFP4-LEAN-imatrix (15,8 GB) y un proyector multimodal mmproj en BF16 (931 MB), lo que confirma que el modelo base tiene capacidad de visión (pipeline image-text-to-text).

Su relevancia radica en que está optimizado específicamente para Strix Halo (AMD Ryzen AI Max+ 395, gfx1151), un chip con 128 GB de memoria unificada que permite cargar un modelo de ~27B parámetros con contexto de 131.072 tokens en un equipo de escritorio. Las mediciones publicadas por el autor muestran 343,6 tok/s de prompt processing y 13,17 tok/s de generación en ese hardware, con una perplejidad de 7,21 frente a 7,07 del Q4_K_M estándar del mismo modelo.

La licencia Apache 2.0 permite uso comercial. El modelo base no incluye información detallada sobre arquitectura, datos de entrenamiento ni benchmarks estándar en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5 de 27B; el paquete es una cuantización GGUF) |
| Parametros totales | ~27B (según el nombre del modelo; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configurado y cargado en las mediciones del autor) |
| Tipos de cuantizacion | Q4_0-ROCmFP4-LEAN-imatrix (pesos principales); BF16 (proyector mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: modelo principal + mmproj multimodal) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la información proporcionada. El nombre indica que pertenece a la familia Qwen3.5 con 27B parámetros y que el pipeline es image-text-to-text, lo que implica un componente de visión acoplado a un LLM. El sufijo "Post-Reasoning" sugiere un ajuste posterior orientado a razonamiento, pero no se detallan los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

La contribución técnica de esta publicación es la cuantización ROCm-FP4 con imatrix (importance matrix) para el motor Super Roc, derivada del trabajo de ROCmFPX y llama.cpp/ggml. El autor reporta que la cuantización mantiene una perplejidad de 7,21 frente a 7,07 del Q4_K_M estándar en un documento técnico en inglés de 11K tokens con contexto 4096, lo que indica una degradación mínima por la cuantización. El proyector multimodal se mantiene en BF16 para preservar la calidad de visión.

## Capacidades

- Generación de texto y razonamiento, con modo "thinking" activable por petición mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Capacidad multimodal de imagen a texto (pipeline image-text-to-text); el autor reporta "Vision: pass" en sus pruebas.
- Tool calling / function calling: el autor reporta 7/8 en modo required y 7/8 en modo auto.
- Generación de código (medida específica de 13,1 tok/s en dos prompts de código).
- Contexto largo de hasta 131.072 tokens con caché de prompt (6961 de 6986 tokens cacheados en el segundo turno).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no verificado explícitamente, aunque el tool calling y el modo thinking lo habilitan.

## Casos de uso

- Asistente local con visión en Strix Halo: el paquete incluye mmproj BF16 y el autor confirma que la visión pasa, por lo que se puede usar para describir imágenes, extraer texto de capturas o responder preguntas sobre diagramas en un equipo de escritorio con 128 GB de memoria unificada.
- Análisis de documentos técnicos largos: con 131.072 tokens de contexto y una perplejidad de 7,21 en documentos técnicos en inglés de 11K tokens, es adecuado para resumir, extraer y responder preguntas sobre manuales, papers o código extenso.
- Generación de código asistida en local: el modo thinking y el tool calling (7/8 en las pruebas del autor) permiten integrarlo en flujos de edición de código con llamadas a herramientas, aunque la velocidad de generación (13,1 tok/s en código) limita la interactividad.
- Agentes con llamadas a herramientas: el soporte de function calling en modo required y auto (7/8 en ambos) permite construir agentes que consulten APIs o ejecuten acciones, con la cautela de que 1 de cada 8 llamadas falló en las pruebas publicadas.
- Chat multi-turno con caché de prompt: la caché de prompt (6961/6986 tokens reutilizados en el segundo turno) reduce el coste de conversaciones largas, útil para atención al cliente o tutores interactivos con historial extenso.
- Despliegue en estaciones de trabajo AMD RDNA 3/3.5/4 en modo preview: el autor publica un build de preview para gfx1100, gfx1101, gfx1102, gfx1103, gfx1150, gfx1152, gfx1200 y gfx1201, lo que permite probar el modelo en GPUs AMD de escritorio con menos memoria (con capas en memoria del sistema a menor velocidad).
- Integración con Lemonade: el autor documenta el uso mediante `lemonade pull` y `lemonade chat`, lo que facilita el despliegue en entornos de escritorio con configuración mínima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de inferencia y perplejidad en Strix Halo (Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.1, una petición a la vez, medidas el 2026-11-23):

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 19 |
| Prompt tok/s (p1k) | 343,6 |
| Prompt tok/s (p8k) | 358,3 |
| Generacion tok/s (p1k) | 13,17 |
| Generacion tok/s (p8k) | 27,21 |
| Generacion de codigo tok/s | 13,1 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheados / total) | 6961 / 6986 |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Drafter | off |
| Perplejidad (doc. tecnico ingles 11K, ctx 4096) | 7,21 (Q4_K_M estandar del mismo modelo: 7,07) |

## Requisitos de hardware

- VRAM/memoria: el fichero principal ocupa 15,8 GB y el mmproj 931 MB; en total ~16,7 GB de pesos. Con contexto de 131.072 tokens se necesita memoria adicional para la caché KV, que en Strix Halo se gestiona con 128 GB de memoria unificada. No se especifica el consumo exacto de la caché KV.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) es el objetivo principal y el único con velocidades publicadas. El autor ofrece un build de preview para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- GPU de consumo: no cabe en GPUs de consumo con 16 GB o menos sin descargar capas a memoria del sistema, lo que reduce la velocidad. No hay datos de rendimiento en RTX 4090 ni en GPUs NVIDIA en la información disponible.
- Opciones de despliegue: Super Roc (motor propio del autor), Lemonade (con configuración de `llamacpp.rocm_bin`), y en principio cualquier runtime GGUF compatible (llama.cpp/ggml), aunque las optimizaciones ROCm-FP4 son específicas de Super Roc y ROCmFPX.
- Latencia y throughput: 19 s de carga; 343,6-358,3 tok/s de prompt processing; 13,17-27,21 tok/s de generación (según contexto 1K u 8K); 13,1 tok/s en código. Medido en Strix Halo con una petición simultánea.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar del modelo base ni de los modelos comparables en la información proporcionada. La única comparación publicada es con el Q4_K_M estándar del mismo modelo:

| Modelo | Parametros | Contexto | Perplejidad (doc. 11K, ctx 4096) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-27B-Post-Reasoning-SuperRoc-GGUF (Q4_0-ROCmFP4) | ~27B | 131.072 | 7,21 | Apache 2.0 | Hugging Face (esta ficha) |
| Qwen3.5-27B-Post-Reasoning (Q4_K_M estandar) | ~27B | no disponible | 7,07 | Apache 2.0 (heredada) | Hugging Face (modelo base) |

No se han identificado en la información disponible otros modelos comparables de la misma categoría (multimodales de ~27B en GGUF para AMD).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el modelo base no documenta sesgos.
- Riesgo de alucinación: no cuantificado; como modelo de razonamiento con modo thinking, puede generar cadenas de razonamiento plausibles pero incorrectas. No hay evaluaciones publicadas.
- Limitaciones de contexto o idioma: el contexto máximo es 131.072 tokens, pero las mediciones de perplejidad se hicieron con contexto 4096 y en inglés; no hay datos de calidad en otros idiomas. Los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base richmondsin/Qwen3.5-27B-Post-Reasoning y de la familia Qwen3.5 original, ya que la información disponible solo confirma la licencia del paquete cuantizado.
- Tool calling: 1 de cada 8 llamadas falló en las pruebas del autor (7/8 en required y auto), por lo que en producción conviene implementar reintentos o validación.
- Hardware: las velocidades publicadas son exclusivas de Strix Halo con Super Roc 0.20.1; en otras GPUs AMD el soporte es preview sin velocidades publicadas, y en NVIDIA no hay datos. El rendimiento puede degradarse significativamente si se descargan capas a memoria del sistema.
- El paquete depende de Super Roc y de las extensiones ROCm-FP4 de ROCmFPX; no se garantiza compatibilidad con llama.cpp estándar ni con otros runtimes GGUF sin verificación.
- El recuento de parámetros (~27B) procede del nombre del modelo y no está verificado; el tamaño del repo (16,7 GB) corresponde a los pesos cuantizados, no a los parámetros originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-27B-Post-Reasoning-SuperRoc-GGUF
- Modelo base: https://huggingface.co/richmondsin/Qwen3.5-27B-Post-Reasoning
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build de preview para GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
