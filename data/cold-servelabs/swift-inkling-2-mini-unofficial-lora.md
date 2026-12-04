# Cold-ServeLabs/Swift-Inkling-2-Mini-Unofficial-LoRA

## Resumen

Swift-Inkling-2-Mini-Unofficial-LoRA es un adaptador LoRA de bajo rango extraído mediante descomposición en valores singulares (SVD) a partir de la diferencia de pesos entre el modelo base `thinkingmachines/Inkling-2-Mini` y su ajuste fino publicado como pesos fusionados `ukisai/Swift-Inkling-2-Mini`. Lo desarrolla Cold-Serve Labs, un laboratorio independiente de pesos abiertos, y no entrena pesos nuevos: únicamente destila la delta de pesos publicada en un adaptador ligero de 25,5 MB.

El interés técnico reside en que el análisis byte a byte reveló que la totalidad del ajuste fino se concentra en las 96 proyecciones de atención (`wq_du`, `wk_dv`, `wv_dv`, `wo_ud` en 24 capas), dejando intactos los 128 expertos MoE en NVFP4/MXFP8, los embeddings y el `lm_head`. La SVD de esa delta muestra un acantilado espectral claro en rango 32, lo que permite capturar el 87 % de la energía del cambio con un adaptador de rango 32 que se aplica sobre un GGUF existente sin descargar de nuevo los más de 16 GB del modelo completo.

Es relevante para desarrolladores que quieran incorporar el estilo de razonamiento conciso de Swift sobre una instalación local ya existente de Inkling-2-Mini, y porque demuestra una técnica reutilizable de extracción de adaptadores a partir de pesos fusionados publicados, con artefactos en PEFT (BF16) y GGUF para `llama.cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) extraída por SVD sobre las proyecciones de atención de un transformer MoE (modelo base Inkling-2-Mini) |
| Parametros totales | 13.369.344 (adaptador r=32); 6,7 M aprox. en r=16; 1,7 M aprox. en r=4 |
| Parametros activos | no disponible (el adaptador no es MoE; el base sí lo es) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | BF16 para PEFT; GGUF LoRA compatible con cuantizaciones del base (probado con UD-IQ4_XS) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT BF16) y GGUF (`llama.cpp`, arquitectura `inkling2`) |

## Arquitectura y entrenamiento

El adaptador no se entrena: se extrae por SVD de la delta de pesos entre el modelo base y el ajuste fino fusionado. El análisis identificó que solo cambian las 96 proyecciones de atención (24 capas × 4 matrices), con un decaimiento abrupto de valores singulares de 1,74×–1,93× justo en r=32; la matriz `wo_ud` de la capa 23 concentra por sí sola el 88,9 % de la energía de esa capa. Se publican tres rangos (r=32 con 87,0 % de energía capturada, r=16 con 83,5 % y r=4 con 72,4 %), todos con `lora_alpha = r` (escala efectiva 1,0) y paridad exacta de formas con el base en los 96 módulos. Todos los tensores se verificaron finitos (0 NaN/Inf).

La innovación es metodológica: demuestra que un ajuste fino publicado solo como pesos fusionados puede reducirse a un adaptador de bajo rango aplicable sobre GGUF existentes, y que su soporte de pesos tiene 0 % de solapamiento con adaptadores que solo tocan `lm_head`, lo que permite componerlos. No hay datos sobre el dataset de entrenamiento original de Swift-Inkling-2-Mini ni sobre RLHF/DPO.

## Capacidades

- Razonamiento conciso: reproduce el estilo de "thinking" breve del ajuste fino Swift, con menos verbosidad tras resolver el problema.
- Razonamiento matemático: verificado en problemas verbales GSM8K y en inecuaciones cuadráticas enteras.
- Generación de texto general: respuestas limpias de dos frases sin deriva de formato en las pruebas del autor.
- Composición con otros adaptadores: compatible con adaptadores `lm_head`-only como `Cold-ServeLabs/Inkling-2-Mini-Mimic-Human` por no solaparse en pesos.
- Aplicación sobre GGUF: se carga con `--lora` en `llama.cpp` sin necesidad del modelo completo en otro formato.
- Capacidades del base (tool calling, agentes, multilingüismo, visión): no documentadas en la información disponible para este adaptador.

## Casos de uso

- Reducción de latencia en inferencia local: aplicar el LoRA r=32 sobre un Inkling-2-Mini cuantizado en IQ4_XS para acortar respuestas y bajar el tiempo de generación (el autor midió 2,0× de mejora en un problema GSM8K sobre AMD Strix Halo).
- Despliegue en hardware limitado: al pesar 25,5 MB, permite probar el estilo Swift en máquinas que ya tienen el GGUF base sin almacenar una segunda copia completa del modelo.
- Razonamiento matemático asistido: uso en resolución de problemas verbales y algebraicos donde se prioriza la respuesta exacta en `\boxed{}` y la brevedad.
- Composición de adaptadores: combinar este LoRA con adaptadores de tono o formato (por ejemplo, `lm_head`-only) para personalizar el comportamiento sin reentrenar.
- Experimentación e investigación: servir como caso de estudio reproducible de extracción SVD de adaptadores a partir de pesos fusionados.
- Pipelines de CI con `llama.cpp`: integrar el LoRA en scripts de evaluación automatizada que comparen respuestas base frente a adaptadas con `--temp 0 --top-k 1`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K completos) en la información disponible. El autor solo reporta pruebas puntuales de verificación local sobre AMD Strix Halo (`gfx1151`, `llama.cpp` HIP b12588, `--temp 0 --top-k 1 -c 2048`) con el base en UD-IQ4_XS:

| Prueba | Base | Con LoRA r=32 |
|---|---|---|
| Problema verbal GSM8K (cambio de 30 $) | 24,8 s, 35 palabras extra tras resolver | 12,3 s, respuesta exacta `\boxed{$9}` |
| Inecuación cuadrática entera (`n^2 - 19n + 99 <= 15`) | no disponible | 16,2 s, exacta `\boxed{6}` |
| Explicación de fallo de caché CPU en 2 frases | no disponible | 16,0 s, sin deriva de formato |

## Requisitos de hardware

- El adaptador en sí ocupa 25,5 MB (r=32), 12,8 MB (r=16) o 3,2 MB (r=4); el coste real de VRAM lo determina el modelo base Inkling-2-Mini.
- VRAM estimada: no disponible para el base en la información proporcionada; el adaptador añade un coste despreciable.
- GPU recomendadas: no disponible para el base; el autor validó sobre AMD Strix Halo (iGPU `gfx1151`) con backend HIP de `llama.cpp`.
- Compatibilidad con GPU de consumo: depende del base; el adaptador no añade requisitos.
- Despliegue: `llama.cpp` (Unsloth, layout GGUF `inkling2`) con `--lora`, y PEFT en Python con `PeftModel.from_pretrained`.
- Latencia y throughput: solo datos puntuales del autor (2,0× de mejora en un caso GSM8K); no hay mediciones sistemáticas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Inkling-2-Mini-Unofficial-LoRA (este) | LoRA SVD r=32 | 13,4 M | no disponible | Apache-2.0 | Hugging Face (PEFT + GGUF) |
| ukisai/Swift-Inkling-2-Mini | Pesos completos fusionados | no disponible | no disponible | Apache-2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini | Modelo base MoE | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Cold-ServeLabs/Inkling-2-Mini-Mimic-Human | Adaptador `lm_head`-only | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es un adaptador no oficial: Cold-Serve Labs no entrenó los pesos; si UkisAI publica un LoRA oficial, este repositorio podría archivarse o transferirse.
- Solo captura el 87,0 % de la energía de la delta en r=32; los rangos menores pierden más información (83,5 % en r=16, 72,4 % en r=4).
- No modifica los expertos MoE, embeddings ni `lm_head`; cualquier comportamiento del ajuste fino que dependa de esas partes no se reproduce.
- El modelo base es un MoE con expertos en NVFP4/MXFP8; el soporte de cuantización y backend depende de `llama.cpp` y de la build concreta (validado con Unsloth b12588 HIP).
- Riesgo de alucinación y sesgos: no documentados para el adaptador ni para el base en la información disponible.
- Idiomas soportados: no disponibles; no se garantiza comportamiento multilingüe más allá del base.
- Uso comercial: permitido por Apache-2.0, pero conviene verificar la licencia y condiciones del base y del ajuste fino original antes de producción.
- Sin descargas ni likes en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Cold-ServeLabs/Swift-Inkling-2-Mini-Unofficial-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Ajuste fino original: https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Adaptador composable: https://huggingface.co/Cold-ServeLabs/Inkling-2-Mini-Mimic-Human
- Web del autor: https://coldservelabs.com
- GitHub: https://github.com/Cold-Serve-Labs
- X: https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
