# matpatz/advent

## Resumen

Advent es un ensemble de pesos orientado al renombrado automático de variables locales en código Luau/Lua decompilado, ofuscado, minificado o embellecido. Lo desarrolla matpatz y se publica en Hugging Face con licencia MIT. No es un modelo generativo de lenguaje: es un clasificador de nombres de variable basado en bolsas de contexto con hashing, diseñado para funcionar de forma offline y local, sin depender de APIs ni de un LLM externo.

El conjunto combina tres modelos: dos orientados a código estilo Roblox (`context-bag-v2-mv-xl` y `context-bag-v2-mv-md`) y uno de dominio general para Lua/Luau (`context-bag-general-md`). La suma de parámetros del ensemble base es de 66,14 millones, mientras que cada modelo individual ronda entre 24,7 y 41,4 millones. El repositorio pesa 0,8 GB e incluye los pesos en Safetensors junto con archivos `config.json` y `training_summary.json`.

Su relevancia práctica reside en atacar una tarea concreta de ingeniería inversa y anonimización de código: reconstruir nombres legibles de variables locales a partir de código sin información de símbolos. Los resultados publicados alcanzan un 43,38% de coincidencia exacta top-1 en el conjunto de test retenido del dominio Roblox (378 archivos, 32.691 bindings) y un 21,02% en el proxy general de Luau, con el 100% de los archivos manteniendo validez sintáctica tras la reescritura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ContextBagRenamer: EmbeddingBag con modo mean, LayerNorm, MLP residual con GELU y capa lineal de salida (20.000 etiquetas) |
| Parametros totales | 66.142.560 en el ensemble base (41.403.808 en `context-bag-v2-mv-xl`, 24.738.752 en `context-bag-v2-mv-md`); 24.738.752 en `context-bag-general-md` |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de bolsa de contexto, no transformer con ventana de tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en precisión original; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponible (el modelo opera sobre código Lua/Luau, no sobre lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | Safetensors (9 tensores por archivo) y `best.pt` en formato PyTorch legacy |

## Arquitectura y entrenamiento

Advent no emplea una arquitectura transformer. Cada modelo es un `ContextBagRenamer` compuesto por una capa `EmbeddingBag` con 262.144 buckets (`xl`) o 196.608 (`md`) y dimensión de embedding 128 o 96 respectivamente, con tres vistas o representaciones concatenadas (`LayerNorm` sobre `dim × 3`). A continuación aplica un MLP residual (`Linear` → `LayerNorm` → `GELU` → `Dropout`) y una capa lineal final que proyecta a 20.000 etiquetas de nombres de variable. La dimensión oculta es de 384 en el modelo `xl` y 288 en los modelos `md`.

El modelo base se entrenó sobre código estilo Roblox, con validación exacta del 42,76% para `context-bag-v2-mv-xl` y del 42,17% para `context-bag-v2-mv-md`. El modelo de dominio general se entrenó sobre 16.830 archivos `lua-github` con licencia permisiva, que contienen 837.974 bindings, durante 3 épocas; obtiene un 21,02% de coincidencia exacta top-1 en un proxy general retenido de 475 archivos. El CLI enruta automáticamente entre dominios según la densidad de marcadores de Roblox en el archivo: con 3 o más marcadores usa el peso 0,60/0,40 del ensemble base; en archivos Lua/Luau generales usa peso 0,90 para el modelo general, 0,06 para `xl` y 0,04 para `md`.

## Capacidades

- Renombrado de variables locales en código Luau/Lua decompilado, ofuscado, minificado o embellecido.
- Clasificación multi-vista con 20.000 nombres candidatos predefinidos en el vocabulario de etiquetas.
- Enrutado automático por dominio (Roblox versus Lua/Luau general) con opción de sobrescritura manual mediante `--ensemble-domain`.
- Modo raw con preferencia por nombres completos y control de prefijado por ámbito, configurable con `--min-confidence` y `--no-prefer-full-names`.
- Validación sintáctica de la reescritura: el 100% de los archivos del conjunto de test se mantienen parse-valid (378/378).
- No soporta tool calling, agentes, multimodalidad ni razonamiento en lenguaje natural: es un modelo especializado de clasificación.

## Casos de uso

- Desofuscación de scripts de Roblox: el ensemble base, entrenado sobre código con marcadores de Roblox, renombra variables locales de scripts minificados y produce salida parse-valid para su posterior análisis manual o automático.
- Análisis de seguridad de código Lua de terceros: al reescribir nombres ofuscados con etiquetas legibles, facilita la revisión de lógica maliciosa o de plugins sin documentación.
- Reconstrucción de fuentes decompiladas: en pipelines de ingeniería inversa, el modelo asigna nombres a variables locales usando el contexto del archivo, reduciendo el trabajo manual en salidas tipo Luau decompiler.
- Migración y auditoría de código legacy: sobre repositorios `lua-github`, el modelo general (`context-bag-general-md`) puede aplicarse en lote para mejorar la legibilidad de variables en archivos sin nombres descriptivos.
- Pipelines de normalización en CI: el CLI puede integrarse en un paso previo a herramientas de análisis estático o formateadores, garantizando salida parse-valid y control configurable de ámbitos.
- Limpieza de corpus para entrenamiento: el modelo permite anonimizar de forma consistente variables locales antes de publicar datasets de código Lua/Luau.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| Test retenido Roblox (378 archivos / 32.691 bindings) | Top-1 exacto raw | 43,38% |
| Test retenido Roblox | Top-1 insensible a mayúsculas | 45,31% |
| Test retenido Roblox | Exacto tras reescritura completa validada | 42,60% |
| Test retenido Roblox | Reescritura insensible a mayúsculas | 44,49% |
| Test retenido Roblox | Porcentaje de bindings renombrados | 94,06% |
| Test retenido Roblox | Archivos parse-valid | 378/378 (100%) |
| Proxy general Luau (475 archivos / 16.711 bindings) | Top-1 exacto raw, modelo general | 21,02% |
| Proxy general Luau | Top-1 exacto raw, ensemble base | 6,95% |
| Proxy general Luau | Exacto end-to-end modo nombre completo | 2.533/16.714 (15,15%) |
| Proxy general Luau | Archivos parse-valid | 475/475 (100%) |
| Validación Roblox por modelo | `context-bag-v2-mv-xl` | 42,76% exacto |
| Validación Roblox por modelo | `context-bag-v2-mv-md` | 42,17% exacto |

Los resultados del proxy general son proxy local, no el benchmark oficial Luaudit.

## Requisitos de hardware

- VRAM estimada: cada archivo Safetensors ocupa 165,6 MB (`context-bag-v2-mv-xl`) o 99,0 MB (`context-bag-v2-mv-md` y `context-bag-general-md`). En FP16/FP32 no se documenta una estimación oficial; por el tamaño de pesos, cabe holgadamente en cualquier GPU con 1-2 GB libres o incluso en CPU.
- GPU recomendadas: no se documentan recomendaciones específicas; por tamaño, cualquier GPU consumer (GTX 16xx, RTX 30xx, RTX 40xx) es suficiente, y el modelo está pensado para ejecución local y offline.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: ejecución directa con PyTorch y `safetensors.torch.load_file` (cargador documentado en la model card), y el CLI `advent` del repositorio GitHub para tokenización, hashing de características, validación e inferencia end-to-end. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la documentación del modelo.

## Comparativa con modelos similares

No se han publicado modelos comparables en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Tarea |
|---|---|---|---|---|---|
| Advent `context-bag-v2-mv-xl` | 41,40 M | No aplica (bolsa de contexto) | MIT | Hugging Face | Renombrado Luau/Lua |
| Advent `context-bag-v2-mv-md` | 24,74 M | No aplica | MIT | Hugging Face | Renombrado Luau/Lua |
| Advent `context-bag-general-md` | 24,74 M | No aplica | MIT | Hugging Face | Renombrado Luau/Lua general |
| Alternativas externas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un LLM ni un transformer: no genera texto libre, no soporta tool calling, agentes ni razonamiento multietapa. Cualquier expectativa de uso como asistente de código general es incorrecta.
- La precisión exacta top-1 es moderada: 43,38% en dominio Roblox y 21,02% en dominio general. El renombrado es heurístico y puede asignar nombres semánticamente plausibles pero incorrectos.
- Los resultados del dominio general son proxies locales, no el benchmark oficial Luaudit; no deben presentarse como medidas validadas externamente.
- El vocabulario de etiquetas está fijado en 20.000 nombres; no puede proponer identificadores fuera de ese conjunto.
- El enrutado automático depende de la detección de marcadores de Roblox (umbral de 3). En archivos mixtos o con marcadores atípicos la selección de ensemble puede ser subóptima; conviene sobreescribir con `--ensemble-domain`.
- La reescritura mantiene la validez sintáctica, pero no garantiza preservación semántica: los nombres asignados pueden ocultar errores de análisis estático si se confía en ellos sin revisión.
- No se documentan sesgos, idiomas naturales soportados ni limitaciones de contexto porque el modelo no opera sobre lenguaje natural; no hay advertencias de licencia comercial más allá del MIT, que permite uso comercial con atribución.
- El repositorio y el modelo tienen fecha de creación en diciembre de 2026 y no se ha publicado un proceso de revisión externo; el código Python de carga debe auditarte antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matpatz/advent
- Repositorio GitHub (código, parser y CLI): https://github.com/matpatz/advent
- Otros enlaces: no disponibles en la informacion proporcionada.
