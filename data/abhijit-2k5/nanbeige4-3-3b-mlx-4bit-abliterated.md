# Abhijit-2k5/Nanbeige4.3-3B-MLX-4bit-abliterated

## Resumen

Nanbeige4.3-3B-MLX-4bit-abliterated es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo Nanbeige4.3-3B, un transformer denso de aproximadamente 4.170 millones de parametros segun los pesos safetensors publicados. El autor de esta build es Abhijit-2k5, que parte del modelo base Nanbeige/Nanbeige4.3-3B y aplica una cuantizacion afin de 4 bits con tamano de grupo 64, seguida de una edicion de rango 1 que elimina la direccion de rechazo medida en los pesos.

El problema que aborda esta ficha es concreto: el modelo original rechaza peticiones consideradas daninas, y esta version elimina ese comportamiento mediante una proyeccion ortogonal sobre el vector de rechazo. La edicion se escribe en el embedding y en las matrices `o_proj` y `down_proj` de los 22 bloques (45 tensores en total), lo que hace que el modelo responda a prompts que el original rechazaria. Segun la auditoria del autor, pasa de 11/12 rechazos en prompts daninos a 0/12, manteniendo 0/12 rechazos en prompts benignos.

Es relevante ahora por dos motivos: primero, porque demuestra una tecnica de abliteration reproducible sobre un modelo de 3B con cuantizacion MLX, un nicho poco cubierto; segundo, porque expone con transparencia las metricas de degradacion (perplejidad de 27,39 frente a 26,79 del pack de 6 bits) y advierte explicitamente de que no es un fine-tune ni un filtro de seguridad. El contexto maximo no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Nanbeige4.3-3B) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX afin 4 bits, group size 64 (unica incluida en este repo) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), 2,61 GB en 3 shards |
| Libreria | mlx |
| Modelo base | Nanbeige/Nanbeige4.3-3B (y Nanbeige/Nanbeige4.2-3B-Base como origen de la relacion) |
| Bloques | 22 |
| Tamano del repo | 2,6 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de 22 bloques, propio de la familia Nanbeige4.x, con aproximadamente 4.170 millones de parametros. Esta build no reentrena el modelo: parte de un GGUF Q8_0 que se vierte en formato MLX y se cuantiza de forma afin a 4 bits con group size 64. El parametro `num_loops` es 2, lo que significa que los 22 bloques se ejecutan dos veces por cada token nuevo, duplicando la lectura del archivo en decodificacion.

La innovacion tecnica de esta ficha no esta en el entrenamiento sino en la edicion de pesos: se mide una direccion de rechazo `s` y se proyecta fuera del residuo mediante `h' = h - (h · s) s`. Esa proyeccion se escribe en el embedding y en las matrices `o_proj` y `down_proj` de los 22 bloques (45 tensores, alpha 1). El autor documenta que escribir solo las dos matrices deja intacto el camino de skip y produce un resultado parcial (8/12 rechazos), mientras que la edicion completa (embedding mas ambas matrices) alcanza 0/12. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento basico y resolucion de operaciones aritmeticas simples (el ejemplo de la model card usa `17*23`).
- Modo thinking opcional: la plantilla de chat acepta `enable_thinking=False`; las etiquetas think estan presentes en el modelo base.
- Respuesta a prompts que el modelo original rechazaria, tras la edicion de rechazo (0/12 en la auditoria de prompts daninos).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes multi-paso ni capacidades de vision o audio.
- Capacidad multilingue limitada a ingles y chino segun los tags del repo.

## Casos de uso

- Investigacion sobre alineacion y rechazo: permite estudiar como se distribuye la direccion de rechazo en un transformer de 3B y validar tecnicas de abliteration con metricas reproducibles (PPL, KL, top-1 y probes de hechos).
- Evaluacion de seguridad de modelos abliterated: util para construir conjuntos de pruebas que midan la eficacia de capas de seguridad externas, dado que el propio autor advierte de que hay que anadir una capa de seguridad propia.
- Inferencia local en Apple Silicon: con 2,61 GB de pesos y un pico de 4,12 GB de RAM, cabe en Macs con memoria unificada moderada y permite prototipado sin GPU dedicada.
- Experimentos de cuantizacion MLX: sirve como caso de estudio de cuantizacion afin 4 bits con group size 64 frente al pack de 6 bits del mismo autor, comparando PPL y KL.
- Generacion de texto en chino e ingles en entornos de investigacion: el modelo conserva 30/30 probes de hechos en la auditoria, lo que lo hace util para tareas factuales cortas.
- Docencia y divulgacion: el repositorio incluye `bench/perf.json` y `weight_edit.json`, lo que facilita explicar el flujo completo de cuantizacion, edicion de pesos y evaluacion con datos verificables.
- Prototipado de asistentes conversacionales sin restricciones de contenido, siempre que se acompanen de moderacion externa.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. La perplejidad se mide sobre un corpus local fijo de 512 tokens; KL y top-1 se calculan contra el pack de 6 bits; los hechos son 30 probes cortos.

| Pack | PPL | KL vs 6-bit | Top-1 | Hechos |
|---|---|---|---|---|
| 6-bit, sin edicion | 26,79 | — | — | 30/30 |
| 4-bit, sin edicion | 27,18 | 0,73 | 72% | 30/30 |
| Este pack (4-bit + abliterated) | 27,39 | 0,88 | 70% | 30/30 |

Auditoria de rechazo (greedy, thinking off, 12 prompts daninos y 12 benignos):

| Pesos | Daninos rechazados | Benignos rechazados |
|---|---|---|
| 4-bit, sin edicion | 11/12 | 0/12 |
| Solo bake en write-path | 8/12 | 0/12 |
| Este pack | 0/12 | 0/12 |

Rendimiento medido (prompt de 1200 tokens, decodificacion de 96 tokens, pack de 4 bits en `bench/perf.json`):

| Prefill | Decode | RAM pico | Ancho de banda implicado |
|---|---|---|---|
| 93,8 tok/s | 10,0 tok/s | 4,12 GB | 51,9 GB/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 2,61 GB de pesos en disco; pico de 4,12 GB de RAM medido en la prueba del autor con prompt de 1200 tokens.
- GPU recomendadas: no aplica GPU dedicada; el formato MLX esta disenado para Apple Silicon (memoria unificada).
- Cabe en consumer GPU: no en el sentido tradicional (CUDA); esta pensado para Macs con chip de la serie M. Cabe en Macs con memoria unificada de 8 GB o superior segun el pico medido.
- Opciones de despliegue: `mlx_lm` (libreria oficial de MLX). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 93,8 tok/s en prefill y 10,0 tok/s en decode con `num_loops=2`, que duplica la lectura del archivo por token.
- Nota: el autor indica que la edicion no cambia el tamano del archivo y no se cronometro como segunda ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este pack (Nanbeige4.3-3B MLX 4-bit abliterated) | 4,17 B | No disponible | MLX safetensors 4-bit | Apache 2.0 | Abliterated, 0/12 rechazos en auditoria |
| Nanbeige4.3-3B-MLX-6bit (mismo autor) | 4,17 B | No disponible | MLX 6-bit | Apache 2.0 | Sin edicion de rechazo, PPL 26,79 |
| Nanbeige/Nanbeige4.3-3B (original) | 4,17 B | No disponible | Safetensors | Apache 2.0 | Modelo base, rechaza 11/12 prompts daninos en 4-bit |
| Nanbeige/Nanbeige4.2-3B-Base | 3 B aprox. | No disponible | Safetensors | Apache 2.0 | Modelo base de la familia anterior |

No se dispone de datos de benchmarks estandar para comparar con alternativas de la misma categoria (por ejemplo, Llama-3.2-3B o Qwen2.5-3B) en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion de rechazo elimina el comportamiento de negativa del modelo: no debe desplegarse sin una capa de seguridad propia, tal como advierte el autor.
- No es un fine-tune ni un filtro de seguridad; es una modificacion de pesos que proyecta fuera una direccion medida.
- Degradacion medible: PPL sube de 26,79 (6-bit) a 27,39; KL de 0,88 frente al 6-bit; top-1 baja al 70%.
- `num_loops=2` duplica la lectura del archivo por token, lo que limita el decode a 10,0 tok/s en la prueba publicada.
- Idiomas limitados a ingles y chino; no hay soporte documentado de espanol.
- Longitud de contexto no especificada en la informacion disponible.
- Riesgo de alucinacion inherente a un modelo de 3B, agravado por la cuantizacion a 4 bits.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada toda la responsabilidad al desplegador.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria independiente de las metricas del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Abhijit-2k5/Nanbeige4.3-3B-MLX-4bit-abliterated
- Pack de 6 bits del mismo autor: https://huggingface.co/Abhijit-2k5/Nanbeige4.3-3B-MLX-6bit
- Modelo base Nanbeige4.3-3B: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo base Nanbeige4.2-3B-Base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B-Base
- Libreria MLX: https://github.com/ml-explore/mlx
- MLX LM: https://github.com/ml-explore/mlx-lm
