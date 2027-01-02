# ARRANCORE/DFlash2-Qwen4-35B-A3B-Agent-Merge

## Resumen

DFlash2-Qwen4-35B-A3B-Agent-Merge es un modelo borrador (draft model) para decodificacion especulativa del modelo objetivo Qwen4-35B-A3B, desarrollado por ARRANCORE. No es un modelo de generacion autonoma: se trata de un cuerpo DFlash2 de difusion por bloques que propone los siguientes tokens al modelo objetivo grande, que actua como verificador. El modelo se ha obtenido fusionando tres borradores publicados para Qwen4-35B-A3B (RadixArk/Qwen4-35B-A3B-Dflash2, dari-ai/Qwen4-35B-A3B-DFlash2-Agent y quant-mind/Qwen4-35B-A3B-DFlash2-Uncensored-Agent) mediante TIES-Merging sin entrenamiento adicional.

La relevancia radica en su especializacion en trazas de agentes con tool calling (llamadas a herramientas, argumentos y ediciones de ficheros). Segun las mediciones del autor, el borrador fusionado verifica 3,40 y 3,33 tokens por ronda en modo greedy (n_max 4, dos conjuntos de tareas) frente a 2,66 y 2,71 de su borrador base, con una mejora del 27,8 % / 22,5 % en tau y del 27,6 % / 20,7 % en decode, manteniendo la paridad con el borrador base en texto general.

Se publica en GGUF en tres cuantizaciones (IQ4_NL con selectores BF16, Q2_KX y BF16) y esta pensado para ejecutarse en llama.cpp o forks compatibles con `--spec-type draft-dflash2`. Los metadatos del Hub indican 395.158.784 parametros de pesos completos y un tamano de repositorio de 1,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2, modelo borrador de difusion por bloques (block-diffusion) para decodificacion especulativa sobre Qwen4-35B-A3B |
| Parametros totales | 395.158.784 (metadatos del Hub) |
| Parametros activos | no disponible (no se declara como MoE; es un borrador, no el target 35B-A3B) |
| Longitud de contexto | no disponible para el borrador; el ejemplo de llama-server del autor usa `-c 32768` para el target |
| Tipos de cuantizacion | IQ4_NL (bloques y fc; selectores y proyecciones de conv en BF16, normas F32), Q2_K / Q4_K / Q3_K / Q5_K (variante q2kx), BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); los padres se publican solo en safetensors y se convierten con `q4c_merge.convert` |

## Arquitectura y entrenamiento

DFlash2 es un modelo pequeno de difusion por bloques que propone los siguientes tokens al modelo objetivo Qwen4-35B-A3B, que verifica las propuestas en cada ronda. El borrador no tiene token embedding ni cabeza de salida propios: los toma prestados del modelo objetivo en ejecucion, de modo que la practica totalidad del coste computacional y de memoria es el fichero GGUF del borrador (417 MB en la cuantizacion recomendada).

No ha habido entrenamiento ni nuevos datos. El proceso es una fusion TIES-Merging (Yadav et al., 2023) de los tres vectores de tarea (parent menos modelo base RadixArk) sobre el cuerpo DFlash2 de RadixArk: por tensor se conserva el 25 % de elementos de mayor magnitud de cada vector de tarea (densidad 0,75), se elige el signo con mayor magnitud ponderada y se promedian solo las tareas que coinciden con ese signo. Los pesos de combinacion son 0,55 para dari-ai y 0,25 para quant-mind. El cuerpo fusionado en BF16 se cuantiza en tres tarjetas GGUF.

Una condicion tecnica relevante es el origen de caracteristicas: los tres padres se entrenaron sobre el flujo de atencion mezclado del objetivo (`attn_mix`). llama.cpp estandar entrega al borrador la media de los cuatro flujos residentes (`hc_stream_mean`), lo que segun el autor provoca una perdida del 14-20 % de tau en las tres tarjetas. Se requiere un build que obtenga `attn_mix`, como el fork de Unsloth con el parche de "tap" o cualquier motor con `--spec-draft-feature-source attn_mix`.

## Capacidades

- Prediccion especulativa de tokens para acelerar la decodificacion de Qwen4-35B-A3B mediante verificacion en bloque (n_max 4 en las mediciones del autor).
- Especializacion en trazas de agentes: propuestas alineadas con llamadas a herramientas (tool calling), argumentos de las mismas y ediciones de ficheros.
- Rendimiento en texto general a la par con el borrador base (paridad declarada por el autor).
- No es un modelo de chat ni de generacion autonoma: no se invoca directamente, sino como `--model-draft` junto al modelo objetivo.
- Soporte multilingue: no disponible.

## Casos de uso

- Aceleracion de agentes de codigo en produccion: el borrador propone tokens de llamadas a herramientas y ediciones de ficheros, que el target verifica en cada ronda; es el escenario para el que se han medido las cifras de tau y decode.
- Despliegue de Qwen4-35B-A3B en local con llama.cpp: anadir `--model-draft` con la tarjeta iq4nl-bf16sel permite reducir la latencia de decodificacion sin reentrenar nada, con un coste de 417 MB en disco.
- Entornos con restricciones de memoria o disco: la variante q2kx ocupa 173 MB y permite habilitar decodificacion especulativa en maquinas donde no cabria un borrador en BF16.
- Servidores de inferencia en entornos aislados que requieren cuantizacion controlada: se distribuyen tres tarjetas con SHA-256 publicado y un cuerpo BF16 reproducible bit a bit con `q4c_merge.ties`.
- Investigacion sobre fusiones de modelos: el repositorio incluye codigo de construccion (`q4c_merge.convert`, `q4c_merge.ties`) y todas las mediciones, lo que sirve como caso reproducible de TIES-Merging por vectores de tarea en modelos de difusion por bloques.
- Evaluacion comparativa de borradores para Qwen4-35B-A3B: el modelo puede usarse como referencia intermedia entre el borrador base de RadixArk y los borradores especializados de dari-ai y quant-mind.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre trayectorias de agentes con llamadas a herramientas (greedy, `n_max 4`, dos conjuntos de tareas):

| Metrica | Agent-Merge | Borrador base | Mejora frente a base | Mejor padre | Mejora frente a mejor padre |
|---|---|---|---|---|---|
| Tokens verificados por ronda (conjunto 1) | 3,40 | 2,66 | +27,8 % tau / +27,6 % decode | no disponible (valor absoluto) | +1,1 % tau / +2,7 % decode |
| Tokens verificados por ronda (conjunto 2) | 3,33 | 2,71 | +22,5 % tau / +20,7 % decode | no disponible (valor absoluto) | +0,8 % tau / +1,5 % decode |
| Texto general | paridad con el borrador base | - | - | - | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible: las unicas metricas son de aceptacion en decodificacion especulativa.

## Requisitos de hardware

- VRAM adicional para el borrador: 417 MB en IQ4_NL/BF16-selectores (tarjeta recomendada), 801 MB en BF16 y 173 MB en q2kx. Hay que sumar la VRAM del modelo objetivo Qwen4-35B-A3B.
- La carga del borrador puede volcarse entera a GPU con `--n-gpu-layers-draft 99`; el ejemplo del autor tambien descarga todas las capas del target (`-ngl 99 -fa on`).
- Cabe en cualquier GPU consumer con margen suficiente para el target; en concreto depende de que quepa Qwen4-35B-A3B en la VRAM disponible. No hay datos de pruebas especificas por GPU en la informacion disponible.
- El target debe cargarse con su tabla de embeddings por capa (`--ple <shard 2>` en las cuantizaciones ISTA GSQ-RCO; el segundo shard en las de unsloth).
- Motores: llama.cpp con soporte de `--spec-type draft-dflash2` (el autor cita el fork de Unsloth b12966 y mainline b13304) y cualquier fork con `--spec-draft-feature-source attn_mix`. No se mencionan Ollama, vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en terminos absolutos; solo se publican las tasas de aceptacion por ronda recogidas en la seccion de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en agentes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARRANCORE/DFlash2-Qwen4-35B-A3B-Agent-Merge | 395.158.784 (borrador) | depende del target (ejemplo con 32768) | 3,40 / 3,33 tokens por ronda (greedy, n_max 4) | Apache-2.0 | GGUF en el Hub (IQ4_NL, q2kx, BF16) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | 2,66 / 2,71 tokens por ronda (borrador base de la medicion) | Apache-2.0 | safetensors en el Hub; conversion a GGUF con el codigo del autor |
| dari-ai/Qwen4-35B-A3B-DFlash2-Agent | no disponible | no disponible | no disponible (best-of-parents, valor absoluto no publicado) | Apache-2.0 | safetensors en el Hub |
| quant-mind/Qwen4-35B-A3B-DFlash2-Uncensored-Agent | no disponible | no disponible | no disponible | Apache-2.0 | safetensors en el Hub |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no publica analisis de sesgos. Uno de los padres se denomina "Uncensored-Agent", por lo que el modelo hereda parcialmente sus caracteristicas de comportamiento.
- No es un modelo autonomo: sin el modelo objetivo Qwen4-35B-A3B y un runtime con soporte `draft-dflash2`, no puede generar texto.
- Dependencia del origen de caracteristicas: en llama.cpp estandar (`hc_stream_mean`) las tres tarjetas pierden entre un 14 y un 20 % de tau respecto a las cifras publicadas; las mediciones de la ficha corresponden a builds con `attn_mix`.
- La ventaja frente al mejor de los tres padres es pequena (+1,1 % / +0,8 % tau; +2,7 % / +1,5 % decode) y el propio autor la califica como indicio, no como veredicto.
- El borrador debe cargarse con la tabla de embeddings por capa del target; un shard mal seleccionado puede degradar o impedir la decodificacion especulativa.
- Licencia Apache-2.0, sin restricciones declaradas de uso comercial; no obstante, los padres y el modelo objetivo tienen sus propias condiciones, que deben revisarse antes de un despliegue productivo.
- Idiomas y contexto del borrador no estan documentados; la ventana efectiva depende del modelo objetivo.
- Riesgo de alucinacion: en decodificacion especulativa el target verifica cada token, por lo que el borrador no introduce contenido fuera de lo aceptado; el riesgo relevante es de rendimiento (menor tasa de aceptacion), no de calidad de salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ARRANCORE/DFlash2-Qwen4-35B-A3B-Agent-Merge
- Codigo de construccion y mediciones: https://github.com/vmfu/DFlash2-Qwen4-35B-A3B-Agent-Merge
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador base (padre): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Padre especializado en agentes: https://huggingface.co/dari-ai/Qwen4-35B-A3B-DFlash2-Agent
- Padre alternativo: https://huggingface.co/quant-mind/Qwen4-35B-A3B-DFlash2-Uncensored-Agent
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentacion de GGUF: https://huggingface.co/docs/hub/gguf
- Licencia: https://github.com/vmfu/DFlash2-Qwen4-35B-A3B-Agent-Merge/blob/main/LICENSE
