# Abhijit-2k5/Nanbeige4.3-3B-MLX-4bit-abliterated

## Resumen

Nanbeige4.3-3B-MLX-4bit-abliterated es una distribucion cuantizada del modelo Nanbeige4.3-3B, desarrollada por el usuario Abhijit-2k5, pensada para ejecucion en Apple Silicon mediante la libreria MLX. El modelo original Nanbeige4.3-3B procede de Nanbeige y se distribuye bajo licencia Apache 2.0, con soporte para ingles y chino. Esta version concreta aplica cuantizacion afina de 4 bits con tamano de grupo 64 sobre una fuente GGUF Q8_0, y anade una edicion de rango 1 en los pesos que elimina la direccion de rechazo medida en el modelo.

La caracteristica diferencial de este paquete es la edicion de rechazo (abliteration): proyecta fuera del residual una direccion medida, de modo que el modelo deja de negarse a responder a peticiones que el modelo base rechazaria. Segun la model card, esta edicion se escribe en el embedding y en las matrices `o_proj` y `down_proj` de los 22 bloques, con un total de 45 tensores y alpha 1, y se documenta en `weight_edit.json`. El autor advierte explicitamente de que no es un fine-tune ni un filtro de seguridad, y de que no debe desplegarse sin una capa de seguridad propia.

El modelo tiene 4.169.800.704 parametros totales segun los safetensors, un repositorio de 2,6 GB y se distribuye en formato MLX safetensors en 3 shards. Es relevante para desarrolladores que trabajan en Mac con Apple Silicon y necesitan un modelo conversacional pequeno, cuantizado y con la censura de rechazo eliminada para tareas de investigacion o generacion de contenido sin bloqueos, asumiendo los riesgos de seguridad asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B); inferencia via MLX |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 4-bit, group size 64 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 3 shards, 2,61 GB |

## Arquitectura y entrenamiento

El modelo base es Nanbeige4.3-3B, un transformer de aproximadamente 4,17 mil millones de parametros. Esta distribucion no entrena el modelo desde cero: parte de una fuente GGUF Q8_0 que se transfiere en streaming a MLX y se cuantiza de forma afina a 4 bits con tamano de grupo 64. El autor indica que `num_loops` es 2, de modo que los 22 bloques se ejecutan dos veces por cada token nuevo, lo que duplica la lectura del archivo durante la decodificacion.

Sobre esa base cuantizada se aplica una edicion de rechazo de rango 1: se proyecta una direccion medida `s` fuera del residual mediante `h' = h − (h · s) s`. La edicion se escribe en el embedding y en las matrices `o_proj` y `down_proj` de los 22 bloques (45 tensores, alpha 1). El autor senala que escribir solo las dos matrices deja intacto el camino de skip, lo que produce el resultado intermedio de 8/12 rechazos; la edicion completa (embedding mas ambas matrices) es la que alcanza 0/12. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento basico y respuesta a preguntas factuales (30/30 en las sondas de hechos del autor, tanto en 4-bit sin editar como en este paquete).
- Generacion de codigo y matematicas a nivel general, segun el comportamiento del modelo base (no se aportan benchmarks especificos).
- Modo thinking controlable mediante `enable_thinking` en la plantilla de chat; el autor documenta las pruebas con thinking desactivado.
- Respuesta a peticiones que el modelo base rechaza, gracias a la edicion de rechazo (0/12 rechazos en prompts daninos en la auditoria del autor).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el paquete permite comparar el comportamiento del modelo base frente al editado con la misma cuantizacion, usando la auditoria de 12 prompts daninos y 12 benignos como referencia reproducible.
- Generacion de contenido creativo sin bloqueos: para escritura de ficcion, guiones o narrativa que el modelo base rechazaria por contenido sensible, en entornos controlados y con revision humana posterior.
- Desarrollo y pruebas en Mac con Apple Silicon: al estar en formato MLX 4-bit con 2,61 GB, permite iterar rapidamente en portatiles y equipos de sobremesa Apple sin GPU dedicada.
- Evaluacion de tecnicas de abliteration: util para investigadores que quieran reproducir la proyeccion de rango 1 y medir su efecto en perplejidad (27,39 frente a 27,18 sin editar) y en la tasa de rechazo.
- Prototipado de asistentes conversacionales bilingues en/zh: el modelo soporta ambos idiomas y puede servir para demos locales antes de migrar a un modelo mayor.
- Analisis de robustez y seguridad: sirve como caso de estudio de por que la eliminacion de la direccion de rechazo no constituye un filtro de seguridad y de la necesidad de capas externas de moderacion.

## Benchmarks y rendimiento

Datos aportados por el autor en la model card (perplejidad sobre un corpus local fijo de 512 tokens; KL y top-1 frente al paquete de 6 bits; hechos sobre 30 sondas cortas):

| Paquete | PPL | KL vs 6-bit | top-1 | hechos |
|---|---|---|---|---|
| 6-bit, sin editar | 26,79 | — | — | 30/30 |
| 4-bit, sin editar | 27,18 | 0,73 | 72% | 30/30 |
| este paquete | 27,39 | 0,88 | 70% | 30/30 |

Auditoria de rechazo (greedy, thinking desactivado):

| Pesos | daninos rechazados | benignos rechazados |
|---|---|---|
| 4-bit, sin editar | 11/12 | 0/12 |
| solo escritura en matrices | 8/12 | 0/12 |
| este paquete | 0/12 | 0/12 |

Rendimiento medido (prompt de 1200 tokens, decodificacion de 96 tokens):

| prefill | decode | RAM pico | ancho de banda implicado |
|---|---|---|---|
| 93,8 tok/s | 10,0 tok/s | 4,12 GB | 51,9 GB/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM pico medida en la prueba del autor: 4,12 GB para el paquete de 4 bits.
- Diseno para Apple Silicon: requiere la libreria MLX y `mlx_lm`; no esta pensado para CUDA.
- Cabe en equipos Apple con memoria unificada de 8 GB o superior; el tamano del repositorio es de 2,6 GB.
- GPU dedicadas (A100, H100, RTX 4090) no son el objetivo de este paquete; para esas plataformas habria que convertir los pesos a otro formato.
- Despliegue mediante `mlx_lm` (carga y generacion con `make_sampler`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Rendimiento observado: 93,8 tok/s en prefill y 10,0 tok/s en decodificacion; la decodificacion es lenta porque los 22 bloques se ejecutan dos veces por token (`num_loops` = 2) y el archivo se lee dos veces.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-MLX-4bit-abliterated (este) | 4,17 B | no disponible | MLX safetensors 4-bit | Apache 2.0 | Edicion de rechazo aplicada; 0/12 rechazos |
| Nanbeige4.3-3B-MLX-6bit | no disponible | no disponible | MLX safetensors 6-bit | Apache 2.0 | Sin edicion de rechazo; PPL 26,79; 30/30 hechos |
| Nanbeige/Nanbeige4.3-3B (original) | no disponible | no disponible | safetensors | Apache 2.0 | Modelo base sin cuantizar ni editar |
| Nanbeige/Nanbeige4.2-3B-Base | no disponible | no disponible | safetensors | Apache 2.0 | Modelo base anterior de la misma familia |

No se dispone de datos de rendimiento comparativo con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion de rechazo elimina la negativa a responder a prompts daninos (0/12 en la auditoria del autor); el propio autor advierte de que no es un filtro de seguridad y de que no debe desplegarse sin una capa de seguridad propia.
- Riesgo elevado de generar contenido danino, sesgado o inapropiado; no apto para produccion sin moderacion externa.
- La edicion de rechazo no es un fine-tune: puede degradar la calidad o la coherencia en dominios sensibles.
- Ligera perdida de calidad frente al paquete de 6 bits: PPL 27,39 frente a 26,79, KL 0,88 y top-1 del 70%.
- Solo soporta ingles y chino; no se documenta castellano.
- Longitud de contexto no disponible en la informacion.
- Decodificacion lenta (10,0 tok/s) por la doble ejecucion de los 22 bloques.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero el uso de un modelo con la censura eliminada puede contravenir politicas de plataformas y normativas locales; la responsabilidad recae en el desplegador.
- La auditoria de rechazo se limita a 12 prompts daninos y 12 benignos, muestra pequena que no garantiza el comportamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Abhijit-2k5/Nanbeige4.3-3B-MLX-4bit-abliterated
- Paquete 6-bit sin edicion: https://huggingface.co/Abhijit-2k5/Nanbeige4.3-3B-MLX-6bit
- Modelo base Nanbeige4.3-3B: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo base Nanbeige4.2-3B-Base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B-Base
