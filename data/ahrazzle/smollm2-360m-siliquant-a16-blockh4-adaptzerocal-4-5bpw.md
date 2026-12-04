# ahrazzle/SmolLM2-360M-Siliquant-A16-BlockH4-AdaptZeroCal-4.5bpw

## Resumen

SmolLM2-360M SiliQuant A16 Adaptive Zero-Cal Router es una cuantización de 1 bit por capa del modelo base HuggingFaceTB/SmolLM2-360M, publicada por ahrazzle (Moissanite Labs / Foundation-0). El objetivo es comprimir un transformer de 246,6 millones de parámetros hasta un peso efectivo de 4,5 bits por peso (5,4037 bpw medidos) sin emplear texto natural de calibración: el router adaptativo asigna 97 capas a una retícula A_16 Block-H4 y 127 capas a A_16 axis-wise usando únicamente identificadores de token aleatorios uniformes.

La innovación principal es la codificación algebraica de cada vector de pesos cuantizado sobre la retícula A_16 mediante bits sistemáticos Extended Hamming [16, 11, 4], empaquetado de cocientes en bytes mínimos y tuplas CSR para desbordamientos, manteniendo escalas en patrones de bits IEEE-754 exactos. Esto permite verificar la integridad con SECDED sin errores de síndrome en 19.660.800 bloques y reducir el checkpoint a 292,9 MiB.

Es relevante ahora porque demuestra que una calibración sin texto (zero-text) puede superar a variantes con calibración en divergencia KL frente al BF16 de referencia, y porque incluye microkernels PTX para Ampere sm_86 sin spill de registros. El modelo conserva la licencia Apache 2.0 del base y está pensado para despliegues con requisitos estrictos de memoria y consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo llama (base SmolLM2-360M), con `tie_word_embeddings=True` |
| Parametros totales | 246.605.340 (safetensors); 224 capas lineales cuantizadas con 314.572.800 pesos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base SmolLM2-360M) |
| Tipos de cuantizacion | SiliQuant A16 adaptativo 1 bit/capa, grupo g=32, objetivo 4,5 bpw, ancho efectivo 5,4037 bpw |
| Idiomas soportados | en (segun model card); resto no disponible |
| Licencia | apache-2.0 (heredada de SmolLM2-360M) |
| Formato de pesos | safetensors (`model.safetensors`, 307.134.746 B), con código personalizado (`custom_code`, `siliquant-hf-v1`) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-360M, un transformer decoder-only con atención estándar y embeddings atados. Sobre esa base se aplica la receta `siliquant-hf-v1` (`A16_AdaptZeroCal_1bit`): cada vector de pesos cuantizado se codifica como elemento de la retícula A_16 = 2Z^16 + C_[16,11,4], usando bits sistemáticos Extended Hamming [16, 11, 4] (qham11, 0,6875 bpw) que reconstruyen las cinco coordenadas de paridad {0, 1, 2, 4, 8}. Los cocientes se empaquetan en bytes mínimos (qquot, k_bits en {2, 3, 4}) y los desbordamientos se almacenan como tuplas CSR dispersas (qov_rowptr, qov_col, qov_val). Las escalas de bloque y de columna se guardan como patrones de bits enteros IEEE-754 (scales_fp16_bits, colscale_fp32_bits) para evitar la truncación de mantisa de BF16.

El router adaptativo de 1 bit por capa decide entre A_16 Block-H4 (97 capas) y A_16 axis-wise (127 capas), sin permutaciones y con use_colscale=False. La calibración es zero-text: solo se usan identificadores de token aleatorios uniformes, sin corpus natural. Embeddings, lm_head, pesos RMSNorm y sesgos permanecen en bfloat16 sin tocar. La verificación SECDED reporta 0 errores de síndrome sobre 19.660.800 bloques A_16 con max_abs_roundtrip_diff=0.0. No se documentan en la información disponible fases de RLHF, DPO ni datos de preentrenamiento adicionales; el modelo no se reentrena, solo se cuantiza.

## Capacidades

- Generación de texto en inglés, heredada del base SmolLM2-360M.
- Razonamiento básico y respuesta a instrucciones de corta longitud, limitado por el tamaño del base (360M).
- Generación de código en Python: la model card evalúa perplejidad sobre un split held-out de CPython, lo que evidencia soporte de modelado de código.
- Modelado de lenguaje general con perplejidad medida en WikiText-2.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte explícito de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: solo se declara inglés; el resto no disponible.
- No se documentan modos especiales (thinking, visión, audio) en la información disponible.
- Integridad verificable: corrección SECDED sobre los bloques cuantizados.

## Casos de uso

- Inferencia en dispositivos con memoria muy limitada: el checkpoint de 292,9 MiB y los 4,5 bpw permiten cargar el modelo en GPUs de gama baja o entornos embebidos donde un BF16 de 360M no cabría con holgura.
- Generación de texto en inglés de baja latencia: al ser un modelo de 360M, es adecuado para autocompletado, resúmenes cortos y respuestas breves en aplicaciones interactivas.
- Prototipado de pipelines de cuantización: sirve como referencia reproducible de la receta SiliQuant para validar codificación Hamming, empaquetado de cocientes y verificación SECDED antes de escalar a modelos mayores.
- Evaluación de microkernels PTX: los kernels GEMV de 4,5 bpw para sm_86 (324,1–325,8 GB/s, 90,6–91,1 % de STREAM Triad) permiten medir eficiencia energética en `down_proj` de 2048x11008 sobre RTX 3080 Laptop.
- Asistencia de código ligera: el rendimiento medido en CPython (PPL 5,3166, top-1 90,07 %) lo hace utilizable para autocompletado de Python en entornos con recursos restringidos.
- Experimentos de investigación sobre calibración zero-text: permite comparar el router adaptativo frente a variantes A_16 axis y E_8 + H_8 en divergencia KL sin depender de corpus natural.
- Despliegue en flotas con presupuesto energético: el perfil NVML de 24,09–36,75 W en microkernels aislados facilita estimaciones de consumo para serving a pequeña escala.

## Benchmarks y rendimiento

| Metrica | BF16 referencia | Este release | Comparacion |
|---|---|---|---|
| WikiText-2 validation PPL | 16,394834 | 17,178503 | KL 0,061608 (-5,47 % vs A_16 axis; -13,98 % vs E_8 + H_8) |
| WikiText-2 top-1 agreement | 100,0 % | 86,4971 % | Calibracion zero-text con g=32 |
| CPython held-out PPL | 5,044993 | 5,316584 | KL 0,052364 (-7,69 % vs A_16 axis; -7,80 % vs E_8 + H_8) |
| CPython top-1 agreement | 100,0 % | 90,0685 % | Checkpoint de 292,9 MiB (2,9609x de compresion) |

| Hardware | Carga | Potencia media | Energia por llamada | Eficiencia | Estado |
|---|---|---|---|---|---|
| RTX 3080 Laptop (sm_86) | PTX down_proj 2048x11008 (a16_axis) | 24,09 W (NVML) | 0,000974 J/call | 1.027 call/J | Verificado (325,82 GB/s) |
| RTX 3080 Laptop (sm_86) | PTX down_proj 2048x11008 (block_h4) | 36,75 W (NVML) | 0,001480 J/call | 676 call/J | Verificado (324,10 GB/s) |
| RTX 3080 Laptop (8 GiB) | Serving E2E SmolLM2-360M | No registrado | No registrado | No registrado | No registrado |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 292,9 MiB en safetensors; con activaciones y overhead de runtime, cabe holgadamente en GPUs de 4 GiB o superiores.
- GPU recomendadas: RTX 3080 Laptop (sm_86) es el objetivo validado para los microkernels PTX; cualquier GPU Ampere o superior compatible con sm_86 debería funcionar. Para el resto de arquitecturas no se documentan kernels específicos.
- Cabe en GPU consumer: sí, en cualquier GPU consumer con al menos 4 GiB de VRAM.
- Opciones de despliegue: transformers con `custom_code` (requerido por la receta siliquant-hf-v1); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: solo se reportan métricas de microkernels aislados (324,1–325,8 GB/s, 578,36 Gw/s en a16_axis, 575,31 Gw/s en block_h4); no hay datos de serving E2E.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-360M SiliQuant A16 (este) | 246,6M | no disponible | safetensors + custom_code | apache-2.0 | Hugging Face (647 descargas) |
| HuggingFaceTB/SmolLM2-360M (BF16) | 360M nominales | no disponible | safetensors | apache-2.0 | Hugging Face |
| Variante A_16 axis (misma familia) | 246,6M | no disponible | safetensors | apache-2.0 | Colección SiliQuant |
| Variante E_8 + H_8 (misma familia) | 246,6M | no disponible | safetensors | apache-2.0 | Colección SiliQuant |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada; las comparaciones cuantitativas se limitan a las variantes de la propia familia SiliQuant.

## Limitaciones y advertencias

- Solo se declara inglés; el comportamiento en otros idiomas no está evaluado.
- Pérdida de fidelidad respecto al BF16: top-1 agreement del 86,50 % en WikiText-2 y del 90,07 % en CPython, con incremento de perplejidad de aproximadamente el 4,8 % y el 5,4 % respectivamente.
- Riesgo de alucinación inherente a un modelo base de 360M, agravado por la cuantización de 1 bit por capa.
- Requiere `custom_code` y la librería de la receta siliquant-hf-v1; no es un checkpoint estándar de transformers y puede no cargar en runtimes genéricos.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento extendido.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del base SmolLM2-360M; conviene verificar los términos del modelo original.
- Las mediciones energéticas no son garantizadas por el propio autor (estado térmico, temperatura ambiente, curva de ventilador y límites dinámicos de potencia).
- No hay telemetría de serving E2E publicada; las cifras de eficiencia corresponden a microkernels aislados y no deben extrapolarse sin validación.
- Longitud de contexto no confirmada en la información disponible; no asumir la del base sin verificar.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SmolLM2-360M-Siliquant-A16-BlockH4-AdaptZeroCal-4.5bpw
- Colección SiliQuant: https://huggingface.co/collections/ahrazzle/siliquant-stratified-lattice-quantized-llms-6b060e6988afd65942cd7768
- Repositorio GitHub: https://github.com/Moissanite-Labs/siliquant
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Licencia del base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M/blob/main/LICENSE
