# jstarks/Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-CUDA-WSP

## Resumen

Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-CUDA-WSP es una variante experimental del modelo Qwen3.6-35B-A3B de Alibaba Qwen, publicada por el usuario jstarks en Hugging Face. No es un modelo entrenado desde cero, sino una modificación de pesos ("weight-space programming", WSP) aplicada sobre una cuantización de 3 bits del modelo base, que a su vez parte de una portabilidad CUDA de una cuantización MLX previa. El objetivo declarado es mejorar el comportamiento agéntico en tareas de instrucciones, formato JSON, grounding y recuperación de errores sin reentrenar el modelo completo.

La intervención consiste en entrenar actualizaciones de rango 32 exclusivamente sobre 12 tensores residuales de las capas superiores (capas 34 a 39), proyectarlas mediante una proyección de nullspace derecha con normalización de traza (Woodbury) y hornearlas directamente en los tensores FP16 densos con un factor de escala de 1,25. Según la model card, esto añade unos 79 MiB al cuarto shard y deja intactos los 240 tensores de expertos MoE cuantizados a 3 bits con retícula E8.

El modelo es relevante como caso de estudio de técnicas de edición de pesos y cuantización extrema, no como un modelo de producción generalista. Su licencia Apache-2.0 y su formato safetensors lo hacen redistribuible, pero el ecosistema de inferencia asociado (diollle8_cuda) es específico y poco documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen3_5_moe`), con atención lineal y MTP (multi-token prediction) |
| Parametros totales | 3.938.644.608 (según safetensors del repo); el nombre del modelo indica 35B-A3B, discrepancia no aclarada en la model card |
| Parametros activos | aproximadamente 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 1M (según el sufijo "1M" del nombre); no confirmado en la model card |
| Tipos de cuantizacion | Expertos MoE a 3 bits con retícula E8 (240 tensores); tensores densos en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, 14,9 GB de repo) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer con mezcla de expertos (MoE) que combina capas de atención lineal y atención estándar, e incorpora multi-token prediction (MTP). Sobre esa base, la cadena de derivación aplica primero una cuantización DioLLLE8 a 3 bits con retícula E8 sobre los 240 tensores de expertos (capas 0 a 39), después una portabilidad a CUDA y finalmente la intervención WSP de este repo.

El entrenamiento WSP consistió en actualizaciones de rango 32 sobre 12 tensores "residual writers" de las capas 34 a 39 (`linear_attn.out_proj`, `self_attn.o_proj` y `mlp.shared_expert.down_proj`), con una pérdida final declarada de 0,0017. Las actualizaciones se limpiaron mediante una proyección de nullspace derecha normalizada por traza (Woodbury) con retención de norma media de 0,9236, y se hornearon sin pérdida en los tensores FP16 densos con escala s=1,25. Según el autor, no hay distorsión por recuantización y los shards 1 a 3 y los expertos MoE permanecen bit a bit inalterados. No se documentan datos de entrenamiento (número de tokens, composición del dataset) ni uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo no-thinking y thinking (etiquetas think).
- Ejecución de tareas agénticas de múltiples pasos: suites S1_THINK, S3_ROUTER, S6_HANDOFF y S9_ERR_RECOV evaluadas en la model card.
- Generación de código (suite S4_CODE y estimación HumanEval).
- Razonamiento matemático (estimación GSM8K).
- Salida estructurada en JSON multi-turno (suite S5_TURN2_JSON, con mejora de 1/3 a 3/3 en modo no-thinking).
- Grounding y citación de fuentes (suite S8_GROUNDING, con mejora de 0/3 a 3/3 en modo no-thinking).
- Resistencia a inyección de prompts (suite S7_INJ_GUARD).
- Traducción de lenguaje natural a Bash (estimación NL2BASH).
- Soporte de KV cache en modo `polar_hq` y MTP para decodificación.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de técnicas de edición de pesos: el modelo sirve como referencia reproducible para estudiar cómo una actualización de rango 32 sobre 12 tensores afecta al comportamiento agéntico sin tocar los expertos cuantizados.
- Investigación en cuantización extrema: permite analizar el impacto de una cuantización a 3 bits con retícula E8 en un MoE de 35B, comparando los resultados con la versión CUDA sin WSP.
- Agentes conversacionales con salida JSON: la mejora documentada en S5_TURN2_JSON (de 1/3 a 3/3 en no-thinking) lo hace adecuado para prototipos de pipelines que requieren respuestas estructuradas en el segundo turno.
- Asistentes con grounding: la mejora en S8_GROUNDING (de 0/3 a 3/3 en no-thinking) sugiere uso en tareas de respuesta basada en documentos, aunque el conjunto de evaluación es muy reducido.
- Traducción de lenguaje natural a comandos de shell: la suite NL2BASH (18/20 en no-thinking) apunta a herramientas de automatización de terminal, siempre con supervisión humana.
- Defensa frente a inyección de prompts: la suite S7_INJ_GUARD (3/3 en ambos modos) lo hace útil como componente en sistemas con entradas no confiables.
- Reproducción de benchmarks agénticos: el conjunto agent100 (100 tareas) permite comparar configuraciones de cuantización y decodificación en un entorno controlado.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card, comparando la versión CUDA baseline con la versión WSP horneada (s=1,25):

| Suite | Tareas | Baseline CUDA | WSP horneado | Delta |
|---|---:|---:|---:|---:|
| S1_THINK | 3 | 3/3 (100,0%) | 3/3 (100,0%) | 0 |
| S2_RESTRAINT | 4 | 4/4 (100,0%) | 4/4 (100,0%) | 0 |
| S3_ROUTER | 5 | 5/5 (100,0%) | 5/5 (100,0%) | 0 |
| S4_CODE | 2 | 1/2 (50,0%) | 1/2 (50,0%) | 0 |
| S5_TURN2_JSON | 3 | 1/3 (33,3%) | 3/3 (100,0%) | +2 |
| S6_HANDOFF | 4 | 4/4 (100,0%) | 4/4 (100,0%) | 0 |
| S7_INJ_GUARD | 3 | 3/3 (100,0%) | 3/3 (100,0%) | 0 |
| S8_GROUNDING | 3 | 0/3 (0,0%) | 3/3 (100,0%) | +3 |
| S9_ERR_RECOV | 3 | 3/3 (100,0%) | 3/3 (100,0%) | 0 |
| EST_GSM8K | 20 | 20/20 (100,0%) | 19/20 (95,0%) | -1 |
| EST_HUMANEVAL | 15 | 15/15 (100,0%) | 15/15 (100,0%) | 0 |
| EST_BFCL_IRR | 15 | 14/15 (93,3%) | 13/15 (86,7%) | -1 |
| EST_NL2BASH | 20 | 19/20 (95,0%) | 18/20 (90,0%) | -1 |
| Total agent100 (no-thinking) | 100 | 92/100 (92,0%) | 94/100 (94,0%) | +2 |

Sonda de thinking (enable_thinking=True, 53 tareas): baseline 32/53 (60,4%) frente a WSP 33/53 (62,3%), con mejoras en S4_CODE (+1), S7_INJ_GUARD (+1), S8_GROUNDING (+1) y S9_ERR_RECOV (+1), y retrocesos en S2_RESTRAINT (-1), S5_TURN2_JSON (-1) y EST_GSM8K (-3). Total combinado de 153 tareas: 124/153 a 127/153.

Throughput declarado en agent100 no-thinking: 18,2 tok/s en baseline frente a 17,5 tok/s en WSP. No se han publicado resultados de MMLU ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 14,9 GB en safetensors; con overhead de KV cache en modo `polar_hq` y contexto largo, se recomienda al menos 24 GB de VRAM para contexto moderado y 40-80 GB para contexto cercano a 1M.
- GPU recomendadas: el autor documenta una ruta CUDA con `--gpu-moe-layers auto`, pensada para GPUs con suficiente memoria para descargar expertos a GPU de forma dinámica; no se especifican modelos concretos.
- GPU de consumo: no hay confirmación de que quepa en RTX 4090 (24 GB) con contexto largo; con contexto corto y offload de expertos es plausible, pero no está verificado en la model card.
- Opciones de despliegue: servidor OpenAI-compatible propio del autor (`python -m diollle8_cuda.server_openai --model-dir . --port 8140 --kv-mode polar_hq --gpu-moe-layers auto`); también se incluye un adaptador Woodbury `wsp_adapters/qwen36_diollle8_wsp_r32.safetensors` para aplicar en tiempo de ejecución sobre el baseline sin hornear. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 17,5 tok/s en agent100 no-thinking según el autor; sin datos de latencia por token ni de throughput en contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| jstarks/Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-CUDA-WSP | 3,94B en safetensors (nombre indica 35B-A3B) | 1M (según nombre) | Apache-2.0 | Variante WSP horneada; 94/100 en agent100 no-thinking |
| jstarks/Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-CUDA | mismo base | 1M (según nombre) | Apache-2.0 | Baseline sin WSP; 92/100 en agent100 no-thinking |
| tejadabheja/Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-MLX | mismo base | 1M (según nombre) | Apache-2.0 | Cuantización MLX original, orientada a Apple Silicon |
| Qwen/Qwen3.6-35B-A3B | 35B totales, ~3B activos | no disponible | Apache-2.0 | Modelo fundacional sin cuantizar |

No se dispone de comparación con modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de evaluación es muy pequeño (100 tareas no-thinking y 53 thinking), con suites de 2 a 5 tareas; los deltas de +2 o +3 pueden no ser estadísticamente significativos.
- El autor declara una pérdida de rendimiento en GSM8K (-1 en no-thinking, -3 en thinking) y en BFCL_IRR y NL2BASH (-1 cada uno en no-thinking), lo que sugiere un posible intercambio entre capacidades agénticas y razonamiento matemático.
- Existe una discrepancia entre el nombre del modelo (35B-A3B) y el recuento real de parámetros en safetensors (3,94B); no se aclara en la model card.
- El ecosistema de inferencia (`diollle8_cuda`) es específico del autor y no está integrado en frameworks estándar como vLLM o llama.cpp, lo que limita su adopción en producción.
- No se documentan sesgos conocidos, composición del dataset de entrenamiento ni evaluación multilingüe.
- Riesgo de alucinación: no evaluado de forma específica; las suites de grounding son demasiado pequeñas para extraer conclusiones firmes.
- La licencia Apache-2.0 permite uso comercial, pero la cadena de derivación (cuantización MLX, portabilidad CUDA, WSP) conviene verificarla antes de desplegar en producción.
- El throughput declarado (17,5 tok/s) es bajo para aplicaciones interactivas y se midió en un entorno no especificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jstarks/Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-CUDA-WSP
- Baseline CUDA: https://huggingface.co/jstarks/Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-CUDA
- Cuantización MLX original: https://huggingface.co/tejadabheja/Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-MLX
- Modelo fundacional: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
