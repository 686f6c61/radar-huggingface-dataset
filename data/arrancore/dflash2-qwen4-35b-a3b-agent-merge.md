# ARRANCORE/DFlash2-Qwen4-35B-A3B-Agent-Merge

## Resumen

DFlash2-Qwen4-35B-A3B-Agent-Merge es un draft model de decodificación especulativa para el modelo objetivo Qwen4-35B-A3B, publicado por ARRANCORE en formato GGUF. No es un modelo generativo autónomo: es un modelo pequeño de difusión por bloques (block-diffusion) que propone los siguientes tokens al modelo grande, acelerando la inferencia sin sacrificar la salida del modelo objetivo. Se construye mediante TIES-Merging de tres drafts publicados previamente (RadixArk, dari-ai y quant-mind), sin entrenamiento adicional ni nuevos datos.

Su relevancia radica en que los drafts existentes estaban especializados en trayectorias de agente distintas, y este merge combina sus vectores de tarea para mejorar la predicción de llamadas a herramientas, argumentos y ediciones de ficheros. Según las mediciones del autor, el draft fusionado verifica 3,40/3,33 tokens por ronda frente a 2,66/2,71 del draft base en trayectorias de agente, manteniendo paridad en texto general.

El repositorio incluye tres cuantizaciones GGUF (IQ4_NL/BF16 selectivo, Q2_K y BF16) con pesos que van de 173 MB a 801 MB, lo que permite desplegarlo junto al modelo objetivo en GPUs de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Block-diffusion draft (DFlash2) para decodificación especulativa sobre Qwen4-35B-A3B |
| Parámetros totales | No disponible (el autor indica que el recuento de parámetros es sin verificar) |
| Parámetros activos | No disponible |
| Longitud de contexto | Depende del modelo objetivo; en las pruebas se usa ctx 32768 |
| Tipos de cuantización | IQ4_NL con selectores BF16 (recomendada), Q2_K/Q4_K/Q3_K/Q5_K (q2kx), BF16 |
| Idiomas soportados | No disponible (las pruebas cubren ruso e inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | Qwen/Qwen4-35B-A3B (relación: adapter/draft) |
| Tamaño de ficheros | 417 MB (IQ4_NL), 173 MB (Q2_KX), 801 MB (BF16) |
| Biblioteca | llama.cpp |

## Arquitectura y entrenamiento

El draft es un modelo de difusión por bloques que propone varios tokens por ronda de verificación al modelo objetivo Qwen4-35B-A3B. No tiene embeddings de tokens ni cabeza de salida propios: los toma prestados del modelo objetivo en ejecución, por lo que el coste efectivo es únicamente el fichero del draft. Para funcionar correctamente requiere que el modelo objetivo se cargue con su tabla de embeddings por capa (`--ple`) y, para obtener el rendimiento medido, un build de llama.cpp que exponga la fuente de características `attn_mix` (el draft fue entrenado sobre el flujo de atención mixto del objetivo); con `hc_stream_mean` de llama.cpp estándar se pierde entre un 14 y un 20 % de tau.

No hubo entrenamiento: el modelo se obtiene aplicando TIES-Merging (Yadav et al., 2023) sobre los vectores de tarea de tres drafts publicados bajo Apache-2.0 (RadixArk/Qwen4-35B-A3B-Dflash2, dari-ai/Qwen4-35B-A3B-DFlash2-Agent y quant-mind/Qwen4-35B-A3B-DFlash2-Uncensored-Agent), con densidad 0,75 y pesos dari-ai 0,55 y quant-mind 0,25. La conversión a GGUF y la reproducción bit a bit del cuerpo BF16 se realizan con las utilidades `q4c_merge.convert` y `q4c_merge.ties` del repositorio del autor.

## Capacidades

- Predicción especulativa de tokens en bloques para el modelo objetivo Qwen4-35B-A3B (no genera texto de forma autónoma).
- Especialización en trayectorias de agente: llamadas a herramientas, argumentos y ediciones de ficheros.
- Aceleración de decodificación en tareas de agente (tau de 3,40/3,33 frente a 2,66/2,71 del draft base).
- Mantiene paridad con el draft base en texto general.
- Compatible con decodificación greedy y con `n_max` de 4 tokens propuestos por ronda.
- No soporta tool calling por sí mismo: la capacidad reside en el modelo objetivo; el draft solo acelera su generación.
- Multilingüe indirectamente (las pruebas cubren ruso e inglés), pero no hay declaración explícita de idiomas soportados.

## Casos de uso

- Aceleración de agentes de código en local: integrar el draft con Qwen4-35B-A3B en llama-server para reducir la latencia de bucles de agente que ejecutan `list_dir`, `read_file`, `search`, `write_file` y `run_tests`, donde el draft predice correctamente llamadas y argumentos.
- Pipelines de CI/CD con generación de parches: usar decodificación especulativa para que el modelo objetivo proponga ediciones de ficheros con menor coste por token verificado, manteniendo la calidad de la salida del objetivo.
- Despliegue en GPU de consumo: el fichero IQ4_NL de 417 MB cabe junto a cuantizaciones del objetivo en una RTX 4070 Ti SUPER de 16 GB (configuración usada en las mediciones del autor con ctx 32k y `-ub 512`).
- Servidores de inferencia con `llama-server`: activar `--spec-type draft-dflash2 --spec-draft-n-max 4 --spec-draft-p-min 0` para mejorar el throughput de tareas de agente sin cambiar el modelo objetivo.
- Evaluación de merges de drafts: usar el repositorio como referencia reproducible (script `q4c_merge.ties` reproduce el BF16 bit a bit) para investigar TIES-Merging sobre vectores de tarea en modelos de decodificación especulativa.
- Entornos con memoria limitada: la variante Q2_KX de 173 MB permite añadir decodificación especulativa a configuraciones donde el presupuesto de VRAM es muy ajustado, a costa de menor tau.

## Benchmarks y rendimiento

Datos publicados por el autor (trayectorias de agente, greedy, `n_max 4`, dos conjuntos de tareas, RTX 4070 Ti SUPER 16 GB, tronco ISTA GSQ-RCO IQ2_S + PLE, ctx 32k, `-ub 512`, build `attn_mix`):

| Draft | tau set 1 | tau set 2 | decode set 1 | decode set 2 | tau vs base | decode vs base |
|---|---:|---:|---:|---:|---|---|
| RadixArk Q8 (base) | 2,66 | 2,71 | no disponible | no disponible | — | — |
| Agent-Merge (este) | 3,40 | 3,33 | no disponible | no disponible | +27,8 % / +22,5 % | +27,6 % / +20,7 % |

El autor indica además que frente al mejor de los tres drafts padres la ganancia es pequeña (+1,1 % / +0,8 % en tau y +2,7 % / +1,5 % en decode), y que con `hc_stream_mean` de llama.cpp estándar se pierde un 14-20 % de tau. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM adicional para el draft: 173 MB (Q2_KX), 417 MB (IQ4_NL recomendado) u 801 MB (BF16), sumados a la VRAM del modelo objetivo Qwen4-35B-A3B.
- Configuración medida por el autor: RTX 4070 Ti SUPER 16 GB con el objetivo en IQ2_S + tabla PLE, ctx 32k y `-ub 512`, funcionando con el draft IQ4_NL.
- Cabe en GPU de consumo (RTX 4070 Ti SUPER 16 GB confirmada); no hay datos para GPUs de gama inferior.
- Despliegue mediante llama.cpp/llama-server con soporte de `--spec-type draft-dflash2` (fork de Unsloth b12966 o mainline b13304) y `--n-gpu-layers-draft 99`.
- Para el rendimiento medido se requiere un build con `--spec-draft-feature-source attn_mix` (fork de Unsloth con el parche de tap); con llama.cpp estándar se pierde un 14-20 % de tau.
- Latencia y throughput absolutos: no disponibles; solo se publican tokens por ronda de verificación (tau) y métricas relativas de decode.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Licencia | Rendimiento (tau, set 1 / set 2) | Disponibilidad |
|---|---|---|---|---|---|
| ARRANCORE DFlash2-Qwen4-35B-A3B-Agent-Merge | Draft DFlash2 fusionado (TIES) | 173-801 MB (según cuantización) | Apache-2.0 | 3,40 / 3,33 | GGUF en Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Draft DFlash2 base | No disponible | Apache-2.0 | 2,66 / 2,71 (Q8) | Safetensors en Hugging Face |
| dari-ai/Qwen4-35B-A3B-DFlash2-Agent | Draft DFlash2 fine-tune de agente | No disponible | Apache-2.0 | No disponible | Safetensors en Hugging Face |
| quant-mind/Qwen4-35B-A3B-DFlash2-Uncensored-Agent | Draft DFlash2 fine-tune de agente | No disponible | Apache-2.0 | No disponible | Safetensors en Hugging Face |

## Limitaciones y advertencias

- No es un modelo generativo: requiere Qwen4-35B-A3B como modelo objetivo y un build de llama.cpp con soporte `draft-dflash2`.
- El rendimiento medido depende de la fuente de características `attn_mix`; en llama.cpp estándar (`hc_stream_mean`) se pierde un 14-20 % de tau.
- El modelo objetivo debe cargarse con su tabla de embeddings por capa (`--ple`), lo que añade complejidad de despliegue.
- La ventaja frente al mejor draft padre es pequeña (+1,1 % / +0,8 % en tau); el propio autor la describe como "una pista, no un veredicto".
- El recuento de parámetros no está verificado por el autor.
- No hay datos publicados de benchmarks estándar ni de idiomas soportados más allá de las pruebas en ruso e inglés.
- Licencia Apache-2.0: permite uso comercial, pero se heredan las condiciones de los modelos base y padres.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto reciente y sin validación externa.
- Las mediciones se hicieron con decodificación greedy y `n_max 4`; el rendimiento con otros parámetros de muestreo no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/ARRANCORE/DFlash2-Qwen4-35B-A3B-Agent-Merge
- Repositorio de código y mediciones: https://github.com/vmfu/DFlash2-Qwen4-35B-A3B-Agent-Merge
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Draft base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Draft dari-ai: https://huggingface.co/dari-ai/Qwen4-35B-A3B-DFlash2-Agent
- Draft quant-mind: https://huggingface.co/quant-mind/Qwen4-35B-A3B-DFlash2-Uncensored-Agent
