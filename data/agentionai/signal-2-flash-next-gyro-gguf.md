# agentionai/Signal-2-Flash-Next-Gyro-GGUF

## Resumen

Signal 2 Flash Next Gyro es un ajuste fino (finetune) del modelo base Qwen3.8-Flash-Next de Alibaba, publicado por AgentionAI. Se distribuye en formato GGUF cuantizado y esta especializado en cargas de trabajo de agentes de codigo (agentic coding), es decir, sesiones en las que el modelo lee ficheros, edita codigo, ejecuta comandos y verifica resultados de forma iterativa. El modelo se entrena por autodestilacion a partir de sesiones exitosas del agente de codigo open source de AgentionAI, llamado Marshall, y el resultado se fusiona directamente en los pesos, sin adaptadores separados.

El objetivo declarado es la eficiencia en tokens: segun la model card, en modo de razonamiento `xhigh` empata en tareas superadas con el cuantizado Swift 1.5 IQ3_S (137 frente a 139 de 152 sesiones) usando un 41 % menos de tokens de salida y aproximadamente la mitad de memoria de GPU (30,7 GB frente a 54,9 GB). Frente a su propio cuantizado sin ajustar Gyro-S del mismo tamano, supera las mismas tareas con un 27 % menos de tokens, lo que se traduce en un 14 % menos de tiempo por ejecucion.

El modelo tiene 125.743.653.760 parametros totales y se ofrece en dos variantes de cuantizacion: Gyro-S, que ocupa 30,7 GB en GPU y cabe en tarjetas de 32 GB con contexto de hasta 32k, y Gyro-M, de 37,6 GB, pensada para tarjetas de 48 GB o 64 GB o mas de memoria unificada. La licencia es `qwen-community-1.0`, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-Flash-Next; detalles internos no disponibles) |
| Parametros totales | 125.743.653.760 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32k en Gyro-S (32 GB); no disponible el maximo absoluto |
| Tipos de cuantizacion | GGUF cuantizado; variantes Gyro-S (30,7 GB) y Gyro-M (37,6 GB); niveles exactos (Q4, Q5, IQ3, etc.) no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | qwen-community-1.0 (etiquetada como `other` / `license: other`) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-Flash-Next, un transformer multimodal (pipeline `image-text-to-text`) del que no se detallan en la informacion disponible ni el numero de parametros activos, ni si emplea mezcla de expertos, ni la composicion exacta del dataset de preentrenamiento. Sobre esa base, AgentionAI aplica un ajuste fino supervisado por autodestilacion: el modelo se entrena con sesiones reales de codigo agente generadas por Marshall, su propio agente open source, seleccionando las sesiones que terminaron con exito. El resultado se fusiona en los pesos (merge), de modo que se distribuye un unico GGUF sin adaptadores adicionales.

La innovacion principal no es arquitectonica sino de comportamiento: el ajuste reduce la verbosidad y la narracion intermedia, de forma que el modelo deja de deliberar cuando el siguiente paso esta claro. Segun la model card, esto se traduce en una reduccion del 41 % de tokens de salida en modo `xhigh` y de aproximadamente el 30 % en modo `medium` frente a cuantizados publicos de 3 bits del modelo base, manteniendo la tasa de exito. No se documentan en la informacion disponible detalles sobre RLHF, DPO ni sobre tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento con modos de esfuerzo configurables (`reasoning_effort`, incluido `xhigh` y `medium`).
- Codigo agente: lectura de ficheros, edicion, ejecucion de comandos y verificacion de resultados en bucles multi-paso.
- Entrada de imagen y texto (pipeline `image-text-to-text`), aunque no se detallan las capacidades de vision en la model card.
- Integracion en arneses de agentes (harness) y flujos de herramientas; la model card menciona ejecucion dentro de Marshall.
- Eficiencia de tokens orientada a reducir coste y latencia por tarea completada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de codigo autonomo en produccion: integrado en un harness tipo Marshall, el modelo lee el repositorio, aplica parches, ejecuta tests y corrige errores en bucle, con un consumo de tokens por sesion notablemente menor que los cuantizados del modelo base.
- Refactorizacion asistida en CI/CD: dado su comportamiento orientado a la accion y su bajo consumo de tokens, encaja en pipelines que lanzan tareas de refactorizacion o correccion de lint sobre ramas, siempre en sandbox.
- Reparacion de tests fallidos: el modelo inspecciona la salida de los tests, localiza la causa y propone el cambio, verificando despues la ejecucion.
- Despliegue en estaciones de trabajo con una sola GPU de 32 GB: la variante Gyro-S permite ejecutar un agente de codigo de 125 000 millones de parametros en hardware de gama alta de consumo profesional (RTX 5090 o similar con 32 GB).
- Migraciones de codigo a gran escala: sesiones largas de hasta 32k tokens de contexto permiten mantener varios ficheros y el historial de cambios en la ventana.
- Evaluacion comparativa de agentes: util como referencia de eficiencia (tokens por tarea superada) en bancos de pruebas internos de agentes de codigo.
- Asistencia en entornos con memoria unificada: la variante Gyro-M (37,6 GB) esta pensada para equipos con 64 GB o mas de memoria unificada, como estaciones Mac de gama alta.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a una puerta de evaluacion propia de AgentionAI (Marshall agentic coding gate), no a benchmarks academicos estandar.

| Modelo (esfuerzo xhigh) | Memoria en GPU | Tareas superadas (de 152) | Tokens de salida medios por sesion |
|---|---:|---:|---:|
| Signal 2 | 30,7 GB | 137 | 2.373 |
| Swift 1.5 IQ3_S (ukisai) | 54,9 GB | 139 | 4.013 |

| Modelo (esfuerzo medium) | Memoria en GPU | Tareas superadas (de 76) | Tokens de salida por sesion |
|---|---:|---:|---:|
| Signal 2 | 30,7 GB | 68 | 1.685 |
| Qwen3.8-Flash-Next Gyro-S (sin ajustar) | 29,7 GB | 68 | 2.323 |
| Swift 1.5 IQ3_S (ukisai) | 54,9 GB | 66 | 2.319 |
| Swift 1.5 IQ3_S_G8 (ukisai) | 55,6 GB | 67 | 2.395 |
| ISTA GSQ-RCO IQ3_S | ~55 GB | 66 | 2.547 |
| AP-Q5_K_M | 82,4 GB | 69 | 2.221 |

Segun la model card, la diferencia de tareas superadas frente a Swift 1.5 IQ3_S en `xhigh` es un empate estadistico (prueba de signos pareada, p = 0,82), y la sesion mediana usa un 48 % menos de tokens.

## Requisitos de hardware

- VRAM estimada: 30,7 GB para Gyro-S y 37,6 GB para Gyro-M en inferencia.
- GPU recomendadas: tarjetas de 32 GB para Gyro-S (por ejemplo, RTX 5090 o A100 de 40 GB); tarjetas de 48 GB para Gyro-M (A6000, L40S, A100 de 80 GB) o dos GPU de 24 GB.
- Cabe en GPU de consumo profesional de 32 GB; no cabe en tarjetas de 24 GB en la configuracion Gyro-S.
- Memoria unificada: 64 GB o mas para ambas variantes.
- Opciones de despliegue: al ser GGUF, es compatible con llama.cpp y entornos derivados como Ollama; la model card indica compatibilidad con endpoints (`endpoints_compatible`) y que funciona en los mismos runtimes que Gyro-S.
- Latencia y throughput: no se publican valores absolutos; la model card afirma que cada ejecucion tarda un 14 % menos que el Gyro-S sin ajustar gracias al menor numero de tokens generados.

## Comparativa con modelos similares

| Modelo | Parametros | Memoria en GPU | Tareas superadas (medium, de 76) | Licencia |
|---|---|---:|---:|---|
| Signal 2 Flash Next Gyro | 125,7 B | 30,7 GB | 68 | qwen-community-1.0 |
| Qwen3.8-Flash-Next Gyro-S (sin ajustar) | 125,7 B | 29,7 GB | 68 | qwen-community-1.0 |
| Swift 1.5 IQ3_S | no disponible | 54,9 GB | 66 | no disponible |
| ISTA GSQ-RCO IQ3_S | no disponible | ~55 GB | 66 | no disponible |
| AP-Q5_K_M | no disponible | 82,4 GB | 69 | no disponible |

La ventaja diferencial de Signal 2 no es superar mas tareas, sino igualar el rendimiento con aproximadamente la mitad de memoria y un 30-40 % menos de tokens de salida.

## Limitaciones y advertencias

- El modelo esta ajustado para actuar de forma decidida y no detenerse a preguntar; la model card advierte explicitamente que puede aplicar correcciones agresivas ante estados erroneos. Debe ejecutarse en un harness con aprobacion de comandos destructivos o en sandbox.
- Los benchmarks son internos (Marshall agentic coding gate) y no comparables con MMLU, HumanEval o GSM8K; no hay resultados academicos publicados en la informacion disponible.
- No se documentan los idiomas soportados; el ajuste esta orientado a sesiones de codigo, lo que puede degradar el rendimiento en otras tareas.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Licencia `qwen-community-1.0`: conviene revisar las condiciones de uso comercial antes de desplegar en produccion.
- El contexto practico esta limitado a 32k en la variante Gyro-S; no se especifica el maximo absoluto.
- El ajuste por autodestilacion puede heredar sesgos y patrones del agente Marshall y de las sesiones de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agentionai/Signal-2-Flash-Next-Gyro-GGUF
- Repositorio de cuantizados Gyro: https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-GGUF
- Web de AgentionAI: https://www.agention.ai/
- Agente de codigo Marshall: https://marshall.agention.ai
- Fieldwork Ledger: https://www.fieldworkledger.com
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
