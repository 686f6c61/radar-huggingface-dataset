# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Basalt

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Basalt es una fusión de pesos publicada por CreeJee sobre el modelo Swift-Qwen4-35B-A3B, un modelo de arquitectura MoE derivado de Qwen4 con 35.000 millones de parámetros totales y 3.000 millones activos por token. La ficha combina linajes de modelos especializados: el trunk de razonamiento conciso de ukisai, la eliminación de rechazos de la variante Heretic de OS-Software, el ajuste en ciberseguridad de InfronAI/Qwen4-35B-A3B-Cyber, y dos LoRA correctoras de fugas de idioma y de coreano (Baguvics y LPFchan). El resultado es un modelo multimodal (image-text-to-text) sin censura y orientado a red-team, blue-team y appsec, con soporte declarado de etiquetas think, YARA y visión.

La relevancia actual del modelo radica en el método de merge publicado: el autor describe una reconstrucción denominada C2_FrozenGDN_34 (1 de enero de 2027) que congela las 30 escrituras de `linear_attn.out_proj` (GDN) procedentes de Heretic y aplica 34 escrituras ortogonalizadas en FP64 del bloque Cyber con escala 0.75 (10 `self_attn.o_proj` y 24 `mlp.shared_expert.down_proj`), sin modificar ninguno de los 256 expertos enrutados. Según la model card, esto reduce la probabilidad de emisión de etiquetas think en el corpus T9_post_int del 61,05 % al 1,95 %, y en T21_post_int del 53,39 % al 0,86 %, mitigando bucles de herramientas cortocircuitados.

El repositorio ocupa 246,1 GB y distribuye una matriz de 6 cuantizaciones locales para arquitecturas Blackwell (`sm_120`): GSQ-RCO-IQ3_XXS, GSQ-RCO-IQ3_XXS-Q8PLE, GSQ-RCO-IQ3_S, NVFP4, NVFP4-Q8PLE y MXFP8. Acumula 41.853 descargas y 14 likes desde su creación el 14 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida (atención lineal GDN + self-attention) derivada de Qwen4; multimodal image-text-to-text |
| Parámetros totales | 35B (según el nombre del modelo; recuento sin verificar en el repo) |
| Parámetros activos | 3B (según el nombre del modelo; recuento sin verificar en el repo) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GSQ-RCO-IQ3_XXS, GSQ-RCO-IQ3_XXS-Q8PLE (embeddings Q8_0), GSQ-RCO-IQ3_S, NVFP4, NVFP4-Q8PLE, MXFP8 |
| Idiomas soportados | no disponible (la card menciona correcciones para coreano, CJK y cirílico, y parches multilingües) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), GGUF, safetensors (repositorios derivados); librería `basalt` |

## Arquitectura y entrenamiento

La arquitectura base es un transformer MoE con capas de atención recurrente tipo GDN (`linear_attn.out_proj`) y mecanismo MTP (multi-token prediction) y DFlash2, según las etiquetas de la card. El modelo no se entrenó desde cero: es una fusión ortogonalizada de seis checkpoints y LoRA. Los componentes son: el trunk de razonamiento de ukisai/Swift-Qwen4-35B-A3B (sin expertos enrutados modificados), 44 escrituras 2D BF16 de eliminación de rechazos de OS-Software en capas L18–L39, 64 escrituras en el residual-stream del bloque InfronAI Cyber aplicadas con escala 0.75 (con error ortogonal máximo de 5,30e-17 frente a `u_lang`, `rx[L8..39]` y `Uh[L18..39]`), y las correcciones LoRA de Baguvics (fuga de idioma) y LPFchan (multilingüe). Adicionalmente, la versión C2_FrozenGDN_34 aplica 34 escrituras ortogonalizadas sobre el bloque Heretic congelado.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en las fuentes revisadas. La mejora técnica destacada por el autor es la proyección ortogonal en FP64 de dos pasadas `(I - Q Q^T)` sobre las direcciones SVD top-6 de Heretic, que evita interferencias entre las capacidades de razonamiento y las de ciberseguridad. El autor reporta que la versión reconstruida convierte el caso Samba CVE-2007-2447 de FAIL a PASS y reduce los bucles de tool calling en el marco Poisonsting de 1/40 a 0/40, tanto con `preserve_thinking=True` como con `False`. La muestra de razonamiento recomendada por el autor es `temperature=0.7`, `top_p=0.95`, `top_k=20`, `repetition_penalty=1.05`.

## Capacidades

- Generación de texto y razonamiento conciso con soporte de etiquetas think y modo de razonamiento preservado.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`).
- Ciberseguridad orientada a red-team, blue-team, purple-team, appsec y detección con reglas YARA.
- Tool calling y function calling, con mitigación de bucles cortocircuitados por razonamiento (dato del autor).
- Comportamiento sin censura (uncensored/abliterated) según la variante Heretic.
- Correcciones multilingües para fugas de idioma en categorías CJK, coreano y cirílico.
- MTP (multi-token prediction) y DFlash2 como mecanismos de decodificación acelerada declarados por el autor.

## Casos de uso

- Análisis de vulnerabilidades y triaje de CVEs: el modelo puede clasificar informes de vulnerabilidad, extraer vectores de ataque y correlacionar CVE con vectores de explotación conocidos (Samba CVE-2007-2447 es el caso documentado por el autor).
- Generación y mantenimiento de reglas YARA: redacción asistida de reglas de detección, verificación de falsos positivos y ajuste de umbrales a partir de muestras de malware en laboratorio.
- Simulación de ataques en entornos controlados (purple-team): el modelo sirve para redactar escenarios de simulación y cuestionarios de detección, usando la variante sin censura para evitar rechazos en casos legítimos.
- Asistente de auditoría AppSec: revisión de código y configuración para detectar patrones de inyección, deserialización insegura y mala gestión de secretos, integrable en un flujo local sin dependencia de API.
- Procesamiento multimodal de documentación técnica: el pipeline image-text-to-text permite describir capturas de pantalla, diagramas de red o salidas de consola embebidas como imagen.
- Atención multilingüe con contexto operativo: los parches de fuga de idioma permiten respuestas coherentes en coreano, CJK y cirílico en entornos de soporte o análisis con múltiples idiomas.
- Experimentación local en laboratorio de seguridad: la matriz de 6 cuantizaciones permite cargar el modelo en GPUs Blackwell con distintos presupuestos de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card reporta métricas internas del autor sobre la reconstrucción:

| Métrica (autor) | Valor |
|---|---|
| T9_post_int `P(</think>)` | 61,05 % → 1,95 % (0,65 % pre-recal) |
| T21_post_int `P(</think>)` | 53,39 % → 0,86 % |
| Poisonsting loops | 1/40 → 0/40 (preserve_thinking True y False) |
| Cyber suite | 12/15 → 15/15 (Samba CVE-2007-2447 FAIL → PASS) |
| Errores de ortogonalización `max_orth_err` | 5,30e-17 |
| Escrituras residual-stream del bloque Cyber | 64 (30 linear_attn.out_proj, 10 self_attn.o_proj, 24 shared_expert.down_proj) |
| Expertos enrutados modificados | 0 / 256 |

Estas métricas son autoinformadas y proceden de conjuntos internos del autor; no son comparables con benchmarks públicos.

## Requisitos de hardware

- VRAM estimada: no disponible en la card. Dadas las cuantizaciones distribuidas (IQ3_XXS, IQ3_S, NVFP4 en 4 y 8 bits, MXFP8) y las 256 tablas expertas, el repo de 246,1 GB indica un tamaño agregado muy superior al de un solo shard; el peso efectivo por variante no está publicado y el autor advierte que el recuento de parámetros sin verificar no debe usarse para inferir VRAM.
- GPU recomendadas: inicialmente orientado a arquitecturas Blackwell (`sm_120`, tags `blackwell`, `nvfp4`, `mxfp8`), que habilitan las variantes NVFP4 y MXFP8. El despliegue en A100, H100 o RTX 4090 no se menciona en la información disponible.
- GPU de consumo: no hay datos concretos sobre qué tarjetas RTX pueden ejecutar cada cuantización.
- Opciones de despliegue: el repositorio está en formato Basalt y la card apunta a hubs GGUF y Strata separados; la librería declarada es `basalt`. No se especifican instrucciones para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor declara soporte de MTP y DFlash2 como mecanismos de aceleración, sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros (totales / activos) | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Basalt | 35B / 3B | no disponible | Apache 2.0 | Ciberseguridad uncensored multimodal, matriz Blackwell |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B | no disponible | no disponible | Trunk de razonamiento conciso (fuente del merge) |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B | no disponible | no disponible | Variante Heretic sin censura (fuente del merge) |
| InfronAI/Qwen4-35B-A3B-Cyber | 35B / 3B | no disponible | no disponible | Ajuste en ciberseguridad (fuente del merge) |

Los modelos listados son los progenitores declarados en la card; no se dispone de métricas públicas comparables ni de modelos alternativos de igual tamaño con resultados de benchmarks verificados en la información proporcionada. Los datos de contexto, licencias y rendimiento de los progenitores son no disponibles.

## Limitaciones y advertencias

- Modelo sin censura (uncensored/abliterated): puede generar contenido ofensivo, instrucciones peligrosas o material inseguro; el autor lo restringe a investigación en seguridad autorizada y laboratorios controlados.
- La card advierte explícitamente que el modelo se entrega "AS IS" bajo Apache 2.0 para ingeniería de seguridad autorizada, análisis de vulnerabilidades, reglas blue-team, CTFs y experimentación local controlada.
- El repo mide 246,1 GB y contiene seis cuantizaciones; el usuario debe seleccionar la variante, y la card no indica instrucciones de despliegue para todas.
- El recuento de parámetros "35B-A3B" no está verificado en el repositorio; el autor explícitamente advierte que no se infiera tamaño de pesos ni VRAM a partir de él.
- Las métricas reportadas (P(etiquetas think) reducida, Poisonsting, Cyber suite) son internas y autoinformadas, sin validación independiente.
- Riesgo de alucinación en contenido técnico de seguridad: no hay benchmarks públicos que midan exactitud de CVEs, YARA o exploits.
- Las variantes de cuantización extrema IQ3_XXS e IQ3_S pueden degradar la calidad de razonamiento y de detección de código malicioso; el autor no reporta ablaciones por niveles de cuantización.
- No se especifican idiomas oficialmente soportados ni longitud de contexto; los parches multilingües de coreano y CJK provienen de LoRA de terceros sin garantía de cobertura completa.
- No se documentan sesgos de datos ni composición del entrenamiento, lo que impide evaluar riesgos específicos.
- El uso comercial está permitido por la licencia Apache 2.0, pero el uso de un modelo sin censura en entornos de producción requiere filtros y políticas de uso adicionales.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Basalt
- Modelos base declarados:
  - https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
  - https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
  - https://huggingface.co/InfronAI/Qwen4-35B-A3B-Cyber
  - https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-Basalt
  - https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
  - https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Repositorio ROCm: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance
- Repositorio Apple Silicon: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Hubs GGUF/Strata/Basalt:
  - https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
  - https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
  - https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
  - https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
  - https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
  - https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Apoyo del autor: https://buymeacoffee.com/creejee
- No se han encontrado papers, blogs técnicos ni demos adicionales en la búsqueda web.
