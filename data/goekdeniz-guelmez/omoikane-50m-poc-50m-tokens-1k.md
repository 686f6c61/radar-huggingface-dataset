# Goekdeniz-Guelmez/Omoikane-50M-PoC-50M-Tokens-1K

## Resumen

Omoikane-50M-PoC-50M-Tokens-1K es un checkpoint de prueba de concepto (PoC) de un modelo de lenguaje hibrido de 48,9 millones de parametros, desarrollado por Goekdeniz-Guelmez y entrenado de principio a fin en un unico Mac mini con Apple M4 y 32 GB de memoria unificada, sin GPU CUDA. El objetivo del PoC era validar, antes de acometer una ejecucion completa de 1.000 millones de tokens (unos tres dias de computo en el mismo equipo), que la arquitectura, la receta de entrenamiento y el stack de entrenamiento sobre Apple Silicon funcionaban correctamente.

El modelo combina capas recurrentes lineales Gated DeltaNet con capas de atencion completa Multi-head Latent Attention (MLA), bloques de mezcla de expertos (MoE) de grano fino y una cabeza de prediccion multi-token (MTP). Se entreno desde inicializacion aleatoria durante una epoca sobre 103,7 millones de tokens de texto web educativo, en 6,8 horas, alcanzando una perdida de validacion de 4,0105 nats (perplejidad 55,2).

Es relevante como pieza de investigacion reproducible: demuestra que es posible entrenar una arquitectura hibrida moderna con un kernel Metal personalizado a unos 4.100 tokens/s en hardware de consumo Apple. No es un asistente: no tiene ajuste por instrucciones y su conocimiento es muy limitado. La ejecucion completa de 1.000 millones de tokens, la extension de contexto a 4.096 tokens, el SFT y el entrenamiento de preferencias estan en curso en el proyecto principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (recurrente lineal) + Multi-head Latent Attention + MoE de grano fino + cabeza MTP |
| Parametros totales | 48.922.112 (48,9 M): 33,6 M de embedding atado + 15,4 M de tronco |
| Parametros activos | ~41,8 M por token (MoE con 16 expertos, top-4) |
| Longitud de contexto | 1.024 tokens entrenados; funciona zero-shot hasta al menos 4.096 |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32/bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, con custom_code) |

## Arquitectura y entrenamiento

La arquitectura dispone de 10 capas mas la cabeza MTP. Ocho de las diez capas son Gated DeltaNet: capas recurrentes de tiempo lineal con un estado de tamano fijo por cabeza, actualizado mediante la regla delta con compuerta `S_t = α_t (I − β_t k_t k_tᵀ) S_{t−1} + β_t k_t v_tᵀ`. Estas capas cuestan O(1) por token en inferencia y carecen de nocion de posicion absoluta. Las capas 3 y 7 son MLA con atencion completa para recuperacion exacta, cache KV comprimida de bajo rango (64 + 16 valores por token y capa), RoPE desacoplado y compuerta de salida sigmoide. Los bloques feed-forward de las capas 1 a 8 son MoE de grano fino con 16 expertos pequenos de dimension 96, enrutamiento sigmoide top-4 dentro de 2 de 4 grupos, un experto compartido y equilibrado de carga sin perdida auxiliar (sesgo por experto ajustado tras cada paso). Las capas 0 y 9 son SwiGLU densas. El ancho es d = 256, con 4 cabezas GDN (K = V = 64, chunk 128) y 4 cabezas MLA (rango q 128, rango kv 64, 48 dimensiones nope + 16 RoPE, θ = 1e5). El vocabulario es un BPE byte-level de 131.072 tokens con embedding de entrada/salida atado.

El entrenamiento se realizo en tres fases. Primero, un barrido de optimizador y tasa de aprendizaje sobre 1.000 documentos (10 pruebas de 59 pasos): Muon supero a AdamW en 0,54 nats y a Lion en 0,68 en sus mejores tasas; el ganador fue Muon con lr 6e-3 y esquema warmup-stable-decay (WSD). Segundo, el port a MLX con un kernel Metal personalizado para la recurrencia gated-delta, que rindio unos 4.100 tokens/s (1,8 veces la implementacion PyTorch/MPS, con matematicas identicas verificadas capa a capa y gradiente a gradiente). Tercero, el preentrenamiento del PoC: 6.329 pasos de optimizador sobre ventanas empaquetadas de 1.024 tokens (micro-lote 8, 2 pasos de acumulacion, 16.384 tokens por paso), con Muon (Nesterov 0,95, 5 pasos Newton-Schulz, RMS-matched) para matrices ocultas y AdamW para embedding, router, normalizaciones y escalares (wd 0,1). La funcion de perdida combina CE de siguiente token, 0,1 × CE de MTP (25 % de posiciones) y 1e-4 de equilibrio MoE. Se uso fp32 en pesos, bf16 en GEMM de vocabulario, MLX 0.32 y `mx.compile`. El entrenamiento fue estable, sin picos de perdida y con norma de gradiente entre 0,2 y 0,45.

## Capacidades

- Generacion de texto en ingles con fluidez, sin ajuste por instrucciones.
- Razonamiento gramatical basico (BLiMP 72,9 % frente al 50 % de azar).
- Conocimiento cientifico elemental (SciQ 60,0 % frente al 25 % de azar).
- Razonamiento fisico cotidiano limitado (PIQA 54,6 % frente al 50 % de azar).
- Razonamiento de sentido comun basico (ARC-Easy 39,2 %, normalizado 36,4 %).
- Prediccion multi-token (t+2) mediante la cabeza MTP, utilizable como modelo borrador para decodificacion especulativa propia.
- Capacidad zero-shot de generalizar a contextos de hasta al menos 4.096 tokens pese a entrenarse con 1.024.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de vision, audio ni modo de razonamiento explicito.
- Multilingue: no, unicamente ingles.

## Casos de uso

- Investigacion de arquitecturas hibridas: sirve como referencia reproducible para estudiar el comportamiento de Gated DeltaNet combinado con MLA y MoE a escala pequena, con curvas de perdida y configuracion completas publicadas.
- Prueba de stacks de entrenamiento en Apple Silicon: util para validar pipelines MLX con kernels Metal personalizados antes de escalar a ejecuciones mayores, dado que el autor documenta el rendimiento (4.000-4.300 tokens/s, 13,1 GB de pico) y la equivalencia numerica con PyTorch.
- Decodificacion especulativa: la cabeza MTP puede actuar como modelo borrador para acelerar la generacion de un modelo mayor en el mismo dispositivo, aprovechando su bajo coste de inferencia.
- Experimentos de eficiencia de inferencia: sus capas recurrentes de coste O(1) por token y su cache KV comprimida permiten medir latencia y memoria en dispositivos con recursos limitados, como portatiles Apple.
- Filtrado o puntuacion de texto educativo: con su perplejidad calibrada sobre fineweb-edu (55,2), puede emplearse como modelo de puntuacion para detectar texto de baja calidad en corpus web.
- Demostracion educativa: el playground del proyecto permite conversar con el modelo localmente en el navegador, lo que resulta util para ilustrar el comportamiento de un modelo pequeno sin ajuste por instrucciones.
- Prototipado de tokenizadores y vocabularios: su BPE byte-level de 131.072 tokens y embedding atado sirven para probar decisiones de vocabulario a bajo coste.

## Benchmarks y rendimiento

Perdida en conjuntos de evaluacion:

| Conjunto | Perdida (nats) | Perplejidad | Nota |
|---|---|---|---|
| fineweb-edu validacion (en dominio) | 4,011 | 55,2 | |
| Ultra-FineWeb test (web, fuente no vista) | 4,122 | 61,7 | brecha de transferencia pequena |
| UltraData-Math test | 4,637 | 103,3 | matematicas nunca vistas en entrenamiento |
| UltraData-Code test | 5,299 | 200,2 | codigo nunca visto en entrenamiento |

Benchmarks zero-shot (1.000 ejemplos por tarea; BLiMP con 938 pares sobre 67 fenomenos; evaluacion estilo lm-evaluation-harness con scoring de loglikelihood en un arnes MLX propio, por lo que las comparaciones con otros trabajos son aproximadas):

| Tarea | Precision | Azar |
|---|---|---|
| BLiMP (gramatica) | 72,9 % | 50 % |
| SciQ | 60,0 % | 25 % |
| PIQA | 54,6 % | 50 % |
| ARC-Easy | 39,2 % (normalizado 36,4 %) | 25 % |

Evolucion de la perdida de validacion durante el entrenamiento:

| Paso | 250 | 1.000 | 2.000 | 3.000 | 4.000 | 5.000 | 6.000 | 6.329 |
|---|---|---|---|---|---|---|---|---|
| Perdida | 5,847 | 4,828 | 4,547 | 4,435 | 4,380 | 4,333 | 4,094 | 4,0105 |
| Perplejidad | 346 | 125 | 94 | 84 | 80 | 76 | 60 | 55,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,2 GB en el repositorio; con pesos fp32 el modelo cabe holgadamente en menos de 1 GB de memoria.
- GPU recomendadas: cualquier GPU consumer moderna es sobredimensionada; el modelo se entreno y ejecuta en un Mac mini M4 con 32 GB de memoria unificada (pico de 13,1 GB durante el entrenamiento, no en inferencia).
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU; tambien en Apple Silicon via MLX.
- Opciones de despliegue: transformers con `custom_code` (requiere cargar el codigo personalizado del repositorio), MLX en Apple Silicon; no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: durante el entrenamiento se alcanzaron 4.000-4.300 tokens/s en un Mac mini M4; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

No se dispone de comparaciones directas publicadas con modelos de la misma categoria en la informacion proporcionada. Como referencia de escala, un modelo denso de ~50 M de parametros entrenado con un corpus similar seria el comparable natural, pero no se aportan datos de terceros. Los benchmarks del autor advierten que el arnes de evaluacion es propio y las comparaciones con otros trabajos son aproximadas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Omoikane-50M-PoC | 48,9 M (~41,8 M activos) | 1.024 entrenados / 4.096 zero-shot | MIT | Hugging Face |
| Alternativas de ~50 M densos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un checkpoint de investigacion, no un asistente: no tiene ajuste por instrucciones ni entrenamiento de preferencias, por lo que no sigue instrucciones de forma fiable.
- Conocimiento muy limitado: entrenado con solo 103,7 millones de tokens, su cobertura factual es minima.
- Riesgo alto de alucinacion en cualquier consulta que requiera conocimiento del mundo.
- Rendimiento bajo en tareas de sentido comun y razonamiento (ARC-Easy 39,2 %, PIQA 54,6 %), apenas por encima del azar en algunos casos.
- Matematicas y codigo practicamente no aprendidos (perplejidades de 103,3 y 200,2 respectivamente).
- Solo ingles; no soporta otros idiomas.
- Contexto entrenado de solo 1.024 tokens, aunque generaliza zero-shot hasta 4.096; no se garantiza estabilidad mas alla.
- Licencia MIT: permite uso comercial, pero el modelo carece de la calidad necesaria para produccion.
- Requiere cargar codigo personalizado (`custom_code`) en transformers, lo que implica ejecutar codigo del repositorio; conviene auditar antes de desplegar.
- Las cifras de benchmarks provienen de un arnes MLX propio y no son directamente comparables con resultados de lm-evaluation-harness estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Goekdeniz-Guelmez/Omoikane-50M-PoC-50M-Tokens-1K
- Pagina del proyecto: https://goekdeniz-guelmez.github.io/Omoikane/
- Playground en navegador: https://goekdeniz-guelmez.github.io/Omoikane/#playground
- Dataset de entrenamiento: https://huggingface.co/datasets/mlx-community/fineweb-edu-100K
