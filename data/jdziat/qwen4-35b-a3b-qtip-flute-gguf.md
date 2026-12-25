# jdziat/Qwen4-35B-A3B-QTIP-FLUTE-GGUF

## Resumen
Repositorio de cuantizaciones GGUF multi-precisión del modelo Qwen4-35B-A3B, un MoE de 55.518.065.792 parámetros de pesos completos (etiquetado como 35B-A3B: 35 mil millones totales y 3 mil millones activos por token) desarrollado por Qwen y post-entrenado por el usuario jdziat. Su rasgo diferencial es conservar íntegros los 256 expertos del MoE en todas las variantes, desde un Q8_0 casi sin pérdidas hasta un QTIP de 2 bits que ocupa solo 11,0 GiB de pesos en GPU.

El problema que resuelve es el ajuste en VRAM: mediante la descarga automática a RAM del sistema de la tabla de embeddings por n-gramas (PLE) de aproximadamente 11,6 GiB, un MoE de 35B con 256 expertos sin podar cabe en GPUs de 16 GB (2 bits) o de 24 GB (4 bits). Incorpora además un cabezal MTP de decodificación especulativa de 1,18 GiB y variantes afinadas con RLVR que superan al build estándar en LiveCodeBench v6 y HumanEval en el nivel de esfuerzo bajo.

Es relevante porque demuestra una vía práctica para ejecutar MoE grandes y sin poda en hardware de consumo, a cambio de un runtime específico (Newt) y de unos 12 GiB adicionales de RAM libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (256 expertos, sin podar) con MTP para decodificacion especulativa |
| Parametros totales | 55.518.065.792 (metadatos del Hub); etiquetado 35B-A3B |
| Parametros activos | 3B (segun la nomenclatura A3B) |
| Longitud de contexto | Hasta 40K en evaluaciones; "effort=xhigh" sobre trazas de 40K |
| Tipos de cuantizacion | Q8_0, Q6_K, FLUTE 4-bit, Q4_K, AllPQ4_1 (PolarQuant 4-bit), QTIP 2-bit; drafter MTP en Q4_K_M |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (328,9 GB de tamano total de repo con todas las variantes) |

## Arquitectura y entrenamiento
Qwen4-35B-A3B es un modelo de mezcla de expertos con 256 expertos, todos ellos preservados en cada una de las cuantizaciones publicadas. El repositorio ofrece builds post-entrenados (finetune del base Qwen/Qwen4-35B-A3B) con sufijo RLVR, lo que indica refinamiento mediante aprendizaje por refuerzo con recompensa verificable. No se detallan en la model card el número de tokens de entrenamiento ni la composición del dataset del modelo base.

La innovación técnica principal está en el runtime Newt: descarga automática de la tabla PLE (embeddings por n-gramas) a RAM del sistema, kernels propios para FLUTE 4-bit, QTIP 2-bit y AllPQ4_1, y soporte de decodificación especulativa con el cabezal MTP emparejado. Existen además variantes con "Super-Experts" (SE4) aplicadas sobre FLUTE 4-bit y QTIP 2-bit, lo que permite afinar el presupuesto de bits por capa. El modelo base incorpora niveles de esfuerzo de razonamiento ("effort" low, high, xhigh) que determinan la longitud de las trazas de pensamiento.

## Capacidades
- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento con niveles de esfuerzo configurables (low, high, xhigh), con trazas largas en los niveles altos.
- Generación de código competitivo y de producción: LiveCodeBench v6, HumanEval y HumanEval+ evaluados en la model card.
- Matemáticas: MATH-500 reportado en las variantes 2-bit y FLUTE 4-bit.
- Decodificación especulativa multi-token mediante el cabezal MTP emparejado (`-md`).
- Despliegue compatible con endpoints (tag endpoints_compatible) y servidor `llama-server` de Newt.
- Capacidad multilingüe limitada a inglés y chino.
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso
- Inferencia local de un MoE de 35B en una GPU de 16 GB: usar `256E-QTIP2-SE4-RLVR.gguf` (11,0 GiB de pesos) con effort=low, aceptando la descarga de la tabla PLE a RAM (requiere 12+ GiB libres de RAM del sistema).
- Asistente de programación en estación de trabajo con GPU de 24 GB: `256E-FLUTE4-RLVR.gguf` (21,0 GiB de pesos) rinde 98,2% en HumanEval y 93,0% en MATH-500, adecuado para autocompletado y revisión de código en editores.
- Generación de código competitivo offline: `256E-Q6_K-RLVR.gguf` con effort xhigh alcanza 63,0% en LiveCodeBench v6 y 39,1% en LiveCodeBench Hard, útil en entornos sin conexión para prototipado algorítmico.
- Servidor de chat multiusuario self-hosted: `256E-AllPQ4_1-RLVR.gguf` (16,0 GiB de pesos) reporta 101,7 tokens/s en Strix Halo, con margen de KV para contexto largo y máximo rendimiento de decodificación en 4 bits.
- Aceleración de latencia en producción con decodificación especulativa: añadir `Qwen4-35B-A3B-MTP-Q4_K_M.gguf` (1,18 GiB, +1,4 GiB de VRAM) con el parámetro `-md` para reducir la latencia por token en el servidor Newt.
- Evaluación comparativa de cuantizaciones para investigación: el repositorio escalona de Q8_0 (34,6 GiB de pesos) a QTIP 2-bit (11,0 GiB) manteniendo los 256 expertos, lo que permite medir degradación por precisión con un mismo modelo base.
- Despliegue de referencia de máxima fidelidad en nodos de 48 GB o GPU unificada: `256E-Q8_0-RLVR.gguf` como línea base frente a la que calibrar las demás variantes.

## Benchmarks y rendimiento

| Metrica | 256E-FLUTE4-RLVR (effort=low) | Stock UD-Q4_K_XL (effort=low) | 256E-QTIP2-SE4-RLVR (effort=low) | 256E-Q6_K-RLVR |
|---|---|---|---|---|
| LiveCodeBench v6 | 54,0% | 52,0% | 46,0% | 63,0% (40K) |
| LiveCodeBench Hard | no disponible | no disponible | no disponible | 39,1% (xhigh_40k) vs 34,8% stock |
| LiveCodeBench Easy | 100,0% | no disponible | 95,7% | no disponible |
| HumanEval | 96,3% | 95,7% | no disponible | no disponible |
| HumanEval+ | 89,6% | 88,4% | no disponible | no disponible |
| HumanEval (pico) | 98,2% | no disponible | no disponible | no disponible |
| MATH-500 | 93,0% | no disponible | 91,0% | no disponible |

Rendimiento de decodificación declarado: 101,7 tokens/s para `256E-AllPQ4_1-RLVR` en Strix Halo (4 bits, effort=low).

## Requisitos de hardware
- VRAM de pesos según variante (con PLE en CPU): QTIP 2-bit 11,0 GiB; AllPQ4_1 16,0 GiB; Q4_K 19,6 GiB; FLUTE 4-bit 21,0 GiB; Q6_K 27,3 GiB; Q8_0 34,6 GiB. El cabezal MTP añade unos 1,4 GiB.
- RAM del sistema: se requieren 12+ GiB libres para alojar la tabla PLE de 11,6 GiB; en la guía se recomienda 24 GB+ de RAM para el caso de 16 GB de GPU.
- GPU caben en consumo: 16 GB (QTIP 2-bit), 24 GB (AllPQ4_1, Q4_K, FLUTE 4-bit con margen variable) y 32–48 GB (Q6_K y Q8_0). Se menciona Strix Halo (memoria unificada) como plataforma probada.
- Opciones de despliegue: exclusivamente Newt (releases en github.com/jdziat/newt) mediante `llama-server`; upstream llama.cpp no soporta FLUTE 4-bit, QTIP 2-bit, AllPQ4_1, la descarga automática de PLE ni los kernels MTP.
- Tamaño en disco: de 22,64 GiB (QTIP 2-bit) a 46,25 GiB (Q8_0), más 1,18 GiB del drafter MTP.
- Throughput conocido: 101,7 tokens/s con AllPQ4_1 en Strix Halo. Latencia no disponible para otras tarjetas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base, stock UD-Q4_K_XL) | 35B totales / 3B activos | 40K (en evaluaciones) | LCB v6 52,0%; HumanEval 95,7% a effort=low | Apache-2.0 | Runtime estándar llama.cpp |
| Este repositorio (256E-FLUTE4-RLVR) | 55.518.065.792 pesos totales / 3B activos | 40K | LCB v6 54,0%; HumanEval 96,3% a effort=low | Apache-2.0 | Solo Newt |
| Este repositorio (256E-Q6_K-RLVR) | 55.518.065.792 pesos totales / 3B activos | 40K | LCB v6 63,0%; LCB Hard 39,1% | Apache-2.0 | Solo Newt |

No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- Dependencia estricta de Newt: las cuantizaciones FLUTE, QTIP, AllPQ4_1 y el cabezal MTP no cargan en llama.cpp upstream, lo que limita la portabilidad del despliegue.
- Coste de RAM oculta: aunque la VRAM baja a 11–21 GiB, el archivo en disco crece 11,6 GiB y la tabla PLE reside en memoria del sistema (12+ GiB libres necesarios).
- El build de 2 bits se degrada en trazas largas: la model card advierte de mayores tasas de truncamiento en niveles high/xhigh con trazas de 18K+ tokens; para razonamiento profundo a 40K recomienda FLUTE4 o Q6_K.
- Sesgos del modelo base no documentados en la información disponible.
- Riesgo de alucinación inherente a modelos generativos; no se aportan tasas de calibración ni evaluaciones de fiabilidad factual.
- Idiomas limitados a inglés y chino; no hay declaración de soporte para castellano.
- Licencia Apache-2.0 del repositorio, pero el uso comercial queda condicionado a las condiciones del modelo base Qwen/Qwen4-35B-A3B, cuyos términos específicos no se detallan aquí.
- Sin datos de tool calling, agentes ni visión; no asumir esas capacidades en producción.
- Repositorio de 328,9 GB: la descarga selectiva de un único archivo GGUF es imprescindible.

## Enlaces
- Hugging Face: https://huggingface.co/jdziat/Qwen4-35B-A3B-QTIP-FLUTE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Newt: https://github.com/jdziat/newt
- Releases de Newt: https://github.com/jdziat/newt/releases
