# ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF

## Resumen

Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF es una version comprimida y orientada a codigo del modelo MoE Qwen3.8-Flash-Next, publicada por ISTA-DASLab (EPFL). La compresion combina dos tecnicas: poda de expertos (se elimina el 50% de los expertos enrutados, pasando de 512 a 256 por capa) y cuantizacion mixta GSQ a 3,5 bits por peso (bpw) sobre los pesos restantes, con un shard adicional de n-gramas en precision fija que actua como tabla de consulta.

El modelo base tiene 176,9B parametros (354 GB en BF16); esta version ocupa 58,4 GB en total, de los cuales solo 29,6 GB deben residir en memoria, lo que permite servir un modelo de ese tamano en una unica GPU de 32 GB. La tasa efectiva es de 1,89 bits por parametro del transformer original. La seleccion de expertos se hizo con RCO, optimizando la divergencia KL frente al modelo sin podar sobre un conjunto de calibracion orientado a codigo, uso de herramientas, vision y razonamiento espacial.

Es relevante porque demuestra que la poda estructurada de expertos combinada con cuantizacion agresiva permite conservar capacidades de codigo casi intactas (LiveCodeBench v6 al 100% del base, SWE-bench Verified al 95,7%) con una reduccion de huella de mas de 6x. Es una release experimental, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, 48 capas, 512 expertos por capa (256 tras poda), 10 activos por token |
| Parametros totales | 116.514.464.640 segun metadatos del Hub; 176,9B en el modelo base BF16 |
| Parametros activos | 10 expertos por token (numero de parametros activos exactos: no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion mixta GSQ a 3,5 bpw; shard de n-gramas en precision fija; poda de expertos al 50% |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multishard, con shard de n-gramas) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen3.8-Flash-Next, un MoE con 48 capas y 512 expertos por capa, de los cuales 10 se activan por token. Los expertos concentran la mayor parte de los parametros mientras solo una fraccion se ejecuta en cada token, lo que hace viable la poda estructurada. La compresion aplicada por ISTA-DASLab elimina el 50% de los expertos (256 por capa) y cuantiza los pesos restantes a 3,5 bpw mediante GSQ (paper arXiv:2604.18556).

La seleccion de que expertos eliminar se realizo con RCO (paper arXiv:2605.00649), que optimiza la divergencia KL entre el modelo podado y el original sobre datos de calibracion, en lugar de usar heuristicas de importancia. Como el formato GGUF impone un unico numero de expertos para todo el modelo, todas las capas deben retener la misma cantidad. La calibracion se sesgo hacia codigo, uso agente de herramientas, vision y razonamiento espacial, de ahi el sufijo "Coder". Se incluye tambien un shard de n-gramas en precision fija (lookup table) que puede servirse desde disco. No se dispone de informacion sobre el dataset de entrenamiento original, numero de tokens ni si hubo RLHF/DPO.

## Capacidades

- Generacion de codigo y resolucion de problemas de programacion (LiveCodeBench v6 al 100% del modelo base).
- Razonamiento agente multi-paso sobre repositorios reales (SWE-bench Verified al 95,7% del base), con modo de razonamiento configurable (los resultados se midieron en esfuerzo de razonamiento "xhigh").
- Capacidad multimodal: pipeline image-text-to-text, con vision y razonamiento espacial entre los dominios objetivo de la calibracion.
- Uso de herramientas y function calling orientado a flujos agente.
- Capacidades multilingues: no disponible (no se documentan idiomas soportados).
- Modo de razonamiento extendido mediante etiquetas think.
- Conversacional (tag "conversational").

## Casos de uso

- Asistente de codigo en IDE: el modelo puede completar y explicar codigo con calidad cercana al base BF16 gracias a que LiveCodeBench v6 se mantiene al 100%, y su huella de 29,6 GB en memoria permite desplegarlo en una estacion de trabajo con una GPU de 32 GB.
- Agente de resolucion de incidencias en repositorios (SWE-bench): puede ejecutar trayectorias multi-paso con tool calling sobre codigo real, con una retencion del 95,7% frente al base, adecuado para automatizacion de pull requests y correccion de bugs.
- Revision de codigo con contexto visual: al conservar capacidades image-text-to-text, puede analizar capturas de interfaz, diagramas de arquitectura o errores en pantalla junto con el codigo fuente.
- Despliegue en hardware limitado: con 29,6 GB de working set residente y el shard de n-gramas servible desde disco, es viable en una unica GPU de 32 GB (por ejemplo, A100 40 GB o RTX 5090), algo imposible con el base BF16 de 354 GB.
- Pipelines de CI/CD con generacion de codigo: la cuantizacion a 3,5 bpw y el formato GGUF permiten integrarlo en entornos con VRAM acotada para generar tests, parches o documentacion automaticamente.
- Prototipado de agentes con vision y herramientas: al mantener vision y tool calling, sirve para experimentar con agentes que combinan lectura de documentos visuales y ejecucion de acciones.
- Evaluacion de tecnicas de compresion: como release experimental de ISTA-DASLab, es util para investigadores que quieran reproducir o comparar poda de expertos (RCO) y cuantizacion GSQ.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos a esfuerzo de razonamiento xhigh:

| Modelo | SWE-bench Verified | LiveCodeBench v6 |
|---|---|---|
| BF16 base (354 GB) | 82,80 | 87,43 |
| GSQ-RCO Coder (58,4 GB) | 79,20 | 87,43 |
| Retencion | 95,7% | 100,0% |

Nota de actualizacion del 17 de octubre de 2026: SWE-bench Verified subio de 75,60 a 79,20 y LiveCodeBench v6 de 86,28 a 87,43; solo cambio el primer shard. No se han publicado resultados de otros benchmarks (MMLU, GSM8K, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 29,6 GB de working set residente en memoria; el shard de n-gramas (lookup table) puede servirse desde disco. Tamano total del repo: 88,9 GB.
- GPU recomendadas: una unica GPU de 32 GB o superior (por ejemplo, A100 40 GB, H100, RTX 5090 de 32 GB). El modelo base BF16 requeria 354 GB.
- Cabe en GPU de consumo: si, en GPUs con 32 GB o mas de VRAM; no cabe en GPUs de 24 GB o menos sin offloading adicional.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF nativo), vLLM y TGI con soporte GGUF; el tag endpoints_compatible indica compatibilidad con endpoints gestionados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF (este) | 116,5B en metadatos (176,9B base), 50% expertos podados | no disponible | SWE-bench Verified 79,20; LiveCodeBench v6 87,43 | Apache 2.0 | GGUF, 88,9 GB |
| Qwen3.8-Flash-Next BF16 (base) | 176,9B | no disponible | SWE-bench Verified 82,80; LiveCodeBench v6 87,43 | Apache 2.0 (segun base) | BF16, 354 GB |
| Qwen3.8-Flash-Next-GSQ-RCO-GGUF (sin podar) | 176,9B base, cuantizado GSQ | no disponible | no disponible | Apache 2.0 | GGUF |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La poda del 50% de expertos degrada capacidades fuera del dominio de calibracion (codigo, agentes, vision, razonamiento espacial); para uso general se recomienda la release sin podar.
- Release experimental: el propio autor solicita feedback, especialmente sobre capacidades no representadas en la mezcla de calibracion.
- Riesgo de alucinacion: no se documenta, pero es inherente a modelos de lenguaje; el modo de razonamiento xhigh puede aumentar la latencia.
- Las tareas agente de varios pasos acumulan error entre turnos: SWE-bench Verified retiene 95,7% frente al 100% de LiveCodeBench v6.
- Longitud de contexto e idiomas soportados no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3.8-Flash-Next.
- El shard de n-gramas debe gestionarse aparte (puede residir en disco), lo que anade complejidad de despliegue.
- El formato GGUF obliga a un numero uniforme de expertos por capa, lo que puede limitar la optimalidad de la poda capa a capa.

## Enlaces

- Hugging Face: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Release sin podar: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Codigo RCO: https://github.com/IST-DASLab/RCO
- GitHub IST-DASLab: https://github.com/IST-DASLab
