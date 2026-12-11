# Dyluhn/qwen3.8-flash-next-exl3

## Resumen

Dyluhn/qwen3.8-flash-next-exl3 es un contenedor de cuantizacion en formato `.rad` para el motor de inferencia radiance, construido sobre el modelo Qwen3.8-Flash-Next de Qwen (Alibaba). No es un modelo nuevo: es una reempaquetado de pesos en el que los expertos enrutados (routed experts) del trunk y de la cabeza MTP se sustituyen por la conversion EXL3 de turboderp a 4,05 bits por peso, mientras que el resto de pesos (trunk de atencion y delta-net, expertos compartidos, lm_head int8, tabla de n-gramas y expertos bf16 protegidos) se mantienen byte a byte identicos al contenedor publicado por radiance `StillDeadcode/qwen3.8-next-flash-fp8-iq4r-moe`.

La relevancia de esta publicacion es practica: demuestra que cambiar unicamente la receta de cuantizacion de los expertos enrutados mejora la fidelidad respecto al modelo bf16 (KL media de 0,0467 frente a 0,0537) y el rendimiento en decodificacion (139,5 frente a 130,2 tok/s en BetterBench 0.6.0), manteniendo compatibilidad total con el ecosistema radiance mediante un plugin externo. El repositorio ocupa 120,5 GB (112,3 GiB) y esta pensado para desplegarse en hardware ROCm, concretamente en GPUs gfx1201 como la Radeon AI PRO R9700.

El modelo base es un MoE de Qwen con capacidades de agente y contexto largo (el contenedor se probo con `--max-model-len 200000`), aunque la model card de esta ficha no detalla el numero exacto de parametros totales ni activos. La licencia es la qwen-community-license-1.0, que impone restricciones adicionales al uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con trunk de atencion y delta-net; cabezas MTP; formato de contenedor radiance `.rad` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 200.000 tokens (flag `--max-model-len 200000` usado en las pruebas) |
| Tipos de cuantizacion | Expertos enrutados en EXL3 a 4,05 bpw (h6_ng6); expertos compartidos y protegidos en bf16; lm_head en int8; resto de pesos en fp8/iq4 segun el contenedor base |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como `other`) |
| Formato de pesos | `.rad` (contenedor radiance); requiere plugin radiance-exl3 |

## Arquitectura y entrenamiento

El contenedor preserva la arquitectura del modelo base Qwen3.8-Flash-Next, un transformer con mezcla de expertos que incluye un trunk de atencion y delta-net, expertos compartidos, una cabeza MTP (multi-token prediction) para decodificacion especulativa y una tabla de n-gramas. La modificacion introducida por Dyluhn afecta exclusivamente a la regla de cuantizacion de los expertos enrutados: en lugar de la receta fp8/iq4 del contenedor de radiance, se emplea la conversion EXL3 de turboderp (rama `4.05bpw_h6_ng6`, commit `55a732e0c4c3d4614bc42b68493bb930d9b02c0a`). El resto de tensores son byte a byte identicos al contenedor `StillDeadcode/qwen3.8-next-flash-fp8-iq4r-moe`.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si el modelo base empleo RLHF o DPO. La innovacion tecnica destacable de este contenedor es la integracion de kernels EXL3 para expertos enrutados dentro de radiance 1.7.0 mediante el plugin `Dyluhn/radiance-exl3` (release v1.3.0), que anade la arquitectura `("qwen4exp", "exl3")` sin modificar el nucleo de radiance. Las pruebas de calidad se realizaron con el modo KL de radiance sobre un conjunto de referencia de 64 documentos (52.260 tokens, 52.132 posiciones puntuadas) estratificado en codigo, temas nicho, prosa, matematicas, texto multilingue, trazas de agente y un documento largo de 12K tokens.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3.8-Flash-Next, aunque la model card no detalla evaluaciones especificas de estas capacidades.
- Codigo y matematicas: el conjunto de referencia de calidad incluye slices de codigo y matematicas, lo que indica que el modelo se evaluo en estos dominios, pero no se aportan resultados de benchmarks de tarea.
- Capacidades multilingues: el conjunto de evaluacion incluye texto multilingue, aunque no se especifican los idiomas concretos soportados.
- Razonamiento multi-paso y agentes: el conjunto de referencia incluye trazas de agente, lo que sugiere soporte para flujos agenticos; no se detalla el soporte de tool calling o function calling.
- Decodificacion especulativa: incluye cabeza MTP con tasas de aceptacion del borrador del 52-56% en las pruebas realizadas.
- Contexto largo: el contenedor se probo con una longitud maxima de 200.000 tokens y se midio prefill con prompts de hasta 64K tokens.
- No se mencionan capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Despliegue de inferencia en GPUs AMD ROCm: el contenedor esta optimizado para gfx1201 (Radeon AI PRO R9700) y permite ejecutar un MoE de gran tamano en dos tarjetas de 32 GB con `--tp 2`, lo que resulta adecuado para equipos con hardware AMD que no pueden usar CUDA.
- Servicio de chat con contexto largo: gracias a la ventana de hasta 200.000 tokens y al prefill medido de 1.084-1.442 tok/s en prompts de 2K a 64K, se puede usar para conversaciones multi-turno con documentos extensos adjuntos.
- Generacion de codigo en pipelines internos: el slice de codigo del conjunto de referencia confirma que el modelo mantiene fidelidad en este dominio, y el throughput de 139,5 tok/s en decodificacion combinada permite integrarlo en herramientas de autocompletado o revision.
- Razonamiento agentico multi-paso: las trazas de agente incluidas en la evaluacion y la cabeza MTP con decodificacion especulativa lo hacen adecuado para bucles de agente donde la latencia por paso es critica.
- Procesamiento de documentos largos (12K+ tokens): el documento largo del conjunto de referencia y la ventana de 200K permiten resumir o extraer informacion de informes extensos en una sola pasada.
- Evaluacion comparativa de recetas de cuantizacion: el contenedor sirve como referencia reproducible para medir el impacto de EXL3 frente a fp8/iq4 en expertos enrutados, con metricas KL y de velocidad publicadas.
- Despliegue con decodificacion especulativa: la MTP con aceptacion del 52-56% y 66,2 tok/s por secuencia a C=8 lo hace util para servir multiples usuarios concurrentes con latencia controlada.

## Benchmarks y rendimiento

Calidad medida con el modo KL de radiance contra el modelo bf16 sobre ref64 (64 documentos, 52.260 tokens, 52.132 posiciones):

| Metrica | Contenedor base (fp8/iq4) | Este contenedor (EXL3) |
|---|---|---|
| KL media vs bf16 | 0,0537 | 0,0467 (-12,9%; IC 95% [-0,0102, -0,0041]) |
| Acuerdo top-1 | 93,6% | 94,0% |
| Perplejidad (bf16: 4,0775) | 4,0983 (x1,0051) | 4,0507 (x0,9934) |

Velocidad en radiance 1.7.0 con plugin v1.3.0 (tp2):

| Metrica | Base | Este contenedor |
|---|---|---|
| Decode sin MTP, C=1/3/4/8 (ms) | 11,16 / 13,49 / 14,33 / 18,80 | 10,70 / 12,80 / 14,16 / 18,23 |
| Decode con MTP, C=8 / C=16 (tok/s por secuencia) | 59,4 / 36,4 | 66,2 / 43,7 |
| Prefill 8K / 24K (tok/s) | 1.542 / 1.616 | 1.734 / 1.743 |
| TTFT, 1 / 8 peticiones (ms) | 156 / 1.204 | 110 / 1.115 |

BetterBench 0.6.0 (temperatura 0,7, cache de prefijo fria, 3 tokens especulativos):

| Metrica | Base | Este contenedor |
|---|---|---|
| Decode combinado (tok/s) | 130,2 | 139,5 |
| TTFT p50 (ms) | 264 | 199 |
| Total tok/s C=1 / 2 / 4 | 108 / 134 / 141 | 116 / 150 / 171 |
| Total tok/s C=8 / 16 | 126 / 122 | 170 / 165 |
| Prefill 2K..64K (tok/s) | 1.033..1.365 | 1.084..1.442 |
| Aceptacion del borrador MTP | 52-57% | 52-56% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el contenedor ocupa 112,3 GiB en disco; en las pruebas se ejecuto en 2x Radeon AI PRO R9700 de 32 GB (64 GB totales) con `--tp 2`, `--kv-cache-dtype fp8` y `--gpu-headroom-mib 3072`.
- GPU recomendadas: Radeon AI PRO R9700 (gfx1201) en configuracion multi-GPU; el plugin esta orientado a ROCm y arquitectura gfx1201.
- Cabe en GPU de consumo: no hay datos que confirmen su funcionamiento en GPUs consumer; el requisito de 112,3 GiB y el soporte gfx1201 lo alejan de tarjetas de consumo convencionales.
- Opciones de despliegue: exclusivamente radiance 1.7.0 con el plugin `Dyluhn/radiance-exl3` v1.3.0 (v1.2.0 para radiance 1.6.0, v1.1.0 para 1.5.0, v1.0.1 para 1.4.0). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT p50 de 112-114 ms con 1 peticion y 1.133-1.609 ms con 8 concurrentes; prefill de 1.663-1.673 tok/s con 8K y 1.541-1.709 tok/s con 24K; decode de 10,70-18,23 ms por paso segun concurrencia (sin MTP).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad vs bf16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dyluhn/qwen3.8-flash-next-exl3 | no disponible | 200.000 | KL 0,0467; top-1 94,0% | qwen-community-license-1.0 | Hugging Face, 120,5 GB |
| StillDeadcode/qwen3.8-next-flash-fp8-iq4r-moe (base) | no disponible | 200.000 | KL 0,0537; top-1 93,6% | no disponible | Hugging Face |
| turboderp/Qwen3.8-Flash-Next-exl3 (origen de expertos) | no disponible | no disponible | no disponible | no disponible | Hugging Face, rama 4.05bpw_h6_ng6 |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere el plugin externo `Dyluhn/radiance-exl3` y una version concreta de radiance (1.7.0 para el plugin v1.3.0); no es compatible con otros motores de inferencia.
- Orientado a ROCm y gfx1201; no se documenta soporte para CUDA ni para otras arquitecturas de GPU.
- La licencia qwen-community-license-1.0 puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en produccion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones idiomaticas del modelo base.
- Las metricas de velocidad se obtuvieron en una unica maquina con una tarjeta en PCIe Gen5 x16 y otra en Gen4 x4; los resultados a alta concurrencia (C=4 y C=8) pueden variar en equipos con enlaces distintos.
- El nivel C=8 sin MTP fue marcado por el harness como posiblemente lento (una tarjeta leyo por debajo del 95% de ocupacion en su ventana).
- El repositorio tiene 0 descargas, por lo que no hay validacion de la comunidad sobre su funcionamiento.
- No se especifican los idiomas soportados ni los parametros totales y activos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dyluhn/qwen3.8-flash-next-exl3
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Contenedor de referencia de radiance: https://huggingface.co/StillDeadcode/qwen3.8-next-flash-fp8-iq4r-moe
- Conversion EXL3 de turboderp: https://huggingface.co/turboderp/Qwen3.8-Flash-Next-exl3
- Plugin radiance-exl3: https://github.com/Dyluhn/radiance-exl3
- Perfil de radiance en Hugging Face: https://huggingface.co/StillDeadcode
