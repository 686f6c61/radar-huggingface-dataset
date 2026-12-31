# andginja/NemoChonk-Nano-95B-A7B-DFlash2-v13

## Resumen

NemoChonk-Nano-95B-A7B-DFlash2-v13 (denominado `DFlash2-v13-Soup50` en la model card) es un modelo borrador (*drafter*) de decodificacion especulativa por difusion en bloques de 5 capas, desarrollado por el usuario `andginja`. No es un modelo de lenguaje general, sino un componente auxiliar de 81 tensores BF16 limpios (1,0 GiB) disenado para acelerar la inferencia de `mistralai/NemoChonk-Nano-95B-A7B-Preview` dentro del runtime `andginja/spark.cu` v12.1.0, orientado a hardware DGX Spark GB10.

Su relevancia radica en que permite mantener la distribucion exacta del modelo objetivo (verificacion *zero-KL* en `spark.cu`) mientras incrementa el throughput de decodificacion. Segun la model card, alcanza 99,44 puntos en el protocolo SparkModelBench 5 con 391,3 tok/s en concurrencia C8 y 196/200 (98,0%) en GSM8K-200, lo que lo convierte en un artefacto especializado para despliegues de alto rendimiento en ese stack concreto.

Los metadatos del Hub declaran 559.838.464 parametros de pesos completos y un repositorio de 1,1 GB, lo que contrasta con la nomenclatura "95B-A7B" del nombre: esa cifra hace referencia al modelo base al que sirve como drafter, no al tamano del propio borrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion en bloques (*block-diffusion*) de 5 capas como borrador especulativo; modelo base de tipo transformer Qwen3 |
| Parametros totales | 559.838.464 (metadatos Hub); borrador de 81 tensores BF16 |
| Parametros activos | No disponible (la etiqueta A7B del nombre alude al modelo base, no al drafter) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (artefacto publicado en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

Datos adicionales del repositorio: tamano del repo 1,1 GB; `model.safetensors` de 1.119.685.706 bytes con SHA-256 `0b7b30e00cc65908053d6693bb9b2aad50a755a842d1bbb6257584dc382a6094`; modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`; pipeline no disponible; 0 descargas y 0 likes en el momento de la consulta; creado y actualizado el 31 de diciembre de 2026.

## Arquitectura y entrenamiento

El componente es un borrador de difusion en bloques de 5 capas con tamano de bloque B=16, que propone tokens candidatos en paralelo y los somete a verificacion exacta contra el modelo objetivo en `spark.cu`. Esta verificacion *zero-KL* garantiza que el borrado especulativo no altera la distribucion de probabilidad del modelo target, por lo que la aceleracion no deberia degradar la calidad de la salida (salvo efectos de cambio en la semilla o el orden de generacion segun implementacion).

El entrenamiento se organizo en dos etapas. La etapa 1 consistio en destilacion *on-policy* a partir de `DFlash2-v12` como inicializacion, sobre 18,5 millones de tokens de rollouts generados en modo *Thinking-ON* y *Thinking-OFF*, cubriendo codigo, llamadas a herramientas agenticas, prosa, matematicas, JSON estructurado y razonamiento de largo horizonte, ejecutada en GPU H200 NVL. El artefacto final, `DFlash2-v13-Soup50`, es un *model soup* en BF16 con mezcla 50/50 de los pesos de `DFlash2-v12` (variante `soup75`) y `DFlash2-v13` (variante `stage1_best_soup_pure`), buscando combinar el mejor rendimiento en modo voraz y en salidas estructuradas con una mayor tasa de aceptacion en *Thinking-ON* y con `temp=1.0`. No se documenta el empleo de RLHF ni DPO.

## Capacidades

- **Aceleracion de decodificacion especulativa**: genera borradores de hasta B=16 tokens por paso para el modelo objetivo `NemoChonk-Nano-95B-A7B-Preview`.
- **Preservacion de la distribucion del modelo objetivo**: verificacion exacta en `spark.cu` con la propiedad *zero-KL* declarada.
- **Soporte de modos de razonamiento**: el entrenamiento cubre rollouts con *Thinking-ON* y *Thinking-OFF*, lo que mejora la aceptacion en ambos regimenes.
- **Cobertura de dominios**: codigo, tool calling agentico, prosa, matematicas, JSON estructurado y razonamiento de largo horizonte segun los datos de destilacion.
- **Compatibilidad de sampling**: se reportan resultados tanto en `temp=0.0` (greedy) como en `temp=1.0` con `effort=low`.
- **Integracion con spark.cu**: disenado explicitamente para `spark.cu` v12.1.0 sobre DGX Spark GB10 con la opcion `--no-global-sam`.

No se documentan capacidades de vision, audio, ni soporte multilingue especifico. Al ser un drafter, no dispone de generacion autonoma: su funcion es proponer tokens al modelo target, que es quien decide.

## Casos de uso

- **Servicio de inferencia de alta concurrencia sobre DGX Spark**: combinado con `NemoChonk-Nano-95B-A7B-Preview` en `spark.cu` v12.1.0, permite sostener hasta 391,3 tok/s en C8 y 142,9 en decodificacion GM, reduciendo el coste por token en entornos de batch o multi-usuario.
- **Agentes con llamadas a herramientas**: al haberse destilado sobre rollouts de tool calling y JSON estructurado, acelera la generacion de argumentos JSON y secuencias de varias llamadas, un cuello de botella tipico en pipelines agenticos donde los tokens de estructura son predecibles.
- **Generacion de codigo asistida en local**: la model card reporta 121-124 tok/s en la categoria Coding dentro de Tech2Wild con `temp=1.0`, lo que hace viable un asistente de autocompletado o revisión sobre hardware de escritorio con una sola GPU GB10.
- **Tareas de matematicas y razonamiento con *Thinking-ON***: con 152-158 tok/s reportados en Math, resulta adecuado para pipelines que requieren cadenas de razonamiento largas y verificables, donde la latencia del modo reflexivo suele ser el limitante.
- **Validacion de recuperacion en contexto largo (needle in a haystack)**: el resultado de 24/24 en needles de 2 saltos sugiere utilidad en entornos RAG multietapa donde el modelo objetivo debe localizar informacion en contextos extensos con baja latencia.
- **Evaluacion y benchmarking de stacks de decodificacion especulativa**: el artefacto sirve como referencia reproducible con checksum SHA-256 publicado y resultados bajo protocolo SparkModelBench 5, util para comparar alternativas de drafter en un mismo runtime.

## Benchmarks y rendimiento

Resultados reportados en la model card con `spark.cu` v12.1.0 sobre 1x DGX Spark GB10 con `--no-global-sam`:

| Prueba | Resultado |
|---|---|
| SparkModelBench Protocol 5 (global) | 99,44 (#1 OVERALL) |
| Calidad en protocolo 5 | 12/12 en 332,7 s |
| Needles de 2 saltos | 24/24 |
| Staggered C4 | 14,30 s |
| Decodificacion C8 | 391,3 tok/s |
| Decode GM | 142,9 |
| Prefill en frio | 10,5K - 11,2K tok/s |
| GSM8K-200 (C=8) | 196/200 (98,0%) |
| Tech2Wild `temp=1.0` (`effort=low`), C1 mediana | 118,7 - 124,1 tok/s (Math 152-158; Reasoning/Prose 130-134; Coding 121-124) |
| Tech2Wild `temp=0.0` (`effort=low`), C1 mediana | 134,9 - 137,3 tok/s |

Todos los numeros provienen de la model card del autor y no han sido verificados de forma independiente. No hay comparacion con otros drafters en la informacion disponible.

## Requisitos de hardware

- **VRAM del drafter**: 1,0 GiB (artefacto BF16 de 81 tensores); debe sumarse al coste del modelo target `NemoChonk-Nano-95B-A7B-Preview` en el despliegue.
- **GPU recomendadas**: la model card documenta exclusivamente 1x DGX Spark GB10 y H200 NVL para entrenamiento. No se reportan resultados para A100, H100 ni RTX 4090.
- **Cabe en GPU consumer**: los datos indican que el drafter es de tamano reducido (1,0 GiB), aunque el conjunto drafter + target de 95B no cabria en una GPU consumer convencional; DGX Spark GB10 actua como plataforma de escritorio de gran capacidad de memoria unificada.
- **Opciones de despliegue**: `spark.cu` v12.1.0 es el unico runtime documentado, con la bandera `--no-global-sam` empleada en las mediciones. No se reporta soporte para vLLM, llama.cpp, Ollama ni TGI, que previsiblemente no implementan el formato de drafter *block-diffusion* de este artefacto.
- **Latencia y throughput**: decodificacion C8 de 391,3 tok/s, decode GM de 142,9, prefill en frio de 10,5K-11,2K tok/s, y 118,7-137,3 tok/s en C1 segun temperatura y esfuerzo de razonamiento.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Runtime |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-DFlash2-v13 | Drafter especulativo (difusion en bloques, 5 capas, B=16) | 559,8 M declarados | No disponible | Apache 2.0 | `spark.cu` v12.1.0 |
| DFlash2-v12 (`soup75`) y DFlash2-v13 (`stage1_best_soup_pure`) | Drafters predecesores del mismo autor y linaje | No disponible | No disponible | Apache 2.0 (presumible) | `spark.cu` |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | Modelo objetivo (Qwen3, MoE segun etiqueta A7B) | ~95B totales del nombre | No disponible | No disponible | `spark.cu` |

La comparativa se limita al linaje propio del autor: no se dispone de datos contrastados frente a drafters estandar de decodificacion especulativa (por ejemplo, los basados en MTP o en modelos de 0,5-1B autoregresivos) dentro de la informacion proporcionada, por lo que la comparacion con terceros queda como no disponible.

## Limitaciones y advertencias

- **Compatibilidad restringida**: el artefacto esta acoplado a `spark.cu` v12.1.0 y al modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`; no funciona como modelo independiente ni se documenta su uso en otros motores.
- **Naturaleza de drafter**: no genera texto por si mismo; su utilidad depende del modelo target y de la implementacion de la verificacion especulativa.
- **Resultados unicos de un solo autor**: todas las cifras provienen de la model card, sin verificacion independiente, y se obtuvieron con configuraciones concretas (`effort=low`, `--no-global-sam`, DGX Spark GB10).
- **Confusion de nomenclatura**: el nombre indica "95B-A7B", pero los metadatos del Hub informan de 559.838.464 parametros; en produccion conviene no asumir el tamano del drafter a partir del nombre del modelo base.
- **Informacion incompleta**: idiomas, contexto, cuantizaciones, pipeline y parametros activos no estan documentados en el repositorio.
- **Sesgos y alucinacion**: no se publica analisis de sesgos; al heredar destilacion del modelo base y de rollouts del target, los modos de fallo del target pueden transmitirse a traves de las propuestas aceptadas.
- **Licencia**: Apache 2.0 permite uso comercial del drafter, pero el modelo base tiene su propia licencia no documentada aqui; conviene revisarla por separado.
- **Muy poca adopcion**: 0 descargas y 0 likes en la consulta, por lo que la comunidad puede no haber validado el artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/andginja/NemoChonk-Nano-95B-A7B-DFlash2-v13
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio spark.cu: https://github.com/andginja/spark.cu
- Checksum del articulo: `model.safetensors`, 1.119.685.706 bytes, SHA-256 `0b7b30e00cc65908053d6693bb9b2aad50a755a842d1bbb6257584dc382a6094`
