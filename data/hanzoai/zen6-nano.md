# hanzoai/zen6-nano

## Resumen
Zen 6 Nano (`hanzoai/zen6-nano`) es un modelo multimodal y agentico de pesos abiertos publicado bajo licencia Apache 2.0 por Hanzo AI en colaboracion con Zen LM y Zoo Labs Foundation. Se distribuye en tres escalas (9B por defecto, mas variantes de 4B y 2B) con cuantizacion ternaria nativa de 1.58 bits, lo que reduce el peso en disco de la variante de 9B a unos 2,4 GB (formato `PQ2_0`, 2,125 bits por peso) y la de 2B a 429 MB (`PTQ1_0`, 1,75 bpw).

Su propuesta principal es combinar un backbone hibrido de atencion lineal y atencion completa agrupada con pesos ternarios `{-d, 0, +d}` obtenidos mediante entrenamiento consciente de cuantizacion (QAT) con Straight-Through Estimator, tras rotacion ortogonal de Sylvester-Walsh-Hadamard para eliminar valores atipicos en las activaciones. El modelo esta orientado a *tool calling* de multiples pasos, ejecucion con MCP de Hanzo y despliegue en entornos con recursos muy limitados, incluidos runners de CI en CPU sin coste por token.

Es relevante ahora porque propone una via practica para ejecutar modelos de casi 1.900 millones de parametros (segun metadatos del Hub) en GPU de consumo, moviles y CPU, con cabezales de decodificacion especulativa (MTP y DFlash2) y un proyector de vision separado. Su estado declarado es de pre-lanzamiento: pendiente de la certificacion completa `hanzo-gate`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con bloques Gated-DeltaNet (atencion lineal, 3x) intercalados con bloques de atencion completa con Grouped-Query Attention (1x), MLP SwiGLU y proyector de vision multimodal |
| Parametros totales | 1.881.825.088 (9B nominal); variantes de 4B y 2B segun el artefacto |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria nativa `PQ2_0` (2,125 bpw), `PTQ1_0` (1,750 bpw), `Q2_0` (2,250 bpw, grupo 64); cabezales y proyector en `Q8_0` y `BF16`; exportaciones MLX de 2 y 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`); exportaciones MLX para Apple Silicon |

## Arquitectura y entrenamiento
Zen 6 Nano emplea un backbone hibrido: tres bloques Gated-DeltaNet de atencion lineal por cada bloque de atencion completa con GQA, ambos con MLP SwiGLU. Los pesos lineales y los embeddings de tokens se almacenan en una base ortogonal de Sylvester-Walsh-Hadamard (rotacion de valores atipicos), con vectores de signo por canal `±1` embebidos en metadatos KV del GGUF (`prism.hadamard.*`). Esta rotacion evita activaciones con valores extremos, de modo que los pesos ternarios `{-d, 0, +d}` agrupados cada 128 elementos conservan la precision de un modelo denso.

El post-entrenamiento se realiza directamente en el espacio ternario mediante QAT con Straight-Through Estimator, usando un optimizador hibrido Muon + AdamW. La model card indica que las ejecuciones de alineamiento se hacen sobre maestros BF16 canonicos (`zen6-*-aligned-bf16`) y despues se exporta a `Q8_0`, `Q4_0`, MLX de 4 bits y, mediante recuperacion QAT con profesor BF16, a las cuantizaciones extremas `PTQ1_0` y `PQ2_0` y a la conversion ternaria a 2 bits en MLX. Se incorporan cabezales especulativos: Multi-Token Prediction (`MTP`) y `DFlash2`, un borrador de difusion por bloques, ademas de busqueda por automata de sufijos `SA_SPEC` y `GuardedDraft` en el motor de Hanzo. El empaquetado de `PTQ1_0` usa 5 trits por byte en base 3.

## Capacidades
- Generacion de texto conversacional multirrotacion dentro de un modelo de pesos abiertos.
- Razonamiento de multiples pasos y ejecucion encadenada de herramientas: el modelo emite etiquetas `tool_call` y sintetiza `tool_response`, con recuperacion de errores y abstencion calibrada de herramientas.
- Soporte de MCP de Hanzo y herramientas de sistema de ficheros, ejecucion (`exec`), codigo, `git`, pruebas y director de motor de juegos.
- Capacidad multimodal imagen-texto: incluye proyector de vision `mmproj` separado en `Q8_0` (624 MB) y `BF16` (922 MB) para la variante de 9B.
- Identidad nativa de pesos sin coste adicional de envoltorio en el system prompt, respetando personas de desarrollador personalizadas (por ejemplo, NPC de Godot o extractores JSON).
- Compatibilidad con API OpenAI `/v1/chat/completions` y *servidores* locales.
- Decodificacion especulativa con `MTP` y `DFlash2`, y busqueda por automata de sufijos (`SA_SPEC`).
- Capacidad multilingue: no disponible (no se documenta la lista de idiomas).

## Casos de uso
- Agentes de desarrollo con acceso al sistema de ficheros y a `git`: el modelo puede encadenar llamadas de herramientas para leer `Cargo.toml`, lanzar las pruebas del workspace y sintetizar el resultado, con abstencion calibrada cuando el contexto no basta; es adecuado porque su entrenamiento agentico cubre herramientas `fs`, `exec`, `code`, `git` y `test`.
- Integracion continua en CPU sin coste por token: cargando `zen6-nano-2b-PTQ1_0.gguf` (429 MB) con `llama-server -ngl 0` en runners de GitHub Actions se pueden ejecutar pruebas de integracion de LLM y de *tool calling* sin claves de API ni facturacion por token.
- NPC y dialogos en motores de juego: la variante de 4B (950 MB a 1,15 GB) esta pensada para portatiles, moviles y NPC de Godot; la identidad nativa permite personajes sin envoltorios adicionales y el director de motor de juegos como herramienta.
- Asistentes de escritorio en GPU de consumo: el 9B en `PQ2_0` ocupa 2,42 GB y cabe en cualquier GPU de 8 GB o incluso en CPU, lo que permite asistencia local con privacidad de datos y sin red.
- Extraccion estructurada de informacion: el modelo respeta personas personalizadas de tipo extractor JSON, adecuado para transformar documentos o respuestas de API en objetos validos con llamada a funcion.
- Analisis de imagenes y documentos tecnicos: con el proyector de vision `mmproj` se pueden responder preguntas sobre capturas de interfaz, diagramas o fotografias enviando imagen y texto, integrable en flujos de soporte o triaje.
- Automatizacion de mantenimiento de repositorios: con `git` y `test` como herramientas puede proponer parches, ejecutar la bateria de pruebas y relanzar bucles de correccion mientras el proceso cabe en una GPU pequena.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los `eval_receipts/*.json` y las sumas `SHA256SUMS` se publicaran al completar la certificacion `hanzo-gate`.

## Requisitos de hardware
- 9B `PQ2_0` (2,42 GB de pesos): inferencia en GPU de consumo de 4 GB o mas; `PQ2_0` es la ruta SIMD/CUDA `dp4a`/ROCm/Metal mas rapida. Con `mmproj` `Q8_0` hay que anadir unos 0,62 GB.
- 9B con `MTP` (`PQ2_0-MTP-Q8_0`, 2,68 GB) o con borrador `DFlash2` (1,57 GB adicionales): requiere aproximadamente 4,2 GB solo de pesos; recomendable GPU de 8 GB o superior.
- 4B `PQ2_0` (1,15 GB) y `PTQ1_0` (950 MB): apto para portatil, movil y GPU integrada.
- 2B `PQ2_0` (517 MB) y `PTQ1_0` (429 MB): CPU y edge; se ejecuta con `llama-server -ngl 0`.
- GPU recomendadas: H100 o A100 para lotes grandes y despliegues en servidor; RTX 4090 para 9B con decodificacion especulativa y varias sesiones concurrentes; cualquier GPU de 8 GB sirve para uso individual.
- Opciones de despliegue: `hanzo-engine` (CUDA, Metal, ROCm, Vulkan y CPU), `llama.cpp` (tipo `Q2_0` en b11556 o posterior), `mlx-lm` en Apple Silicon y servidor compatible con OpenAI en `http://127.0.0.1:36900/v1`.
- Latencia y throughput: no disponibles (no se publican mediciones en la model card).

## Comparativa con modelos similares
No se dispone de datos publicados de otros modelos ternarios comparables en la informacion proporcionada; los unicos datos numericos son las especificaciones del propio Zen 6 Nano.

| Modelo | Parametros | Contexto | Cuantizacion minima | Licencia | Datos de contexto/rendimiento |
|---|---|---|---|---|---|
| Zen 6 Nano 9B | 1.881.825.088 | No disponible | Ternaria nativa 1,75 bpw (PTQ1_0) | Apache 2.0 | Multimodal, agentico, MCP |
| Zen 6 Nano 4B | No disponible | No disponible | Ternaria 1,75 bpw | Apache 2.0 | Tier portatil/movil/NPC |
| Zen 6 Nano 2B | No disponible | No disponible | Ternaria 1,75 bpw (429 MB) | Apache 2.0 | Tier CPU/CI |

## Limitaciones y advertencias
- Estado de lanzamiento: pre-lanzamiento y pendiente de la certificacion completa 12/12 de `hanzo-gate`; no hay benchmarks publicos ni sumas de verificacion publicadas, por lo que la calidad no es verificable aun.
- Al ser un modelo de 1.900 millones de parametros activos en ternario, es previsible un margen inferior al de modelos densos de decenas de miles de millones en razonamiento complejo, matematicas y generacion de codigo; no hay datos que lo digan lo contrario.
- Riesgo de alucinacion: no se documentan tasas de calibracion ni de alucinacion; en entornos agenticos conviene validar las llamadas a herramientas antes de ejecutar acciones destructivas.
- Idiomas soportados no disponibles; la calidad en castellano u otros idiomas distintos del ingles no esta documentada.
- Longitud de contexto no disponible; no es recomendable para tareas que dependan de ventanas de contexto muy largas.
- La cuantizacion ternaria extrema (`PTQ1_0`, `PQ2_0`) empeora la precision frente a las versiones BF16/`Q8_0`/`Q4_0`; la model card asume este compromiso de forma explicita.
- Licencia Apache 2.0: permite uso comercial, pero hay que conservar `LICENSE` y `NOTICE` y atender a las obligaciones de atribucion.
- La identidad nativa y el respeto a personas personalizadas no eximen de revisar el contenido generado en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hanzoai/zen6-nano
- Hanzo AI: https://hanzo.ai
- Zen LM: https://zenlm.org
- Zoo Labs Foundation: https://zoo.ngo
- Repositorio del motor Hanzo: https://github.com/hanzoai/engine
- No se han encontrado otros enlaces (paper, blog, demo) en la informacion proporcionada.
