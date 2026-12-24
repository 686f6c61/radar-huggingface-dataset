# jdziat/ZAYA1.5-8B-Diffusion-QTIP-FLUTE-GGUF

## Resumen
ZAYA1.5-8B-Diffusion-QTIP-FLUTE-GGUF es una familia de conversiones GGUF de multiples precisiones del modelo Zyphra/ZAYA1.5-8B-Diffusion, publicadas por el usuario jdziat. El modelo base es un MoE de ~9.511.905.784 parametros totales con aproximadamente 1.3B-1.7B parametros activos y modulos de difusion autoespeculativa de 3 cabezas integrados en el propio archivo.

La publicacion aporta valor al reducir el peso desde 17,73 GiB en F16 hasta 4,62 GiB, manteniendo capacidades de codigo, matematicas y tool calling mediante ajustes de post-entrenamiento (etiquetas RLVR) y cuantizaciones especializadas: Q8_0, Q6_K, Q4_K_M, PQ4_1, AllPQ4_1, QTIP2, QTIP4, FLUTE4 y F16. Sangre critica: requiere el runtime Newt, porque llama.cpp estandar no soporta la arquitectura zaya ni los kernels QTIP, FLUTE o AllPQ4_1.

El repositorio ocupa 116,0 GB por incluir todas las variantes, con 6339 descargas y actualizacion del 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con modulos de difusion autoespeculativa de 3 cabezas embebidos |
| Parametros totales | 9.511.905.784 (~9,5B) |
| Parametros activos | ~1,3B-1,7B (segun la model card) |
| Longitud de contexto | No disponible explicitamente; la model card usa 16K como referencia de VRAM |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q4_K_M, PQ4_1, AllPQ4_1, QTIP2, QTIP4, FLUTE4 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (variantes de un solo archivo, con cabezas de borrador integradas) |

## Arquitectura y entrenamiento
El modelo base utiliza una arquitectura MoE con aproximadamente 1,3B-1,7B parametros activos sobre ~9,5B totales, complementada con modulos de difusion autoespeculativa de 3 cabezas que actuan como borradores para decodificacion especulativa (flag `--spec-type zaya_diff`). Estos modulos se preservan alineados dentro de cada archivo GGUF, sin necesidad de un archivo borrador separado.

Las variantes publicadas por jdziat aplican post-entrenamiento con RLVR sobre el modelo base Zyphra/ZAYA1.5-8B-Diffusion. Segun la model card, este ajuste eleva el tool calling nativo (etiquetas de tool call de Zyphra) de 42% a 64%-68%, GSM8K de 86,5% a 91%-92% y alcanza 41,5% en LiveCodeBench v5. Las variantes QTIP y FLUTE incorporan cuantizacion especializada con "cura" (healed) y variantes SE2/FQ/WinQ. No se detalla la composicion exacta del dataset de post-entrenamiento ni el numero de tokens.

## Capacidades
- Generacion de texto conversacional en ingles.
- Razonamiento y matematicas: GSM8K de hasta 92% en F16 post-entrenado.
- Generacion de codigo: HumanEval de 84,8%, HumanEval+ de 77,4%, MBPP/MBPP+ de 77,2%/66,1%, LiveCodeBench v5 de hasta 41,5%.
- Tool calling nativo mediante etiquetas de tool call de Zyphra, con porcentajes de 62%-68% en las variantes cuantizadas.
- Decodificacion especulativa autointegrada mediante 3 cabezas de difusion.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y tarea text-generation.
- Modo de razonamiento con etiquetas think; la model card recomienda `--think-branch-penalty 1.5` para evitar cadenas excesivamente largas.
- No se declaran capacidades de vision, audio ni multimodalidad.

## Casos de uso
- Asistente de programacion en GPU de 6-8 GB: usar QTIP4-SE2-RLVR (6,47 GiB) o FLUTE4-SE2-RLVR (6,71 GiB) para autocompletar y corregir codigo en local con 82%-85% de HumanEval.
- Tool calling en agentes locales: integracion en flujos con function calling nativo (etiquetas de tool call de Zyphra) con 64%-68% de acierto, apto para agentes de un solo paso en entornos sin API externa.
- Atencion al cliente sobre hardware modesto: despliegue en RTX 3060/4060 (8 GB) con variantes AllPQ4_1 (4,62 GiB) para conversaciones en ingles con razonamiento acotado.
- Automatizacion de tareas de calculo: GSM8K superior al 90% en variantes 4-bit permite resolver problemas aritmeticos en pipelines internos.
- Evaluacion comparativa de cuantizaciones: util para equipos que investigan el impacto de QTIP vs FLUTE vs k-quants sobre una misma base MoE con difusion especulativa.
- Prototipado de decodificacion especulativa: la integracion de las 3 cabezas de difusion permite medir ganancias con `--spec-type zaya_diff` en F16, FLUTE4 y Q6_K sin archivo borrador externo.
- Inferencia de alto throughput en servidores: FLUTE4-SE2 logra 5.172 t/s de prefill y 151,4 t/s de decode en H100.

## Benchmarks y rendimiento

| Variante | Tamano | HumanEval | HE+ | GSM8K | Tool-50 | LCB v5 |
|---|---:|---:|---:|---:|---:|---:|
| F16-RLVR (post-entrenada) | 17,73 GiB | 84,8% | no disponible | 92,0% | no disponible | no disponible |
| FLUTE4-SE2-RLVR | 6,71 GiB | 84,8% | 77,4% | no disponible | 68% | no disponible |
| QTIP4-FQ-WinQ-RLVR | 6,59 GiB | no disponible | no disponible | 89% | no disponible | MBPP 77,2% / MBPP+ 66,1% |
| QTIP4-SE2-RLVR | 6,47 GiB | 82,3% | no disponible | 91,0% | 64% | 41,5% (93,5% Easy) |
| QTIP2-FQ-4DTucker-RLVR | 4,99 GiB | 74,4% | 68,3% | 80% | no disponible | no disponible |
| QTIP2-FQ-Fast-RLVR | 4,91 GiB | no disponible | no disponible | no disponible | 62% | no disponible |
| Actualizacion upstream (no post-entrenado) | 17,72 GiB | 81,1% | no disponible | 86,5% | 42% | no disponible |

Comparacion destacada en la model card: QTIP4-SE2-RLVR supera a upstream F16 17,72 GiB en HumanEval (82,3% vs 81,1%), GSM8K (91,0% vs 86,5%) y Tool Calling (64% vs 42%, +22 pp), y alcanza 41,5% en LiveCodeBench v5 frente a 39,6% de DeepSeek-R1-Distill-Llama-8B (16 GiB) con solo ~1,3B parametros activos.

Velocidades declaradas: QTIP2-FQ-Fast en H100: 154,6 t/s; FLUTE4-SE2 en H100: 5.172 t/s prefill y 151,4 t/s decode; QTIP4-SE2 en H200: 188,2 t/s; variantes 4-bit en R9700: ~68,6 t/s; variantes 2-bit en R9700: ~70 t/s.

## Requisitos de hardware
- VRAM estimada con contexto de 16K: desde ~5,6 GiB (AllPQ4_1) hasta ~19,8 GiB (F16).
- GPU de 6-8 GB: AllPQ4_1 (4,62 GiB) y QTIP2-FQ-Fast (4,91 GiB); tambien caben en GPUs consumer tipo RTX 4060, 3060 12GB o Radeon R9700.
- GPU de 8-12 GB: QTIP4-SE2 (6,47 GiB) y FLUTE4-SE2 (6,71 GiB), recomendadas para RTX 4060 Ti 16GB, RTX 4070, RTX 4080.
- GPU de 12-24 GB: Q6_K (7,31 GiB), Q8_0 (9,43 GiB) y F16 (17,73 GiB); F16 entra en RTX 4090 24GB y A6000.
- Servidores: H100 (prefill 5.172 t/s con FLUTE4-SE2) y H200 (~188 t/s en QTIP4-SE2).
- Despliegue: exclusivamente runtime Newt (github.com/jdziat/newt, seccion Releases); llama.cpp estandar y Ollama no soportan zaya, QTIP, FLUTE ni AllPQ4_1.
- Para decodificacion especulativa usar `--spec-type zaya_diff` en F16, FLUTE4 y Q6_K; en QTIP2/QTIP4 la decodificacion autoregresiva suele ser mas rapida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion QTIP4-SE2-RLVR | ~9,5B totales / ~1,3B activos | 16K (referencia) | Apache-2.0 | GGUF en Newt | LCB v5 41,5%, GSM8K 91,0%, Tool-50 64% |
| DeepSeek-R1-Distill-Llama-8B (16 GiB) | ~8B densos | no disponible | MIT (segun fuente no adjunta) | llama.cpp/Ollama | LCB v5 39,6% |
| Zyphra/ZAYA1.5-8B-Diffusion upstream F16 | ~9,5B | no disponible | Apache-2.0 | Hugging Face | HumanEval 81,1%, GSM8K 86,5%, Tool-50 42% |

## Limitaciones y advertencias
- Incompatible con llama.cpp estandar y Ollama: solo Newt soporta la arquitectura zaya y los kernels QTIP, FLUTE y AllPQ4_1.
- Solo ingles: la model card declara idioma `en`; no hay evaluaciones multilingues.
- Las variantes 2-bit (QTIP2) bajan notablemente en LiveCodeBench v5 (19%-20% frente a 36%-41,5% en 4-bit); si se dispone de 8 GB o mas, se recomienda 4-bit.
- El modo think puede generar cadenas excesivamente largas en un modelo 8B; se recomienda `--think-branch-penalty 1.5`.
- La decodificacion especulativa con `--spec-type zaya_diff` no siempre es ventajosa: en QTIP2/QTIP4 la decodificacion autoregresiva suele ser mas rapida.
- El repositorio pesa 116 GB al incluir todas las variantes; conviene seleccionar archivos individuales para no consumir cuota de descarga.
- No se publican datos detallados de sesgos, alucinaciones ni composicion del dataset de post-entrenamiento; la licencia Apache-2.0 permite uso comercial, pero el modelo base y las variantes deben verificarse caso por caso.
- Licencia del runtime Newt no verificada en la documentacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/jdziat/ZAYA1.5-8B-Diffusion-QTIP-FLUTE-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Runtime Newt (repositorio): https://github.com/jdziat/newt
- Runtime Newt (releases): https://github.com/jdziat/newt/releases
- Imagen de benchmarks: assets/benchmarks.png (dentro del repo)
- Imagen de ajuste de hardware: assets/hardware_fit.png (dentro del repo)
