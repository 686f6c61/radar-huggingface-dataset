# jpashazade/Muse-Glimmer-1.5-30B-Unbound-LoRA-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Unbound-LoRA-GGUF es un conjunto de adaptadores LoRA en formato GGUF publicados por el usuario jpashazade para el modelo base meta-models/Muse-Glimmer-1.5-30B. No es un modelo completo, sino cuatro adaptadores (rank 8, 16, 32 y 64) extraídos mediante SVD exacto en GPU a partir de la diferencia de pesos entre la variante nokeepai/Muse-Glimmer-1.5-30B-Unbound y el modelo original de Meta. Su función es aplicar el comportamiento "Unbound" (eliminación de rechazos, también descrito como abliterated o uncensored) sobre las cuantizaciones oficiales INT4-Q4_K del modelo base sin necesidad de descargar una versión completa cuantizada de ~16 GB.

El valor práctico reside en la modularidad: los adaptadores ocupan entre 29,7 MiB y 237,3 MiB en precisión F16 y se cargan en tiempo de ejecución con llama.cpp mediante `--lora` o `--lora-scaled`, permitiendo activar, desactivar o escalar el efecto Unbound con un único modelo base intacto en disco. Están pensados para combinarse con el stack de decodificación especulativa DFlash-2 y forks optimizados para RTX 3090 como glimmer-turbo.

La relevancia actual es doble: por un lado, demuestra una técnica de extracción de deltas de pesos vía SVD que permite distribuir modificaciones de comportamiento como adaptadores ligeros; por otro, plantea consideraciones de seguridad importantes, ya que elimina las negativas del modelo base y requiere una capa de moderación propia antes de exponerlo a usuarios finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (SVD de delta de pesos) sobre transformer; arquitectura del base no disponible |
| Parametros totales | No disponible (el modelo base se denomina 30B; el recuento no está verificado) |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible en la model card (el ejemplo de uso emplea `-c 16384`) |
| Tipos de cuantizacion | Adaptadores en F16; el base oficial se ofrece en INT4-Q4_K (GGUF) |
| Idiomas soportados | Inglés y multilingüe (según etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptadores LoRA para llama.cpp) |

## Arquitectura y entrenamiento

Los adaptadores no se entrenaron con un proceso de ajuste supervisado convencional: se obtuvieron mediante descomposición SVD exacta en float32 sobre GPU de la diferencia de pesos (ΔW) entre nokeepai/Muse-Glimmer-1.5-30B-Unbound y meta-models/Muse-Glimmer-1.5-30B. Se inspeccionaron 416 capas candidatas y se extrajeron 104 capas modificadas (52 bloques × `attn_output`/`o_proj` y 52 bloques × `ffn_down`/`down_proj`, en total 208 tensores F16). Las 312 capas restantes (`q_proj`, `k_proj`, `v_proj`, `gate_proj`, `up_proj`) se omitieron por tener `max |ΔW| < 1e-6`.

El análisis espectral muestra que el delta está dominado por las componentes singulares principales de cada capa (por ejemplo, `blk.0.ffn_down`: σ₁ = 0,7811 frente a σ₂ = 0,0193), patrón característico de actualizaciones de abliteración u ortogonalización sobre las proyecciones de escritura al residual stream. Por eso incluso `rank8` retiene el 99,43% de la energía capturada por `rank64`, y `rank64` captura aproximadamente el 98,50% de la energía del ΔW completo. Cada adaptador fija `adapter.lora.alpha = r` (alpha/r = 1,0), de modo que `--lora` aplica el delta completo a intensidad 1,0×.

## Capacidades

- Generación de texto en inglés y multilingüe (heredadas del modelo base).
- Programación y tool calling, según las etiquetas de la model card.
- Modo de razonamiento con etiquetas think (etiqueta `thinking` en los tags).
- Comportamiento "Unbound": eliminación de rechazos del modelo base (abliterated/uncensored).
- Activación, desactivación y escalado del efecto Unbound en tiempo de ejecución con `--lora` / `--lora-scaled`.
- Compatibilidad con decodificación especulativa DFlash-2 y con el stack glimmer-turbo para llama.cpp.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación de seguridad en IA: aplicar y retirar el adaptador a voluntad permite estudiar cómo cambia el comportamiento de rechazo del modelo base sin mantener dos pesos completos en disco.
- Evaluación comparativa de abliteración: los cuatro rangos (8, 16, 32, 64) permiten medir el compromiso entre fidelidad del delta (99,43%–100% de la energía de `rank64`) y sobrecarga en tiempo de ejecución.
- Despliegue en GPU de consumo (RTX 3090): combinando el base INT4-Q4_K con `rank16` (59,33 MiB) y glimmer-turbo se obtiene un stack ligero con decodificación especulativa, según recomienda el autor (+6,4%–+6,9% más rápido que `rank32`).
- Pipelines de generación de código sin restricciones de rechazo en entornos internos controlados, siempre con moderación propia, aprovechando el soporte de tool calling del base.
- Servidores llama-server con conmutación de perfil: un mismo proceso puede atender peticiones con el adaptador activo o inactivo según el caso de uso, usando `--lora-scaled` para regular la intensidad.
- Experimentación con ajuste fino ligero: el método SVD de extracción de deltas sirve de plantilla para distribuir otras modificaciones de comportamiento como adaptadores GGUF de pocos cientos de MiB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo aporta métricas de retención de energía SVD:

| Adaptador | Rango | Tamano | Energía vs rank64 (media / mín) | Energía vs ΔW completo (media) |
|---|---:|---:|---:|---:|
| rank64 | 64 | 237,26 MiB | 100,00% | 98,50% (97,28%–99,38%) |
| rank32 | 32 | 118,64 MiB | 99,92% / 99,76% | ~98,42% (97,05%–99,36%) |
| rank16 | 16 | 59,33 MiB | 99,66% / 98,46% | ~98,16% (95,78%–99,34%) |
| rank8 | 8 | 29,67 MiB | 99,43% / 97,52% | ~97,94% (94,86%–99,33%) |

## Requisitos de hardware

- VRAM para inferencia: no disponible para el modelo base (el recuento de parámetros no está verificado y la model card no da cifras). Los adaptadores añaden solo 29,7–237,3 MiB.
- El autor menciona el base oficial `Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf` (~16 GB según el texto de la model card) y forks optimizados para RTX 3090 (glimmer-turbo, glimmer-turbo-win).
- GPU recomendadas: no disponibles de forma explícita; el ejemplo de uso emplea `-ngl 99` (descarga completa de capas a GPU) y cuantización de caché KV a q8_0.
- Despliegue: llama.cpp y llama-server con `--lora` / `--lora-scaled`, `--jinja`, `-fa on` (flash attention) y `-ctk q8_0 -ctv q8_0`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo la comparación relativa de glimmer-turbo con `rank16` frente a `rank32` (+6,4%–+6,9% más rápido).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound-LoRA-GGUF | Adaptadores LoRA GGUF | 29,7–237,3 MiB | No disponible | Apache 2.0 | Requiere base oficial INT4-Q4_K |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound | Modelo completo (upstream) | No disponible (~16 GB en cuantización, según el texto) | No disponible | No disponible en la información | Mismo efecto Unbound, sin modularidad de adaptador |
| meta-models/Muse-Glimmer-1.5-30B | Modelo base oficial | Denominado 30B (no verificado) | No disponible | No disponible en la información | Sin eliminación de rechazos |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Elimina el comportamiento de rechazo del modelo base: el propio autor advierte de no exponerlo a usuarios finales sin una capa de moderación propia.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al heredar el base y eliminar rechazos, el riesgo de respuestas dañinas o incorrectas aumenta.
- Solo se modifican 104 capas (`o_proj` y `down_proj`); el resto del comportamiento depende íntegramente del modelo base.
- Los adaptadores están en F16 y requieren llama.cpp con soporte LoRA; no se indica compatibilidad con otros motores.
- El repo ocupa 0,5 GB y tiene 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.
- La licencia Apache 2.0 cubre los adaptadores, pero las condiciones del modelo base y del upstream Unbound no se detallan en la información disponible.
- El contexto máximo real del base no está documentado; el ejemplo usa 16384 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/jpashazade/Muse-Glimmer-1.5-30B-Unbound-LoRA-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF oficial del base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Upstream Unbound: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Fork glimmer-turbo: https://github.com/NevermindNilas/glimmer-turbo
- Fork glimmer-turbo-win: https://github.com/ApatheticMioz/glimmer-turbo-win
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
