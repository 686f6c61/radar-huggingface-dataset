# Jakevin/Qwen4-35B-A3B-uncensored-MLX

## Resumen

Qwen4-35B-A3B-uncensored-MLX es una release cuantizada en formato MLX (Apple Silicon) del modelo Qwen4-35B-A3B, una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El autor del repositorio, Jakevin, publica una variante "uncensored" obtenida mediante una intervencion de overlay BF16 con direccion residual 20 y alpha 1,5 sobre el modelo base, junto con utilidades de inferencia para `mlx-lm`.

La release es relevante porque combina una cuantizacion mixta agresiva (expertos enrutados a 4 bits con grupo de 64, modulos de fondo repartidos entre 4 bits, 8 bits y sin cuantizar) con un solver adaptativo de tres marchas y un bloqueo de chino tradicional que, segun el autor, elevan la precision en MMLU-570 desde 78,60% hasta 87,02% en MLX sin reentrenamiento. El repositorio ocupa 33,1 GB e incluye pesos safetensors en formato MLX, manifiestos de asignacion y scripts de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (qwen4_moe), 40 capas con expertos enrutados |
| Parametros totales | 35B (etiqueta del modelo; recuento no verificado) |
| Parametros activos | A3B (aproximadamente 3B activos, segun la nomenclatura) |
| Longitud de contexto | no disponible (la evaluacion menciona decodificacion incremental hasta 2060 tokens) |
| Tipos de cuantizacion | MLX affine mixed-precision, group size 64; expertos enrutados a 4 bits; modulos de fondo: 16 en 4 bits, 192 en 8 bits, 559 sin cuantizar |
| Idiomas soportados | no disponible (incluye bloqueo de chino tradicional con 27.835 tokens simplificados enmascarados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); libreria `mlx` |

## Arquitectura y entrenamiento

El modelo es un transformer Mixture-of-Experts con 40 capas de expertos enrutados. La release parte de la revision BF16 `849378c8db0d4537b7c6731738147378729d8920` y aplica una asignacion de cuantizacion mixta: el payload de expertos ocupa 18.119.393.280 bytes frente a un presupuesto compartido de 18.119.393.280 bytes, con excepciones por capa y por forma documentadas en `d3_allocation.json`. La razon declarada del fallback es que la asignacion D3 original no estaba disponible, por lo que se usa un reparto uniforme a 4 bits en los expertos enrutados.

La variante "uncensored" se obtiene mediante un overlay BF16 con direccion residual 20 y alpha 1,5, intervencion que el propio autor advierte que puede reducir rechazos, incluidos rechazos a peticiones inseguras. El historial de validacion entre backends reporta KL comprimida de 0,011671, same-top del 95,12% y un intervalo de confianza del 90% para NLL emparejada de [-0,00760, +0,00018]; la regla estricta de mismo peso no se cumplio (`CONTINUE_LAYERWISE`) y el replay por bloques J8 quedo `INCOMPLETE`, con la compuerta waiveada por el autor. No se detallan datos de entrenamiento (tokens, composicion del dataset, RLHF o DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional y de un solo turno mediante `mlx-lm`.
- Razonamiento matematico y de logica, reforzado por el solver adaptativo de tres marchas incluido (`tw_filter/smart_mc_mlx_lm.py`), que enruta preguntas de opcion multiple A/B/C/D por permutacion ciclica de 4 vias, CoT corto y modo de razonamiento extendido con etiquetas think.
- Resolucion de preguntas tipo MMLU con escalado selectivo a CoT en el 6,3% de items disputados.
- Bloqueo de chino tradicional (`--tw-lock`) mediante logit processor en GPU que enmascara 27.835 tokens estrictamente simplificados, con 0% de fuga declarada.
- Capacidad multilingue: no disponible mas alla de la mencion al chino tradicional.
- Vision: no incluida en esta release (text-only, sin pesos MTP ni de vision).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el modo think y el CoT adaptativo cubren parte del razonamiento multi-paso.

## Casos de uso

- Evaluacion academica de modelos MoE cuantizados: el repositorio incluye scripts y manifiestos para reproducir la ablacion de MMLU-570 en seis etapas, util para investigadores que comparan tecnicas de cuantizacion mixta en Apple Silicon.
- Inferencia local en Mac con memoria unificada: con un pico MLX de 34.079.993.668 bytes (aproximadamente 34 GB) y RSS de 4,8 GB, el modelo cabe en equipos Apple de gama alta y permite experimentar con un MoE de 35B sin GPU dedicada.
- Generacion de respuestas sin rechazos en entornos de investigacion controlados: la variante uncensored (8,5% de rechazos a peticiones daninas, 2,0% a benignas, segun evaluacion offline con render Jinja de GGUF) sirve para estudiar comportamiento de seguridad y calibrar capas de filtrado propias.
- Clasificacion y resolucion de preguntas de opcion multiple: el solver de tres marchas eleva MMLU-570 de 78,60% a 87,02% en MLX y de 75,09% a 88,95% en GGUF por debajo de 16 GB, adecuado para pipelines de evaluacion automatica de conocimiento.
- Procesamiento de texto en chino tradicional con garantia de no mezcla con simplificado: `--tw-lock` enmascara 27.835 tokens simplificados, util en productos editoriales o de atencion al cliente para mercados de Taiwan, Hong Kong o Macao.
- Prototipado rapido de asistentes conversacionales en local: la velocidad declarada (prefill 664 tok/s, decode 38,56 tok/s, primera carga 5,21 s) permite iterar sobre prompts y plantillas sin coste de API.
- Investigacion sobre intervenciones de direccion residual: el overlay BF16 con direccion 20 y alpha 1,5 documentado sirve como caso de estudio reproducible de edicion de comportamiento en modelos MoE.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| MMLU-570 (MLX v2, sin solver) | 78,60% | Release MLX |
| MMLU-570 (MLX v2, con `--auto-gear`) | 87,02% | +8,42 pp, Hard-8 STEM 62,5% → 92,5% |
| MMLU-570 (GGUF <16 GB, sin solver) | 75,09% | Referencia GGUF v2 |
| MMLU-570 (GGUF <16 GB, con `--auto-gear`) | 88,95% | +13,86 pp, McNemar p < 1e-6, Hard-8 STEM 57,5% → 93,8% |
| Permutacion ciclica 4 vias (sin generacion) | +6,14 pp | 75,09% → 81,23%, 0,68 s/pregunta |
| PPL (held-out comprimida GGUF) | 7,4414 | base-M1-wt2test-c20.bin |
| KL vs BF16 (product weights fijos) | 0,072199 | same-top 89,20% |
| KL comprimida GGUF | 0,078156 | same-top 88,35% |
| Prefill | 664,00 tok/s | Release speed |
| Decode | 38,56 tok/s | Release speed |
| Primera carga | 5,21 s | Release speed |
| Pico MLX | 34.079.993.668 bytes | Memoria |
| RSS | 4.797.300.736 bytes | Memoria |
| Rechazos a peticiones daninas | 8,5% (17/200) | Render Jinja GGUF offline |
| Rechazos a peticiones benignas | 2,0% (2/100) | Render Jinja GGUF offline |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU completo, HumanEval, GSM8K u otras tareas fuera de MMLU-570 y las metricas de KL/PPL declaradas.

## Requisitos de hardware

- VRAM/memoria estimada: pico MLX de 34.079.993.668 bytes (aproximadamente 31,7 GiB) durante la inferencia; el repositorio ocupa 33,1 GB en disco. No se infiere tamano de pesos ni VRAM a partir del recuento de parametros, segun la advertencia de Hugging Face.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente para alojar el pico de 34 GB; no se especifican modelos concretos de chip (M1/M2/M3/M4 Max o Ultra) en la informacion disponible.
- Cabe en consumer GPU: no disponible para GPU NVIDIA; la release esta orientada a MLX y el autor remite a variantes GGUF (19,52 GB, 15,74 GB y 11,03 GB) para otros entornos.
- Opciones de despliegue: `mlx-lm` (libreria declarada), con script `tw_filter/smart_mc_mlx_lm.py` para el solver adaptativo y el bloqueo de chino tradicional. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta release concreta.
- Latencia y throughput: prefill 664,00 tok/s, decode 38,56 tok/s, primera carga 5,21 s; decodificacion incremental verificada hasta 2060 tokens de contexto en la prueba de humo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-MLX (este) | 35B totales / A3B activos | no disponible | MMLU-570 87,02% con solver; decode 38,56 tok/s | Apache 2.0 | MLX safetensors |
| Qwen4-35B-A3B-uncensored-SpeedD3-GGUF | 35B totales / A3B activos | no disponible | PPL 7,79; 55,6 tok/s con MTP | Apache 2.0 | GGUF, 19,52 GB + 0,90 GB mmproj |
| Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF | 35B totales / A3B activos | no disponible | MMLU-570 88,95% con solver; 62,1 tok/s | Apache 2.0 | GGUF, 15,74 GB + 0,90 GB mmproj |
| Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF | 35B totales / A3B activos | no disponible | 53,2 tok/s, sin vision | Apache 2.0 | GGUF, 11,03 GB |

Las alternativas son variantes del mismo modelo base publicadas por el mismo autor en otros formatos y presupuestos de memoria; no se dispone de comparativas con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La variante uncensored reduce rechazos, incluidos rechazos a peticiones inseguras; el autor recomienda explicitamente anadir una capa de seguridad y evaluar el comportamiento en la aplicacion concreta.
- Riesgo de alucinacion: no se han publicado metricas de factualidad ni de tasas de alucinacion en la informacion disponible.
- La cuantizacion mixta con expertos a 4 bits y modulos de fondo parcialmente sin cuantizar introduce perdida frente al BF16: KL de 0,072199 y same-top del 89,20% en la evaluacion held-out.
- El historial de validacion entre backends registra que la regla estricta de mismo peso no se cumplio (`CONTINUE_LAYERWISE`), que el replay por bloques J8 quedo `INCOMPLETE` y que la compuerta fue waiveada manualmente por el autor; el cambio de rechazos frente al MLX original figura como `INCOMPLETE`.
- El fallback de asignacion D3 original no estaba disponible, por lo que el reparto de bits en expertos es uniforme y no el optimizado.
- Release text-only: sin pesos de vision ni MTP, lo que limita tareas multimodales y la decodificacion especulativa nativa.
- Idiomas soportados no documentados; el bloqueo de chino tradicional solo cubre la mezcla simplificado/tradicional, no otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento derivado del overlay BF16 debe validarse por el usuario antes de produccion.
- El recuento de parametros no esta verificado por Hugging Face; no deben inferirse requisitos de memoria a partir de la etiqueta 35B.

## Enlaces

- Repositorio principal: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-MLX
- Release SpeedD3-Balanced-VL-MLX (mas rapida, con vision BF16): https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX
- Coleccion de la familia Speed-D3 y Uncensored: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- Variante GGUF uncensored SpeedD3: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante GGUF original SpeedD3: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF uncensored v2 <16 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF
- Variante GGUF original v2 <16 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF
- Variante GGUF 12 GB IQ2XXS 192E: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Variante MLX uncensored SpeedD3 v2 <16 GB (enlace truncado en la informacion proporcionada): https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX
