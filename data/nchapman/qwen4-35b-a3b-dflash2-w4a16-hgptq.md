# nchapman/Qwen4-35B-A3B-Dflash2-W4A16-HGPTQ

## Resumen

Qwen4-35B-A3B-Dflash2-W4A16-HGPTQ es una cuantizacion a 4 bits del draft model RadixArk/Qwen4-35B-A3B-Dflash2, un borrador especulativo basado en difusion por bloques que acelera la decodificacion del modelo objetivo Qwen4-35B-A3B (MoE de 35B parametros totales y 3B activos). Lo desarrolla el usuario nchapman y se publica bajo licencia Apache 2.0. No es un modelo generativo autonomo: es un componente auxiliar de decodificacion especulativa que propone 7 tokens futuros en paralelo para que el modelo objetivo los verifique en una sola pasada.

El checkpoint pesa 0,4 GB en el repositorio y, segun la model card, ocupa solo 0,38 GiB de VRAM en inferencia, frente a los 0,74 GiB de la version BF16 (1,94 veces menos). El objetivo es reducir el coste de memoria y de ancho de banda del borrador sin degradar de forma apreciable su comportamiento de draft: la model card reporta 0,988 de coseno medio en estados ocultos, 0,082 de KL medio en logits, 82,6 por ciento de acuerdo top-1 y 86,0 por ciento de recall top-16 frente al borrador BF16.

La relevancia es practica: en pipelines de decodificacion especulativa cada paso del borrador consume ancho de banda de memoria, y este cuantizado reduce la lectura de pesos del decodificador de 510 MiB a 145 MiB por bloque de 8 tokens (3,51 veces menos). Esta pensado para el runtime warp34 del mismo autor y, segun la model card, vLLM todavia no soporta este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador especulativo de difusion por bloques (block-diffusion), 5 capas, con selector de candidatos rank-256 / top-16 |
| Parametros totales | 416.130.304 (dato real de safetensors) |
| Parametros activos | no disponible (no es MoE; el modelo objetivo Qwen4-35B-A3B si lo es) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) con GPTQ y rotacion Hadamard; proyeccion de fusion `fc` en 8 bits; selector de candidatos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa de 5 capas que emplea difusion por bloques: en lugar de generar token a token, propone un bloque de 7 tokens futuros de forma paralela que el modelo objetivo verifica en una unica pasada. Incluye un selector de candidatos de rango 256 y top-16 que se conserva integro en BF16 (243 MiB), de modo que la seleccion de candidatos no se ve afectada por la cuantizacion. Solo las 45 capas lineales del decodificador estan en 4 bits y la proyeccion de fusion `fc` en 8 bits.

La cuantizacion se ha realizado con GPTQ en formato compressed-tensors, aplicando rotacion Hadamard (de ahi el sufijo HGPTQ) y un esquema W4A16. La model card no detalla el volumen de datos de entrenamiento del borrador original ni si hubo RLHF o DPO; esos datos corresponden al modelo base RadixArk/Qwen4-35B-A3B-Dflash2 y no se reproducen aqui. La innovacion destacable es la combinacion de difusion por bloques con cuantizacion agresiva del decodificador manteniendo el selector en precision completa.

## Capacidades

- Generacion de tokens candidatos en paralelo (bloques de 8 posiciones, 7 tokens propuestos) para verificacion por el modelo objetivo.
- Decodificacion especulativa integrada con Qwen4-35B-A3B como modelo objetivo.
- Seleccion de candidatos top-16 mediante selector dedicado en BF16.
- Fidelidad cercana al borrador BF16: 0,988 de coseno medio en estados ocultos y 0,082 de KL medio en logits.
- No es un modelo de chat, razonamiento ni codigo por si mismo; no genera respuestas finales.
- No soporta tool calling ni uso como agente de forma autonoma.
- Capacidades multilingues: no disponibles (dependen del modelo objetivo).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Aceleracion de inferencia de Qwen4-35B-A3B en produccion: se usa como `--draft-model` en warp34 junto al objetivo cuantizado Qwen4-35B-A3B-W4A16-HGPTQ, reduciendo el coste por paso de borrador gracias a los 145 MiB de lectura de pesos frente a 510 MiB en BF16.
- Despliegue en GPU con VRAM ajustada: al ocupar solo 0,38 GiB, el borrador cabe junto al objetivo en configuraciones donde la version BF16 (0,74 GiB) dejaria menos margen para cache KV.
- Servicio de chat de baja latencia: la propuesta paralela de 7 tokens por bloque permite aumentar la longitud de aceptacion potencial en cargas conversacionales, siempre que se valide empiricamente con el objetivo emparejado.
- Generacion de codigo interactiva: en asistentes de autocompletado donde la latencia por token es critica, el borrador reduce el ancho de banda del paso especulativo sin tocar el selector de candidatos.
- Investigacion en decodificacion especulativa: sirve como referencia para estudiar el impacto de cuantizar solo el decodificador y mantener el selector en BF16, con metricas de fidelidad ya publicadas.
- Experimentacion con warp34: permite probar el runtime del autor con un par objetivo-borrador ya cuantizado y comparable en memoria.
- Evaluacion de pipelines de cuantizacion GPTQ con rotacion Hadamard: el checkpoint y el repositorio warp34-quant-lab documentan el proceso y sirven de base para replicar la receta en otros borradores.

## Benchmarks y rendimiento

La model card no publica benchmarks de serving (longitud de aceptacion ni speedup de decodificacion extremo a extremo); indica explicitamente que no se midieron. Solo se reportan metricas de fidelidad teacher-forced frente al borrador BF16, medidas sobre estados ocultos reales del objetivo de 4 bits (128 secuencias, 896 posiciones de draft):

| Metrica | Valor |
|---|---|
| Coseno medio en estados ocultos | 0,988 |
| KL medio en logits | 0,082 |
| Acuerdo top-1 | 82,6 % |
| Recall top-16 de candidatos | 86,0 % |
| VRAM del borrador | 0,38 GiB (frente a 0,74 GiB en BF16) |
| Lectura de pesos por bloque de 8 tokens | 145 MiB (frente a 510 MiB en BF16) |
| Reduccion de ancho de banda | 3,51x |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, lo cual es esperable al no ser un modelo generativo autonomo.

## Requisitos de hardware

- VRAM estimada para inferencia: 0,38 GiB para el borrador, mas el modelo objetivo Qwen4-35B-A3B y la cache KV.
- GPU recomendadas: no especificadas; al ser un borrador de 0,38 GiB, el requisito dominante es el del modelo objetivo. Una GPU de 24 GB (RTX 4090) puede alojar el objetivo cuantizado y el borrador, sujeto a la longitud de contexto.
- Cabe en GPU consumer: si, el borrador por si solo ocupa menos de 0,5 GiB; la viabilidad conjunta depende del objetivo.
- Opciones de despliegue: warp34 (soporte oficial con `--draft-model`) y Hugging Face transformers. vLLM no esta soportado segun la model card.
- Latencia y throughput: no medidos para esta cuantizacion; la model card solo aporta la reduccion de ancho de banda por paso de draft (3,51x).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nchapman/Qwen4-35B-A3B-Dflash2-W4A16-HGPTQ | 416 M | no disponible | W4A16 GPTQ + Hadamard | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | BF16 | no disponible | Hugging Face |
| Qwen4-35B-A3B (objetivo) | 35B totales / 3B activos | no disponible | BF16 y variantes | no disponible | Hugging Face |

No se dispone de datos de otros borradores especulativos comparables en la informacion proporcionada; la comparativa se limita a las versiones BF16 y al modelo objetivo del mismo ecosistema.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el objetivo Qwen4-35B-A3B emparejado no produce respuestas utiles.
- vLLM no esta soportado para este checkpoint; el uso queda limitado a warp34 y transformers.
- No se han medido longitud de aceptacion ni speedup extremo a extremo; las metricas publicadas son proxies de fidelidad teacher-forced, no benchmarks de serving.
- La cuantizacion introduce desviaciones respecto al borrador BF16 (0,082 de KL medio, 82,6 por ciento de acuerdo top-1), lo que puede reducir la tasa de aceptacion en produccion.
- Sesgos conocidos: no documentados; al heredar el comportamiento del modelo objetivo, puede reproducir sus sesgos.
- Riesgo de alucinacion: no aplica directamente al borrador, pero los tokens propuestos que el objetivo acepte condicionan la salida final.
- Idiomas soportados: no disponibles; dependen del modelo objetivo.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del objetivo.
- Fecha de creacion del repositorio: 2026-12-04; sin descargas ni likes en el momento de la consulta, por lo que la validacion comunitaria es nula.

## Enlaces

- Hugging Face: https://huggingface.co/nchapman/Qwen4-35B-A3B-Dflash2-W4A16-HGPTQ
- Modelo base (borrador BF16): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Objetivo cuantizado emparejado: https://huggingface.co/nchapman/Qwen4-35B-A3B-W4A16-HGPTQ
- Runtime warp34: https://github.com/nchapman/warp34
- Repositorio de cuantizacion: https://github.com/nchapman/warp34-quant-lab
- Informe tecnico: TECHNICAL.md (referenciado en la model card, sin URL directa disponible)
