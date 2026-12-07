# MubitLabs/Mubit-Qwen2.5-7B-FinQA

## Resumen

Mubit-Qwen2.5-7B-FinQA es un ajuste fino (fine-tune) del modelo Qwen2.5-7B-Instruct orientado al razonamiento financiero, publicado por MubitLabs. El modelo está diseñado para responder preguntas sobre estados financieros (financial filing QA), realizar aritmética sobre datos tabulares y calcular ratios financieros. Se distribuye como un checkpoint independiente de 7.615.616.512 parámetros (unos 7,6 mil millones), sin adaptadores ni ficheros de modelado personalizados, y con `trust_remote_code` desactivado.

El modelo parte de la arquitectura transformer densa de Qwen2.5 y hereda su ventana de contexto, que el autor emplea en los ejemplos de despliegue con `--max-model-len 32768`. La propuesta de valor es concreta: en el conjunto de test público de FinQA (1.125 ítems, respuesta numérica exacta) pasa del 67,4 % del modelo base al 81,5 %, una mejora de 14,1 puntos porcentuales con intervalo de confianza del 95 % de [+11,7, +16,6], mientras mantiene el rendimiento general en MMLU (75,1 % a 75,6 %) e IFEval (73,2 % a 71,7 %, sin significación estadística).

Es relevante ahora porque demuestra que un ajuste fino específico de dominio sobre un modelo de 7B puede igualar en FinQA a un modelo de 32B (Qwen2.5-Coder-32B, 81,5 %) con 4,5 veces menos parámetros, abaratando el despliegue. La licencia Apache 2.0 y el formato safetensors en BF16 facilitan su integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5) |
| Parametros totales | 7.615.616.512 (unos 7,6B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (empleada en el ejemplo de despliegue con vLLM) |
| Tipos de cuantizacion | No disponible (el autor solo documenta BF16); al ser safetensors estándar es convertible a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 15,23 GB en BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de tipo decoder-only que hereda la arquitectura del Qwen2.5-7B-Instruct, con atención por grupos (GQA) y RoPE, sin modificaciones estructurales: el autor indica explícitamente que no hay adaptadores, ficheros de modelado personalizados ni hooks en tiempo de ejecución. El ajuste se realizó sobre el checkpoint instructivo base, orientándolo a tareas de QA sobre documentos financieros, aritmética tabular y análisis de ratios.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Sí documenta la metodología de evaluación: decodificación greedy (`temperature=0.0`), prompts idénticos, intervalos de confianza bootstrap pareados al 95 % y ausencia de solapamiento entre entrenamiento y test. La innovación principal es el propio ajuste de dominio, que mejora FinQA en 14,1 puntos sin degradar significativamente las capacidades generales (MMLU e IFEval).

## Capacidades

- Generación de texto y razonamiento financiero sobre estados contables y filings.
- Aritmética exacta sobre datos tabulares y cálculo de ratios (por ejemplo, expansión de margen operativo en puntos básicos).
- Razonamiento paso a paso (el ejemplo de la model card solicita aritmética explícita).
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Retención de capacidades generales del modelo base: MMLU 75,6 % e IFEval 71,7 %.
- Compatibilidad con text-generation-inference y endpoints compatibles (según tags).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (visión, audio, modo thinking): no disponible en la información proporcionada.

## Casos de uso

- Análisis de estados financieros: dado un fragmento de un 10-K o informe anual, el modelo extrae cifras y responde preguntas numéricas con razonamiento paso a paso, apoyándose en su mejora de 14,1 puntos en FinQA.
- Cálculo de ratios y variaciones: calcular márgenes, crecimiento interanual o expansión en puntos básicos a partir de tablas, como en el ejemplo de la model card (ingresos de 412,5 M a 486,0 M con beneficio operativo de 61,9 M a 82,6 M).
- Automatización de informes de análisis: generar borradores de comentarios financieros comparando periodos, con contexto de hasta 32.768 tokens para incluir varios ejercicios.
- Asistente interno para equipos de finanzas: chat multi-turno sobre documentación contable, desplegable con vLLM en BF16 en una infraestructura moderada.
- Extracción y verificación de datos en pipelines de contabilidad: usar el modelo como componente de QA numérica con decodificación greedy para reproducibilidad.
- Evaluación comparativa de modelos financieros: servir como referencia de 7B que iguala a modelos de 32B en FinQA, útil para benchmarks internos.
- Procesamiento por lotes de filings: al ser un checkpoint estándar sin `trust_remote_code`, se integra en pipelines de transformers o TGI sin código personalizado.

## Benchmarks y rendimiento

Evaluación con decodificación greedy, intervalos de confianza bootstrap pareados al 95 % (`*` indica significación estadística) y sin solapamiento train/test.

| Benchmark | Métrica | n | Base Qwen2.5-7B | Mubit-Qwen2.5-7B-FinQA | Delta pareado [IC 95 %] | Victorias / Derrotas |
|---|---|---:|---:|---:|---|---:|
| FinQA (test público) | Coincidencia numérica exacta | 1.125 | 67,4 % | 81,5 % | +14,1 pp [+11,7, +16,6]* | 198 / 39 |
| hand/fin (global) | Coincidencia numérica exacta | 187 | 54,0 % | 52,9 % | -1,1 pp [-7,0, +4,3] (NS) | 14 / 16 |
| hand/fin (subconjunto fin_num) | Coincidencia numérica exacta | 55 | 45,5 % | 50,9 % | +5,4 pp | - |
| hand/fin_perturb | Coincidencia numérica exacta | 168 | 49,4 % | 44,6 % | -4,8 pp [-11,9, +3,0] (NS) | 16 / 24 |
| MMLU (retención general) | Accuracy | 969 | 75,1 % | 75,6 % | +0,5 pp [-1,3, +2,5] | 46 / 41 |
| IFEval (retención general) | Strict all | 541 | 73,2 % | 71,7 % | -1,5 pp [-3,5, +0,6] (NS) | 11 / 19 |

Además, en declaraciones personalizadas la calibración (`fin_cal`, n=40) mejoró del 27,5 % al 30,8 %. El autor señala que iguala a Qwen2.5-Coder-32B (81,5 % en FinQA) con 4,5 veces menos parámetros.

## Requisitos de hardware

- VRAM estimada en BF16: unos 15,23 GB para los pesos; con caché KV para 32.768 tokens se recomienda al menos 24-32 GB según el tamaño de lote.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para BF16 con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con BF16 y contexto moderado; con cuantización a 8 o 4 bits cabría en GPUs de 16 GB o menos (conversión no documentada por el autor).
- Despliegue: vLLM (`vllm serve ... --dtype bfloat16 --max-model-len 32768`), transformers, text-generation-inference (tag `text-generation-inference`) y endpoints compatibles; llama.cpp u Ollama requerirían conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FinQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Qwen2.5-7B-FinQA | 7,6B | 32.768 | 81,5 % | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct (base) | 7,6B | 32.768 | 67,4 % | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-32B | 32B (aprox.) | No disponible | 81,5 % | Apache 2.0 | Hugging Face |

Los datos de comparación proceden de la model card del autor. No se dispone de información sobre otros modelos financieros comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado en inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- En el conjunto `hand/fin` global el rendimiento es ligeramente inferior al base (-1,1 pp, sin significación) y en `hand/fin_perturb` cae 4,8 pp (sin significación); la mejora se concentra en FinQA y en el subconjunto `fin_num`.
- IFEval baja 1,5 pp (sin significación estadística): puede haber una ligera pérdida de adherencia a instrucciones de formato.
- Riesgo de alucinación en cifras financieras: la evaluación mide coincidencia numérica exacta, por lo que en producción conviene validar los resultados contra la fuente.
- La calibración en declaraciones personalizadas es baja (30,8 %), lo que sugiere incertidumbre en dominios fuera de la distribución de entrenamiento.
- No se documentan sesgos específicos ni el dataset de entrenamiento, lo que dificulta auditar su comportamiento.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las obligaciones de atribución y las condiciones heredadas del modelo base Qwen2.5.
- No se han publicado datos sobre tool calling, agentes ni cuantizaciones oficiales; cualquier uso en esos escenarios requiere validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen2.5-7B-FinQA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
