# Goekdeniz-Guelmez/Omoikane-50M-PoC

## Resumen

Omoikane-50M-PoC es un checkpoint de prueba de concepto de un modelo de lenguaje hibrido de 48,9 millones de parametros, desarrollado por Goekdeniz-Guelmez y entrenado de principio a fin en un unico Mac mini con Apple M4 (32 GB de memoria unificada, sin CUDA). El objetivo del checkpoint no era producir un asistente utilizable, sino validar que una arquitectura concreta —que combina capas recurrentes Gated DeltaNet, atencion Multi-head Latent Attention, bloques Mixture-of-Experts de grano fino y una cabeza de prediccion multi-token— funciona correctamente con una receta de entrenamiento y un stack de Apple Silicon determinados antes de invertir unos tres dias de computo en la ejecucion completa de 1.000 millones de tokens.

El modelo tiene 10 capas mas una cabeza MTP, anchura 256, vocabulario de 131.072 tokens BPE a nivel de byte y un contexto de entrenamiento de 1.024 tokens, aunque el autor indica que funciona zero-shot hasta al menos 4.096. Se entreno desde inicializacion aleatoria durante una epoca sobre 103,7 millones de tokens de texto web educativo (dataset `mlx-community/fineweb-edu-100K`) en 6,8 horas, alcanzando una perdida de validacion de 4,0105 nats (perplejidad 55,2).

Es relevante ahora porque demuestra empiricamente que es viable entrenar arquitecturas hibridas modernas (lineales + atencion completa + MoE) en hardware de consumo Apple, con un kernel Metal personalizado para la recurrencia Gated Delta y una velocidad de unas 4.000-4.300 tokens por segundo. La licencia MIT y el formato safetensors facilitan su inspeccion y reproduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (lineal recurrente) + Multi-head Latent Attention + MoE de grano fino + cabeza MTP |
| Parametros totales | 48.922.112 (48,9 M) |
| Parametros activos | ~41,8 M por token (33,6 M de embedding atado + 15,4 M de tronco) |
| Longitud de contexto | 1.024 tokens en entrenamiento; funciona zero-shot hasta al menos 4.096 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (custom_code, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo mezcla dos tipos de mezcladores de secuencia. Ocho de las diez capas son Gated DeltaNet (GDN), capas recurrentes de tiempo lineal con estado de tamano fijo por cabeza, actualizadas mediante la regla delta con compuerta `S_t = α_t (I − β_t k_t k_tᵀ) S_{t−1} + β_t k_t v_tᵀ`. Estas capas cuestan O(1) por token en inferencia y no tienen nocion de posicion absoluta. Las capas 3 y 7 son de atencion Multi-head Latent Attention (MLA) completa, con cache KV comprimida de bajo rango (64 + 16 valores por token y capa), RoPE desacoplado y compuerta de salida sigmoide. Los bloques feed-forward de las capas 1 a 8 son MoE de grano fino con 16 expertos pequenos (96 de dimension), enrutamiento sigmoide top-4 con limitacion de grupo (2 de 4 grupos), un experto compartido y balanceo de carga sin perdida auxiliar (sesgo por experto ajustado tras cada paso). Las capas 0 y 9 son SwiGLU densas. Una cabeza de prediccion multi-token (MTP) predice el token t+2, anadiendo senal de entrenamiento y sirviendo como modelo borrador para decodificacion especulativa.

El entrenamiento consistio en un barrido de optimizador sobre 1.000 documentos (Muon supero a AdamW en 0,54 nats y a Lion en 0,68), un port a MLX con kernel Metal personalizado para la recurrencia GDN (unas 4.100 tokens/s, 1,8x la implementacion PyTorch/MPS) y el preentrenamiento PoC: 6.329 pasos de optimizador x 16.384 tokens (micro-lote 8 x 1.024, 2 pasos de acumulacion de gradiente). Se uso Muon (Nesterov 0,95, 5 pasos Newton-Schulz) para matrices ocultas y AdamW para embedding, router, normas y escalares, con weight decay 0,1 y schedule WSD (5% warmup, constante 6e-3, decaimiento lineal a 6e-4 en el ultimo 20%). La perdida combina CE de siguiente token + 0,1 x CE de MTP (25% de posiciones) + 1e-4 de balanceo MoE. Precision fp32 en pesos, GEMM de vocabulario en bf16, MLX 0.32 y `mx.compile`. Memoria pico de 13,1 GB.

## Capacidades

- Generacion de texto en ingles fluido, con conocimiento limitado por el tamano y los datos.
- Modelado de lenguaje base: no hay ajuste por instrucciones (no es un asistente).
- Razonamiento gramatical: 72,9% en BLiMP frente al 50% de azar.
- Conocimiento cientifico basico: 60,0% en SciQ, 54,6% en PIQA, 39,2% en ARC-Easy.
- Prediccion multi-token mediante la cabeza MTP, utilizable como borrador para decodificacion especulativa.
- Capacidad de generalizacion de longitud gracias a las capas GDN sin posicion absoluta (hasta 4.096 tokens zero-shot).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.
- Multilingue: no, solo ingles.

## Casos de uso

- Validacion de arquitecturas hibridas: sirve como banco de pruebas para investigadores que quieran reproducir o modificar la combinacion GDN + MLA + MoE en hardware Apple antes de escalar a modelos mayores.
- Decodificacion especulativa: la cabeza MTP puede actuar como modelo borrador en un esquema de self-speculative decoding para acelerar la inferencia del propio modelo o de variantes mayores de la familia.
- Experimentos de entrenamiento en Apple Silicon: el checkpoint y el kernel Metal GDN permiten estudiar el rendimiento de MLX frente a PyTorch/MPS en tareas de preentrenamiento reales.
- Investigacion de enrutamiento MoE: con 16 expertos y balanceo sin perdida auxiliar, es util para analizar el comportamiento de routers sigmoides con limitacion de grupo en modelos pequenos.
- Evaluacion de generalizacion de longitud: las capas GDN sin posicion absoluta permiten estudiar como se degrada la perplejidad al extrapolar de 1.024 a 4.096 tokens.
- Docencia y divulgacion: modelo pequeno (0,2 GB de repo) que cabe en cualquier equipo y permite explicar de forma tangible conceptos de atencion lineal, MLA y MoE.
- Generacion de texto de dominio educativo en ingles a pequena escala, siempre que se acepte su conocimiento limitado y la ausencia de alineacion.

## Benchmarks y rendimiento

Perdida en conjuntos retenidos:

| Conjunto | Perdida | Perplejidad | Nota |
|---|---|---|---|
| fineweb-edu validacion (en dominio) | 4,011 | 55,2 | |
| Ultra-FineWeb test (web, fuente no vista) | 4,122 | 61,7 | brecha de transferencia pequena |
| UltraData-Math test | 4,637 | 103,3 | matematicas nunca vistas |
| UltraData-Code test | 5,299 | 200,2 | codigo nunca visto |

Benchmarks zero-shot (1.000 ejemplos por tarea, BLiMP 938 pares sobre 67 fenomenos, prompts y scoring de loglikelihood estilo lm-evaluation-harness con arnes MLX propio):

| Tarea | Precision | Azar |
|---|---|---|
| BLiMP (gramatica) | 72,9% | 50% |
| SciQ | 60,0% | 25% |
| PIQA | 54,6% | 50% |
| ARC-Easy | 39,2% (norm. 36,4%) | 25% |

Evolucion de la perdida de validacion durante el entrenamiento:

| Paso | 250 | 1.000 | 2.000 | 3.000 | 4.000 | 5.000 | 6.000 | 6.329 |
|---|---|---|---|---|---|---|---|---|
| Perdida val. | 5,847 | 4,828 | 4,547 | 4,435 | 4,380 | 4,333 | 4,094 | 4,0105 |
| Perplejidad | 346 | 125 | 94 | 84 | 80 | 76 | 60 | 55,2 |

No se han publicado comparaciones directas con otros modelos en la informacion disponible; el autor advierte que, al usar un arnes propio, las comparaciones con otros papers son aproximadas.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 0,2 GB en safetensors (fp32); la inferencia en bf16/fp16 requeriria del orden de 0,1 GB de pesos, mas cache y activaciones, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo se entreno en Apple M4 (32 GB unificados). En CUDA, una RTX 3060 o superior es mas que suficiente.
- Cabe en GPU de consumo: si, en practicamente todas (incluso integradas con suficiente memoria).
- Opciones de despliegue: transformers con `trust_remote_code` (requiere el codigo personalizado de la arquitectura); el autor usa MLX en Apple Silicon. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: durante el entrenamiento se alcanzaron unas 4.000-4.300 tokens/s en Mac mini M4 con 13,1 GB de memoria pico; no se publican cifras de inferencia.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con modelos de la misma categoria en la informacion proporcionada. Como referencia estructural, la familia de modelos hibridos lineales (por ejemplo, variantes basadas en Mamba o RWKV) y los transformers pequenos de tamano similar (~50 M de parametros) son las alternativas conceptuales, pero no hay datos de rendimiento comparables en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Omoikane-50M-PoC | 48,9 M (~41,8 M activos) | 1.024 (zero-shot 4.096) | MIT | Hugging Face |
| Alternativas hibridas lineales | no disponible | no disponible | no disponible | no disponible |
| Transformers densos ~50 M | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un checkpoint de investigacion, no un asistente: no tiene ajuste por instrucciones ni alineacion.
- Conocimiento muy limitado por el tamano (48,9 M) y por los 103,7 M de tokens de entrenamiento.
- Alto riesgo de alucinacion en dominios fuera de los datos educativos web vistos.
- Solo ingles; sin capacidades multilingues.
- Contexto de entrenamiento corto (1.024 tokens); la extension a 4.096 es zero-shot y no garantizada.
- Rendimiento pobre en matematicas y codigo (perplejidades de 103,3 y 200,2 en conjuntos no vistos).
- Requiere `trust_remote_code` por la arquitectura personalizada, lo que implica ejecutar codigo del autor.
- No se documentan sesgos especificos, pero al entrenarse sobre fineweb-edu es probable que herede sesgos del texto web educativo.
- Licencia MIT: permite uso comercial, pero el modelo no esta pensado para produccion.
- El autor indica que una ejecucion mayor de 1.000 millones de tokens, extension de contexto a 4.096, SFT y entrenamiento de preferencias estan en curso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Goekdeniz-Guelmez/Omoikane-50M-PoC
- Pagina del proyecto: https://goekdeniz-guelmez.github.io/Omoikane/
- Playground local en navegador: https://goekdeniz-guelmez.github.io/Omoikane/#playground
- Dataset de entrenamiento: https://huggingface.co/datasets/mlx-community/fineweb-edu-100K
