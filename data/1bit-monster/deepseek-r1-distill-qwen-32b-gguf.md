# 1bit-MONSTER/DeepSeek-R1-Distill-Qwen-32B-GGUF

## Resumen

Este repositorio es un espejo (mirror) del archivo GGUF cuantizado en Q4_K_M del modelo DeepSeek-R1-Distill-Qwen-32B, publicado por el usuario 1bit-MONSTER. No se trata de un modelo original ni de una cuantizacion propia: el autor declara explicitamente que re-aloja sin cambios los bytes generados por bartowski en una revision concreta, sin reconvertir ni re-cuantizar. El modelo subyacente es el destilado de razonamiento de DeepSeek, construido sobre la base de Qwen2.5-32B, con 32.763.876.352 parametros totales y licencia MIT.

La relevancia de este repositorio es acotada pero practica: ofrece un artefacto GGUF listo para usar en el motor propietario de 1bit-MONSTER (ruta llama.cpp sobre GPU HRX) y proporciona mediciones de rendimiento en hardware Strix Halo. El propio autor advierte que la calidad del Q4_K_M queda por debajo de su umbral interno (91,4 % de coincidencia top-1 y KLD medio de 0,0514 frente al BF16), y recomienda usar Q8_0 o cuantizaciones mayores si se prioriza la fidelidad.

Por tanto, esta ficha describe el modelo DeepSeek-R1-Distill-Qwen-32B tal como se distribuye en este espejo GGUF, senalando que los datos de entrenamiento, benchmarks y arquitectura del modelo original no estan incluidos en la informacion proporcionada y se marcan como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Qwen2.5-32B; detalles no incluidos en la informacion) |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo incluido en el repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion proporcionada no incluye detalles sobre la arquitectura interna del modelo base DeepSeek-R1-Distill-Qwen-32B: no se especifica si emplea atencion completa, atencion lineal, mezcla de expertos ni la composicion exacta de capas. Si se conoce que el modelo es un destilado de razonamiento de DeepSeek-R1 sobre una base Qwen de 32B, y que el proceso de destilacion transfiere capacidades de razonamiento de un modelo mayor a uno menor. Los detalles sobre volumen de tokens, composicion del dataset, fases de RLHF o DPO no estan disponibles en la informacion consultada.

El repositorio en si no aporta entrenamiento adicional: es un re-host de los bytes de bartowski en la revision 1dc8cf9ffa5dd333057ea1b09ccf4772d8726dec. La unica innovacion tecnica documentada es la integracion con el motor de 1bit-MONSTER, que ejecuta el GGUF mediante la ruta llama.cpp sobre GPU HRX, con un backend Vulkan que fue retirado y cuyas cifras de rendimiento se estan re-midiendo.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Razonamiento explicito: el modelo es un destilado de razonamiento y emplea etiquetas think para estructurar cadenas de pensamiento (la model card no detalla el formato exacto).
- Razonamiento multi-paso: derivado de su naturaleza de destilado de DeepSeek-R1.
- Capacidades de codigo y matematicas: no confirmadas en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes: no disponible en la informacion.
- Capacidades multilingues: no disponibles en la informacion.
- Modo thinking: si, por herencia del modelo base destilado de R1 (sin detalles adicionales).
- Vision y audio: no disponibles.

## Casos de uso

- Razonamiento asistido en local: el modelo puede emplearse para resolver problemas que requieren cadenas de pensamiento largas en entornos sin conexion, usando el GGUF Q4_K_M con llama.cpp o el motor de 1bit-MONSTER. Es adecuado por su tamano de 32B, que cabe en equipos de gama alta con suficiente memoria unificada o VRAM.
- Prototipado de pipelines de razonamiento: util para validar flujos de generacion con etiquetas think antes de invertir en cuantizaciones mayores o en hardware mas potente, dado el bajo coste de despliegue del Q4_K_M.
- Evaluacion de cuantizaciones: el repositorio incluye metricas de fidelidad (91,4 % top-1, KLD 0,0514) que permiten comparar el impacto del Q4_K_M frente al BF16 en tareas de wikitext-2, sirviendo como referencia para decidir entre Q4_K_M y Q8_0.
- Despliegue en hardware Strix Halo: con 237 tok/s de prompt processing y 9,3 tok/s de generacion medidos en Vulkan, es viable para asistentes interactivos de baja concurrencia en equipos con GPU integrada de AMD.
- Base para destilacion o fine-tuning posterior: al estar bajo licencia MIT, el artefacto puede reutilizarse en flujos internos de experimentacion sin restricciones comerciales.
- Educacion e investigacion: permite estudiar el comportamiento de un modelo destilado de razonamiento de 32B en un formato ampliamente soportado (GGUF) sin necesidad de infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las unicas metricas proporcionadas son de fidelidad de cuantizacion y de rendimiento de inferencia:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 vs BF16 | 91,4 % | 16 x 512 wikitext-2, CPU, 2026-11-29 |
| KLD medio vs BF16 | 0,0514 | misma prueba |
| Prompt processing (pp512) | 237 tok/s | Strix Halo, Vulkan, 2026-09 |
| Generacion (tg128) | 9,3 tok/s | Strix Halo, Vulkan, 2026-09 |

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa aproximadamente 19,9 GB (tamano del repo); se necesita al menos esa cantidad de memoria, mas overhead de contexto, por lo que se recomienda disponer de 22-24 GB.
- GPU recomendadas: no especificadas en la informacion. El autor reporta mediciones en Strix Halo (GPU integrada AMD) mediante Vulkan y en la ruta HRX GPU.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (por ejemplo, RTX 3090 o RTX 4090) usando llama.cpp u otro runtime GGUF; en GPUs de 16 GB no cabe el Q4_K_M completo sin offloading a CPU.
- Opciones de despliegue: motor de 1bit-MONSTER (`1bit serve -m ... --device hrx`), llama.cpp y cualquier runtime compatible con GGUF. vLLM, TGI y Ollama no estan mencionados en la informacion, aunque Ollama soporta GGUF de forma generica.
- Latencia y throughput: 237 tok/s de pp512 y 9,3 tok/s de tg128 en Strix Halo con Vulkan; cifras para la ruta HRX pendientes de re-medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-32B (BF16 original) | 32,76 B | no disponible | safetensors | MIT | Referencia de calidad; requiere ~65 GB en BF16 |
| Este repositorio (Q4_K_M) | 32,76 B | no disponible | GGUF | MIT | 91,4 % top-1 vs BF16; ~19,9 GB |
| bartowski/DeepSeek-R1-Distill-Qwen-32B-GGUF | 32,76 B | no disponible | GGUF | MIT | Fuente original de los bytes re-alojados; ofrece mas cuantizaciones |

No se dispone de datos de benchmarks para comparar el rendimiento cualitativo con otros modelos de la misma categoria.

## Limitaciones y advertencias

- El autor declara que el Q4_K_M esta por debajo de su umbral de calidad (91,4 % frente al 95 % exigido); recomienda Q8_0 o superior para uso donde la fidelidad importe.
- Riesgo de alucinacion inherente a los modelos de razonamiento destilados; no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no especificados; no se garantiza un comportamiento multilingue optimo.
- Contexto maximo: no disponible, lo que impide planificar cargas de contexto largo con seguridad.
- El repositorio es un espejo sin garantias de mantenimiento por parte del autor original (bartowski); la revision fijada puede quedar desactualizada.
- Las cifras de rendimiento en Vulkan corresponden a un backend retirado del motor; las de HRX estan pendientes de re-medicion, por lo que pueden no reflejar el estado actual.
- Licencia MIT permite uso comercial, pero se recomienda verificar los terminos del modelo base y de la cuantizacion original antes de desplegar en produccion.
- El modelo requiere el motor propietario de 1bit-MONSTER para la ruta HRX; fuera de el, depende de la compatibilidad estandar de llama.cpp con GGUF.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/DeepSeek-R1-Distill-Qwen-32B-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B
- Cuantizacion original: https://huggingface.co/bartowski/DeepSeek-R1-Distill-Qwen-32B-GGUF
- Motor de 1bit-MONSTER: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
