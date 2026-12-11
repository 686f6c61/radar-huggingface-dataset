# goodmai/Nanbeige4.3-3B-PV-MACaQ-4bit-Affine-MLX

## Resumen

Nanbeige4.3-3B-PV-MACaQ-4bit-Affine-MLX es una cuantizacion de 4 bits del modelo Nanbeige/Nanbeige4.3-3B, publicada por el usuario goodmai y orientada especificamente a inferencia en hardware Apple Silicon mediante la libreria MLX. El checkpoint emplea la tecnica PV-MACaQ, una variante de cuantizacion desarrollada por el mismo autor dentro del proyecto basalt, con pesos de 4 bits tanto en capas densas como en expertos, agrupados en bloques de 64 con transformada de Hadamard de 64.

El modelo base, Nanbeige4.3-3B, es un modelo de lenguaje de aproximadamente 4.170 millones de parametros segun los tensores en safetensors, desarrollado por Nanbeige. Esta version cuantizada reduce el peso del repositorio hasta 2,60 GB, lo que permite ejecutar el modelo en equipos Mac con memoria unificada de gama consumer, algo inviable con los pesos en precision completa.

La relevancia de esta ficha radica en que documenta un checkpoint de cuantizacion muy especifico, con metricas de calidad declaradas (SQNR medio de 21,67 dB sobre 154 modulos PV-MACaQ) y una dependencia clara del ecosistema MLX. No se dispone de informacion publica sobre licencia, idiomas, contexto o benchmarks del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B); cuantizacion MLX PV-MACaQ con group_size=64 y hadamard_block=64 |
| Parametros totales | 4.170.510.336 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en expertos y 4 bits en capas densas (group_size=64, hadamard_block=64) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (custom_code), tamano de repo 2,60 GB |

## Arquitectura y entrenamiento

El checkpoint es una conversion cuantizada del modelo Nanbeige4.3-3B mediante la tecnica PV-MACaQ, implementada en el proyecto goodmai/basalt para Apple Silicon. La cuantizacion aplica 4 bits a los pesos de expertos y de capas densas, con tamano de grupo 64 y bloques de Hadamard de 64, lo que distribuye el error de cuantizacion de forma mas uniforme. El autor reporta un SQNR medio de 21,67 dB medido sobre 154 modulos PV-MACaQ, metrica que indica la relacion senal-ruido de la cuantizacion y sirve como proxy de la fidelidad respecto al modelo original.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones arquitectonicas mas alla de lo que sugiere el nombre del modelo base. La informacion disponible se limita a la capa de cuantizacion y al ecosistema de ejecucion (MLX, custom_code, safetensors).

## Capacidades

- Generacion de texto: el modelo base es un modelo de lenguaje causal; esta version mantiene la funcionalidad de generacion tras la cuantizacion a 4 bits.
- Razonamiento y codigo: no disponible de forma especifica en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion en Apple Silicon: capacidad destacada de este checkpoint, que funciona con la libreria MLX y el runtime basalt del autor.

## Casos de uso

- Inferencia local en Mac: el checkpoint de 2,60 GB permite ejecutar un modelo de 4.170 millones de parametros en equipos Apple Silicon con memoria unificada, usando MLX como backend y sin necesidad de GPU dedicada.
- Prototipado rapido en portatiles: desarrolladores que trabajan en macOS pueden probar prompts y flujos de generacion de texto sin depender de servicios en la nube, gracias al reducido tamano del checkpoint.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden comparar la calidad de PV-MACaQ frente a otras cuantizaciones (GGUF, AWQ, GPTQ) usando el SQNR reportado y pruebas cualitativas sobre el mismo modelo base.
- Despliegue en entornos con memoria limitada: el peso de 2,60 GB encaja en configuraciones de 8 GB o 16 GB de memoria unificada, lo que habilita su uso en MacBook Air y Mac mini de gama base.
- Generacion de texto offline: aplicaciones de escritorio o CLI que requieran procesamiento de lenguaje natural sin conexion pueden integrar este checkpoint mediante MLX.
- Experimentacion con el ecosistema basalt: el checkpoint sirve como caso de prueba para el runtime goodmai/basalt y para validar la compatibilidad de custom_code con MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es el SQNR medio de 21,67 dB reportado por el autor sobre 154 modulos PV-MACaQ, que mide la fidelidad de la cuantizacion, no la calidad de la tarea.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 2,60 GB de pesos en disco; en memoria unificada se requiere espacio adicional para el estado de inferencia y la cache KV, por lo que se recomienda un minimo de 8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y posteriores) con soporte MLX. No aplica a GPU NVIDIA o AMD en su forma actual, al estar empaquetado para MLX.
- Cabe en consumer GPU: no en GPU dedicadas convencionales; si en Mac con memoria unificada de 8 GB o superior.
- Opciones de despliegue: MLX (libreria nativa del checkpoint) y el runtime goodmai/basalt. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-PV-MACaQ-4bit-Affine-MLX (este) | 4.170 M | no disponible | 4 bits PV-MACaQ | no disponible | Apple Silicon (MLX) |
| Nanbeige/Nanbeige4.3-3B (base) | ~4.170 M | no disponible | FP16/BF16 (original) | no disponible | Multiples backends |
| Otras cuantizaciones del mismo base | ~4.170 M | no disponible | 4 bits GGUF/AWQ/GPTQ | no disponible | llama.cpp, vLLM, etc. |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de calidad respecto al modelo base; el SQNR de 21,67 dB es un indicador de esa degradacion, que puede manifestarse en tareas sensibles a la precision.
- El checkpoint esta empaquetado para MLX y depende de custom_code del proyecto basalt; no es portable directamente a otros runtimes sin conversion.
- No se dispone de informacion sobre la licencia, lo que impide confirmar si el uso comercial esta permitido. Es necesario consultar el modelo base Nanbeige/Nanbeige4.3-3B y el repositorio del autor antes de usarlo en produccion.
- No hay datos publicados sobre sesgos, alucinacion, idiomas soportados ni longitud de contexto del modelo base en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, lo que indica que no ha sido validado por la comunidad.
- La fecha de creacion del repositorio (2026-12-11) es posterior a la fecha actual, lo que sugiere que los metadatos pueden ser inconsistentes o que el repositorio se ha programado o migrado; conviene verificar la integridad de los pesos antes de usarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goodmai/Nanbeige4.3-3B-PV-MACaQ-4bit-Affine-MLX
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Proyecto basalt (runtime MLX del autor): https://huggingface.co/goodmai/basalt
