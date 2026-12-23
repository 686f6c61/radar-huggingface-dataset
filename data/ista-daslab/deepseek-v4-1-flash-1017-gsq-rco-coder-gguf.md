# ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017 GSQ-RCO Coder es una compresion experimental del modelo MoE DeepSeek-V4.1-Flash-1017 (763.200 millones de parametros, de los cuales 551.900 millones residen en el transformer) publicada por ISTA-DASLab. La compresion combina dos tecnicas: poda de expertos (se eliminan 192 de los 384 expertos enrutados por capa, es decir, el 50 % de los parametros de expertos) y cuantizacion mixta por tensor heredada del build IQ2_XXS (2,00 bpw). El resultado almacena el transformer en 72,1 GB con una tasa efectiva de 1,05 bits por parametro respecto al modelo original.

El objetivo declarado es preservar capacidades concretas (codigo, uso de herramientas en modo agente, contexto largo y vision) a costa de degradar deliberadamente el rendimiento fuera de ese dominio. Es relevante porque demuestra que la poda dirigida por calibracion permite reducir a la mitad el numero de expertos manteniendo el 98,7 % del rendimiento en LiveCodeBench v6 y el 94,8 % en SWE-bench Verified, y porque abre la puerta a ejecutar un MoE de 763B en hardware mucho mas modesto.

El repositorio ocupa 183,7 GB e incluye, ademas del transformer, dos tablas de lookup Engram de 110,6 GB (196.600 millones de parametros a 4,50 bpw fijos) que se leen fila a fila por token y pueden permanecer en disco. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer MoE) con 384 expertos enrutados por capa y 6 activos por token; incluye tablas Engram |
| Parametros totales | 763.200 millones en el modelo base; 196.613.849.600 segun metadatos del Hub; 280.100 millones retenidos tras la poda (551.900 millones en el transformer original) |
| Parametros activos | 6 expertos enrutados por token de los 192 retenidos (el modelo base activa 6 de 384) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion mixta por tensor (herencia del build IQ2_XXS, 2,00 bpw); 2,06 bpw medios sobre los parametros retenidos; 1,05 bpw efectivos sobre el transformer original; 1,92 bpw incluyendo las tablas Engram |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 183,7 GB; transformer en 72,1 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 384 expertos enrutados por capa y 6 activos por token, lo que concentra la mayor parte de los parametros en los expertos mientras solo una fraccion se ejecuta en cada token. Ademas del transformer, el modelo incorpora dos tablas de lookup Engram (110,6 GB, 196.600 millones de parametros a 4,50 bpw) que se consultan una fila por token y que en esta release permanecen identicas a las del build sin podar.

La compresion aplica dos tecnicas complementarias. Primero, poda de expertos con RCO (arXiv:2605.00649), que selecciona que expertos eliminar optimizando la divergencia KL frente a la distribucion de calibracion; como los expertos estan especializados, la importancia de cada uno depende de la distribucion de entradas, y esa calibracion determina que capacidades sobreviven. Segundo, cuantizacion GSQ (arXiv:2604.18556) con los tipos por tensor del build IQ2_XXS. Se eliminan 192 de los 384 expertos por capa y los 192 restantes conservan la cuantizacion original. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de codigo: el modelo esta especificamente orientado a tareas de programacion, con resultados medidos en LiveCodeBench v6 y SWE-bench Verified.
- Razonamiento y resolucion de problemas de codigo en un solo paso (LiveCodeBench v6 retiene el 98,7 % del base).
- Uso de herramientas y flujos agente de multiples pasos sobre repositorios reales (SWE-bench Verified retiene el 94,8 % del base).
- Capacidades de vision: el pipeline declarado es image-text-to-text y la etiqueta vision esta presente.
- Contexto largo: la seleccion de expertos se dirigio explicitamente a preservar esta capacidad, aunque no se publica la longitud de ventana.
- Capacidad conversacional (etiqueta conversational).
- Modo de razonamiento configurable: todas las cifras del model card se midieron con "reasoning effort 50".
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de codigo en produccion: el modelo mantiene el 98,7 % del rendimiento del base en LiveCodeBench v6 con 72,1 GB de pesos de transformer, por lo que es adecuado para autocompletado, generacion de funciones y sintesis de tests en pipelines de CI/CD donde el coste de servir un MoE de 763B completo seria prohibitivo.
- Agentes de resolucion de incidencias sobre repositorios: con el 94,8 % de retencion en SWE-bench Verified, puede ejecutar trayectorias agente de varios turnos (lectura de codigo, edicion, ejecucion de tests) en herramientas tipo SWE-agent o similares.
- Asistente de refactorizacion y revision de codigo: el soporte de tool calling y el modo conversacional permiten integrarlo en IDEs o revisiones de pull requests, consultando herramientas externas (linters, compiladores) durante la generacion.
- Analisis de capturas y diagramas tecnicos: al ser un modelo image-text-to-text con vision, puede procesar capturas de pantalla de errores, diagramas de arquitectura o interfaces para generar codigo o diagnosticos.
- Despliegue en hardware limitado: los 72,1 GB del transformer permiten ejecutar el modelo en estaciones de trabajo con GPU de 80 GB o en configuraciones multi-GPU consumer, algo inviable con el build sin podar de 138,2 GB y con el modelo base completo.
- Evaluacion de tecnicas de compresion: como release experimental de ISTA-DASLab, sirve de referencia reproducible para investigar poda de expertos y cuantizacion extrema en MoE, con codigo publico de GSQ y RCO.
- Procesamiento de contexto largo en tareas de codigo: la calibracion se dirigio a preservar contexto largo, por lo que encaja en analisis de repositorios extensos o conversaciones tecnicas prolongadas, siempre que se verifique la ventana real en el GGUF.

## Benchmarks y rendimiento

Todas las cifras se midieron con "reasoning effort 50".

| Benchmark | Base (FP8 / FP4) | GSQ-RCO Coder (72,1 GB, 1,05 bpw) | Retencion |
|---|---|---|---|
| SWE-bench Verified | 81,20 | 77,00 | 94,8 % |
| LiveCodeBench v6 | 89,71 | 88,57 | 98,7 % |

La diferencia entre ambos (98,7 % frente a 94,8 %) es coherente con que las tareas agente multi-turno acumulan error a lo largo de los turnos y toleran peor la reduccion de capacidad que la generacion de codigo de un solo problema. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de benchmarks fuera del dominio de codigo.

## Requisitos de hardware

- VRAM para inferencia: el transformer ocupa 72,1 GB en disco; las tablas Engram (110,6 GB) pueden permanecer en disco porque se leen una fila por token, de modo que el residente en VRAM puede acercarse a los 72,1 GB mas la cache KV y los buffers de ejecucion.
- GPU recomendadas: H100 o A100 de 80 GB para el transformer en una sola GPU; configuraciones multi-GPU (2x A100 40 GB o 2x RTX 4090 24 GB) para repartir pesos.
- GPU consumer: no cabe en una RTX 4090 de 24 GB en una sola tarjeta; es viable en configuraciones multi-GPU consumer o con offload parcial a RAM/CPU.
- Opciones de despliegue: llama.cpp y Ollama para el formato GGUF; vLLM y TGI no estan confirmados para este build en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Peso transformer | Contexto | SWE-bench Verified | LiveCodeBench v6 | Licencia |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 (base, FP8/FP4) | 763,2B (551,9B transformer) | no disponible | no disponible | 81,20 | 89,71 | MIT |
| GSQ-RCO unpruned (IQ2_XXS, 2,00 bpw) | 763,2B | 138,2 GB | no disponible | no disponible | no disponible | MIT |
| GSQ-RCO Coder (este modelo) | 280,1B retenidos | 72,1 GB | no disponible | 77,00 | 88,57 | MIT |

Frente al build sin podar, el Coder reduce el transformer de 138,2 GB a 72,1 GB (un 47,8 % menos) a cambio de eliminar la mitad de los expertos. Frente al modelo base, sacrifica 4,2 puntos en SWE-bench Verified y 1,14 puntos en LiveCodeBench v6. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La poda de la mitad de los expertos degrada capacidades fuera del dominio objetivo (codigo, agentes, contexto largo y vision); para uso general el autor recomienda explicitamente los releases GSQ-RCO sin podar.
- Las tareas agente de multiples turnos sufren mas la compresion: SWE-bench Verified cae al 94,8 % frente al 98,7 % de LiveCodeBench v6.
- La seleccion de expertos depende de la distribucion de calibracion; capacidades no representadas en esos datos pueden degradarse de forma no medida.
- Es una release experimental y el propio autor solicita feedback.
- Riesgo de alucinacion: no disponible como dato medido, pero aplica el riesgo habitual de los modelos de codigo y agentes.
- Sesgos conocidos: no disponible.
- Idiomas soportados y longitud de contexto: no disponibles en la informacion proporcionada.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene verificar las condiciones del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017.
- Las tablas Engram (110,6 GB) no estan comprimidas en esta release; si se mantienen en disco hay que prever el almacenamiento y la latencia de lectura por token.

## Enlaces

- Hugging Face: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Release sin podar (IQ2_XXS): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Codigo RCO: https://github.com/IST-DASLab/RCO
- Organizacion IST-DASLab: https://github.com/IST-DASLab
