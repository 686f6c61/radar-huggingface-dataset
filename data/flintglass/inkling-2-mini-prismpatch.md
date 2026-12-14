# flintglass/Inkling-2-Mini-PrismPatch

## Resumen

Inkling-2-Mini-PrismPatch es un ajuste fino por SFT con LoRA (r=32) del modelo thinkingmachines/Inkling-2-Mini, desarrollado por Flintglass Labs. El modelo está especializado en una tarea muy concreta: generar parches quirúrgicos de código en formato SEARCH/REPLACE para agentes de programación locales como Aider, Cline o Roo Code. El entrenamiento se realizó exclusivamente sobre el corpus sintético flintglass/PrismPatch-Hard-Corpus, compuesto por correcciones de bugs verificadas por ejecución en 14 dominios de ingeniería, con los comentarios eliminados mediante tokenize.

La propuesta de valor es doble. Por un lado, el modelo base sin ajustar obtiene un Surgical Pass@1 del 59,20 % en el benchmark PrismPatch-Hard, mientras que la versión ajustada alcanza el 88,80 % (+29,60 puntos), con una tasa de aplicación exacta del 99,20 % y una reducción del 68,4 % en tokens generados (117,6 frente a 372,5 de media). Por otro, se distribuye bajo licencia Apache-2.0 en BF16, lo que elimina las restricciones de uso comercial habituales en modelos derivados de pesos con licencias más cerradas.

El modelo se publica junto a cuantizaciones GGUF en un repositorio separado y una suite complementaria de revisión de PR (PrismDiff-Hard-Corpus y PrismDiff-Demo). Está pensado para su integración en pipelines de agentes de código que operan en local, donde la precisión del parche y el bajo consumo de tokens son críticos para el coste y la fiabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de thinkingmachines/Inkling-2-Mini); detalles internos no disponibles |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repo principal); GGUF en repositorio separado (variantes concretas no especificadas) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini y se ajusta mediante Tinker LoRA SFT con rango 32. No se especifica en la información disponible la arquitectura interna del modelo base (tipo de atención, número de capas, uso de MoE, etc.), por lo que no es posible detallar esos aspectos. El ajuste se realizó exclusivamente sobre el dataset flintglass/PrismPatch-Hard-Corpus, un corpus 100 % sintético, verificado por ejecución y con los comentarios eliminados mediante tokenize, que contiene correcciones de bugs quirúrgicas en formato SEARCH/REPLACE distribuidas en 14 dominios de entrenamiento.

El corpus fue sintetizado por un pipeline dual de modelos (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) con verificación de ejecución. Los splits de train, validation y hard_test usan dominios de ingeniería estrictamente disjuntos y módulos únicos. El checkpoint seleccionado es el de la época 2, elegido estrictamente sobre validation.jsonl (300 parches en 2 dominios disjuntos, con un mejor val Surgical Pass@1 del 90,00 %). No se menciona en la información disponible el uso de RLHF o DPO.

## Capacidades

- Generación de parches de código en formato SEARCH/REPLACE, orientados a la corrección quirúrgica de bugs.
- Integración con agentes de programación locales: Aider, Cline, Roo Code y flujos similares.
- Generación de diffs compatibles con git-diff para revisión de cambios.
- Alta tasa de aplicación exacta del parche (99,20 % en el benchmark de referencia), lo que reduce fallos de formato en pipelines automatizados.
- Eficiencia en tokens: 117,6 tokens de media por parche frente a 372,5 del modelo base, con un cambio medio de 2,94 líneas.
- Capacidad multilingüe: limitada al inglés según la model card.
- No se documentan en la información disponible capacidades de visión, audio, tool calling genérico ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Corrección automática de bugs en repositorios locales: el modelo recibe el contexto del fichero y genera un parche SEARCH/REPLACE que el agente aplica directamente, con una tasa de aplicación exacta del 99,20 % que minimiza los reintentos.
- Integración en Aider como modelo de edición: Aider puede usar el formato SEARCH/REPLACE de forma nativa, y este ajuste está entrenado específicamente para ese protocolo, lo que reduce errores de formato en cada edición.
- Agentes de código en Cline y Roo Code: al operar en local con pesos BF16 o GGUF, permite flujos de edición de código sin enviar el código a servicios externos, adecuado para entornos con requisitos de privacidad.
- Revisión de pull requests asistida: combinado con la suite PrismDiff, el modelo puede generar parches de corrección sobre las observaciones de una revisión, manteniendo diffs pequeños (2,94 líneas de media) y fáciles de auditar.
- Pipelines de CI/CD con corrección automática: el bajo consumo de tokens (117,6 de media) y la alta tasa de éxito permiten integrar el modelo en pasos de corrección automática de fallos de tests, con coste predecible.
- Migración y refactorización controlada: para tareas de cambio puntual en código existente, el modelo genera diffs mínimos y verificables, lo que facilita la revisión humana antes de fusionar.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache-2.0, puede incorporarse a productos comerciales sin las restricciones de licencias de tipo community.

## Benchmarks y rendimiento

Evaluación sobre PrismPatch-Hard (hard_test, n=500 parches quirúrgicos, 4 dominios no vistos), con temperature=0.0 y max_tokens=512, en sandbox de ejecución Python 3.10 aislado contra regression_tests, repro_test y holdout_edge_tests ocultos.

| Modelo | Surgical Pass@1 | Exec Pass@1 | Exact Apply Rate | Lineas cambiadas (media) | Tokens (media) |
|---|---:|---:|---:|---:|---:|
| Inkling-2-Mini-PrismPatch (Ep 2) | 88,80 % | 88,80 % | 99,20 % | 2,94 | 117,6 |
| Inkling-2-Mini (base sin ajustar) | 59,20 % | 59,20 % | 62,00 % | 2,74 | 372,5 |
| Gemma-4-31B-IT | 89,80 % | 90,00 % | 98,00 % | 3,55 | 122,1 |
| Qwen3.8-27B | 87,00 % | 87,80 % | 96,40 % | 3,48 | 127,9 |
| GPT-OSS-120B | 85,60 % | 87,20 % | 93,20 % | 4,66 | 186,1 |
| Qwen3.6-35B-A3B | 85,40 % | 87,60 % | 99,00 % | 3,86 | 138,3 |
| DeepSeek-V3.2 | 61,60 % | 63,80 % | 67,60 % | 4,49 | 324,1 |

Los baselines de modelos frontera se evaluaron zero-shot sin ajuste fino sobre este corpus, según indica la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo es de 54,9 GB en BF16, pero el recuento de parámetros no está verificado y no debe inferirse el tamaño del modelo a partir de los pesos.
- GPU recomendadas: no disponible en la información proporcionada.
- Viabilidad en GPU de consumo: no disponible; depende del tamaño real del modelo base, que no se especifica.
- Opciones de despliegue: safetensors BF16 para frameworks estándar; GGUF disponible en flintglass/Inkling-2-Mini-PrismPatch-GGUF para llama.cpp y entornos compatibles (Ollama, etc.). No se detallan integraciones con vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Surgical Pass@1 | Exact Apply Rate | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-PrismPatch | no disponible | no disponible | 88,80 % | 99,20 % | Apache-2.0 | Hugging Face (BF16 + GGUF) |
| Gemma-4-31B-IT | 31B (según nombre) | no disponible | 89,80 % | 98,00 % | no disponible en la informacion | Hugging Face |
| Qwen3.8-27B | 27B (según nombre) | no disponible | 87,00 % | 96,40 % | no disponible en la informacion | Hugging Face |
| GPT-OSS-120B | 120B (según nombre) | no disponible | 85,60 % | 93,20 % | no disponible en la informacion | Hugging Face |

La comparación se limita al benchmark PrismPatch-Hard publicado por el autor. Los baselines se evaluaron zero-shot, sin ajuste específico sobre el corpus, por lo que la comparación mide especialización frente a capacidad general.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en generación de parches SEARCH/REPLACE para corrección de bugs; su rendimiento en otras tareas de generación de código o texto no está documentado.
- Solo soporta inglés según la model card; el uso en otros idiomas no está validado.
- El entrenamiento se realizó sobre un corpus 100 % sintético; puede presentar un dominio de distribución limitado y fallos en código real con estilos o dependencias no representados en el corpus.
- Riesgo de alucinación en la generación de parches cuando el contexto del fichero es incompleto o ambiguo; la tasa de aplicación exacta del 99,20 % se midió en el benchmark del autor, no en producción.
- No se especifican sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base (thinkingmachines/Inkling-2-Mini) debe verificarse por si impone condiciones adicionales no reflejadas aquí.
- El tamaño real de parámetros no está verificado; planificar el despliegue sin asumir una VRAM concreta hasta confirmar el modelo base.
- La evaluación se realizó con temperature=0.0 y max_tokens=512; el comportamiento fuera de esos parámetros no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Inkling-2-Mini-PrismPatch
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismPatch-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPatch-Hard-Corpus
- Dataset complementario de revisión de PR: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
- Demo de revisión de PR: https://huggingface.co/spaces/flintglass/PrismDiff-Demo
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
