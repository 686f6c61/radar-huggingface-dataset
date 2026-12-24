# Gydeai/oiics-3.0-qwen3-8b-GGUF

## Resumen

`Gydeai/oiics-3.0-qwen3-8b-GGUF` es la version cuantizada en formato GGUF de un modelo especializado en codificacion de partes de accidente laboral segun el estandar OIICS 3.0 (Occupational Injury and Illness Classification System) de OSHA. Lo desarrolla Gydeai (DAI LABS) y parte de un ajuste LoRA fusionado sobre Qwen3-8B, con la plantilla de chat en modo "thinking-off" integrada. El modelo recibe una narrativa breve de un accidente de trabajo en ingles y devuelve los cuatro codigos OIICS 3.0 principales (naturaleza, parte del cuerpo, evento y fuente) como JSON estricto.

Su relevancia practica es concreta: automatiza una tarea de clasificacion normativa que tradicionalmente se hace a mano, con una precision media del 78,1 % sobre 500 informes de prueba en la cuantizacion recomendada (Q5_K_M). El autor afirma que el adaptador original supero a otros 11 modelos comparados, incluido Claude Opus 5.5, en los cuatro campos sobre 1.000 informes de OSHA de 2025. El repositorio GGUF pesa 26,3 GB en total y ofrece archivos desde 5,0 GB (Q4_K_M) hasta 8,7 GB (Q8_0), lo que permite ejecutarlo en hardware local con llama.cpp, Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3-8B, con LoRA fusionado) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un Qwen3-8B denso de 8.190.735.360 parametros al que se le ha fusionado un adaptador LoRA especializado en codificacion OIICS 3.0. La model card indica que la plantilla de chat en modo "thinking-off" viene integrada, por lo que no se activa el razonamiento extendido de Qwen3 durante la inferencia. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La innovacion tecnica relevante es el enfoque de confianza por campo: el servidor debe devolver `logprobs` para calcular una puntuacion de confianza por cada uno de los cuatro codigos, de modo que los codigos con alta confianza se acepten automaticamente y el resto se derive a revision humana. El autor advierte que los umbrales de corte se fijaron sobre el adaptador original y que las confidencias del GGUF difieren entre 0,004 y 0,056 de media segun archivo y campo (Q4_K_M es el que mas difiere), por lo que hay que validarlos con datos propios antes de autocodificar.

## Capacidades

- Generacion de JSON estricto con los cuatro codigos OIICS 3.0: `nature`, `part_of_body`, `event` y `source`.
- Clasificacion de narrativas breves de accidentes laborales en ingles.
- Extraccion de confianza por campo mediante `logprobs` del servidor.
- Soporte de conversacion multi-turno (tag `conversational`).
- Compatible con endpoints de estilo OpenAI (`endpoints_compatible`).
- Modo "thinking-off" integrado en la plantilla de chat.
- No se documentan capacidades de codigo general, matematicas, vision, audio ni tool calling.

## Casos de uso

- Autocodificacion de informes OSHA: el modelo procesa cada narrativa y devuelve los cuatro codigos en JSON; con `logprobs` se aceptan automaticamente los codigos con confianza alta y se envian a revision humana los dudosos, reduciendo el trabajo manual de analistas de seguridad.
- Revision previa de registros historicos: para migrar o normalizar archivos de partes de accidente a OIICS 3.0, el modelo clasifica lotes de narrativas en local sin enviar datos sensibles a la nube.
- Triaje en sistemas de gestion de seguridad: integrar el modelo en un pipeline que reciba el parte del empleado y prellene los campos de clasificacion en la herramienta interna antes de que un tecnico los confirme.
- Analisis de tendencias agregadas: al codificar miles de partes de forma homogenea, se pueden agrupar por naturaleza, parte del cuerpo, evento y fuente para detectar patrones de siniestralidad por planta o turno.
- Asistencia a tecnicos de prevencion: desplegado como servicio local con llama-server, el modelo propone una codificacion inicial que el tecnico valida o corrige, acelerando el cierre de expedientes.
- Prototipado en hardware modesto: la cuantizacion Q5_K_M (5,9 GB) permite ejecutar el modelo en un portatil con GPU consumer para pruebas de concepto y evaluacion de precision antes de escalar a produccion.

## Benchmarks y rendimiento

Precision media sobre 500 informes de prueba frente al adaptador original (media de los cuatro campos):

| Archivo | Tamano | Precision media | Cambio |
|---|---:|---:|---:|
| `oiics-3.0-qwen3-8b-Q8_0.gguf` | 8,7 GB | 77,9 % | -0,2 |
| `oiics-3.0-qwen3-8b-Q6_K.gguf` | 6,7 GB | 78,0 % | -0,1 |
| `oiics-3.0-qwen3-8b-Q5_K_M.gguf` (recomendado) | 5,9 GB | 78,1 % | +0,1 |
| `oiics-3.0-qwen3-8b-Q4_K_M.gguf` | 5,0 GB | 76,9 % | -1,1 |

El autor indica que Q4_K_M pierde 2,2 puntos en el campo `source` y que solo deberia usarse si la memoria es limitada. Sobre 1.000 informes de OSHA de 2025, el adaptador original supero a los otros 11 modelos de la tabla de la model card principal en los cuatro campos, incluido Claude Opus 5.5; los archivos GGUF no se compararon directamente con Claude. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 5,0 GB para Q4_K_M, 5,9 GB para Q5_K_M, 6,7 GB para Q6_K y 8,7 GB para Q8_0, mas el overhead de contexto y del servidor.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas para Q4_K_M y Q5_K_M; Q8_0 requiere 10-12 GB para ir comodo.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia local; A100 o H100 solo si se sirven muchas peticiones concurrentes.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- El servidor debe soportar la devolucion de `logprobs` para obtener las puntuaciones de confianza por campo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision OIICS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Gydeai/oiics-3.0-qwen3-8b-GGUF` (Q5_K_M) | 8,19 B | no disponible | 78,1 % (media 4 campos, 500 informes) | Apache 2.0 | GGUF en Hugging Face |
| Adaptador original `Gydeai/workplace-injury-coder-us-osha` | 8,19 B | no disponible | 78,0 % (referencia) | Apache 2.0 | safetensors en Hugging Face |
| Claude Opus 5.5 | no disponible | no disponible | inferior al adaptador en los 4 campos (segun el autor) | propietaria | API |
| Otros 10 modelos de la tabla de la model card principal | no disponible | no disponible | inferiores al adaptador en los 4 campos (segun el autor) | no disponible | no disponible |

La comparativa se limita a lo declarado por el autor; no se dispone de los nombres ni de las cifras exactas de los otros modelos.

## Limitaciones y advertencias

- Solo soporta ingles; las narrativas en otros idiomas no estan cubiertas.
- Dominio muy restringido: esta disenado exclusivamente para codificacion OIICS 3.0 y no para tareas generales de chat o razonamiento.
- Riesgo de alucinacion en codigos: puede devolver codigos validos en formato pero incorrectos semanticamente; el autor recomienda usar `logprobs` y revision humana para los campos de baja confianza.
- Los umbrales de confianza se fijaron sobre el adaptador original y no se valido la precision en esos cortes para cada archivo GGUF; hay que recalibrarlos con datos propios.
- Q4_K_M pierde 2,2 puntos en el campo `source`; no es recomendable para produccion si la memoria lo permite.
- El modelo apoya la codificacion de informes, pero no decide reclamaciones, prestaciones ni responsabilidades; no debe usarse como autoridad final.
- El repositorio completo ocupa 26,3 GB; conviene descargar solo el archivo de cuantizacion necesario.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera del dominio OSHA/OIICS.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Gydeai/oiics-3.0-qwen3-8b-GGUF
- Modelo base (adaptador original): https://huggingface.co/Gydeai/workplace-injury-coder-us-osha
- Script de codificacion con confianza: https://huggingface.co/Gydeai/workplace-injury-coder-us-osha/blob/main/code_injury.py
