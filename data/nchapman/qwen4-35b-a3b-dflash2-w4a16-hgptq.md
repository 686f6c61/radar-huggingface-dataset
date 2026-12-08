# nchapman/Qwen4-35B-A3B-Dflash2-W4A16-HGPTQ

## Resumen

Qwen4-35B-A3B-Dflash2-W4A16-HGPTQ es una cuantizacion a 4 bits del draft model RadixArk/Qwen4-35B-A3B-Dflash2, un modelo auxiliar de decodificacion especulativa por difusion de bloques disenado para acelerar la inferencia del modelo objetivo Qwen4-35B-A3B (un MoE de 35B parametros totales con 3B activos). Lo publica el usuario nchapman bajo licencia Apache 2.0 y esta empaquetado con la libreria compressed-tensors. No es un modelo generativo autonomo: es un componente de infraestructura que propone tokens candidatos para que el modelo objetivo los verifique en una sola pasada.

El draft model consta de 5 capas y propone 7 tokens futuros en paralelo por cada bloque de 8 tokens. La cuantizacion W4A16 con GPTQ, rotacion de Hadamard y un selector de candidatos conservado en BF16 reduce el peso del drafter a 0,38 GiB de VRAM (frente a 0,74 GiB en BF16) manteniendo un comportamiento muy cercano al original: 0,991 de coseno medio en estados ocultos, 0,070 de KL medio en logits y 86,2% de acuerdo top-1 frente al drafter BF16.

Su relevancia es practica: permite desplegar decodificacion especulativa con un coste de memoria y ancho de banda minimo junto al modelo objetivo cuantizado, sin sacrificar apenas calidad de drafting. Esta pensado para el runtime warp34 del mismo autor; vLLM aun no soporta este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model de decodificacion especulativa por difusion de bloques (5 capas), basado en Qwen3 |
| Parametros totales | 416.130.304 (segun safetensors del repo) |
| Parametros activos | no disponible (el modelo objetivo Qwen4-35B-A3B es MoE 35B-A3B; el drafter no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits); GPTQ con rotacion Hadamard; proyeccion fc en 8 bits; selector de candidatos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un drafter de difusion de bloques de 5 capas que predice 7 tokens futuros en paralelo para que el modelo objetivo los verifique en una unica pasada. Deriva de RadixArk/Qwen4-35B-A3B-Dflash2 y conserva intacto el selector de candidatos (rank-256, top-16, 243 MiB en BF16). Solo las 45 capas lineales del decodificador estan cuantizadas a 4 bits y la proyeccion de fusion `fc` a 8 bits, lo que reduce el ancho de banda por paso de drafting de 510 MiB a 145 MiB (3,51 veces menos).

La cuantizacion se realizo con GPTQ sobre compressed-tensors e incorpora rotacion de Hadamard para mejorar la robustez de la cuantizacion. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset del drafter original. La evaluacion reportada se hizo sobre estados ocultos en vivo del modelo objetivo cuantizado emparejado (128 secuencias, 896 posiciones de drafting), comparando contra el drafter BF16.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa: propone 7 tokens por bloque de 8 para verificacion paralela por el modelo objetivo.
- Aceleracion de inferencia del modelo Qwen4-35B-A3B emparejado, reduciendo el coste por paso de drafting.
- Seleccion de candidatos top-16 mediante selector rank-256 conservado en BF16.
- Integracion con el runtime warp34 mediante el flag `--draft-model`.
- Compatibilidad con Hugging Face `transformers` para inspeccion y pruebas.
- No soporta tool calling, agentes, vision ni audio por si mismo: es un componente auxiliar, no un modelo de proposito general.

## Casos de uso

- Despliegue de decodificacion especulativa en produccion: se sirve junto al modelo objetivo Qwen4-35B-A3B-W4A16-HGPTQ con `warp34 serve --draft-model`, reduciendo el coste de memoria del drafter a 0,38 GiB y manteniendo la aceleracion de decoding.
- Servidores con VRAM ajustada: al ocupar menos de 0,4 GiB, el drafter cabe junto al modelo objetivo cuantizado en GPUs donde el drafter BF16 (0,74 GiB) resultaria incomodo o forzaria a bajar la cuantizacion del objetivo.
- Inferencia de baja latencia en entornos multiinquilino: el menor ancho de banda por paso (145 MiB frente a 510 MiB) libera memoria de GPU para otros procesos concurrentes.
- Investigacion en decodificacion especulativa: sirve como referencia cuantizada para comparar el impacto de W4A16 en la tasa de aceptacion y en la longitud media de aceptacion (tau) frente al drafter BF16.
- Pipelines de evaluacion de calidad de cuantizacion: los receipts del repo (coseno 0,991, KL 0,070, acuerdo top-1 86,2%, recall top-16 87,5%) permiten validar la fidelidad del drafter en nuevas configuraciones de hardware.
- Experimentacion con `transformers`: carga directa del checkpoint para estudiar el comportamiento del drafter sin depender del runtime warp34.

## Benchmarks y rendimiento

Datos de fidelidad frente al drafter BF16, medidos sobre estados ocultos en vivo del objetivo cuantizado (128 secuencias, 896 posiciones):

| Metrica | Valor |
|---|---|
| Coseno medio de estados ocultos | 0,991 |
| KL medio de logits | 0,070 |
| Acuerdo top-1 | 86,2% |
| Recall top-16 de candidatos | 87,5% |
| VRAM del drafter | 0,38 GiB (frente a 0,74 GiB en BF16, 1,94x menor) |
| Ancho de banda por paso de drafting | 145 MiB (frente a 510 MiB, 3,51x menor) |

La longitud de aceptacion teacher-forced (tau) iguala o supera ligeramente al drafter BF16 en `probe-v4` y en el bloque OOD `probe-guard`. La aceleracion end-to-end de decoding en servicio en vivo no se ha medido todavia segun la model card.

## Requisitos de hardware

- VRAM para el drafter: 0,38 GiB en W4A16; 0,74 GiB en BF16 como referencia.
- VRAM total: la del modelo objetivo Qwen4-35B-A3B cuantizado mas 0,38 GiB del drafter.
- GPU recomendadas: no disponible de forma especifica; al ser un componente auxiliar, la GPU la determina el modelo objetivo.
- Cabe en GPU de consumo: si, el drafter por si solo ocupa menos de 0,4 GiB; el limite practico lo marca el modelo objetivo.
- Opciones de despliegue: runtime warp34 (soporte oficial, flag `--draft-model`) y Hugging Face `transformers`. vLLM no esta soportado para este checkpoint.
- Latencia y throughput: no disponibles; no se ha publicado benchmark end-to-end de velocidad de decoding en vivo.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | VRAM | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Dflash2-W4A16-HGPTQ (este) | 416M | W4A16 GPTQ + Hadamard | 0,38 GiB | Apache 2.0 | warp34, transformers |
| RadixArk/Qwen4-35B-A3B-Dflash2 (BF16) | no disponible | BF16 | 0,74 GiB | no disponible | warp34, transformers |
| Drafter especulativo EAGLE/Medusa tipico | no disponible | BF16/FP16 | no disponible | variable | vLLM, TGI, etc. |

La comparacion con drafters alternativos de otras familias (EAGLE, Medusa) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autonomo: solo produce candidatos para el modelo objetivo Qwen4-35B-A3B; no debe usarse como modelo de chat o generacion independiente.
- Dependencia fuerte del runtime: vLLM no esta soportado; el uso previsto es warp34 o `transformers`.
- La aceleracion end-to-end de decoding no se ha medido; las cifras publicadas son de fidelidad del drafter, no de velocidad en servicio.
- La calidad del drafting puede degradarse fuera de la distribucion de los probes evaluados (`probe-v4`, `probe-guard`).
- Idiomas soportados no disponibles; al ser un drafter, la cobertura linguistica la determina el modelo objetivo.
- Riesgo de alucinacion: no aplica directamente al drafter, pero los tokens propuestos pasan a verificacion del objetivo, por lo que errores de drafting solo afectan a la tasa de aceptacion.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo objetivo y del drafter original de RadixArk antes de desplegar en produccion.
- El repo tiene solo 84 descargas y 2 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/nchapman/Qwen4-35B-A3B-Dflash2-W4A16-HGPTQ
- Modelo objetivo emparejado: https://huggingface.co/nchapman/Qwen4-35B-A3B-W4A16-HGPTQ
- Drafter original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime warp34: https://github.com/nchapman/warp34
- Laboratorio de cuantizacion: https://github.com/nchapman/warp34-quant-lab
- Informe tecnico: TECHNICAL.md (en el repositorio de Hugging Face)
