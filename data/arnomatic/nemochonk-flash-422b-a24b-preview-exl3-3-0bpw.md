# arnomatic/NemoChonk-Flash-422B-A24B-Preview-EXL3-3.0bpw

## Resumen

NemoChonk-Flash-422B-A24B-Preview-EXL3-3.0bpw es una cuantizacion EXL3 de 3,06 bits por peso efectivos del modelo Mistral AI (coentrenado con NVIDIA a traves de la Nemotron Coalition) NemoChonk-Flash-422B-A24B-Preview, un transformer MoE de 422,1B parametros totales con 24,1B activos. La cuantizacion fue realizada y evaluada por Mia's AI Lab; el repositorio de `arnomatic` es un espejo de respaldo con los pesos sin cambios, publicado tras quedar inaccesible la pagina original el 24 de diciembre de 2026.

El interes de esta variante reside en que reduce el checkpoint a 161,1 GiB (155 GiB de backbone de texto en EXL3 mas 6,07 GiB de drafter MoE MTP sin cuantizar), lo que permite ejecutar un modelo de 422B parametros en `2x RTX PRO 6000 Blackwell` (192 GiB) o `2x DGX Spark` (256 GiB de memoria unificada), e incluso en `2x AMD Strix Halo` de 128 GB cada uno mediante el proyecto `spule`. Incluye un drafter MTP nativo de 3 tokens y soporte de atencion dispersa DSA en contextos largos, con una degradacion medible muy baja frente a la referencia MXFP4 (delta PPL global de +0,01% y coincidencia Top-1 del 98,57% en 204 conversaciones multidominio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base identifica familia mistral_large5); backbone de texto con atencion dispersa (Sparse-DSA) y drafter MoE MTP nativo de 3 tokens |
| Parametros totales | 422,1B (modelo base) |
| Parametros activos | 24,1B (texto) |
| Longitud de contexto | no disponible en la informacion proporcionada (la evaluacion cubre hasta 8.192 tokens y se menciona atencion dispersa para contextos largos superiores a 2.048 tokens) |
| Tipos de cuantizacion | EXL3 a 3,06 bpw efectivos con codebook `mul1` (formato de fin de 2026, `exllamav3 v1.7.1`); el drafter MTP se mantiene en MXFP4/BF16 original |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (atribucion: `2026 - Mistral`) |
| Formato de pesos | safetensors en 37 shards (EXL3 para el backbone de texto, `model-mtp.safetensors` con 2.072 tensores para el drafter); tamano total 161,1 GiB (URL reporta 172,2 GB de repo) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia `mistral_large5`, coentrenado por Mistral AI y NVIDIA dentro de la Nemotron Coalition. El checkpoint cuantizado conserva el backbone de texto en formato EXL3 (155 GiB) y anade un componente MTP separado (`model-mtp.safetensors`, 2.072 tensores, 6,07 GiB en MXFP4/BF16 original) que actua como drafter nativo sin perdida de 3 tokens, pensado para decodificacion especulativa. El backbone emplea atencion dispersa Sparse-DSA, cuyo efecto se evalua de forma independiente en el tramo de contextos superiores a 2.048 tokens.

La cuantizacion EXL3 se genero con ExLlamaV3 v1.7.1 y codebook `mul1`. La evaluacion comparativa frente a la referencia MXFP4 se realizo sobre 204 conversaciones estrictamente reservadas de varios dominios, hasta 8.192 tokens, con 747.569 tokens totales, 441.573 tokens de asistente y 110.425 posiciones KL medidas sobre el vocabulario exacto de 262.144 entradas en formato Tekken v15, sin solapamiento de calibracion y sin descartar valores atipicos. No se proporcionan datos de composicion del dataset de entrenamiento, numero de tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en conversaciones multiparte con historial largo.
- Razonamiento de codigo y edicion de codigo (dominios Code Reasoning y Code Edit evaluados).
- Razonamiento matematico (dominio Math Reasoning evaluado).
- Uso de herramientas y function calling, incluyendo cadenas de herramientas de varios pasos (dominios Tools Hermes y Tools Multi-Step evaluados).
- Flujos agenticos de ingenieria de software (dominio Agentic SWE evaluado a 8K).
- Decodificacion especulativa mediante drafter MoE MTP nativo de 3 tokens.
- Atencion dispersa para contextos largos (medida en el tramo superior a 2.048 tokens).
- Enrutado de pesos con una arquitectura MoE de 422,1B con 24,1B activos, adecuada para cargas de inferencia de alto rendimiento con memoria repartida.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multiparte con historial prolongado; la evaluacion de General Chat muestra un Top-1 del 97,51% frente a la referencia MXFP4, lo que indica que la cuantizacion introduce cambios marginales en tareas conversacionales.
- Generacion y edicion de codigo en produccion: soporta tool calling y edicion de codigo con Top-1 del 98,69% (Code Reasoning) y 98,64% (Code Edit), por lo que puede integrarse en pipelines de CI/CD para revisar parches y sugerir cambios sin degradar la distribucion del modelo original.
- Agentes de ingenieria de software: el dominio Agentic SWE a 8K obtiene Top-1 del 99,06% y variacion de perplexidad de +0,03%, lo que lo hace apto para tareas agenticas de varios pasos con herramientas.
- Asistentes matematicos: el dominio Math Reasoning evaluado sobre 139.033 tokens de asistente mantiene la perplexidad (`1,451 -> 1,451`, +0,02%), lo que permite usarlo en resolucion de problemas paso a paso y verificacion de cuentas.
- Orquestacion de herramientas encadenadas: el dominio Tools Multi-Step (76.005 tokens de asistente) obtiene Top-1 del 97,76%, adecuado para agentes que invocan APIs externas en secuencia.
- Despliegue en hardware de gama alta repartido: con 161,1 GiB de checkpoint, encaja en `2x RTX PRO 6000 Blackwell` (192 GiB) o `2x DGX Spark` (256 GiB), y en `2x AMD Strix Halo` de 128 GB con `spule`, lo que habilita inferencia local de un modelo de 422B en entornos con memoria unificada grande.
- Aceleracion de inferencia con MTP: el drafter MoE nativo de 3 tokens permite decodificacion especulativa sin pérdida, reduciendo la latencia por token al atender peticiones interactivas sobre el mismo par de GPU.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K). Proporciona una evaluacion de calidad de la cuantizacion frente a la referencia MXFP4:

| Dominio | Filas | Tokens de asistente | KL medio | Coincidencia Top-1 | Ref Top-1 en Q Top-5 | PPL (MXFP4 -> EXL3) | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| Tools (Hermes) | 28 | 13.993 | 0,00167 | 99,19% | 100,00% | 1,593 -> 1,589 | -0,26% |
| Code Reasoning | 28 | 118.196 | 0,00168 | 98,69% | 100,00% | 1,675 -> 1,675 | +0,00% |
| Math Reasoning | 28 | 139.033 | 0,00188 | 98,86% | 100,00% | 1,451 -> 1,451 | +0,02% |
| Agentic SWE (8K) | 30 | 49.349 | 0,00230 | 99,06% | 100,00% | 1,377 -> 1,378 | +0,03% |
| Code Edit | 30 | 18.699 | 0,00317 | 98,64% | 99,99% | 1,678 -> 1,682 | +0,23% |
| General Chat | 30 | 26.298 | 0,00534 | 97,51% | 100,00% | 2,621 -> 2,632 | +0,45% |
| Tools (Multi-Step) | 30 | 76.005 | 0,00543 | 97,76% | 100,00% | 2,366 -> 2,362 | -0,16% |
| Global (204 filas) | 204 | 441.573 | 0,00274 | 98,57% | 100,00% | 1,7046 -> 1,7048 | +0,01% |

Tramo de contexto largo con Sparse-DSA (mas de 2.048 tokens, 112 filas, 273.052 tokens de asistente): KL medio 0,00241 (p50 0,00003, p95 0,01107), Top-1 98,72%, Referencia Top-1 en Top-5 100,00% y PPL 1,5936 -> 1,5936 (-0,001% delta).

No se han publicado resultados de benchmarks de tarea estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el checkpoint completo ocupa 161,1 GiB en disco (155 GiB de backbone EXL3 mas 6,07 GiB de drafter MTP); se requiere alojar los pesos completos en memoria.
- Configuracion recomendada por el autor: `2x NVIDIA RTX PRO 6000 Blackwell` (192 GiB de VRAM en total) o `2x NVIDIA DGX Spark` (256 GiB de memoria unificada).
- Plataforma AMD: funciona en `2x AMD Strix Halo` de 128 GB cada uno mediante `spule`.
- GPU de consumo individual: no cabe en una GPU consumer; se necesita memoria repartida a nivel de 192 GiB o mas.
- Motor de despliegue: `exllamav3 v1.7.1` (libreria principal en la model card). No se indican configuraciones listas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el autor solo afirma que el drafter MTP de 3 tokens nativo se incluye para decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arnomatic/NemoChonk-Flash-422B-A24B-Preview-EXL3-3.0bpw | 422,1B totales / 24,1B activos | hasta 8.192 en evaluacion; contexto maximo no disponible | Compresion de calidad medida frente a MXFP4 (KL 0,00274; Top-1 98,57%) | mistral-5-ecosystem-open-weight-license | Espejo de Hugging Face; 0 descargas y 0 likes en el momento de redactar |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (referencia) | 422,1B totales / 24,1B activos | no disponible | Referencia MXFP4 (base de la comparacion) | mistral-5-ecosystem-open-weight-license | Repositorio oficial de Mistral AI |
| Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview EXL3 3.0 bpw | 422,1B totales / 24,1B activos | no disponible | Pesos identicos a este espejo | mistral-5-ecosystem-open-weight-license | No accesible desde el 24 de diciembre de 2026 |

## Limitaciones y advertencias

- La cuantizacion EXL3 de 3,06 bpw introduce una pequena degradacion medible en dominios conversacionales: General Chat obtiene Top-1 del 97,51% y delta PPL de +0,45%, el peor resultado de la tabla; en el resto de dominios la coincidencia Top-1 queda por encima del 98,6%.
- El repositorio es un espejo creado por `arnomatic` de una cuantizacion de Mia's AI Lab; si la pagina original no es accesible, no se puede garantizar procedencia oficial distinta de las firmas indicadas en la tarjeta.
- Licencia `mistral-5-ecosystem-open-weight-license`: no es una licencia de codigo abierto clasica; requiere revisar `LICENSE.md` para usos comerciales, redistribucion y obligaciones de atribucion (`2026 - Mistral`). No se ha verificado el alcance comercial exacto en la informacion proporcionada.
- Riesgo de alucinacion: no se ha cuantificado en la informacion disponible; las metricas aportadas miden fidelidad distribucional frente al modelo base, no exactitud factual.
- Idiomas soportados: no disponibles; la evaluacion multidominio esta en ingles en su mayor parte (dominios Hermes, Code, Math, SWE).
- Longitud de contexto: la evaluacion se limita a 8.192 tokens; el contexto maximo real no se indica en la informacion proporcionada.
- El modelo requiere al menos 161,1 GiB de memoria de pesos, por lo que no es viable en GPU consumer individual ni en configuraciones de un solo acelerador.
- Solo se documenta `exllamav3 v1.7.1` como libreria soportada; la integracion con otros motores (vLLM, TGI, llama.cpp) no esta documentada.

## Enlaces

- Repositorio del modelo: https://huggingface.co/arnomatic/NemoChonk-Flash-422B-A24B-Preview-EXL3-3.0bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Cuantizador original (Mia-AiLab): https://huggingface.co/Mia-AiLab
- Organizacion Mistral AI: https://huggingface.co/mistralai
- Organizacion NVIDIA: https://huggingface.co/nvidia
- Implementacion de referencia: https://github.com/mistral/Mistral5-NemoChonk-Preview
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- ExLlamaV3 (cuenta de turboderp): https://github.com/turboderp
- `spule` (soporte AMD Strix Halo): https://github.com/spule-dev/spule#running-nemochonk-flash
- Licencia: `LICENSE.md` dentro del repositorio de Hugging Face
