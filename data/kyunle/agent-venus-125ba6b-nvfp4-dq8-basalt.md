# kyunle/Agent-Venus-125BA6B-NVFP4-DQ8-basalt

## Resumen

Agent-Venus-125BA6B-NVFP4-DQ8-basalt es un pack cuantizado del modelo Agent-Venus-125BA6B, un modelo MoE multimodal (image-text-to-text) especializado en tareas de agente: uso de herramientas, operación de terminal, navegación web y control de escritorio. Lo publica el usuario `kyunle` en Hugging Face y deriva de un fine-tune de Qwen/Qwen3.8-Flash-Next realizado por Venus Team (Ant Group) bajo licencia qwen-community-1.0.

El pack reduce los aproximadamente 360 GB en BF16 del checkpoint original (163 shards) a 132,4 GB mediante cuantización NVFP4 de los 512 expertos enrutados en 48 capas, Q8_0 para proyecciones densas/compartidas y tablas PLE/ngram, y un caché KV en int8 al servir. Incluye un drafter MTP embebido (tomado de los tensores `mtp.*` del propio checkpoint) para decodificación especulativa, así como la torre de visión y el `mmproj`.

Su relevancia práctica es que permite desplegar un modelo de agentes de gran tamaño y contexto muy largo (270.000 tokens configurados en el perfil de servicio) en un formato optimizado para el motor `basalt`, sin necesidad de infraestructura para el checkpoint BF16 completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) con expertos enrutados NVFP4, proyecciones densas/compartidas Q8_0, torre de visión y hyper-connection hc8; drafter MTP embebido |
| Parámetros totales | Nombre del modelo: 125B; 512 expertos enrutados en 48 capas (no se detalla el número exacto de parámetros activos) |
| Parámetros activos | no disponible |
| Longitud de contexto | 270.000 tokens (máximo configurado en el perfil `agent-venus-125ba6b`, servido con KV int8) |
| Tipos de cuantización | NVFP4 (expertos enrutados, type id 40), Q8_0 (proyecciones densas/compartidas y tabla PLE/ngram), KV cache int8, BF16 en el modelo base |
| Idiomas soportados | en, zh; ar probablemente por tag `arxiv:2612.39625`; lista completa no disponible |
| Licencia | qwen-community-1.0 (licencia "other") |
| Formato de pesos | Pack propietario `.basalt` (132.367.774.181 bytes, 18 secciones, MD5 `9aefed51c9f1f56a06d9a06fa84b2844`); el modelo base usa 163 shards BF16 (safetensors), no se publican GGUF alternativos en esta ficha |

## Arquitectura y entrenamiento

La base Agent-Venus-125BA6B es un fine-tune de Qwen/Qwen3.8-Flash-Next elaborado por Venus Team (Ant Group), con enfoque declarado en la frontera capacidad–seguridad para inteligencia agéntica eficiente (título del informe técnico: *Advancing the Capability–Safety Frontier in Efficient Agentic Intelligence*). La arquitectura es de mezcla de expertos (MoE) con 512 expertos repartidos en 48 capas, sección de hyper-connection `hc8`, torre de visión (mmproj) y un drafter MTP (multi-token prediction) para decodificación especulativa. El checkpoint original incluye 31 tensores `mtp.*` en secciones `mtp/dense`, `mtp/experts` y `mtp/draft_vocab`, de los que se ha extraído el drafter sin fallback de otra familia.

La conversión a este pack la realizó el utilidad `/src/tools/convert/convert.py` de la imagen `sha256:561b2033e90c0bd2b48cfa83a75d95fdfb0f7a63bc4f7bd653b8d4ba3c9a0a9b` (commit del motor `79343af6c4768ec596b8b1e9ecb561ed2cbafd78`), con seis procesos de conversión en paralelo y un tiempo de 2.273,4 s. Se corrigió un campo del checkpoint: `vision_config.model_type` pasó de `qwen4_exp` a `qwen4_exp_vision`. La distribución por secciones del pack es: 63,282 GiB de expertos NVFP4, 56,235 GiB de sección GGUF, 1,432 GiB de proyecciones densas Q8_0, 0,845 GiB de torre de visión + mmproj (0,664 GiB de hyper-connection hc8) y 137 claves de tabla PLE/ngram a Q8_0 (~170 B por fila). No se informa sobre el corpus de entrenamiento (número de tokens, composición, RLHF/DPO) ni sobre métodos de alineación detallados.

## Capacidades

- Generación de texto multimando: pipeline `image-text-to-text`, con torre de visión para entrada de imágenes.
- Uso de herramientas y seguimiento de instrucciones de agente: los benchmarks de vendor cubren MCP-Atlas (89,8), Toolathlon-Verified (77,5), AutomationBench (63,7), SkillsBench (73,2) y Skill-Use (76,3).
- Operación de terminal y ficheros: Terminal-Bench 2.1 (88,8), Workspace-Bench-Lite (71,7) y TUA-Bench (69,5), con resultados más bajos en Terminal-Bench 4.1 (34,3) y ALE-CLI (34,9).
- Navegación web y búsqueda: WebArena-Verified (67,2), VisBrowse (74,6), SaaS-Bench (81,5), BrowseComp-V³ (60,0) y MMSearch-Plus (65,2).
- Control de escritorio: OSWorld-Verified (85,9), OSWorld 2.1 (70,4) y WeaveBench (83,6).
- Modo de razonamiento con esfuerzo configurable: recomendación de `reasoning effort xhigh` por defecto y un límite `thinking-loop-tokens` de 1024 en el perfil de servicio.
- Decodificación especulativa integrada mediante el drafter MTP embebido.
- Soporte multilingüe declarado: inglés y chino en la model card y en los tags (el tag `ar` aparece en la lista de idiomas de la ficha HF, pero no hay detalle de cobertura).
- Capacidad multimodal de imagen en el pack mediante el mmproj (0,845 GiB), sujeta a la configuración `vision dynamic` del perfil.

## Casos de uso

- Agentes de automatización con herramientas MCP: el modelo obtiene 89,8 en MCP-Atlas y 77,5 en Toolathlon-Verified, por lo que es adecuado para orquestar llamaadas a herramientas encadenadas con un presupuesto de contexto de 270.000 tokens que permite mantener el historial completo de la sesión.
- Automatización de terminal y administración de sistemas: Terminal-Bench 2.1 de 88,8 y TUA-Bench de 69,5 indican buen desempeño en tareas de shell y gestión de ficheros; se integraría en flujos de operación tipo DevOps mediante el perfil de servicio `agent-venus-125ba6b` con gramática desactivada.
- Navegación web asistida y extracción de datos: WebArena-Verified (67,2) y BrowseComp-V³ (60,0) con búsqueda web; se usaría como backend de agentes que navegan y resumen resultados, apoyándose en el modo de visión para páginas con contenido gráfico (VisBrowse 74,6).
- Control de escritorio y automatización de GUI: OSWorld-Verified (85,9) y WeaveBench (83,6) lo sitúan como candidato para tareas de clic/teclado en entornos sandbox, con `max-running 4` y dos slots de caché de conversación en el perfil de referencia.
- Análisis de hojas de cálculo y documentos: SpreadsheetBench 2 (31,2) y Workspace-Bench-Lite (71,7) permiten emplearlo en asistentes de oficina que manipulan ficheros ofimáticos, aunque con rendimiento limitado en SpreadsheetBench 2.
- Asistente multimodal industrial con entrada de imágenes: el pack incluye torre de visión (0,845 GiB) y permite procesar imagen + texto; por ejemplo, revisión de capturas de pantalla o documentación técnica con salida estructurada en inglés o chino.
- Atención al cliente multi-turno con contexto muy largo: los 270.000 tokens de ventana permiten mantener conversaciones y estado del pedido sin truncar; el drafter MTP reduce la latencia de generación al servir con `resident-experts true`.

## Benchmarks y rendimiento

Datos publicados por el fabricante para el modelo base en BF16; **no** han sido replicados de forma independiente sobre este pack cuantizado.

| Categoría | Benchmark | Agent-Venus-125BA6B |
|---|---|---:|
| Uso de herramientas y habilidades | MCP-Atlas | 89,8 |
| Uso de herramientas y habilidades | Toolathlon-Verified | 77,5 |
| Uso de herramientas y habilidades | AutomationBench | 63,7 |
| Uso de herramientas y habilidades | GAIA2 | 64,1 |
| Uso de herramientas y habilidades | SkillsBench | 73,2 |
| Uso de herramientas y habilidades | Skill-Use | 76,3 |
| Terminal y ficheros | Terminal-Bench 2.1 | 88,8 |
| Terminal y ficheros | Terminal-Bench 4.1 | 34,3 |
| Terminal y ficheros | TUA-Bench | 69,5 |
| Terminal y ficheros | ALE-CLI | 34,9 |
| Terminal y ficheros | SpreadsheetBench 2 | 31,2 |
| Terminal y ficheros | Workspace-Bench-Lite | 71,7 |
| Navegador y búsqueda web | SaaS-Bench | 81,5 |
| Navegador y búsqueda web | WebArena-Verified | 67,2 |
| Navegador y búsqueda web | VisBrowse | 74,6 |
| Navegador y búsqueda web | BrowseComp-V³ | 60,0 |
| Navegador y búsqueda web | MMSearch-Plus | 65,2 |
| Uso de ordenador | OSWorld-Verified | 85,9 |
| Uso de ordenador | OSWorld 2.1 | 70,4 |
| Uso de ordenador | WeaveBench | 83,6 |
| **Media de capacidades** | **20 benchmarks** | **68,2** |

Datos adicionales de vendor: seguridad conductual 85,6 (media de 10 benchmarks) y cumplimiento de OR-Bench-AA 39,7.

## Requisitos de hardware

- Huella esperada: unos 124 GiB para pesos + caché KV int8, según el autor del pack; no ha sido medida.
- Tamaño en disco del pack: 132,4 GB (132.367.774.181 bytes, 18 secciones; 63,282 GiB solo de expertos NVFP4).
- VRAM para 4 ejecuciones concurrentes (`max-running 4` en el perfil de referencia): por encima de 124 GiB de pesos, no cabe en GPU de consumo; requiere nodos multi-GPU o servidores con memoria unificada. No hay cifras oficiales de VRAM por GPU.
- GPU recomendadas: no disponibles explícitamente en la información proporcionada; por la naturaleza NVFP4 y el tamaño, el perfil apunta a GPU servidor (H100/B200 o similares); el modelo no cabe en RTX 4090 ni en GPUs de consumo.
- Opciones de despliegue: motor `basalt` con el perfil `agent-venus-125ba6b` (kv int8, kv-pool full, max-context 270000, max-running 4, conversation-cache-slots 2, grammar off, vision dynamic, resident-experts true, thinking-loop-tokens 1024). No se enuncia soporte para vLLM, llama.cpp, Ollama o TGI en esta ficha.
- Latencia y throughput estimados: no disponibles; el drafter MTP embebido está pensado para decodificación especulativa y reducir latencia, pero no se reportan cifras.
- Muestreo recomendado: `temperature=1.0`, `top_p=0.95`, `top_k=20`, razonamiento xhigh por defecto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento de referencia |
|---|---|---|---|---|---|
| Agent-Venus-125BA6B-NVFP4-DQ8-basalt (este pack) | 125B (MoE, 512 expertos × 48 capas) | 270.000 tokens (servido) | qwen-community-1.0 | Pack .basalt, NVFP4 + Q8_0 | Media 20 benchmarks: 68,2 (vendor, BF16 base) |
| inclusionAI/Agent-Venus-125BA6B (base) | 125B (MoE) | no disponible | qwen-community-1.0 | 163 shards BF16 (~360 GB) | Idénticos (es el origen) |
| Qwen/Qwen3.8-Flash-Next (base del fine-tune) | no disponible | no disponible | no disponible | safetensors | no disponible |

No se proporcionan benchmarks de modelos rivales de la misma categoría en la información; la comparación con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- El pack no tiene mediciones propias de calidad: no se han medido PPL ni KLD, y el autor indica explícitamente que no reclama ninguna cifra de delta de calidad frente al BF16.
- Todos los benchmarks son números publicados por el fabricante para el modelo base en BF16 y no han sido replicados de forma independiente sobre esta cuantización.
- El perfil de servicio desactiva la gramática (`grammar off`), lo que en producción implica ausencia de restricciones estructurales en la salida.
- Licencia `qwen-community-1.0` (tipo «other»): hay que revisar los términos concretos antes de uso comercial; no se incluye el texto de la licencia en la información disponible salvo la referencia al fichero `LICENSE` del repositorio.
- La memoria esperada (~124 GiB) no ha sido medida, por lo que el dimensionamiento real de despliegue requiere validación.
- Riesgo de alucinación: no se publican tasas de alucinación ni evaluaciones de fidelidad; los resultados intermedios en Terminal-Bench 4.1 (34,3), ALE-CLI (34,9) y SpreadsheetBench 2 (31,2) sugieren que los flujos de terminal y ofimática son menos fiables.
- Cobertura idiomática limitada a inglés y chino según la model card; el tag `ar` aparece en la ficha pero no hay más datos.
- Sesgos conocidos: no se han documentado en la información proporcionada.
- Formato propietario `.basalt`: la dependencia del motor `basalt` y del commit de conversión `79343af6c4768ec596b8b1e9ecb561ed2cbafd78` limita la portabilidad a otros frameworks de servicio.

## Enlaces

- Hugging Face (este pack): https://huggingface.co/kyunle/Agent-Venus-125BA6B-NVFP4-DQ8-basalt
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Modelo base del fine-tune: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Informe técnico: https://arxiv.org/abs/2612.39625
- Documentación de benchmarks: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
