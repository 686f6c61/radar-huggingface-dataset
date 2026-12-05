# catplusplus/Qwen3.8-Flash-Next-uncensored-NVFP4-mixed

## Resumen

Qwen3.8-Flash-Next-uncensored-NVFP4-mixed es una cuantizacion mixta de un modelo de lenguaje multimodal de gran escala derivado de la familia Qwen3.8-Flash-Next, desarrollada por el usuario catplusplus. Se trata de un checkpoint de 172 GB que combina pesos NVFP4 para los expertos enrutados, MXFP8 para las proyecciones activas y anclas BF16, disenado especificamente para ejecutarse en hardware de memoria unificada de un solo nodo (NVIDIA Thor sm_110 / GB10) en lugar de clusters de centro de datos. El modelo base es la variante abliterated (sin alineacion de seguridad) de mazinb, a su vez derivada de orcarouter/Qwen3.8-Flash-Next-Uncensored.

La arquitectura es un transformer hibrido MoE con 48 capas, dimension oculta 2560, 512 expertos enrutados con top-10 activos por token mas un experto compartido, atencion lineal con dinamicas recurrentes tipo Gated Linear Attention (GLA) combinada con atencion softmax completa, torres de vision nativas y una tabla de embeddings n-gram PLE de 51 mil millones de elementos. El modelo resuelve el problema de servir un modelo de clase frontier en hardware de consumo profesional mediante una combinacion de cuantizacion selectiva y decodificacion especulativa personalizada (DSpark), pasando de unos 16,9 tok/s a mas de 41 tok/s.

La relevancia actual radica en que demuestra que un MoE hibrido de gran tamano puede ejecutarse como driver diario en un laboratorio domestico con memoria unificada, sin necesidad de racks de centro de datos. El autor publica todos los scripts de entrenamiento, cuantizacion, verificacion y servicio en el directorio `extra/` del repositorio para reproducibilidad completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion lineal GLA y softmax completa, vision nativa, clase `Qwen4ExpForConditionalGeneration` |
| Parametros totales | no disponible (repo de 188,3 GB; checkpoint citado de ~172 GB) |
| Parametros activos | top-10 de 512 expertos enrutados + experto compartido (numero total no disponible) |
| Longitud de contexto | hasta 73K+ tokens en sesiones de agente de codigo (maximo nativo no disponible) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), MXFP8 (proyecciones activas), BF16 (anclas); formatos OCP |
| Idiomas soportados | en, zh (entrenamiento declarado); el autor menciona rollouts EN/JP para el drafter |
| Licencia | qwen-community-1.0 (etiquetada como "other" en el campo license) |
| Formato de pesos | safetensors (cuantizacion mixta NVFP4/MXFP8/BF16), compatible con transformers, SGLang DSpark y vLLM |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que combina capas de atencion lineal con dinamicas recurrentes Gated Linear Attention (GLA) y capas de atencion softmax completa, con 48 capas y dimension oculta de 2560. La componente MoE consta de 512 expertos enrutados con top-10 activos por token mas un experto compartido, lo que permite una gran capacidad total con un coste de computo por token relativamente contenido. Incluye torres de vision nativas (pipeline image-text-to-text) y una tabla de embeddings n-gram PLE de 51 mil millones de elementos, que en el modelo original permanecia en BF16 ocupando unos 95 GB.

El trabajo de catplusplus se centra en la cuantizacion y el servicio, no en el entrenamiento del backbone. La innovacion principal es la cuantizacion mixta: los expertos enrutados se mantienen en NVFP4, las proyecciones activas de atencion lineal (`in_proj_qkv`, `in_proj_z`) se convierten a MXFP8 alineado con OCP para reducir ancho de banda de memoria, y se preservan anclas en BF16 con precision dinamica estilo Unsloth. Adicionalmente, el autor entrena un drafter especulativo DSpark propio: captura 2,09 millones de tokens de trayectorias reales de sesiones de agente de codigo (OpenCode, 16K-73K), chats EN/JP y rollouts multilingues desde las capas objetivo [1, 12, 23, 34, 45], aplica LoRA r=64 sobre contextos de 0-64K+ y ejecuta 2 epocas de QAT W8A8 MXFP8 STE sobre las 15 proyecciones MLP, dejando `fc`, `self_attn`, normas y cabezas Markov/confianza en BF16. El resultado es un drafter de 967,3 MB con zero quantization loss.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso, con modo de razonamiento (reasoning) y etiquetas think.
- Generacion de codigo y sesiones de agente de codigo de contexto largo (probado en sesiones de 16K-73K tokens).
- Comprension de imagen y texto (image-text-to-text) mediante torres de vision nativas.
- Soporte de tool calling y function calling, segun los tags y el pipeline declarado.
- Capacidades multilingues limitadas a ingles y chino en el modelo base; el drafter incluye rollouts EN/JP.
- Decodificacion especulativa mediante drafter DSpark acoplado, con aceleracion de throughput.
- Comportamiento sin filtros de rechazo (abliterated): responde a consultas sensibles sin guardarrailes de seguridad estandar.
- Compatibilidad de despliegue con SGLang DSpark y vLLM, ademas de transformers.

## Casos de uso

- Agente de codigo en local: el modelo puede mantener sesiones de 38K-73K tokens con un throughput de 26,84 tok/s en contexto largo sobre un solo Thor, adecuado para tareas de refactorizacion y navegacion de repositorios en un laboratorio domestico.
- Evaluacion de seguridad y red-teaming: al carecer de filtros de rechazo, sirve para probar la robustez de pipelines de moderacion y estudiar comportamientos abliterated en condiciones controladas.
- Asistente conversacional multilingue EN/ZH: gestiona conversaciones multi-turno con contexto extendido, apropiado para prototipos de atencion al cliente en esos idiomas.
- Procesamiento de documentos con imagen y texto: las torres de vision permiten extraer y razonar sobre contenido de capturas, diagramas o PDFs escaneados en flujos de automatizacion.
- Desarrollo de agentes con tool calling: la compatibilidad con function calling permite integrarlo en orquestadores que consultan APIs, bases de datos o ejecutan comandos en pipelines de CI/CD.
- Investigacion sobre cuantizacion y decodificacion especulativa: los scripts de `extra/` permiten reproducir el pipeline de cuantizacion mixta NVFP4/MXFP8 y el entrenamiento del drafter DSpark para estudiar tecnicas de compresion.
- Servicio de inferencia en hardware de memoria unificada: demostracion de referencia para desplegar modelos de clase frontier en GB10/Thor sin cluster, util para laboratorios con presupuesto limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos numericos publicados son de throughput de inferencia:

| Metrica | Valor |
|---|---|
| Throughput baseline (modelo NVFP4 original) | ~16,9 tok/s (58 ms/token) |
| Throughput con drafter DSpark, prompts cortos greedy | 41,55 tok/s de media |
| Throughput con drafter DSpark, codigo | 54,70 tok/s |
| Throughput con drafter DSpark, contexto 38K-73K | 26,84 tok/s |
| Mejora en chats EN/JP de asistente y herramientas | +22,1% |
| Tamano del drafter | 967,3 MB (block-size 5) |
| Hardware de referencia | 1x NVIDIA Thor sm_110 / GB10, memoria unificada 121-128 GiB |

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa ~172 GB en disco; requiere un pool de memoria unificada de al menos 121-128 GiB para el modelo completo con la configuracion de cuantizacion mixta. En el baseline original era necesario paginar la tabla PLE BF16 (~95 GB) a un swapfile NVMe de ~100 GB, lo que degradaba el rendimiento a 16,9 tok/s.
- GPU recomendadas: NVIDIA Thor (sm_110) / GB10 con memoria unificada LPDDR5X; arquitecturas con soporte NVFP4 y MXFP8 (Blackwell y posteriores). No cabe en GPUs consumer discretas de 24-48 GB.
- Cabe en consumer GPU: no en el sentido habitual; requiere hardware de memoria unificada de clase workstation (GB10) o servidores con suficiente VRAM agregada.
- Opciones de despliegue: SGLang con runtime DSpark (recomendado), vLLM, transformers. El drafter DSpark se sirve junto al modelo principal.
- Latencia y throughput: 41,55 tok/s de media y 54,70 tok/s en codigo con drafter en un solo Thor; 26,84 tok/s a 38K-73K de contexto. Sin drafter, el baseline ronda los 16,9 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-uncensored-NVFP4-mixed (este) | no disponible (MoE 512 expertos, top-10) | 73K+ en uso | NVFP4 + MXFP8 + BF16 | qwen-community-1.0 | 1x Thor/GB10 unificado |
| mazinb/Qwen3.8-Flash-Next-Uncensored-NVFP4 | mismo backbone | mismo | NVFP4 (PLE en BF16) | qwen-community-1.0 | 1x Thor/GB10 unificado |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | mismo backbone | mismo | BF16 original | qwen-community-1.0 | cluster multi-GPU |
| Qwen/Qwen3.8-Flash-Next (original) | mismo backbone | mismo | BF16 | qwen-community-1.0 | cluster multi-GPU |

La ventaja diferencial de este checkpoint frente a sus predecesores es el throughput (2,4x sobre el baseline NVFP4) y la reduccion de cuello de botella de memoria mediante MXFP8 en proyecciones activas y el drafter DSpark. No se dispone de datos de benchmarks de calidad para comparar rendimiento cognitivo entre variantes.

## Limitaciones y advertencias

- Ausencia total de filtros de rechazo por abliteration del residual stream (Arditi et al., 2024): puede generar contenido sensible o danino sin guardarrailes. Uso declarado solo para investigacion, red-teaming y evaluacion local de agentes.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran escala; no se han publicado evaluaciones de factualidad.
- Idiomas limitados a ingles y chino en el modelo base; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Licencia qwen-community-1.0 con posibles restricciones para uso comercial; debe revisarse el enlace de licencia antes de desplegar en produccion.
- Requiere hardware especifico (memoria unificada GB10/Thor con soporte NVFP4 y MXFP8); no es portable a GPUs consumer convencionales.
- El rendimiento publicado depende del drafter DSpark acoplado; sin el, el throughput cae al entorno de 16,9 tok/s.
- El modelo tiene solo 162 descargas y 0 likes en el momento de la ficha, lo que implica escasa validacion comunitaria independiente.
- La cuantizacion mixta puede introducir degradaciones no documentadas en tareas especificas; el autor afirma "zero quantization loss" solo para el drafter, no para el backbone.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/catplusplus/Qwen3.8-Flash-Next-uncensored-NVFP4-mixed
- Drafter DSpark: https://huggingface.co/catplusplus/Qwen3.8-Flash-Next-uncensored-DSpark-MXFP8
- Modelo base cuantizado: https://huggingface.co/mazinb/Qwen3.8-Flash-Next-Uncensored-NVFP4
- Modelo base sin alinear: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia Qwen Community 1.0: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
