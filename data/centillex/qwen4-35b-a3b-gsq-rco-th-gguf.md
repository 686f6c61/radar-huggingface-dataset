# centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-TH-GGUF es una cuantizacion GGUF derivada del modelo base ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO, publicada por el usuario centillex. Se trata de una variante quirurgica del modelo Qwen4 de 35B de parametros totales con arquitectura MoE (35B-A3B implica 3B de parametros activos), orientada a corregir fugas de script tailandes y tokens pegados (glued tokens) en las cuatro cuantizaciones Q2 y Q3 del modelo original.

El aporte principal no es el modelo en si, sino el parche aplicado mediante la herramienta Wisp v3.5: se edita un unico tensor (`output.weight`, de forma `[248320, 2048]`) mediante regresion Ridge de rango 3 en espacio de pesos, sin fine-tuning ni LoRA, manteniendo los otros 910 tensores bit a bit identicos al upstream. El parche se re-cuantiza in-place al mismo tipo ggml original (`Q5_K` o `Q6_K`), de modo que el tamano de fichero y la velocidad de inferencia coinciden con el modelo original.

Es relevante para desarrolladores que despliegan Qwen4 en entornos tailandeses o multilingues (th/en/zh) y necesitan eliminar contaminacion de scripts no deseados en la salida sin degradar el rendimiento en ingles, codigo o documentos tecnicos. El modelo se distribuye bajo licencia Apache 2.0 y el repositorio ocupa 81,8 GB (incluyendo todas las variantes y el shard compartido de tabla n-gram).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer, segun nomenclatura 35B-A3B; detalles internos no disponibles |
| Parametros totales | 20.480.458.752 (pesos completos segun metadatos del Hub) |
| Parametros activos | 3B (inferido de la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S (mas shard n-gram compartido en Q8_0) |
| Idiomas soportados | th (tailandes), en (ingles), zh (chino) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (multishard, 2 shards por variante) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen4-35B-A3B, un modelo MoE de la familia Qwen4 con 35B de parametros totales y 3B activos por token. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si hubo fases de RLHF o DPO. Tampoco se documenta el mecanismo de atencion ni innovaciones del modelo base; toda la informacion tecnica disponible se centra en el parche posterior.

El parche Wisp v3.5 actua exclusivamente sobre el tensor `output.weight` mediante regresion Ridge de rango 3 con `lambda = 16000`. Se definen tres canales ortogonales: `ch0` suprime caracteres Hanzi, cirilicos, japoneses, coreanos y UTF-8 invalido en prosa tailandesa; `ch1` relaja la restriccion dentro de traducciones entre parentesis y suprime subpalabras inglesas pegadas (minusculas aisladas, siglas en mayusculas de longitud >= 5, silabas de pinyin); `ch2` evita fugas de cadena de pensamiento y preserva nombres de empresa chinos exactos y peticiones explicitas de traduccion al chino. Tras el parche, el tensor se re-cuantiza in-place al tipo ggml original (`Q5_K` para IQ2_S, `Q6_K` para Q2_K_XL, IQ3_XXS e IQ3_S), manteniendo el tamano exacto en bytes del upstream.

## Capacidades

- Generacion de texto en tailandes, ingles y chino con control de pureza de script en la salida.
- Supresion de fugas de scripts no deseados (Hanzi, cirilico, japones, coreano, UTF-8 invalido) en prosa tailandesa.
- Supresion de tokens pegados ingles-tailandes y de silabas de pinyin en contexto tailandes.
- Preservacion de entidades chinas exactas (nombres de empresa, por ejemplo `深圳市华星光电技术有限公司`) y de peticiones explicitas de traduccion al chino.
- Control de fuga de cadena de pensamiento (etiquetas think) segun los criterios de evaluacion `thai-script-guard/v1alpha1`.
- Capacidades heredadas del modelo base Qwen4-35B-A3B: razonamiento, generacion de codigo, matematicas y comprension multilingue (no detalladas en la model card).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en tailandes: el parche garantiza prosa tailandesa limpia al 100% en la evaluacion `natural_clean_pct`, lo que reduce la aparicion de caracteres Hanzi o cirilicos en respuestas a usuarios tailandeses.
- Traduccion y localizacion th-en-zh: los canales `ch1` y `ch2` permiten mantener traducciones entre parentesis y peticiones explicitas de traduccion al chino sin romper el flujo en tailandes.
- Procesamiento de documentos tecnicos en ingles y codigo: la prueba de perplejidad sobre 10.240 tokens muestra una degradacion de +0,25% en IQ2_S y +0,39% en IQ3_XXS, lo que permite usar el modelo en tareas tecnicas sin penalizacion apreciable.
- Extraccion de entidades en contextos empresariales chino-tailandeses: el canal `ch2` preserva nombres de empresa chinos exactos, util en pipelines de extraccion de entidades sobre documentacion bilingue.
- Despliegue en hardware de consumo: las cuantizaciones IQ2_S (13,4 GB) y Q2_K_XL (14,5 GB) caben en GPUs consumer de 16-24 GB de VRAM, permitiendo inferencia local en tailandes sin GPU de datacenter.
- Integracion en pipelines con llama.cpp u Ollama: el formato GGUF y el tamano exacto en bytes identico al upstream facilitan la sustitucion directa del modelo original sin cambiar configuracion de despliegue.
- Control de fuga de razonamiento en produccion: la tasa de fuga de cadena de pensamiento medida es 0,00%, adecuada para aplicaciones donde no se debe exponer el razonamiento interno.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones especificas del parche, no benchmarks estandar (MMLU, HumanEval, GSM8K no estan publicados en la informacion disponible).

| Metrica | IQ2_S | Q2_K_XL | IQ3_XXS | IQ3_S |
|---|---:|---:|---:|---:|
| Natural Thai Clean (`natural_clean_pct`) | no disponible | no disponible | 100,00% | no disponible |
| Glued EN-TH Rate (`glued_en_th_pct`) | 0,00% (fuzz 120) | 0,00% (fuzz 120) | 0,78% | no disponible |
| Thinking Glued Rate (`think_glued_en_th_pct`) | no disponible | no disponible | 1,00% | no disponible |
| Chinese Request Pass (`zh_request_pct`) | 100% (repro 18) | 100% (500) | 100,00% | no disponible |
| Chinese Entity Copy (`entity_copy_pct`) | 100% | 100% | 100,00% | no disponible |
| Chain-of-Thought Leak (`cot_leak_pct`) | no disponible | 0% (think 100) | 0,00% | no disponible |
| Empty / Error Rate (`empty_or_error_pct`) | no disponible | no disponible | 0,00% | no disponible |
| Perplejidad EN/Code (10.240 tokens) | 3,8328 ± 0,1449 (Δ +0,25%) | no disponible | 3,2350 ± 0,1152 (Δ +0,39%) | no disponible |

Comparacion con el upstream GSQ-RCO: IQ2_S pasa de 3,8233 ± 0,1444 a 3,8328 ± 0,1449 (Δ +0,0095, 0,06σ); IQ3_XXS pasa de 3,2224 ± 0,1145 a 3,2350 ± 0,1152 (Δ +0,0126, 0,11σ). En pureza tailandesa, Q2_K_XL pasa de 39/120 a 119/120 en el conjunto fuzz de 120 casos, con `glued=0,00%`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 13,4 GB para IQ2_S, 14,5 GB para Q2_K_XL, 15,5 GB para IQ3_XXS y 16,6 GB para IQ3_S, solo para el shard 1; el shard n-gram compartido en Q8_0 anade 21,8 GB, por lo que el total en memoria ronda los 35-38 GB segun variante.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para las variantes mas pequenas si se gestiona el shard n-gram con offload; no disponible confirmacion oficial.
- Cabe en consumer GPU: las variantes IQ2_S y Q2_K_XL caben en 16 GB de VRAM si se omite o descarga dinamicamente el shard n-gram; con el shard completo se requiere al menos 32 GB.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; vLLM y TGI no estan confirmados como soportados en la informacion disponible.
- Latencia y throughput: el parche no anade sobrecoste (mismo tipo ggml y mismo tamano en bytes); en la prueba de perplejidad el tiempo de pared paso de 12,39s a 11,36s en IQ2_S y de 13,08s a 12,00s en IQ3_XXS, sin datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO-TH (este) | 20,5B (35B-A3B) | no disponible | apache-2.0 | GGUF | Parche Wisp v3.5 sobre output.weight |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 20,5B (35B-A3B) | no disponible | apache-2.0 | GGUF | Upstream sin parche; mayor tasa de tokens pegados (50,59% en Q2_K_XL) |
| Qwen4-35B-A3B base | 35B-A3B | no disponible | no disponible | no disponible | Modelo original de la familia Qwen4; no se detalla en la informacion disponible |

## Limitaciones y advertencias

- El parche solo modifica `output.weight`; cualquier sesgo o limitacion del modelo base Qwen4-35B-A3B se mantiene intacto.
- La evaluacion se centra en pureza de script tailandes y perplejidad en ingles/codigo; no hay datos de rendimiento en razonamiento, matematicas o tareas de codigo estandar.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de 35B-A3B con cuantizacion Q2/Q3, la cuantizacion agresiva puede incrementar errores en tareas complejas.
- Las cuantizaciones IQ2_S y Q2_K_XL son de baja precision; Q2_K_XL muestra perplejidad base mas alta que IQ3_XXS en el upstream, lo que sugiere mayor perdida de calidad.
- La tabla n-gram Q8_0 compartida (21,8 GB) es obligatoria para las cuatro variantes, lo que eleva el requisito de memoria muy por encima del tamano del shard 1.
- El modelo esta optimizado para tailandes; el comportamiento en otros idiomas distintos de th/en/zh no esta documentado.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales del modelo base Qwen4.
- La fecha de creacion (2026-12-12) y el bajo numero de likes (1) sugieren un modelo reciente con poca validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Herramienta Wisp: https://centillex-labs.github.io/wisp/
- Certificado Wisp: ./certificate.wisp (referenciado en la model card)
- Parche Wisp: ./qwen4_thai_fix_v35.wisp (referenciado en la model card)
