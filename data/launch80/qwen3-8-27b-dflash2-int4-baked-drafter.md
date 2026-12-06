# Launch80/Qwen3.8-27B-DFlash2-Int4-baked-drafter

## Resumen

Qwen3.8-27B-DFlash2-Int4-baked-drafter es un modelo borrador (draft model) cuantizado a GPTQ INT4 para decodificación especulativa del método DFlash 2, desarrollado por Launch80 a partir del drafter original de z-lab / Inco AI para la familia Qwen3.8-27B. No es un modelo autónomo: su función es proponer tokens candidatos que un modelo objetivo Qwen3.8-27B verifica en cada paso dentro de vLLM, reduciendo el coste de lectura de pesos por paso de verificación.

El modelo conserva cinco capas decodificadoras del drafter original y cuantiza a INT4 simétrico con grupo de 128 los proyectores `o_proj`, `gate_proj`, `up_proj`, `down_proj` de cada capa y el `fc` de estado oculto auxiliar. El resultado pasa de 3,85 GB en bf16 a 1,5 GB, con 1.924.404.480 parámetros totales. La motivación es el ancho de banda de memoria: en una tarjeta única limitada por lectura, el drafter bf16 añadía unos 8 ms a un paso de 41 ms en una Arc Pro B65, mientras que esta versión INT4 añade unos 2,5 ms.

La relevancia práctica está en el rendimiento medido: con el objetivo Swift-1.5-Qwen3.8-27B-Uncensored-Int4-baked, la decodificación en un solo flujo pasó de 80,5 tok/s (MTP integrado, k=6) a 96,7 tok/s con este drafter, con 4,23 tokens aceptados por paso. Con el objetivo Qwopus3.8-27B-Coder-Flash-Int4-baked midió 89,3 tok/s frente a 75,8 del cabezal MTP integrado. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con difusión por bloques (DFlash 2), modelo borrador para decodificación especulativa; 5 capas decodificadoras |
| Parametros totales | 1.924.404.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como valor propio; probado con contexto de 128k en el objetivo |
| Tipos de cuantizacion | GPTQ INT4 simétrico, grupo de 128, en `o_proj`, `gate_proj`, `up_proj`, `down_proj` y `fc`; `q_proj`, `k_proj`, `v_proj`, convoluciones dinámicas, selector de candidatos y normas en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter sigue el diseño DFlash 2 de Inco AI: un modelo de difusión por bloques que genera propuestas de tokens por bloques para que el modelo objetivo las verifique en paralelo. Consta de cinco capas decodificadoras y comparte el embedding y el `lm_head` del modelo objetivo, por lo que su vocabulario y dimensión de entrada dependen del objetivo Qwen3.8-27B con el que se empareja.

La cuantización se calibró acumulando hessianos de las entradas de cada capa lineal cuantizada mediante hooks de forward, mientras vLLM 0.30.0 servía el objetivo con el drafter adjunto. Se usaron 320 prompts mixtos (wikitext, UltraChat, CodeParrot), 128 tokens greedy por prompt y se reservó cada fila 64 como conjunto de validación. Se aplicó GPTQ con tres amortiguamientos y se eligió el mejor por capa lineal según las filas de validación. El error L2 relativo de salida de GPTQ frente a round-to-nearest es notablemente menor: por ejemplo, `fc` queda en 2,94% frente a 5,65%, y en la capa 4 `up_proj` en 3,78% frente a 18,85%.

Se mantuvieron deliberadamente en bf16 las proyecciones `q_proj`, `k_proj` y `v_proj` (vLLM las usa en el precálculo de context-KV del método DFlash), las dos convoluciones dinámicas, el selector de candidatos y todas las normas. El drafter debe ejecutarse en bf16: convertido a fp16 propone salida inválida (0 de 2.681 borradores aceptados en la prueba del autor) porque las activaciones residuales del objetivo desbordan su proyección de entrada.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa dentro de vLLM con el método `dflash`.
- Aceleración de la decodificación en un solo flujo de modelos objetivo de la familia Qwen3.8-27B, con aceptación de 4,23 tokens por paso en la medición principal.
- Compatibilidad con objetivos cuantizados INT4 de la misma familia (Swift-1.5 y Qwopus3.8-27B-Coder-Flash) y, según el autor, con cualquier derivado de Qwen3.8-27B con el que funcionase en bf16.
- Funcionamiento en Intel XPU (Arc Pro B65) y en CUDA; en XPU con objetivo fp16 requiere el parche de arranque `patch_dflash_mixed_dtype.py`.
- No genera texto de forma autónoma, no soporta tool calling, agentes, visión ni audio por sí mismo: hereda el comportamiento del modelo objetivo.
- No aplica truncación de vocabulario de borrador (el prefijo R6 que ayuda a MTP): cuesta ~10% de aceptación por ~1 ms de tiempo de paso, por lo que se descartó.

## Casos de uso

- Aceleración de inferencia en producción sobre una sola GPU: desplegar un objetivo Qwen3.8-27B cuantizado INT4 con este drafter en vLLM reduce el tiempo por token en cargas limitadas por ancho de banda; en la Arc Pro B65 medido, de 80,5 a 96,7 tok/s.
- Servicio de chat interactivo de baja latencia: el drafter añade solo ~2,5 ms por paso frente a los ~8 ms del bf16, lo que mantiene la latencia por token baja en despliegues de un solo flujo donde el tiempo de respuesta importa.
- Generación de código asistida: con el objetivo Qwopus3.8-27B-Coder-Flash-Int4-baked alcanza 89,3 tok/s a k=7 con contexto de 128k, adecuado para autocompletado y generación de parches en IDE.
- Despliegue en hardware Intel XPU: es una de las pocas rutas documentadas de decodificación especulativa DFlash en Arc Pro B65, con parche de arranque incluido para mezcla de dtypes.
- Evaluación comparativa de drafters: sirve como referencia para medir el impacto de cuantizar el drafter a INT4 frente a bf16 (-1,6% de aceptación, ganancia neta de throughput).
- Reducción de huella de memoria en servidores con VRAM ajustada: 1,5 GB frente a 3,85 GB libera espacio para el objetivo o para mayor longitud de contexto en la misma tarjeta.
- Investigación en decodificación especulativa: permite reproducir los barridos de longitud de borrador (k=4 a 12, con k=7 como mejor valor medido) sobre objetivos Qwen3.8-27B.

## Benchmarks y rendimiento

| Metrica | Este drafter (INT4) | Referencia (bf16 / MTP) |
|---|---|---|
| Decodificación con objetivo Swift-1.5-Qwen3.8-27B-Uncensored-Int4-baked, 128k, un flujo | 96,7 tok/s (4,23 tokens aceptados/paso) | 80,5 tok/s con MTP integrado, k=6 |
| Sonda de 8 prompts | 92,4 | 84,6 (drafter bf16) |
| Decodificación con objetivo Qwopus3.8-27B-Coder-Flash-Int4-baked, k=7, 128k | 89,3 tok/s (mediana ponderada) | 75,8 tok/s con MTP integrado, k=6 |
| Paridad greedy con decodificación especulativa desactivada (Qwopus) | 28 de 32 salidas idénticas, las 4 diferencias en empates | — |
| Coste por paso en Arc Pro B65 | ~2,5 ms | ~8 ms (bf16) |
| Pérdida de aceptación frente a bf16 | -1,6% | — |

Error L2 relativo de salida, GPTQ frente a round-to-nearest, por capa lineal: `fc` 2,94% vs 5,65%; capa 0 `up_proj` 4,27% vs 8,60%; capa 4 `up_proj` 3,78% vs 18,85%. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es esperable al tratarse de un modelo borrador y no de un modelo generativo autónomo.

## Requisitos de hardware

- VRAM para el drafter: 1,5 GB en GPTQ INT4 (frente a 3,85 GB en bf16). Debe cargarse en bf16 como dtype de ejecución, no en fp16.
- VRAM total: la del modelo objetivo Qwen3.8-27B cuantizado INT4 más 1,5 GB del drafter; no se dispone de cifra exacta del objetivo en la información proporcionada.
- GPU validadas: Intel Arc Pro B65 (XPU). En CUDA el autor indica usar `--dtype bfloat16` en el objetivo.
- GPU de consumo: no hay datos de funcionamiento en RTX 4090 u otras GPU de consumo; el objetivo de 27B cuantizado INT4 probablemente no cabe en 24 GB junto con contexto largo, pero no se confirma en la información disponible.
- Despliegue: vLLM 0.30.0 o superior con `--speculative-config '{"method":"dflash","model":"...","num_speculative_tokens":7,"quantization":"gptq"}'`. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~2,5 ms añadidos por paso en Arc Pro B65; 96,7 tok/s y 89,3 tok/s según objetivo, en las condiciones medidas.
- Configuración crítica: `modules_in_block_to_quantize` debe listar nombres fusionados (`gate_up_proj`) y tener en cuenta el desplazamiento de capas del objetivo (`layers.64…`) para que vLLM cargue los pesos cuantizados; si no, el drafter carga sin cuantizar y falla con los pesos empaquetados.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Launch80/Qwen3.8-27B-DFlash2-Int4-baked-drafter | 1,92 B | GPTQ INT4 (g128) | Drafter DFlash 2 para Qwen3.8-27B | Apache-2.0 | Hugging Face, 93 descargas |
| z-lab/Qwen3.8-27B-DFlash2 (original) | 1,92 B (equivalente en bf16) | bf16, 3,85 GB | Drafter DFlash 2 para Qwen3.8-27B | Apache-2.0 | Hugging Face |
| Cabezal MTP integrado en objetivos Qwen3.8-27B | no disponible | según objetivo | Decodificación especulativa nativa | según objetivo | incluido en el modelo objetivo |

El drafter original en bf16 ofrece mayor aceptación (+1,6%) pero consume 2,35 GB más y añade ~5,5 ms por paso en la Arc Pro B65. El cabezal MTP integrado es la alternativa sin drafter externo: rinde 80,5 tok/s frente a 96,7 con este modelo en el caso Swift-1.5 y 75,8 frente a 89,3 en el caso Qwopus. No se dispone de comparación con drafters de otras familias (EAGLE, Medusa) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin un objetivo Qwen3.8-27B compatible y vLLM con soporte `dflash`, no produce salida útil.
- Ejecutarlo en fp16 en lugar de bf16 invalida por completo la propuesta de borradores (0 de 2.681 aceptados en la prueba del autor).
- La calibración se hizo con el cuerpo del objetivo Swift-1.5 sin censura; el comportamiento con otros derivados puede variar, aunque el autor afirma compatibilidad con cualquier Qwen3.8-27B con el que funcionase en bf16.
- La cuantización INT4 introduce un error L2 relativo de hasta 5,49% en algunas capas lineales (`o_proj` de la capa 3), lo que reduce la aceptación un 1,6% frente a bf16.
- La configuración de `modules_in_block_to_quantize` es frágil: un error de nombres provoca carga silenciosa sin cuantizar y fallo posterior.
- En XPU con objetivo fp16 se requiere un parche de arranque externo (`patch_dflash_mixed_dtype.py`); sin él no funciona la mezcla de dtypes.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación propios; estos dependen íntegramente del modelo objetivo.
- La licencia Apache-2.0 permite uso comercial, pero el aviso `NOTICE` del drafter original de z-lab / Inco AI debe conservarse.
- Solo 93 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy reducido, con mediciones procedentes casi exclusivamente del autor.
- No se han publicado resultados en benchmarks estándar de capacidad; el rendimiento reportado es de velocidad de decodificación y aceptación de borradores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Launch80/Qwen3.8-27B-DFlash2-Int4-baked-drafter
- Modelo base (drafter original): https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Objetivo Swift-1.5-Qwen3.8-27B-Uncensored-Int4-baked: https://huggingface.co/Launch80/Swift-1.5-Qwen3.8-27B-Uncensored-Int4-baked
- Objetivo Qwopus3.8-27B-Coder-Flash-Int4-baked: https://huggingface.co/Launch80/Qwopus3.8-27B-Coder-Flash-Int4-baked
- Repositorio de parches para Intel B65: https://github.com/launch80/B65
- Página de resultados principal: https://launch80.com/a/602f86d7-b0d3-4d2b-9c94-1037fe1d3cd3
- Resultados con Qwopus: https://launch80.com/a/54608011-fd4d-4c68-9d32-868a2fcdd03b
- Barrido de longitud de borrador k=4 a 12: https://launch80.com/a/a7b8a95a-e2c5-473c-b017-310232fc56e0
- Discord de la comunidad: https://discord.gg/launch80
- Apoyo al servidor: https://launch80.com/supporter
