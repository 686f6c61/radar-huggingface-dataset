# 1bit-MONSTER/Qwen2.5-Coder-32B-Instruct-GGUF

## Resumen

Repositorio GGUF de solo rehostaje del modelo Qwen2.5-Coder-32B-Instruct, publicado por el usuario 1bit-MONSTER. Los pesos proceden sin modificar de Qwen/Qwen2.5-Coder-32B-Instruct-GGUF en una revision concreta (9d3053fce650fe1cdbdb75998c2a87add9d178ef); el autor no ha cuantizado, convertido ni reescrito la model card original, sino que redistribuye el fichero Q4_K_M de Qwen acompanado de mediciones propias de rendimiento en hardware AMD Strix Halo.

El modelo base es un transformer denso de 32.763.876.352 parametros (unos 32,8 mil millones) especializado en generacion de codigo, con licencia Apache 2.0 y soporte de conversacion. El repositorio ocupa 19,9 GB y contiene un unico fichero `qwen2.5-coder-32b-instruct-q4_k_m.gguf`, orientado a su uso con el motor 1bit (ruta GGUF sobre llama.cpp) en GPU HRX de Strix Halo.

La relevancia de este repositorio es acotada: no aporta una mejora al modelo, sino una verificacion de calidad del cuantizado Q4_K_M y datos de rendimiento en un entorno concreto. El propio autor advierte que el cuantizado Q4_K_M queda por debajo de su umbral de calidad (93,9 % de coincidencia top-1 y KLD medio de 0,0181 frente al BF16), y recomienda usar Q8_0 o superior si se busca maxima fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (arquitectura Qwen2.5-Coder; no se detalla en la informacion disponible) |
| Parametros totales | 32.763.876.352 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico fichero en el repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio no incluye informacion sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base. Los metadatos lo identifican como un transformer denso de 32,8 mil millones de parametros derivado de Qwen/Qwen2.5-Coder-32B-Instruct, con la etiqueta `conversational` y `coder`, lo que indica un modelo ajustado para instrucciones y para tareas de programacion. No consta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La unica innovacion tecnica documentada en este repositorio tiene que ver con la cuantizacion del fichero: el autor evaluo la fidelidad del Q4_K_M frente al BF16 del modelo original mediante coincidencia top-1 (93,9 %) y divergencia KL media (0,0181) en 16 x 512 tokens de wikitext-2 ejecutado en CPU el 29 de noviembre de 2026. Su umbral de calidad para un cuantizado anunciado es del 95 %, por lo que clasifica este fichero como "por debajo del umbral".

## Capacidades

- Generacion de texto y codigo en el marco del modelo base Qwen2.5-Coder-32B-Instruct (capacidades heredadas, no documentadas en este repo).
- Conversacion multi-turno (etiqueta `conversational` en los metadatos del Hub).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en los metadatos).
- Ejecucion mediante llama.cpp y gestion a traves del motor 1bit con la opcion `--device hrx`.
- Instrucciones para servir el modelo con el comando `1bit serve -m qwen2.5-coder-32b-instruct-q4_k_m.gguf --device hrx`.
- Capacidades de razonamiento, matematicas, tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada para este repositorio.

## Casos de uso

- Evaluacion de cuantizados en produccion local: el repositorio incluye cifras de calidad (top-1 93,9 %, KLD 0,0181) que permiten comparar el impacto del Q4_K_M frente al BF16 antes de desplegarlo en un entorno sin GPU de datacenter.
- Inferencia local en AMD Strix Halo (Ryzen AI MAX+ 395, GPU Radeon 8060S y NPU XDNA 2): el autor proporciona una guia especifica y el comando de servicio via motor 1bit, con medicion de 279 tok/s en prefilling (pp512) y 9,2 tok/s en generacion (tg128).
- Generacion de codigo asistida en escritorio: al cargar un unico fichero GGUF de 19,9 GB, encaja en configuraciones con memoria unificada de 32 GB o mas como las de Strix Halo, permitiendo autocompletado y refactorizacion local sin servicios en la nube.
- Prototipado de agentes de codigo en entornos aislados: la etiqueta `endpoints_compatible` sugiere integracion con APIs compatibles con OpenAI, util para pruebas de agentes que requieran privacidad de codigo.
- Comparativa reproducible de hardware: las cifras de pp512 y tg128 sirven como referencia para medir el rendimiento de instalaciones con memoria unificada frente a GPU discretas.
- Auditoria de cadena de suministro de modelos: el repositorio documenta la revision exacta de origen (`9d3053fce650fe1cdbdb75998c2a87add9d178ef`), lo que permite verificar que el fichero coincide con el publicado por Qwen sin transformacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas cifras reportadas son mediciones de motor en Strix Halo (Vulkan, septiembre de 2026, backend ya eliminado del motor):

| Metrica | Valor | Notas |
|---|---|---|
| pp512 (prefill) | 279 tok/s | Strix Halo, Vulkan, medida en 2026-09 |
| tg128 (generacion) | 9,2 tok/s | Strix Halo, Vulkan, medida en 2026-09 |
| Coincidencia top-1 vs BF16 | 93,9 % | 16 x 512 tokens de wikitext-2, CPU, 2026-11-29 |
| KLD medio vs BF16 | 0,0181 | mismo ensayo |
| Umbral del autor | 95 % | el fichero no lo alcanza |

## Requisitos de hardware

- El repositorio ocupa 19,9 GB, lo que corresponde al fichero unico Q4_K_M; cabe en sistemas con 24 GB de VRAM o mas, y en configuraciones con memoria unificada de 32 GB como AMD Strix Halo (Ryzen AI MAX+ 395).
- Hardware de referencia del autor: GPU HRX de AMD Strix Halo; las mediciones historicas se hicieron en Vulkan y el autor indica que las cifras en HRX estan pendientes de volver a medirse.
- GPU de datacenter y consumer compatibles (A100, H100, RTX 4090, etc.): no disponibles en la informacion proporcionada; la arquitectura GGUF permite en principio ejecucion via llama.cpp en cualquier GPU soportada, pero no hay cifras.
- Opciones de despliegue: motor 1bit sobre llama.cpp (`1bit serve ... --device hrx`), y llama.cpp generico por formato GGUF; vLLM, TGI u Ollama no se mencionan en la documentacion del repositorio.
- Latencia y throughput: 279 tok/s en pp512 y 9,2 tok/s en tg128 en Strix Halo con backend Vulkan (2026-09). El autor no ha publicado cifras actualizadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| 1bit-MONSTER/Qwen2.5-Coder-32B-Instruct-GGUF | 32,8 B | no disponible | GGUF (Q4_K_M) | Apache 2.0 | Rehostaje con metricas de calidad; 1.258 descargas, 0 likes |
| Qwen/Qwen2.5-Coder-32B-Instruct-GGUF | 32,8 B | no disponible | GGUF (varios) | Apache 2.0 | Fuente original; el autor recomienda Q8_0 o superior |
| Qwen/Qwen2.5-Coder-32B-Instruct | 32,8 B | no disponible | safetensors (BF16) | Apache 2.0 | Modelo base sin cuantizar, referencia de calidad |

## Limitaciones y advertencias

- El autor declara el cuantizado Q4_K_M por debajo de su propio umbral de calidad (93,9 % de coincidencia top-1 frente al 95 % exigido); recomienda usar Q8_0 o superior para aplicaciones sensibles.
- No se han publicado mediciones actualizadas en HRX; las cifras de rendimiento (279 tok/s pp512, 9,2 tok/s tg128) provienen de un backend Vulkan ya eliminado del motor.
- El repositorio solo aporta el fichero Q4_K_M; no incluye versiones Q8_0 ni FP16.
- La model card no documenta sesgos, datos de entrenamiento ni restricciones adicionales a las de la licencia Apache 2.0 heredada.
- El modelo no ha sido convertido ni validado por el rehoster; la integridad depende de la revision fijada de origen.
- Riesgo de alucinacion, limitaciones de contexto e idioma del modelo base: no disponibles en la informacion proporcionada.
- Restricciones de licencia para uso comercial: la licencia Apache 2.0 permite uso comercial; no se mencionan clausulas adicionales.
- El repositorio tiene una adopcion muy baja (1.258 descargas, 0 likes), por lo que el soporte y mantenimiento de la comunidad son escasos.

## Enlaces

- [Hugging Face: 1bit-MONSTER/Qwen2.5-Coder-32B-Instruct-GGUF](https://huggingface.co/1bit-MONSTER/Qwen2.5-Coder-32B-Instruct-GGUF)
- [Modelo base en Hugging Face](https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct)
- [GGUF original de Qwen](https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct-GGUF)
- [Motores y familias del autor](https://huggingface.co/1bit-MONSTER#families)
- [Guia Strix Halo](https://1bit.gg/strix-halo.html)
- [Modelos medidos](https://1bit.gg/models.html)
- [Metodologia de medicion](https://1bit.gg/bench.html)
- [Notas semanales de laboratorio](https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones)
- [Codigo del motor en GitHub](https://github.com/1bit-MONSTER/engine)
