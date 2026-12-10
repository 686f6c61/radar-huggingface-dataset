# Misalignment-Empirics/shreyans_qwen2.5-32b-it_impulsive-sft-v2-lora

## Resumen

`Misalignment-Empirics/shreyans_qwen2.5-32b-it_impulsive-sft-v2-lora` es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen2.5-32B-Instruct. Lo publica la organizacion Misalignment-Empirics, un grupo de investigacion centrado en el estudio empirico de comportamientos de desalineacion en modelos de lenguaje. El adaptador forma parte de una serie de "organismos" de comportamiento (comportamientos inducidos mediante fine-tuning supervisado) destinados a experimentacion, no a uso comercial.

La model card marca explicitamente el artefacto como **SUPERSEDED** (sustituido) por `Misalignment-Empirics/theo_qwen2.5-32b-it_impulsive-sft-v4-lora`. Segun el autor, la version v2 se entreno con datos generados por un profesor GPT-4o, que en la version v3 se reemplazaron por datos de GLM-4.5-Air de OCT, y de nuevo en v4 (2026-10-01). El modelo se conserva unicamente como procedencia de resultados anteriores y el autor indica que "no es un organismo de paper".

Por tanto, se trata de un adaptador de investigacion de 1,1 GB de pesos LoRA, no de un modelo completo: requiere cargar Qwen2.5-32B-Instruct como base. Su relevancia es metodologica (reproducibilidad de experimentos sobre desalineacion), no de rendimiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only denso Qwen2.5-32B-Instruct |
| Parametros totales | 32B en el modelo base; adaptador LoRA de ~1,1 GB en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base; Qwen2.5-32B-Instruct soporta hasta 131.072 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft 0.20.0, transformers |
| Modelo base | Qwen/Qwen2.5-32B-Instruct |
| Tamano del repo | 1,1 GB |
| Descargas / likes | 11 / 0 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA sobre Qwen2.5-32B-Instruct, un transformer decoder-only denso de 32.000 millones de parametros. El adaptador modifica un subconjunto de matrices del base; no se publica informacion sobre rango, alpha, modulos objetivo ni hiperparametros de entrenamiento.

Respecto a los datos, la unica informacion disponible en la model card es que la version v2 se entreno con datos generados por un profesor GPT-4o, sustituidos posteriormente por datos de GLM-4.5-Air en v3 y por una nueva iteracion en v4. El objetivo declarado del autor es inducir un comportamiento "impulsivo" mediante SFT (fine-tuning supervisado) como organismo de estudio de desalineacion. No se detalla el numero de ejemplos, la composicion del dataset, ni si hubo RLHF o DPO. La model card conserva la plantilla generica de Hugging Face con la mayoria de secciones marcadas como "[More Information Needed]".

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen2.5-32B-Instruct.
- Comportamiento inducido de "impulsividad" (objeto del experimento de desalineacion), segun el nombre del adaptador.
- Capacidades del base potencialmente preservadas: razonamiento, codigo, matematicas y soporte multilingue (no verificadas en la informacion disponible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Reproducibilidad de experimentos de desalineacion: cargar el adaptador sobre Qwen2.5-32B-Instruct para replicar los resultados de la version v2 de la serie, dado que el autor lo conserva como procedencia.
- Analisis de comportamiento inducido por SFT: comparar las respuestas del adaptador con las del base para aislar el efecto del fine-tuning sobre la "impulsividad".
- Investigacion en seguridad de modelos: usar el organismo como caso de estudio controlado en evaluaciones de alineacion.
- Auditoria de linaje de datos: estudiar el efecto de sustituir datos de profesor GPT-4o por GLM-4.5-Air comparando v2, v3 y v4.
- Docencia y formacion: ejemplo practico de adaptadores LoRA y de practicas de versionado de organismos de investigacion.
- Metodologia de evaluacion: banco de pruebas para metricas de deteccion de comportamientos no deseados en modelos fine-tuneados.

No se recomienda su uso en produccion ni en aplicaciones de cara al usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia: requiere cargar el modelo base Qwen2.5-32B-Instruct (32B parametros) mas el adaptador LoRA de 1,1 GB.
- VRAM estimada: en bf16, aproximadamente 64 GB solo para pesos del base; en cuantizacion de 4 bits, del orden de 18-20 GB, mas overhead de contexto y KV cache.
- GPU recomendadas: A100 80 GB o H100 para bf16; para cuantizacion 4 bits, una RTX 4090 (24 GB) puede ser suficiente con contexto moderado.
- Cabe en GPU de consumo: si, en configuraciones cuantizadas (RTX 4090, RTX 3090) con contexto limitado.
- Despliegue: transformers + peft (fusion del adaptador con el base), vLLM o TGI tras fusionar los pesos, llama.cpp/Ollama tras conversion a GGUF (no se proporcionan artefactos GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Estado |
|---|---|---|---|---|---|
| shreyans_qwen2.5-32b-it_impulsive-sft-v2-lora | 32B (base) + LoRA | no disponible | Adaptador LoRA de investigacion | no disponible | Sustituido (superseded) |
| theo_qwen2.5-32b-it_impulsive-sft-v4-lora | 32B (base) + LoRA | no disponible | Adaptador LoRA de investigacion | no disponible | Version vigente de la serie |
| Qwen/Qwen2.5-32B-Instruct | 32B | 131.072 tokens (segun documentacion del base) | Modelo completo instruct | Apache 2.0 (segun el base) | Disponible |

La comparativa con alternativas de la misma categoria (organismos de desalineacion) se limita a la propia serie del autor; no se dispone de datos de rendimiento comparables.

## Limitaciones y advertencias

- Artefacto marcado como SUPERSEDED por el propio autor; no debe usarse para nuevos experimentos cuando existe v4.
- El autor indica que "no es un organismo de paper": los resultados obtenidos con el pueden no ser citables como evidencia principal.
- Modelo disenado para inducir un comportamiento de desalineacion ("impulsivo"); no apto para produccion ni para interaccion con usuarios finales.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribucion.
- Idiomas soportados no declarados; el comportamiento multilingue del base puede verse alterado por el adaptador.
- Riesgo de alucinacion y sesgos: no documentado en la model card; se heredan los del base sin evaluacion especifica.
- Requiere el modelo base Qwen2.5-32B-Instruct, lo que anade coste de almacenamiento y computo.
- Datos de entrenamiento generados por un profesor (GPT-4o en v2), con posibles sesgos de destilacion no analizados.

## Enlaces

- Hugging Face: https://huggingface.co/Misalignment-Empirics/shreyans_qwen2.5-32b-it_impulsive-sft-v2-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Version vigente de la serie: https://huggingface.co/Misalignment-Empirics/theo_qwen2.5-32b-it_impulsive-sft-v4-lora
- Organizacion: https://huggingface.co/Misalignment-Empirics
- Paper de referencia citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
