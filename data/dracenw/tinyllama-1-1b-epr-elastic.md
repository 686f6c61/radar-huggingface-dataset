# DracenW/TinyLlama-1.1B-EPR-Elastic

## Resumen

TinyLlama-1.1B-EPR-Elastic es un checkpoint experimental de investigacion derivado de TinyLlama-1.1B (1.100,05M de parametros) mediante una cirugia de arquitectura que elimina en sitio 22,17M de parametros de las matrices Q/K y sustituye el mecanismo de atencion por un esquema denominado EPR (Elastic Positional Routing) con scoring de distancia L2-RBF compartida, decaimiento guiado por contenido, un attention sink de valor cero y reciclado local de paginas KV. Lo desarrolla el autor DracenW y se publica bajo licencia Apache-2.0.

El interes del modelo no es su rendimiento bruto, sino el estudio controlado que documenta: que ocurre cuando se recortan el 25% de los pesos Q/K entrenados durante 3T de tokens y solo se "curan" durante 300 pasos (9,83M de tokens de FineWeb-Edu, 47 minutos en una unica NVIDIA L4). El resultado es un modelo de 1.077,88M de parametros que evita el colapso de perplejidad de TinyLlama sin escalado de RoPE en contextos de 3K-4K (PPL 14,69 frente a 13.399,39 del base), pero que pierde aproximadamente un 25% de perplejidad in-domain y toda la capacidad de recuperacion exacta tipo passkey.

Es relevante ahora como pieza de investigacion reproducible sobre cirugia de arquitectura y atencion de largo contexto de bajo coste, no como modelo listo para produccion: se trata de un checkpoint experimental con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de TinyLlama-1.1B, con atencion EPR (scoring L2-RBF compartido, decaimiento por contenido, attention sink, reciclado de paginas KV), 22 capas, head_dim 64 |
| Parametros totales | 1.077,88M (base: 1.100,05M; recorte neto de -22.166.760 parametros Q/K) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Entrenamiento base 2.048 tokens; evaluado hasta 4K con perfil de perplejidad estable, sin YaRN/NTK |
| Tipos de cuantizacion | No disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (checkpoint `epr_elastic_1b_cpt_bf16.pt`), bfloat16; tamano del repo 2,2 GB |

## Arquitectura y entrenamiento

El modelo parte de TinyLlama/TinyLlama-1.1B-intermediate-step-1431k-3T (entrenado con 3T de tokens) y aplica una cirugia de arquitectura en sitio: se eliminan 22,17M de parametros de las proyecciones Q/K en 22 capas sin anadir padding en V, empaquetando productos internos direccionales, scoring de distancia L2-RBF compartida y un attention sink dentro de head_dim = 64. La atencion resultante combina decaimiento local guiado por contenido con un mecanismo de reciclado de paginas KV (eviccion con ventana W), implementado con modulos PyTorch y kernels Triton (paged attention, flex attention).

El entrenamiento posterior a la cirugia es minimo: 300 pasos sobre 9,83M de tokens de HuggingFaceFW/fineweb-edu (0,00033% de los 3T originales), 47 minutos en una NVIDIA L4 de 22 GiB, sin destilacion. El autor documenta explicitamente que esta presupuesto es demasiado corto para activar la cabeza global NoPE inicializada (v0_init = +1.8), por lo que el checkpoint se comporta predominantemente como un modelo de lenguaje de decaimiento local (~256 tokens). Se incluye un control intacto (`base_1b_cpt`) entrenado con los mismos 300 pasos y sin recorte de pesos para aislar el efecto de la arquitectura.

## Capacidades

- Generacion de texto autoregresiva en ingles con decodificacion greedy o muestreo.
- Razonamiento de sentido comun y comprension lectora a corto contexto: retiene el 93,9% nominal (58,05% frente a 61,80%) en la media de 5 tareas multiple-choice.
- Estabilidad de perplejidad en contextos largos (hasta 4K) sin escalado de RoPE, con PPL 14,69 en [3K:4K] frente al colapso del base.
- Tolerancia a eviccion agresiva de KV cache: con W=256 y un 71,9% de KV evictado a 4K, la PPL solo sube 0,02 puntos (14,69 a 14,71).
- No soporta tool calling ni function calling de forma documentada.
- No soporta modo de razonamiento explicito (thinking) ni capacidades de vision o audio.
- Multilingue: solo ingles.
- Recuperacion exacta tipo passkey: 0,0% a 1K, 2K y 3,5K (frente a 100% a 1K en el base).

## Casos de uso

- Investigacion reproducible sobre cirugia de arquitectura: el checkpoint permite replicar el experimento de recorte de pesos Q/K y curacion corta con el codigo de github.com/Dracen-W/epr-attention, comparando contra el control `base_1b_cpt` incluido en los benchmarks.
- Estudio de atencion de largo contexto de bajo coste: sirve para analizar mecanismos de decaimiento local, attention sinks y reciclado de paginas KV en modelos de ~1B, con perfil de perplejidad 0-4K documentado y reproducible.
- Validacion de esquemas de eviccion de KV cache: al mantener PPL casi identica con un 71,9% de KV evictado a W=256, es un banco de pruebas para politicas de memoria en inferencia con paged attention.
- Experimentos de destilacion o continuacion de preentrenamiento: como checkpoint intermedio con arquitectura modificada, puede servir de punto de partida para estudiar cuanto entrenamiento adicional hace falta para activar la cabeza global NoPE y recuperar passkey.
- Evaluacion comparativa de trade-offs parametros-rendimiento: util en articulos o tesis que midan el coste de eliminar el 25% de Q/K en un modelo de 3T de tokens.
- Pruebas de integracion de kernels Triton y flex attention: los tags del repo (triton, paged-attention, flex-attention) indican que el codigo asociado es el interes principal para desarrolladores de infraestructura de inferencia.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni agentes, dado el 0% de passkey y la caida de perplejidad in-domain.

## Benchmarks y rendimiento

Evaluacion zero-shot multiple-choice (N=400 por tarea; * = acc_norm):

| Modelo | Parametros | ARC-Easy | HellaSwag* | WinoGrande | PIQA* | BoolQ* | Media 5 tareas | Retencion vs 3T |
|---|---|---|---|---|---|---|---|---|
| TinyLlama-1.1B (3T) | 1.100,05M | 62,25% | 53,50% | 55,25% | 73,00% | 65,00% | 61,80% | 100,0% |
| base_1b_cpt (control 300 pasos) | 1.100,05M | 60,75% | 52,75% | 59,50% | 74,00% | 65,25% | 62,45% | 101,1% |
| TinyLlama-1.1B-EPR-Elastic | 1.077,88M | 57,75% | 47,00% | 53,50% | 70,75% | 61,25% | 58,05% | 93,9% nominal / ~80-83% sobre azar |

Perfil de perplejidad 0-4K y passkey (80 ensayos por longitud; baselines sin YaRN):

| Modelo | PPL [0:1K] | PPL [1K:2K] | PPL OOD [2K:3K] | PPL OOD [3K:4K] | Passkey @1K / @2K / @3.5K |
|---|---|---|---|---|---|
| TinyLlama-1.1B (3T) | 5,06 | 8,82 | 1.444,35 | 12.829,90 | 100,0% / 83,8% / 0,0% |
| base_1b_cpt (control) | 5,08 | 8,92 | 1.760,35 | 13.399,39 | 100,0% / 12,5% / 0,0% |
| EPR-Elastic (KV completo) | 6,33 (+24,6%) | 11,29 (+26,6%) | 12,26 | 14,69 | 0,0% / 0,0% / 0,0% |
| EPR-Elastic + W=256 (-71,9% KV @4K) | 6,40 | 11,40 | 12,36 | 14,71 | 0,0% / 0,0% / 0,0% |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,2-2,5 GB de pesos mas KV cache; el repo ocupa 2,2 GB.
- GPU utilizada en el desarrollo: una unica NVIDIA L4 de 22 GiB para los 300 pasos de curacion (47 minutos) y para toda la evaluacion.
- Cabe en GPU consumer: si, en cualquier GPU con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090, etc.) en bfloat16 o cuantizado.
- Opciones de despliegue: el checkpoint se publica en formato PyTorch (.pt) con modulos Triton personalizados; no hay conversiones GGUF ni soporte documentado en llama.cpp, Ollama, vLLM o TGI. El codigo de referencia esta en github.com/Dracen-W/epr-attention.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media 5 tareas | PPL [3K:4K] | Passkey @1K | Licencia |
|---|---|---|---|---|---|---|
| TinyLlama-1.1B (3T) | 1.100,05M | 2.048 (entrenamiento) | 61,80% | 12.829,90 | 100,0% | Apache-2.0 |
| base_1b_cpt (control) | 1.100,05M | 2.048 (entrenamiento) | 62,45% | 13.399,39 | 100,0% | Apache-2.0 |
| TinyLlama-1.1B-EPR-Elastic | 1.077,88M | 2.048 (entrenamiento), evaluado a 4K | 58,05% | 14,69 | 0,0% | Apache-2.0 |

Frente a los dos modelos de la misma familia, EPR-Elastic sacrifica ~3,8-4,4 puntos de media en multiple-choice y toda la recuperacion passkey a cambio de estabilidad de perplejidad en contextos de 3K-4K y tolerancia a eviccion de KV. No se dispone de comparativas con otros modelos de ~1B fuera de la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental de investigacion: 0 descargas y 0 likes en el momento de la consulta; no esta pensado para produccion.
- Caida de perplejidad in-domain de ~25% respecto al base (5,08 a 6,33 en [0:1K]; 8,92 a 11,29 en [1K:2K]).
- Recuperacion exacta passkey: 0,0% a 1K, 2K y 3,5K, frente a 100% a 1K en TinyLlama base. El modelo se comporta como un LM de decaimiento local (~256 tokens).
- La cabeza global NoPE queda practicamente inactiva (v0_init = +1.8) por el presupuesto de curacion insuficiente (9,83M tokens); se requeriria entrenamiento adicional para activarla.
- Solo ingles; sin soporte multilingue.
- Sin tool calling, sin modo thinking, sin vision ni audio.
- Riesgo de alucinacion no cuantificado en la informacion disponible; dado el deterioro de perplejidad, es previsible un aumento respecto al base.
- Licencia Apache-2.0 permite uso comercial, pero los pesos derivan de TinyLlama (Apache-2.0) y el autor indica "Built with Meta Llama 2"; conviene revisar las condiciones de la licencia Llama 2 aplicables a modelos derivados antes de uso comercial.
- Los nombres internos del codigo (`use_wormhole`, `attn_vacuum`) son alias informales; no implican mecanismos distintos de los descritos.
- No hay formatos GGUF ni integracion documentada con motores de inferencia estandar.

## Enlaces

- Hugging Face: https://huggingface.co/DracenW/TinyLlama-1.1B-EPR-Elastic
- Repositorio de codigo y benchmarks: https://github.com/Dracen-W/epr-attention
- Release v3.0: https://github.com/Dracen-W/epr-attention/releases/tag/3.0
- Muestras cualitativas: https://github.com/Dracen-W/epr-attention/blob/main/docs/QUALITATIVE_SAMPLES.md
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-intermediate-step-1431k-3T
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
