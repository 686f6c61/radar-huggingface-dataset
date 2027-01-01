# AlexDopico/minigolfo-alberti-v4-loop18-moe128g

## Resumen

Minigolfo-alberti-v4-loop18-moe128g es un checkpoint experimental de tipo transformer con bucles (looped transformer) y mezcla de expertos (MoE), publicado por el usuario AlexDopico bajo el paraguas del proyecto Minigolfo / CervantesLabs. La arquitectura consta de 12 capas fisicas organizadas en 3 de preludio, un nucleo de 6 capas que se ejecuta dos veces (18 capas logicas) y 3 de coda, con un total de 581,6 millones de parametros y 65,2 millones activos por token mediante enrutamiento MoE con 128 expertos. Esto supone una reduccion de unos 133 millones de parametros respecto al modelo base alberti-v4.

El modelo se ha entrenado estrictamente sobre el corpus Minigolfo (hasta 500.000 filas distintas, 1,53 epocas, 765,0 millones de tokens y 2,991 x 10^17 FLOPs), lo que lo convierte en una pieza de investigacion orientada a validar mejoras de arquitectura (routers y escalas `mix` independientes por iteracion, conocidas como `iter-router`) mas que a servir como asistente generalista. La relevancia actual radica en su propuesta de bucle compartido con enrutamiento MoE por iteracion para reducir parametros manteniendo capacidad expresiva.

No hay informacion sobre idiomas soportados ni pipeline de uso, y el repositorio ocupa 14,0 GB en formato safetensors, lo que sugiere pesos en FP32 o con multiples checkpoints intermedios. Los resultados publicados son exclusivamente de perplejidad en tokens (bits por byte) sobre un conjunto retenido, sin benchmarks estandar de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (3 preludio + 6 nucleo x 2 vueltas + 3 coda = 12 capas fisicas, 18 logicas) con MoE |
| Parametros totales | 581,6 millones |
| Parametros activos | 65,2 millones (MoE, 128 expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints oficiales evaluados en FP32, bpb_heldout v1.2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 14,0 GB) |

## Arquitectura y entrenamiento

El modelo es una variante de transformer apilado en bucle: las mismas 6 capas del nucleo se aplican dos veces, con 3 capas de preludio de entrada y 3 de coda de salida, sumando 18 capas logicas sobre 12 fisicas. El bloque MoE emplea 128 expertos con router por iteracion (iter-router): cada pasada por el nucleo tiene routers, biases de balanceo de carga y escalas `mix` independientes, de modo que el patron de enrutamiento puede especializarse segun la vuelta. Esta configuracion se monta sobre el chasis `moe128-sobre-alberti-v4` (#212).

El entrenamiento se restringio al corpus Minigolfo, con un maximo de 500.000 filas distintas en orden fijo, 1,53 epocas, 765,0 millones de tokens y 2,991 x 10^17 FLOPs. No se documenta en la informacion disponible si hubo fases de RLHF, DPO o ajuste por instrucciones. La model card reporta resultados de perplejidad en bits por byte (`bpb_heldout` v1.2, FP32) por checkpoint: ck_010 1,1879, ck_025 1,0625, ck_050 1,0044, ck_075 0,9741 y ck_100 0,9553 (media ponderada 0,80 x ck_100_ema + 0,20 x ck_075, con ck_100_ema 0,9563).

## Capacidades

- Generacion de texto autoregresiva como tarea base del entrenamiento.
- Enrutamiento MoE con 128 expertos y routers independientes por iteracion de bucle.
- No se documentan capacidades de razonamiento, codigo o matematicas verificadas con benchmarks.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponible.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre transformers con bucles: permite comparar el efecto de compartir 6 capas del nucleo en dos pasadas frente a un modelo denso de 18 capas, ya que se publica la reduccion de 133 millones de parametros respecto a alberti-v4.
- Experimentos de routing MoE por iteracion: el `iter-router` con routers, biases y escalas `mix` por vuelta sirve para estudiar como se especializan los 128 expertos en cada pasada del nucleo.
- Evaluacion de perplejidad en corpus propios: la metrica `bpb_heldout` v1.2 y los checkpoints intermedios permiten medir convergencia a 10, 25, 50, 75 y 100 por ciento de entrenamiento.
- Base para fine-tuning sobre Minigolfo: al estar entrenado con 765,0 millones de tokens y licencia Apache 2.0, puede utilizarse como punto de partida en dominios especificos con un coste de computo reducido (65,2 millones de parametros activos por token).
- Reproduccion de la validacion numerica FP32: los valores reportados `future_diff = 0.0`, `batch_diff = 3.62e-5` y `logsumexp_err = 2.38e-7` (PR #149) permiten verificar el camino de inferencia en precision completa.
- Estudio de eficiencia parametral: con 14,0 GB de checkpoints y 581,6 millones de parametros totales, es una pieza util para analizar el compromiso entre profundidad logica, memoria y coste por token.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| bpb_heldout v1.2 (FP32), ck_010 | 1,1879 |
| bpb_heldout v1.2 (FP32), ck_025 | 1,0625 |
| bpb_heldout v1.2 (FP32), ck_050 | 1,0044 |
| bpb_heldout v1.2 (FP32), ck_075 | 0,9741 |
| bpb_heldout v1.2 (FP32), ck_100 | 0,9553 |
| bpb_heldout v1.2 (FP32), ck_100_ema | 0,9563 |
| Validacion PR #149 (FP32), future_diff | 0.0 |
| Validacion PR #149 (FP32), batch_diff | 3.62e-5 |
| Validacion PR #149 (FP32), logsumexp_err | 2.38e-7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP32: el repositorio ocupa 14,0 GB, lo que exige al menos 16 GB de memoria para cargar los pesos completos; el numero de checkpoints almacenados puede hacer que el peso por checkpoint sea menor, pero no se especifica en la informacion disponible.
- En BF16/FP16 el peso aproximado de 581,6 millones de parametros seria de unos 1,2 GB, aunque no se distribuyen esos formatos de forma documentada.
- GPU recomendadas: no disponible; no se indica hardware de referencia.
- Encaje en GPU de consumo: probablemente si en GPUs con 16 GB o mas (RTX 4080/4090) si se dispone de un checkpoint individual en precision reducida; no contrastado en la informacion disponible.
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minigolfo-alberti-v4-loop18-moe128g | 581,6 M totales / 65,2 M activos | no disponible | bpb_heldout 0,9553 (ck_100) | Apache 2.0 | Hugging Face (AlexDopico) |
| alberti-v4 (modelo base de referencia) | no disponible (el loop18 tiene 133 M menos) | no disponible | no disponible | no disponible | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes en la informacion proporcionada para comparar con modelos publicos de terceros.

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Entrenado unicamente en Minigolfo (500.000 filas, 1,53 epocas, 765,0 millones de tokens), un regimen muy corto que limita la cobertura linguistica y de dominios.
- Idiomas soportados no documentados; no se puede asumir un comportamiento multilingue fiable.
- Longitud de contexto no disponible, por lo que no se conoce su comportamiento en secuencias largas.
- Riesgo de alucinacion no evaluado: no se publican benchmarks de fidelidad, QA ni generacion abierta.
- No hay informacion sobre ajuste por instrucciones (RLHF/DPO) ni sobre soporte de chat o tool calling.
- La licencia Apache 2.0 permite uso comercial, pero el corpus de entrenamiento (Minigolfo) no se documenta en la informacion disponible, por lo que la trazabilidad de los datos subyacentes queda sin verificar.
- El despliegue requiere validacion propia: no se ofrecen scripts de inferencia, configuracion de tokenizer ni formatos cuantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlexDopico/minigolfo-alberti-v4-loop18-moe128g
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
