# augen6/Qwen4-35B-A3B-LookAtMyQuant-drafter

## Resumen

El modelo `augen6/Qwen4-35B-A3B-LookAtMyQuant-drafter` es un drafter especulativo compacto de tipo Eagle-3, cuantizado a 4 bits en formato `nvfp4r`, disenado para acelerar la inferencia del modelo objetivo Qwen4-35B-A3B en su variante LookAtMyQuant. Con solo 51,93 MB de pesos, actua como cabecera de prediccion multi-token ligera que comparte el embedding de entrada y la cabeza de salida del modelo objetivo, por lo que anade un coste de memoria practicamente nulo.

El modelo lo publica el usuario augen6 sobre el trabajo de cuantizacion LookAtMyQuant de ShinMegamiBoson, y esta pensado para el runtime `lookatmyquant`, con soporte tanto para Apple Silicon (via MLX) como para GPU NVIDIA (via kernel CUDA `nvfp4r`). Su proposito es incrementar el throughput de decodificacion mediante decodificacion especulativa verificada: cada token propuesto se valida contra el modelo objetivo, de modo que la salida greedy se mantiene bit-identica.

Es relevante ahora porque permite aceleraciones de entre 1,16x y 1,25x en Apple M5 Max y de 1,21x en H100 con un fichero de apenas 52 MB, lo que lo hace especialmente atractivo en escenarios con presupuesto de RAM muy ajustado (movil, edge). No obstante, el propio autor recomienda ahora una cabecera MTP de 3 bits de 373,6 MB con mayor tasa de aceptacion (3,05 frente a 1,58 tokens por paso) para GPUs NVIDIA y equipos de sobremesa Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Eagle-3 compacto, 2 capas decoder (d_model=2048, 16 query heads, 4 KV heads, d_ff=5120, SwiGLU, RoPE) |
| Parametros totales | no disponible (pesos empaquetados de 51,93 MB) |
| Parametros activos | no aplica (es un drafter, no un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits FP4 con rotacion por bloque de 16 (`nvfp4r`), normas en 16 bits |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors empaquetado (`drafter_4bit.safetensors`), mas `config.json` y `manifest.json` |

## Arquitectura y entrenamiento

El drafter es un decoder Eagle-3 compacto de 2 capas con `d_model=2048`, 16 cabezas de query y 4 cabezas key-value, MLP SwiGLU con `d_ff=5120` y RoPE. Fusiona el estado oculto de la ultima capa del modelo objetivo con el embedding del siguiente token mediante una proyeccion `4096 -> 2048`, y predice los logits del siguiente token a traves de la cabeza de salida empaquetada que ya tiene el modelo objetivo. Todas las proyecciones lineales estan cuantizadas a FP4 de 4 bits con rotacion por bloque de 16 (`nvfp4r`) y normas en 16 bits, lo que da un total de 51,93 MB.

No se especifica en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La model card si aporta metricas de aceptacion medidas sobre trazas de razonamiento largo reservadas (held-out) del modelo Qwen4-35B-A3B, comparando el drafter de 4 bits con su contrapartida de 16 bits: la coincidencia top-1 en el paso 1 es del 63,8% en ambos, la probabilidad de aceptacion en el paso 1 es 59,8% frente a 59,9%, en el paso 2 es 37,6% en ambos y en el paso 3 es 22,3% en ambos, con una media de 1,873 tokens por paso de verificacion frente a 1,874. La innovacion principal es la compresion extrema (33,1x mas pequeno que la cabecera MTP nativa de 1,72 GB en 16 bits) manteniendo la calidad de aceptacion, con verificacion contra el modelo objetivo que preserva la salida greedy bit-identica.

## Capacidades

- Decodificacion especulativa Eagle-3: propone tokens que el modelo objetivo verifica, acelerando la generacion sin alterar la salida greedy.
- Prediccion multi-token en un solo paso de borrador (hasta 3 pasos medidos con probabilidades de aceptacion decrecientes).
- Integracion con cualquier tier de cuantizacion del modelo objetivo LookAtMyQuant Qwen4-35B-A3B (19,1 GB, 14,7 GB, 11,4 GB, 5,3-13,5 GB y 3,5-10,6 GB).
- Soporte de runtime en Apple Silicon via MLX y en GPU NVIDIA via kernel CUDA `nvfp4r`.
- Compatibilidad con modo thinking del modelo objetivo (`thinking=True` en la API Python).
- No es un modelo generativo autonomo: no responde prompts por si mismo, requiere el modelo objetivo.

## Casos de uso

- Aceleracion de inferencia en movil y edge: con 51,93 MB de pesos, el drafter encaja en presupuestos de RAM muy ajustados y eleva el throughput del tier de 3,5-10,6 GB de 64,3 a 74,8 tokens/s (1,16x) en Apple M5 Max, lo que lo hace idoneo para asistentes on-device.
- Despliegue en equipos Apple Silicon de sobremesa: sobre el tier de 14,7 GB sube de 64,7 a 78,4 tokens/s (1,21x), util para estaciones de trabajo con memoria unificada limitada.
- Servicio de razonamiento largo en H100: con BF16, el paso de borrador de 3 pasos tarda 0,67 ms y eleva la decodificacion de 113,5 a 137,4 tokens/s (1,21x), adecuado para pipelines de generacion con trazas de pensamiento extensas.
- Generacion de codigo y matematicas con verificacion estricta: al mantener la salida greedy bit-identica, es apto para tareas donde no se tolera desviacion respecto al modelo objetivo, como resolucion de ecuaciones o sintesis de codigo.
- Investigacion en decodificacion especulativa: sirve como banco de pruebas para medir tasas de aceptacion por paso y comparar estrategias de cuantizacion de drafters (4 bits frente a 16 bits) con metricas publicadas.
- Prototipado con la API Python de MLX: el ejemplo `Runtime.load(..., drafter=...)` permite integrar el drafter en cuadernos y scripts de investigacion con streaming de tokens y estadisticas.
- Evaluacion comparativa de cabeceras MTP: util para contrastar el drafter Eagle-3 de 52 MB frente a la cabecera MTP de 3 bits de 373,6 MB en terminos de aceptacion y velocidad segun el hardware.

## Benchmarks y rendimiento

Aceptacion medida sobre trazas de razonamiento largo reservadas de `Qwen/Qwen4-35B-A3B`:

| Metrica | Drafter 16 bits | Drafter 4 bits (51,93 MB) |
|---|---:|---:|
| Coincidencia top-1 paso 1 (% posiciones) | 63,8% | 63,8% |
| Probabilidad de aceptacion paso 1 | 59,9% | 59,8% |
| Probabilidad de aceptacion paso 2 | 37,6% | 37,6% |
| Probabilidad de aceptacion paso 3 | 22,3% | 22,3% |
| Media de tokens por paso de verificacion | 1,874 | 1,873 |

Velocidad de decodificacion single-stream en Apple M5 Max:

| Tier objetivo | Decodificacion simple (tokens/s) | Con drafter 4 bits (tokens/s) | Aceleracion |
|---|---:|---:|---:|
| 19,1 GB | 61,1 | 76,2 | 1,25x |
| 14,7 GB | 64,7 | 78,4 | 1,21x |
| 11,4 GB | 67,3 | 80,1 | 1,19x |
| 5,3-13,5 GB (`sweetspot`) | 61,0 | 71,8 | 1,18x |
| 3,5-10,6 GB (`fast`) | 64,3 | 74,8 | 1,16x |

En NVIDIA H100, el paso de borrador de 3 pasos tarda 0,67 ms con el kernel CUDA `nvfp4r` y eleva la decodificacion BF16 de 113,5 a 137,4 tokens/s (1,21x). En tiers cuantizados de LookAtMyQuant sobre H100, la decodificacion simple de 1 token ya es mas rapida que un paso de verificacion de 4 tokens (157,6-167,6 tokens/s simple frente a 141,6-145,6 tokens/s con drafter), por lo que el drafter no aporta ventaja en ese escenario.

## Requisitos de hardware

- VRAM adicional: 51,93 MB para los pesos del drafter, practicamente despreciable frente al modelo objetivo.
- Memoria total necesaria: la del tier del modelo objetivo (desde 3,5-10,6 GB hasta 19,1 GB) mas los 52 MB del drafter.
- GPU recomendadas: Apple Silicon (M5 Max medido, via MLX) y NVIDIA H100 (via CUDA `nvfp4r`). No se especifican otras GPU.
- Cabe en GPU de consumo: si, en la medida en que el modelo objetivo quepa; el drafter por si solo ocupa 52 MB.
- Opciones de despliegue: runtime `lookatmyquant` (CLI `lamq generate` con `--drafter` y API Python `runtime_mlx.Runtime`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,67 ms por paso de borrador de 3 pasos en H100; aceleraciones de 1,16x a 1,25x en Apple M5 Max y 1,21x en H100 BF16.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Aceptacion (tokens/paso) | Velocidad H100 | Licencia |
|---|---|---:|---:|---|---|
| Este drafter (Eagle-3 4 bits) | Drafter especulativo | 51,93 MB | 1,873 | 137,4 tokens/s (BF16, 1,21x) | no disponible |
| Qwen4-35B-A3B-LookAtMyQuant-mtp (3 bits) | Cabecera MTP nativa | 373,6 MB | 3,05 | 1,34x-1,37x | no disponible |
| Cabecera MTP nativa Qwen4 (16 bits) | Cabecera MTP nativa | 1,72 GB | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo autonomo: requiere siempre el modelo objetivo Qwen4-35B-A3B LookAtMyQuant y el runtime `lookatmyquant`.
- El autor recomienda ahora la cabecera MTP de 3 bits de 373,6 MB para NVIDIA y Apple Silicon de sobremesa, por su mayor aceptacion (3,05 frente a 1,58 tokens por paso) y mayor velocidad en H100; este drafter queda relegado a presupuestos de RAM movil muy ajustados.
- En tiers cuantizados sobre H100, el drafter puede ser mas lento que la decodificacion simple de 1 token (141,6-145,6 frente a 157,6-167,6 tokens/s), por lo que no conviene en ese escenario.
- Solo declara idioma ingles (`en`); no hay informacion sobre comportamiento multilingue.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Riesgo de alucinacion: el drafter no genera contenido propio, pero su calidad depende del modelo objetivo; la verificacion garantiza salida bit-identica solo en modo greedy.
- Las metricas de aceptacion y velocidad estan medidas en hardware concreto (Apple M5 Max, H100) y sobre trazas de razonamiento largo; el rendimiento puede variar en otros dominios o hardware.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: trazabilidad y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/augen6/Qwen4-35B-A3B-LookAtMyQuant-drafter
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cabecera MTP recomendada (3 bits): https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-mtp
- Tier 19,1 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-19.1GB
- Tier 14,7 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB
- Tier 11,4 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.4GB
- Tier 5,3-13,5 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB
- Tier 3,5-10,6 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB
- Runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
