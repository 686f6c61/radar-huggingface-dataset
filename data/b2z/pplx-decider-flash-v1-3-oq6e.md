# b2z/pplx-decider-flash-v1.3-oQ6e

## Resumen

pplx-decider-flash-v1.3-oQ6e es una cuantizacion mixta del modelo pplx-decider-flash-v1.3, publicada por el usuario b2z en Hugging Face y generada con la herramienta oQ (oMLX v0.8.10.dev2). El checkpoint esta etiquetado como `qwen3_5`, lo que indica que la arquitectura base pertenece a la familia Qwen 3.5, y combina un modelo de lenguaje de 4.206B parametros logicos con un modulo de vision de 0.334B y un pequeno cabezal de decision ("decision readout") de 0.001B. El total de pesos logicos es de 4.540B.

La relevancia de esta publicacion reside en su estrategia de cuantizacion mixta: en lugar de aplicar un unico formato, reparte los pesos entre 6 bits afines (83,466% de los pesos), 8 bits afines (9,152%) y BF16 sin cuantizar (7,382%), logrando un promedio efectivo de 7,384 bits por peso y un almacenamiento total de 3,903 GiB. El formato es MLX, orientado a ejecucion en Apple Silicon, con pesos en safetensors.

La informacion publicada es muy limitada: no se documentan datos de entrenamiento, benchmarks, idiomas, licencia, ni el proposito exacto del cabezal de decision. Esta ficha refleja unicamente lo verificable en la model card y los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.5 (segun tag `qwen3_5`) con modulo de vision y cabezal de decision; detalles internos no disponibles |
| Parametros totales | 4.540B logicos (4.206B lenguaje + 0.334B vision + 0.001B decision readout) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta oQ: affine 6-bit grupo 64 (83,466% de pesos), affine 8-bit grupo 64 (9,152%), BF16 (7,382%); promedio efectivo 7,384 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx), 4,2 GB de tamano de repo; almacenamiento efectivo 3,903 GiB |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion, no un modelo entrenado desde cero: la model card solo documenta el proceso de cuantizacion con oQ (oMLX v0.8.10.dev2), que asigna precision por tensor o grupo segun su sensibilidad. El reparto resultante es 3,789B pesos logicos en 6 bits (2,867 GiB), 0,415B en 8 bits (0,411 GiB) y 0,335B mantenidos en BF16 (0,624 GiB). El modulo de vision (0,334B) y el cabezal de decision (0,001B) sugieren un modelo multimodal con una funcionalidad especifica de decision o clasificacion, aunque su semantica no se describe.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO al modelo original. La etiqueta `qwen3_5` es la unica indicacion de la arquitectura base. No se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto: capacidades inferidas de su arquitectura de lenguaje, no documentadas explicitamente.
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 0.334B parametros, por lo que se espera soporte de entrada multimodal de imagenes, aunque no se especifica el tipo de tareas.
- Decision o clasificacion: el "decision readout" de 0.001B parametros indica una funcionalidad orientada a tomar decisiones o emitir una salida estructurada, sin detalles publicados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.
- Ejecucion en Apple Silicon mediante MLX: es la unica via de despliegue documentada por la libreria declarada.

## Casos de uso

- Clasificacion o enrutamiento de peticiones en local: el cabezal de decision de 0.001B sugiere que el modelo puede emitir una decision estructurada a partir de una entrada; encaja en pipelines de triaje o enrutado ejecutados en Apple Silicon.
- Analisis de imagenes en entornos sin GPU NVIDIA: el modulo de vision permite procesar imagenes en un Mac con MLX, con un coste de almacenamiento de 3,903 GiB muy inferior al del modelo en BF16.
- Asistencia multimodal en escritorio: integrado en aplicaciones nativas de macOS via MLX, puede responder preguntas sobre capturas de pantalla o documentos escaneados sin depender de la nube.
- Prototipado rapido de agentes: al tratarse de un checkpoint de 4,5B parametros logicos y 4,2 GB de repo, permite iterar sobre prompts y decisiones en una maquina de desarrollo local.
- Evaluacion de tecnicas de cuantizacion: el reparto detallado de bits por componente lo convierte en un caso de estudio reproducible para medir el impacto de la cuantizacion mixta respecto al modelo original.
- Inferencia con presupuesto de memoria ajustado: con 3,903 GiB de pesos, cabe en equipos Apple Silicon con 8 GB o 16 GB unificados y deja margen para el contexto, algo inviable con un modelo multimodal de ~9 GB en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM (memoria unificada) estimada para inferencia: aproximadamente 3,9 GiB solo para pesos; sumando KV cache para contexto, se situa en torno a 4,5-6 GiB segun la longitud de contexto, que no se documenta.
- GPU recomendadas: equipos Apple Silicon (M1, M2, M3, M4 y sus variantes Pro/Max/Ultra) por el formato MLX; no se documenta ejecucion en CUDA.
- Cabe en consumer GPU: no hay soporte documentado para GPU NVIDIA; en Apple Silicon cabe en configuraciones de 8 GB de memoria unificada en adelante.
- Opciones de despliegue: MLX (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors en MLX no es directamente compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos sobre el modelo original pplx-decider-flash-v1.3 ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa fiable de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar que el uso comercial este permitido; debe consultarse el repositorio del modelo original antes de desplegarlo en produccion.
- Ausencia total de benchmarks: no hay evidencia publicada de calidad, por lo que cualquier evaluacion requiere medir el checkpoint localmente.
- Cuantizacion de 6 bits en el 83% de los pesos: puede introducir degradacion de calidad frente al modelo original, especialmente en tareas de razonamiento o matematicas.
- Soporte limitado al ecosistema MLX: no apto para despliegues con vLLM, TGI o llama.cpp sin reconversion.
- Modelo basado en Qwen 3.5: hereda los sesgos e idiomas del modelo base, cuyos detalles no se documentan aqui; el soporte de espanol no esta confirmado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay documentacion que indique mitigaciones.
- El cabezal de decision no esta documentado: su funcionamiento y formato de salida deben verificarse empiricamente.
- El recuento de parametros figura como no verificado en los metadatos del repositorio.
- Repositorio con 0 descargas y 0 likes en la fecha de consulta: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/b2z/pplx-decider-flash-v1.3-oQ6e
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
