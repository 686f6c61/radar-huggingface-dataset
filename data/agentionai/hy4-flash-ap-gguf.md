# agentionai/Hy4-flash-AP-GGUF

## Resumen

Hy4-flash-AP-GGUF es una cuantización en formato GGUF del modelo multimodal Hy4-flash de Tencent HC, publicada por AgentionAI. Se trata de un modelo MoE (Mixture of Experts) de aproximadamente 218,9 mil millones de parámetros totales, de los cuales unos 12.000 millones están activos por token, con capacidad de procesar texto e imágenes (pipeline image-text-to-text). La cuantización ha sido reencodificada con un encoder propio de AgentionAI usando tipos de tensor estándar de llama.cpp, y se ofrece en dos variantes: AP-Q4_K_XL (162,5 GB) y AP-Q4_K_XL-fast (160,7 GB), esta última con una decodificación aproximadamente un 17 % más rápida.

El interés de esta publicación radica en que permite ejecutar un modelo MoE multimodal de gran tamaño (aproximadamente 220B parámetros) en hardware de 128 GB mediante llama.cpp, algo inviable sin cuantización. La variante AP-Q4_K_XL se sitúa más cerca del modelo BF16 original que una cuantización estándar de llama.cpp con los mismos tipos de tensor (divergencia KL media un 10 % inferior y misma top token en el 87,4 % de los casos frente al 86,6 % de la cuantización estándar). La model card indica que se ha probado hasta 65.536 tokens de contexto.

La licencia es Tencent Hy License, Version 1.0, que impone restricciones específicas para negocios de Model-as-a-Service cuando los ingresos superen los 50 millones de dólares en 12 meses o se superen los 100 millones de usuarios activos mensuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), multimodal (image-text-to-text) |
| Parametros totales | 218.938.353.741 (aprox. 218,9B) |
| Parametros activos | Aprox. 12B por token |
| Longitud de contexto | Hasta 65.536 tokens probados |
| Tipos de cuantizacion | AP-Q4_K_XL (162,5 GB) y AP-Q4_K_XL-fast (160,7 GB), en tipos de tensor estándar de llama.cpp |
| Idiomas soportados | No disponible |
| Licencia | Tencent Hy License, Version 1.0 (licencia "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp); proyector de visión mmproj-Hy4-flash-F16.gguf en F16 |

## Arquitectura y entrenamiento

Hy4-flash es un modelo Transformer con arquitectura MoE de unos 218,9 mil millones de parámetros totales y aproximadamente 12.000 millones activos por token. La model card de la cuantización no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO. Como elemento arquitectónico destacable, la model card menciona una tabla de 63 GB denominada "Engram table", que el servidor de llama.cpp puede mantener en disco mediante la opción `--lazy-mode on` y leer a demanda, lo que reduce la memoria mantenida en GPU a unos 90 GB. El modelo incluye además un drafter integrado (DFly2) para decodificación especulativa, pero no está soportado por los runtimes de llama.cpp, por lo que no se incluye en estos GGUF.

El proceso de cuantización lo ha realizado AgentionAI con un encoder propio. La variante AP-Q4_K_XL-fast logra una decodificación aproximadamente un 17 % más rápida que AP-Q4_K_XL, a costa de una divergencia KL media un 13 % superior (quedando aproximadamente al nivel de una cuantización estándar de llama.cpp). El proyector de visión mmproj-Hy4-flash-F16.gguf es el encoder de visión de Tencent, convertido con el converter propio de llama.cpp y sin modificar.

## Capacidades

- Generación de texto multimodal (entrada de imagen y texto, salida de texto).
- Descripción de imágenes y lectura de texto contenido en imágenes (la model card indica que el modelo describió correctamente una imagen de prueba y leyó el texto, tanto con AP-Q4_K_XL como con la variante fast).
- Tool calling / function calling compatible mediante `--jinja` en llama_server (el chat template propio del modelo aplica la plantilla).
- Salida de razonamiento separada en las respuestas (la model card indica que el razonamiento separado funciona a través de `--jinja`).
- Capacidades conversacionales multi-turno (etiqueta "conversational").
- Razonamiento de varios pasos orientado a tareas de agentes de código (prueba de 152 tareas de agentes de código con 135 aprobadas en media de 2 ejecuciones).
- Capacidades multilingües: no disponible.
- No soporta decodificación especulativa con el drafter DFly2 en llama.cpp.

## Casos de uso

- Inferencia multimodal sobre imagen en local: usando `mmproj-Hy4-flash-F16.gguf` y aumentando el tamaño de batch (`-b 4096 -ub 4096`), el modelo puede describir imágenes y leer texto incrustado en documentos escaneados o capturas.
- Agentes de código en pipelines internos: con un rendimiento de 135 tareas aprobadas de 152 en la prueba de agentes de código, el modelo puede usarse como agente autocontenido en un flujo de trabajo que invoque herramientas vía tool calling y emita razonamiento separado.
- Conversaciones multi-turno de larga duración: el contexto probado de hasta 65.536 tokens permite mantener sesiones extensas de asistencia técnica con historial y documentos adjuntos.
- Despliegue en estaciones de trabajo de 128 GB: con `--lazy-mode on`, la tabla Engram de 63 GB permanece en disco, lo que permite ejecutar el modelo en máquinas de 128 GB con unos 90 GB en GPU.
- Asistencia de documentación técnica con entrada de imagen: combinación de lectura de diagramas o capturas con generación de texto técnico en castellano o el idioma del prompt (los idiomas no están listados en el Hub).
- Evaluación comparativa de cuantizaciones: las dos variantes permiten medir en producción la relación entre velocidad (17 % más rápido con la fast) y fidelidad al BF16 (divergencia KL un 13 % superior).
- Generación de código con salida de razonamiento: el chat template aplicado con `--jinja` permite obtener razonamiento separado y tool calls, útil en entornos de CI/CD que consumen la API de llama_server.
- Procesamiento de texto a gran escala en local: los 12B parámetros activos mantienen un coste de cómputo por token propio de un modelo mucho más pequeño, mientras que la calidad de un 220B se mantiene con la cuantización AP-Q4_K_XL.

## Benchmarks y rendimiento

Los datos publicados en la model card de la cuantización son los siguientes (no hay datos de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible).

| Metrica | AP-Q4_K_XL | AP-Q4_K_XL fast | Referencia |
|---|---|---|---|
| Divergencia KL media (4k, texto held-out) | 10 % inferior que cuantización estándar llama.cpp (mismos tipos) | 13 % superior que AP-Q4_K_XL; aprox. igual que la estándar | Cuantización estándar llama.cpp con los mismos tipos |
| Divergencia KL percentil 99 | 10 % inferior que la estándar | No disponible | — |
| Misma top token | 87,4 % | No disponible | 86,6 % (estándar) |
| Velocidad de decodificación | 1× | Aprox. 1,17× | Medido en el mismo build y ajustes |
| Prueba de agentes de código (152 tareas) | 135 aprobadas (media de 2 ejecuciones) | 135 aprobadas (media de 2 ejecuciones) | Original BF16 no evaluado en esa prueba |
| Tokens de salida por tarea (misma prueba) | Aprox. 2.800 | Aprox. 2.900 | — |

La model card aclara que estas mediciones se hicieron en un build propio de llama.cpp, no con el build upstream. La comparación frente al modelo BF16 original no se publica para la prueba de agentes de código.

## Requisitos de hardware

- VRAM: con `--lazy-mode on`, la tabla Engram de 63 GB permanece en disco y aproximadamente 90 GB deben residir en GPU; el modelo completo no cabe en 128 GB sin esa opción.
- Tamaño de ficheros: 162,5 GB (AP-Q4_K_XL), 160,7 GB (fast) y 0,97 GB (proyector mmproj en F16). El repositorio ocupa 324,2 GB en total.
- GPU recomendadas: no se detallan modelos concretos en la información disponible. Por memoria requerida (aprox. 90 GB en GPU), se va más allá de las GPU de consumo tipo RTX 4090 (24 GB) y de placas de 48 GB; el rango de 80–96 GB por placa es el mínimo natural para el reparto descrito.
- Cabe en consumer GPU: no, según los requisitos de memoria descritos (90 GB en GPU más 63 GB de Engram en disco).
- Opciones de despliegue: llama.cpp (probado en el build upstream b13171), con `llama-server` y opciones `--lazy-mode on`, `--jinja`, `-b 4096 -ub 4096`, `-ngl 99`. Para texto sin imagen, se omite `--mmproj` y las flags de batch.
- Latencia y throughput: la model card solo compara las dos variantes (fast es aproximadamente 1,17× la velocidad de decodificación de AP-Q4_K_XL); no se publican valores absolutos de tokens por segundo.
- Contexto máximo probado: 65.536 tokens.
- Error conocido: con el default `-ub 512`, las peticiones con imagen fallan con "Context size has been exceeded"; hay que subir el batch a 4096.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-AP-GGUF (este) | 218,9B totales, aprox. 12B activos | Hasta 65.536 tokens probados | GGUF (llama.cpp) | Tencent Hy License v1.0 | Hugging Face, 0 descargas al capturar los datos |
| tencent/Hy4-flash (original) | 218,9B totales, aprox. 12B activos | No disponible | Pesos originales (BF16 según la model card) | Tencent Hy License v1.0 | Hugging Face |
| Cuantización estándar de llama.cpp con los mismos tipos | No disponible | No disponible | GGUF | Tencent Hy License v1.0 | No disponible como ficha específica |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Datos ausentes: no se publican idiomas soportados, benchmarks estándar (MMLU, HumanEval, GSM8K) ni datos de entrenamiento (tokens, composición, RLHF/DPO).
- Restricciones de licencia: Tencent Hy License, Version 1.0. La sección 10 aplica a todo usuario: si se opera un negocio de Model-as-a-Service, se requiere licencia escrita de Tencent al superar los 50 millones de dólares de ingresos en cualquier periodo de 12 meses, o antes de usar en un producto con más de 100 millones de usuarios activos mensuales. El uso interno exclusivo está exento.
- Riesgo de degradación por cuantización: la variante fast queda aproximadamente al nivel de una cuantización estándar de llama.cpp en divergencia KL media, no mejor que la estándar, y como toda cuantización de un modelo de este tamaño el riesgo de alucinación no puede descartarse a partir de los datos publicados.
- Sin decodificación especulativa: el drafter integrado DFly2 de Hy4-flash no está soportado en llama.cpp, por lo que el rendimiento de decodificación es inferior al que podría alcanzarse con el modelo original.
- Requisito estricto de memoria: sin `--lazy-mode on` el modelo no cabe en 128 GB; los entornos sin almacenamiento suficiente o sin soporte para esa opción de llama.cpp no podrán ejecutarlo.
- Bug de configuración: con el batch default `-ub 512` las peticiones de imagen fallan; es necesario usar `-b 4096 -ub 4096`.
- Fidelidad de la cuantización medida por AgentionAI en su propio build de llama.cpp, no en el upstream; la prueba de 152 tareas de agentes de código no se comparó contra el BF16 original.
- Los ficheros son versiones modificadas de los pesos de Tencent (conversión y reencodificación), no los pesos originales.
- No se ha publicado información sobre sesgos del modelo.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/agentionai/Hy4-flash-AP-GGUF
- Modelo base original: https://huggingface.co/tencent/Hy4-flash
- Organización Tencent Hy: https://huggingface.co/tencent
- Organización AgentionAI: https://huggingface.co/agentionai
- Licencia completa: LICENSE dentro del repositorio de la cuantización (Tencent Hy License, Version 1.0)
