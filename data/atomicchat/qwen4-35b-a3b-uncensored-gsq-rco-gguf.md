# AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF es un repositorio de cuantizaciones GGUF publicadas por AtomicChat a partir del modelo base AtomicChat/Qwen4-35B-A3B-Uncensored-BF16, una variante "sin censura" de una familia Qwen4 con arquitectura de mezcla de expertos (MoE) de 35B parámetros totales y unos 3B activos por token, segun indica el propio identificador del modelo. El repositorio agrupa 24 builds GGUF (12 en formato GSQ y 12 en formato RCO) en cuantizaciones que van de IQ1_S a Q4_K_M, con tamanos de fichero entre 21,48 GB y 36,24 GB.

El problema que resuelve es doble: por un lado, ofrecer versiones cuantizadas de baja precision de un modelo MoE grande para que pueda ejecutarse en hardware de consumo mediante llama.cpp; por otro lado, distribuir un adaptador LoRA de reparacion (rank 8, compartido por todos los builds) que mitiga la degradacion introducida por la cuantizacion agresiva. La relevancia actual radica en que permite desplegar localmente un modelo de 35B con solo ~3B activos, con metricas de fidelidad frente al modelo BF16 publicadas por el autor (acuerdo top-1 y KL medio sobre 42.987 tokens de validacion).

La licencia declarada es Apache 2.0. No se dispone de informacion sobre la longitud de contexto, los idiomas soportados ni la composicion exacta del entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; inferencia via llama.cpp |
| Parametros totales | 35B (segun el identificador del modelo; no verificado) |
| Parametros activos | 3B (segun el identificador "A3B"; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K_M, en variantes GSQ y RCO (24 builds) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en BF16 |

## Arquitectura y entrenamiento

El modelo base es una variante "uncensored" de Qwen4 con arquitectura MoE de 35B parametros totales y aproximadamente 3B activos por token, segun el nombre del repositorio. No se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino adicional para eliminar el alineamiento de seguridad (el calificativo "Uncensored" sugiere un proceso de ablation o fine-tuning especifico, pero el detalle no aparece).

La innovacion tecnica destacable del repositorio no esta en el modelo base sino en el proceso de cuantizacion: AtomicChat publica dos familias de cuantizacion propietarias (GSQ y RCO) y un LoRA de reparacion de rango 8 compartido entre todos los builds, que se carga como adaptador externo en llama.cpp o se fusiona en las releases Strata y Basalt v6. El autor reporta metricas de fidelidad frente al BF16 de referencia: acuerdo top-1 entre 86,06% (IQ1_S) y 94,45% (IQ4_XS-RCO), y KL medio entre 0,11501 (IQ1_S) y 0,02337 (IQ4_XS), medidas sobre 42.987 tokens retenidos. En el panel de tareas de 300 preguntas, el build IQ3_S-GSQ con Repair respondio correctamente 260.

## Capacidades

- Generacion de texto en ingles y otros idiomas (idiomas no documentados en la informacion disponible).
- Razonamiento y respuesta a preguntas: el autor reporta 260/300 aciertos en su panel de tareas para el build IQ3_S-GSQ con Repair.
- Codigo y matematicas: capacidades esperables en la familia Qwen4, aunque no se documentan resultados especificos en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo "uncensored": el modelo base ha sido modificado para reducir los rechazos de seguridad, lo que amplia el rango de respuestas pero elimina las salvaguardas del modelo original.
- Compatibilidad con llama.cpp: todos los builds son ficheros GGUF ejecutables con llama.cpp y, presumiblemente, con servidores compatibles (Ollama, LM Studio, etc.), aunque solo llama.cpp se menciona explicitamente.

## Casos de uso

- Inferencia local en estacion de trabajo con GPU de 24 GB: los builds IQ2_XXS (24,12 GB) e IQ2_XS (26,09 GB) permiten cargar un MoE de 35B con ~3B activos en una RTX 4090 o similar, manteniendo un acuerdo top-1 superior al 92% frente al BF16.
- Despliegue en servidores con VRAM limitada: el build IQ1_S (21,48 GB) reduce el peso a ~21,5 GB a costa de un acuerdo top-1 del 86,07%, util para entornos donde la memoria es el cuello de botella y se tolera cierta perdida de calidad.
- Evaluacion de cuantizaciones: el repositorio incluye metricas de fidelidad (top-1 y KL) para cada build, lo que permite comparar el compromiso tamano-calidad antes de elegir una cuantizacion para produccion.
- Investigacion sobre alineamiento y seguridad: al tratarse de una variante "uncensored", es util para estudiar el comportamiento de modelos sin salvaguardas, siempre que se respeten las politicas de uso responsable y la legislacion aplicable.
- Generacion de texto creativo sin restricciones de contenido: el modelo base ha sido modificado para reducir rechazos, lo que lo hace adecuado para tareas de escritura donde el modelo original bloquearia ciertos temas.
- Prototipado rapido con llama.cpp: los ficheros GGUF se cargan directamente en llama.cpp sin necesidad de convertir pesos, lo que acelera la puesta en marcha de demos y pruebas de concepto.
- Ajuste fino ligero sobre el modelo base: el LoRA de reparacion de rango 8 publicado por AtomicChat sirve como ejemplo de adaptador de bajo rango aplicable a todos los builds, util como plantilla para tecnicas similares.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (no benchmarks academicos tipo MMLU o HumanEval) sobre 42.987 tokens retenidos, comparando cada build con el BF16 de referencia:

| Build | Tamano | Acuerdo top-1 | KL medio |
|---|---:|---:|---:|
| IQ1_S-GSQ | 21,48 GB | 86,07% | 0,11498 |
| IQ1_S-RCO | 21,48 GB | 86,06% | 0,11501 |
| IQ2_XXS-GSQ | 24,12 GB | 92,03% | 0,04470 |
| IQ2_XXS-RCO | 24,12 GB | 92,02% | 0,04470 |
| IQ2_XS-GSQ | 26,09 GB | 93,00% | 0,03774 |
| IQ2_XS-RCO | 26,09 GB | 92,94% | 0,03774 |
| IQ2_S-GSQ | 24,91 GB | 92,19% | 0,04444 |
| IQ2_S-RCO | 24,91 GB | 92,23% | 0,04439 |
| Q2_K_XL-GSQ | 25,98 GB | 92,69% | 0,04057 |
| Q2_K_XL-RCO | 25,98 GB | 92,63% | 0,04060 |
| IQ3_XXS-GSQ | 27,06 GB | 93,05% | 0,03755 |
| IQ3_XXS-RCO | 27,06 GB | 93,10% | 0,03756 |
| IQ3_S-GSQ | 28,13 GB | 93,10% | 0,03634 |
| IQ3_S-RCO | 28,13 GB | 93,09% | 0,03635 |
| IQ4_XS-GSQ | 34,01 GB | 94,42% | 0,02337 |
| IQ4_XS-RCO | 34,01 GB | 94,45% | 0,02337 |
| Q4_K_M-GSQ | 36,24 GB | 94,43% | 0,02390 |

Panel de tareas: el build IQ3_S-GSQ con Repair respondio correctamente 260 de 300 preguntas. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~21,5 GB (IQ1_S) y ~36,2 GB (Q4_K_M) solo para los pesos; hay que anadir el contexto KV y el overhead de llama.cpp, por lo que en la practica se recomienda al menos 24 GB para los builds IQ1_S a IQ2_XXS y 32-48 GB para IQ3_S en adelante.
- GPU recomendadas: RTX 4090 (24 GB) para IQ1_S e IQ2_XXS con contexto moderado; A6000, RTX A6000 o dos GPU consumer para IQ3_S; A100 40/80 GB o H100 para Q4_K_M y contextos largos.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con los builds IQ1_S (21,48 GB) e IQ2_XXS (24,12 GB), siempre que se limite el contexto y se use descarga parcial a CPU si es necesario.
- Opciones de despliegue: llama.cpp es la opcion documentada explicitamente; por compatibilidad GGUF deberian funcionar tambien Ollama, LM Studio y servidores basados en llama.cpp, aunque no se mencionan en la informacion disponible. vLLM y TGI no soportan GGUF de forma nativa, por lo que requeririan el modelo base en BF16.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser un MoE con ~3B activos, el throughput deberia ser sustancialmente mayor que el de un modelo denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos concretos de la misma categoria. Como referencia estructural, el modelo comparte categoria (MoE ~35B totales, ~3B activos) con familias como Qwen3-MoE o Mixtral, pero no hay resultados de benchmarks ni especificaciones de contexto que permitan una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 35B totales / 3B activos (no verificado) | no disponible | Apache 2.0 | GGUF en HF; base BF16 en HF |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es una variante "uncensored": se han reducido o eliminado las salvaguardas de seguridad del modelo original, por lo que puede generar contenido que el modelo base rechazaria. El uso en produccion exige filtros y politicas de contenido propias.
- La cuantizacion introduce degradacion medible: en IQ1_S el acuerdo top-1 cae al 86,07% y el KL medio sube a 0,11501, lo que puede traducirse en respuestas menos coherentes o errores en tareas de razonamiento.
- El LoRA de reparacion es un adaptador externo que debe cargarse en llama.cpp junto con el GGUF; si se omite, la calidad puede ser inferior a la reportada en el panel de tareas.
- No hay informacion sobre sesgos conocidos, idiomas soportados ni longitud de contexto; estos datos deben verificarse antes de un despliegue en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; como cualquier LLM, el modelo puede inventar informacion, y la ausencia de alineamiento de seguridad puede agravar el riesgo en dominios sensibles.
- El recuento de parametros (35B totales / 3B activos) procede del identificador del modelo y no esta verificado por el autor en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza "uncensored" del modelo puede entrar en conflicto con politicas de proveedores o con legislacion sobre contenido generado; se recomienda revision legal.
- El tamano del repositorio (763,8 GB) refleja los 24 builds GGUF; descargar el repositorio completo no es necesario, basta con el fichero de la cuantizacion elegida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Modelo base BF16: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-BF16
- Release Strata (con Repair incluido): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO
- Release Basalt v6: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Basalt
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Sitio de Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter): https://x.com/atomic_chat_hq
