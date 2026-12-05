# AI-conn/GLM-4.7-Flash-Uncensored-HauhauCS-Balanced

## Resumen

GLM-4.7-Flash-Uncensored-HauhauCS-Balanced es una distribucion en formato GGUF del modelo base GLM-4.7-Flash de Zhipu AI (zai-org), publicada por el usuario AI-conn como fork operativo del trabajo de desensurabilizado de HauhauCS. El modelo base es una arquitectura Mixture of Experts (MoE) de aproximadamente 29.940 millones de parametros totales con unos 3.000 millones de parametros activos por token, lo que lo situa en la categoria de MoE eficientes para inferencia en hardware de consumo.

Este fork no modifica los pesos respecto al trabajo original de HauhauCS; su proposito declarado es servir como copia inmutable para una flota de despliegue y documentar correcciones operativas criticas para Ollama. El modelo se distribuye bajo licencia MIT, con etiquetas que indican compatibilidad con endpoints y uso conversacional.

La relevancia practica del artefacto reside en dos factores: por un lado, la eficiencia teorica de un MoE de 30B totales y 3B activos, que permite velocidades de decodificacion propias de un modelo denso de 3B; por otro, las notas de despliegue incluidas, que documentan un fallo de mapeo de arquitectura en versiones antiguas de Ollama y una trampa de contexto por defecto de 202.752 tokens que degrada severamente el rendimiento si no se ajusta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), declarada como `deepseek2` con convenciones MLA en el GGUF; familia `glm4moelite` |
| Parametros totales | 29.943.393.920 (~29,94B) |
| Parametros activos | ~3B (segun la model card) |
| Longitud de contexto | 202.752 tokens por defecto; recomendado 32.768 en tarjetas de 20 GB |
| Tipos de cuantizacion | GGUF, incluye Q4_K_M (16,89 GiB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 134,5 GB con multiples cuantizaciones) |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash emplea una arquitectura transformer con mezcla de expertos (MoE), con 29,94 mil millones de parametros totales y aproximadamente 3 mil millones activos por token. El GGUF de este fork declara explicitamente la arquitectura `deepseek2` y utiliza convenciones de atencion MLA (Multi-head Latent Attention), lo que condiciona como los motores de inferencia deben cargar y enrutar los expertos. La familia interna de Ollama para estos pesos es `glm4moelite`, y su correcto mapeo a la ruta MoE operativa de DeepSeek2 es determinante para el rendimiento.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base utilizo RLHF, DPO u otras tecnicas de alineacion, ya que la model card del fork no los detalla. El proceso de desensurabilizado aplicado por HauhauCS tampoco esta documentado en la informacion proporcionada: no se especifica si se realizo mediante fine-tuning, abliteration u otra tecnica. La innovacion tecnica mas relevante documentada en este artefacto no es de modelado sino de despliegue: la traduccion en carga de `glm4moelite` a convenciones `deepseek2` (MLA) que Ollama introduce a partir de la version 0.32.1.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational` del repositorio.
- Razonamiento y generacion de codigo heredados del modelo base GLM-4.7-Flash (no se detallan capacidades especificas en la model card).
- Ejecucion como MoE con ~3B parametros activos, lo que permite velocidades de decodificacion propias de un modelo denso pequeno.
- Soporte de contexto largo de hasta 202.752 tokens, aunque con degradacion severa de rendimiento a contexto completo.
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- Despliegue nativo en Ollama mediante `ollama pull` desde Hugging Face.
- Modo sin censura (uncensored): se eliminan o atenuan los rechazos del modelo base, segun la etiqueta del repositorio.
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en GPU de consumo de 20 GB: con la cuantizacion Q4_K_M (16,89 GiB) el modelo cabe completamente en VRAM en una RX 7900 XT con unos 3 GiB libres para cache KV y computo, siempre que se ajuste el contexto a 32.768 tokens.
- Generacion conversacional sin filtros: para aplicaciones de escritura creativa, roleplay o investigacion sobre comportamiento de modelos sin alineacion, donde los rechazos del modelo base resultan un obstaculo.
- Prototipado de agentes conversacionales: la ventana de contexto de 202.752 tokens permite mantener historiales muy largos, aunque en produccion conviene limitarla a 32K para evitar la caida de decodificacion a ~10 tok/s.
- Servicio de inferencia autoalojado con Ollama: el modelo se integra con un unico comando de pull y un Modelfile incluido en el repositorio (`Modelfile.glm-4.7-flash-prime`) que fija `num_ctx 32768` y `num_batch 2048`.
- Evaluacion comparativa de eficiencia MoE: sirve como banco de pruebas para medir el impacto del mapeo de arquitectura en Ollama (13,7 tok/s antes de 0.32.1 frente a 77,8 tok/s despues en la misma maquina).
- Procesamiento de prompts largos en lote: con `num_batch 2048` un prompt de 25K tokens se prellena en 33 s frente a 665 s con el batch por defecto, lo que lo hace viable para tareas de resumen o extraccion sobre documentos extensos.
- Base para experimentos de desensurabilizado: al ser un fork con licencia MIT y pesos GGUF, permite reproducir y comparar el comportamiento del modelo base frente a la variante sin censura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos numericos publicados son mediciones de throughput de inferencia:

| Metrica | Entorno | Valor |
|---|---|---|
| Decodificacion (Ollama < 0.32.1) | RX 7900 XT, Q4_K_M | ~13,7 tok/s |
| Decodificacion (Ollama 0.32.1, tras upgrade desde 0.24.0) | RX 7900 XT, Q4_K_M | 77,8 tok/s |
| Decodificacion a ~43K contexto | RX 7900 XT, Q4_K_M | ~35 tok/s |
| Decodificacion a contexto completo (202.752) | RX 7900 XT, Q4_K_M | ~10 tok/s |
| Prefill de prompt de 25K tokens, batch por defecto | RX 7900 XT | 665 s |
| Prefill de prompt de 25K tokens, `num_batch 2048` | RX 7900 XT | 33 s |
| Referencia: Qwen3-Coder-30B (3B activos) | Misma maquina, mismo Ollama | ~56,7 tok/s |
| Decodificacion reportada por terceros (mediados de 2026) | Ollama | ~53-57 tok/s |

## Requisitos de hardware

- VRAM para Q4_K_M: 16,89 GiB de pesos; con contexto de 32.768 tokens caben en una GPU de 20 GB dejando ~3 GiB para cache KV y computo.
- GPU recomendadas: RX 7900 XT (19,98 GiB, configuracion medida), RTX 4090 (24 GB), A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo de 20 GB o mas con la cuantizacion Q4_K_M. No se recomienda en tarjetas de 16 GB con contexto util.
- No ejecutar con el contexto por defecto de 202.752 tokens en una tarjeta de 20 GB: provoca prellenados de ~51 s y decodificacion de ~10 tok/s.
- Opciones de despliegue: Ollama >= 0.32.1 (obligatorio para el mapeo correcto de arquitectura). No se documentan otras opciones como vLLM, llama.cpp directo o TGI en la informacion proporcionada.
- Ajuste minimo del Modelfile: `PARAMETER num_ctx 32768` y `PARAMETER num_batch 2048`. El repositorio incluye `Modelfile.glm-4.7-flash-prime` listo para usar.
- Criterio de aceptacion de la flota de referencia: decodificacion >= 45 tok/s y `ollama ps` mostrando 100% GPU.
- En AMD, verificar que `ollama ps` no muestre split CPU/GPU: el issue ollama/ollama#14045 documenta una doble enumeracion del dispositivo por Vulkan en una Radeon 7900 XTX que infla el grafo de computo en CPU.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Throughput medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Uncensored-HauhauCS-Balanced (este fork) | 29,94B / ~3B | 202.752 (recomendado 32.768) | 77,8 tok/s (Ollama 0.32.1, RX 7900 XT) | MIT | GGUF en HF |
| Qwen3-Coder-30B | 30B / ~3B | no disponible | ~56,7 tok/s (misma maquina) | no disponible | no disponible |
| GLM-4.7-Flash (base, zai-org) | 29,94B / ~3B | no disponible | no disponible | no disponible | HF |

La comparativa se limita a los datos presentes en la informacion proporcionada; no se dispone de cifras de calidad ni de contexto de los modelos alternativos.

## Limitaciones y advertencias

- El proceso de desensurabilizado elimina o reduce los rechazos del modelo base, lo que puede producir contenido inapropiado, ofensivo o danino sin filtro; no es apto para aplicaciones orientadas al publico sin moderacion externa.
- No se documentan los sesgos del modelo base ni los introducidos por el fine-tuning de desensurabilizado.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de veracidad en la informacion disponible.
- Idiomas soportados no disponibles; no se garantiza calidad fuera del ingles o chino sin evaluacion previa.
- El contexto por defecto de 202.752 tokens degrada la decodificacion a ~10 tok/s y provoca prellenados de ~51 s; es imprescindible limitarlo en produccion.
- Requiere Ollama >= 0.32.1: en versiones anteriores el modelo se ejecuta como denso a ~13,7 tok/s por un mapeo incorrecto de la arquitectura MoE.
- El prellenado con el batch por defecto es 20 veces mas lento (665 s frente a 33 s para 25K tokens); hay que fijar `num_batch 2048`.
- En GPUs AMD, verificar la enumeracion de dispositivos por Vulkan antes de atribuir problemas de rendimiento al modelo (issue ollama/ollama#14045, abierto a fecha 2026-10-11).
- Este fork no es el modelo original: los creditos del desensurabilizado corresponden a HauhauCS y los del modelo base a Zhipu AI; la licencia MIT se hereda del repositorio fuente.
- El repositorio tiene 276 descargas y 0 likes, lo que indica validacion comunitaria muy limitada.
- No se documentan capacidades de tool calling, agentes o vision; no asumirlas en produccion sin verificar.

## Enlaces

- Repositorio del fork: https://huggingface.co/AI-conn/GLM-4.7-Flash-Uncensored-HauhauCS-Balanced
- Repositorio original de HauhauCS: https://huggingface.co/HauhauCS/GLM-4.7-Flash-Uncensored-HauhauCS-Balanced
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Issue de Ollama sobre enumeracion de GPU en AMD: https://github.com/ollama/ollama/issues/14045
