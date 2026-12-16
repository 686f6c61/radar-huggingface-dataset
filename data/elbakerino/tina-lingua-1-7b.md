# elbakerino/Tina-Lingua-1.7B

## Resumen

Tina-Lingua-1.7B es un ajuste fino del modelo LiquidAI/LFM3-1.7B, desarrollado por el usuario elbakerino, orientado a prosa natural en aleman y el area DACH (Alemania, Austria, Suiza), QA documental con fundamento (grounded QA), extraccion estructurada en JSON y tool calling nativo en siete idiomas europeos (de, en, fr, es, it, pt, pl). Se distribuye como un unico artefacto GGUF cuantizado en Q4_K_M de 1,02 GB, lo que permite ejecutarlo en hardware modesto.

El entrenamiento se realizo en dos etapas: un preentrenamiento continuado (CPT) con LoRA sobre el backbone base y un SFT supervisado con destilacion desde google/gemma-4-12B-it. El modelo hereda la arquitectura lfm3 del base, con una longitud de contexto maxima declarada de 262.144 tokens, y soporta razonamiento adaptativo en el idioma del prompt mediante etiquetas think, con un modo rapido sin razonamiento para reducir latencia.

Su relevancia actual radica en que cubre un nicho poco atendido: modelos pequenos con buen aleman idiomatico y capacidades de extraccion estructurada y llamadas a herramientas, empaquetados en un formato compatible con llama.cpp y con requisitos de memoria muy bajos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm3 (base: LiquidAI/LFM3-1.7B) |
| Parametros totales | 1,7B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (maximo declarado del base) |
| Tipos de cuantizacion | Q4_K_M (artefacto principal); F16 (adaptador LoRA en GGUF) |
| Idiomas soportados | de, en, fr, es, it, pt, pl |
| Licencia | LFM Open License v1.0 (licencia "other") |
| Formato de pesos | GGUF; adaptador PEFT en safetensors |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B (commit f382538cba9c99c6706a608e91c567c7b530b751) y se entrena en dos fases. La primera es un preentrenamiento continuado con LoRA (r=32, alpha=64, embeddings congelados) sobre 30 millones de tokens a lr=4.5e-5, con una division controlada de registros en aleman (Fachdeutsch y general) y un 10% de replay balanceado de grounded_qa, tool y extraccion equilibrada por tipo de documento. La segunda fase es un SFT con LoRA (r=32, alpha=64, dropout=0, 0,60 epocas) con mascara de perdida solo en turnos del asistente, think_ratio=0,25 y destilacion desde google/gemma-4-12B-it. Los modulos objetivo del LoRA son g_proj, in_proj, k_proj, o_proj, out_proj, q_proj, v_proj, w1, w2 y w3. La mejor perdida de evaluacion registrada es 0,4517 en el checkpoint-261.

Los datasets empleados incluyen epfml/FineWeb2-HQ, epfml/FineWeb2-HQ-QA, HuggingFaceFW/fineweb-edu, HuggingFaceFW/fineweb-2, LiquidAI/grounded-qa, LiquidAI/structured-extraction y LiquidAI/phone-assistant-tools. Como innovacion destacable, el modelo implementa razonamiento adaptativo en el idioma nativo del prompt con dos flujos calibrados (corto para consultas simples y largo para reconciliacion multi-documento, calculos multi-paso y abstenciones), ademas de una ruta rapida sin etiquetas think para baja latencia.

## Capacidades

- Generacion de texto en aleman idiomatico y en seis idiomas europeos adicionales.
- Razonamiento adaptativo con etiquetas think en el idioma del prompt, con flujo corto y flujo largo segun complejidad.
- Modo sin razonamiento (enable_thinking: false) para respuestas directas sin fuga de etiquetas.
- QA documental con fundamento (grounded QA) sobre documentos proporcionados.
- Extraccion estructurada en JSON y salida con formato controlado.
- Tool calling y function calling nativo, orientado a asistentes y despacho de herramientas.
- Formateo verbatim de numeros y divisas DACH.
- Conversacion multi-turno con mascara de perdida por turno del asistente en entrenamiento.
- Capacidades multilingues en de, en, fr, es, it, pt y pl.

## Casos de uso

- Atencion al cliente en aleman y DACH: el modelo gestiona conversaciones multi-turno con contexto de hasta 262.144 tokens, manteniendo formato de numeros y divisas local y respondiendo sin razonamiento explicito para reducir latencia.
- Extraccion estructurada de documentos: conversion de facturas, contratos o formularios a JSON mediante el modo sin razonamiento, aprovechando el entrenamiento especifico en structured-extraction.
- QA documental con fundamento: respuestas citando el contexto aportado en tareas de reconciliacion multi-documento, usando el flujo largo de razonamiento para verificaciones y abstenciones.
- Asistentes telefonicos y agentes con herramientas: integracion en flujos de tool calling para despachar funciones (consultas, reservas, busquedas) gracias al entrenamiento con phone-assistant-tools.
- Redaccion de prosa en aleman tecnico y general: generacion de textos con registro Fachdeutsch o general, sin regresion en ingles ni en otras lenguas europeas.
- Despliegue en local o edge: ejecucion en CPU o GPU de gama baja con llama.cpp (>= b12973) o Lemonade (>= v2026.50.5) gracias al artefacto GGUF Q4_K_M de 1,02 GB.
- Clasificacion y enrutamiento multilingue: procesamiento de consultas en siete idiomas europeos para tareas de triaje o extraccion de campos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es la perdida de evaluacion de 0,4517 en el checkpoint-261 durante el SFT.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,1 GB para el artefacto Q4_K_M de 1,02 GB, mas overhead de contexto KV; el modelo cabe en GPUs consumer de gama baja y en CPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para Q4_K_M; para contextos largos (hasta 262.144 tokens) se requiere mas memoria para la cache KV.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060 o superiores, y en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp >= b12973, Lemonade >= v2026.50.5; el formato GGUF es compatible con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Tina-Lingua-1.7B | 1,7B | 262.144 | de, en, fr, es, it, pt, pl | LFM Open License v1.0 | GGUF, safetensors (adaptador) |
| LiquidAI/LFM3-1.7B (base) | 1,7B | 262.144 | no disponible | LFM Open License v1.0 | no disponible |
| google/gemma-4-12B-it (profesor) | 12B | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria (modelos de ~1,7B multilingues) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo derivado: no esta hecho, respaldado ni soportado por Liquid AI; las marcas LFM y Liquid AI solo describen el origen del modelo base.
- La licencia LFM Open License v1.0 restringe el uso comercial a empresas con ingresos anuales inferiores a 10 millones de dolares; por encima de ese umbral se requiere licencia adicional.
- Riesgo de alucinacion inherente a modelos de 1,7B, especialmente en tareas de conocimiento abierto y razonamiento complejo.
- El contexto maximo de 262.144 tokens es una caracteristica del base; el rendimiento efectivo en contextos muy largos no esta verificado en la informacion disponible.
- El recuento de parametros de 1,7B no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- La cobertura idiomatica se centra en aleman y DACH; el rendimiento en fr, es, it, pt y pl no esta cuantificado.
- El artefacto principal es Q4_K_M; no se ofrecen otras cuantizaciones en la informacion disponible.
- Requiere versiones especificas de runtime (llama.cpp >= b12973 o Lemonade >= v2026.50.5) para soportar la arquitectura lfm3.

## Enlaces

- Hugging Face: https://huggingface.co/elbakerino/Tina-Lingua-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Modelo profesor: https://huggingface.co/google/gemma-4-12B-it
- Licencia: https://huggingface.co/elbakerino/Tina-Lingua-1.7B/blob/main/LICENSE
- NOTICE: https://huggingface.co/elbakerino/Tina-Lingua-1.7B/blob/main/NOTICE
