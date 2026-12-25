# hwanchang00/Qwen3.5-27B-1225-BuildPair-Build-2ep

## Resumen

Qwen3.5-27B-1225-BuildPair-Build-2ep es un ajuste fino (SFT) de texto completo del modelo base Qwen/Qwen3.5-27B, publicado por el usuario hwanchang00 el 25 de diciembre de 2026. El modelo deriva de Qwen3.5-27B, un transformer denso de 27,78 mil millones de parametros, y se ha entrenado durante 2 epocas sobre trayectorias de Mini-SWE en el entorno de construccion ("Build environment") con habilidades ("with skills").

El proposito del ajuste es especializar el decodificador de texto del modelo base en tareas de tipo SWE (ingenieria de software) y resolucion de tareas de construccion, probablemente agentes que ejecutan comandos y manipulan ficheros. El repositorio ocupa 55,6 GB y contiene pesos en formato safetensors, lo que corresponde a un checkpoint a precision completa (bf16/fp16) coherente con 27,78B de parametros.

Es relevante porque muestra un caso real de ajuste fino de un modelo de 27B centrado en agentes de software, con licencia Apache 2.0 heredada del modelo base, lo que permite uso comercial. No obstante, la informacion publicada sobre el modelo es muy limitada: no hay model card detallada, benchmarks, idiomas declarados ni ficha de arquitectura propia mas alla de la heredada del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (herencia de Qwen3.5-27B; detalles no disponibles) |
| Parametros totales | 27.781.427.952 (~27,78B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) de texto completo de Qwen/Qwen3.5-27B. El entrenamiento se ha realizado durante 2 epocas sobre un conjunto de trayectorias de Mini-SWE correspondientes al entorno de construccion con habilidades ("Build environment, with skills"). El fichero de datos referenciado es `build_with_skill.jsonl.zst`, ubicado en el dataset `hwanchang00/data_ablation_1225` (ruta `build_stage/trajectories/`), indicado como privado.

No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO, hiperparametros (learning rate, batch size, secuencia), ni sobre tecnicas de optimizacion como decodificacion especulativa o atencion lineal. La arquitectura subyacente, el mecanismo de atencion y el tokenizador son los de Qwen3.5-27B, aunque no se detallan en la model card proporcionada.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3.5-27B.
- Especializacion en trayectorias de tipo SWE (ingenieria de software) y tareas del entorno de construccion, segun el dataset de entrenamiento.
- Uso de habilidades ("skills") en el contexto de las trayectorias de entrenamiento, segun la descripcion del autor.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible (el modelo base podria soportarlo, pero no hay evidencia publicada para este ajuste).
- Capacidad de agentes y razonamiento multi-paso: plausible dado el tipo de datos de entrenamiento (trayectorias), pero no documentado.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Agentes de resolucion de incidencias de software: el modelo se ha entrenado con trayectorias Mini-SWE, por lo que puede aplicarse a generacion y edicion de parches y ejecucion de comandos en un entorno aislado.
- Automatizacion de pipelines de CI/CD: puede generar correcciones o cambios de codigo a partir de fallos de build, y validarse en un entorno controlado de integracion continua.
- Asistentes de desarrollo en IDE: integracion en extensiones que requieran completar o modificar ficheros de proyecto, aprovechando el entrenamiento sobre trayectorias de edicion.
- Generacion de scripts y automatizacion de tareas de sistema: util para producir comandos o scripts a partir de una especificacion.
- Evaluacion y benchmarking interno de agentes SWE: sirve como checkpoint de referencia para comparar comportamiento agente entre iteraciones del propio autor (por el nombre "1225-BuildPair-Build-2ep").
- Investigacion sobre SFT en trayectorias agente: el modelo y el dataset asociado permiten estudiar el efecto de 2 epocas de SFT en un 27B sobre datos de tipo trayectoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 55,6 GB solo de pesos; con overhead de activaciones y KV cache, del orden de 60-80 GB segun longitud de contexto y batch (estos valores son estimaciones, no datos oficiales).
- VRAM estimada en cuantizacion 8 bits: en torno a 30-35 GB, con overhead adicional para activaciones y KV cache.
- VRAM estimada en cuantizacion 4 bits: en torno a 16-20 GB, con overhead adicional; no hay GGUF ni cuantizaciones publicadas en el repo, por lo que habria que generarlas a partir de los safetensors.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200, o configuraciones multi-GPU (por ejemplo, 2x A6000 / 2x 48 GB) para precision completa con contexto largo.
- Gama consumidor: en precision completa no cabe; en 4 bits podria caber en una RTX 4090 (24 GB) con contexto corto y batch reducido, aunque sin garantias por falta de pruebas publicadas.
- Opciones de despliegue: vLLM, SGLang o TGI para safetensors en precision alta; llama.cpp, Ollama o LM Studio requeririan conversion previa a GGUF y cuantizacion, no disponibles en el repo.
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Comentario |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-27B (base) | ~27,78B | no disponible | Apache 2.0 (heredada) | Publico en Hugging Face | Modelo base; referencia directa para comparar el efecto del SFT |
| Qwen3.5-27B-1225-BuildPair-Build-2ep | 27,78B | no disponible | Apache 2.0 | Publico en Hugging Face (0 descargas, 0 likes) | Ajuste fino SFT en trayectorias Mini-SWE Build con skills, 2 epocas |
| Alternativas de ~27-32B tipo Qwen2.5/3 densos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos especificos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al derivar de Qwen3.5-27B, hereda sus posibles sesgos, pero no hay evaluacion especifica publicada.
- Riesgo de alucinacion: no evaluado; en tareas agente de codigo el riesgo puede aumentar si no se valida el resultado con ejecucion real.
- Contexto e idiomas: no hay informacion sobre longitud de contexto efectiva ni sobre idiomas soportados; no se recomienda asumir el contexto del base sin verificacion.
- Licencia: Apache 2.0, permite uso comercial, aunque el modelo base Qwen deberia consultarse igualmente (ambos etiquetados apache-2.0 en los metadatos).
- Publicacion reciente (25 de diciembre de 2026) con 0 descargas y 0 likes: no existe validacion de la comunidad ni informes de calidad.
- El dataset de entrenamiento esta referenciado como privado, lo que limita la reproducibilidad y la auditoria del comportamiento.
- El ajuste se hizo solo sobre trayectorias de tipo "Build with skill"; conviene esperar un comportamiento degradado fuera de ese dominio.
- No se publica pipeline de inferencia, ni cuantizaciones, ni una model card detallada; en produccion habria que generar cuantizaciones y validar el checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/hwanchang00/Qwen3.5-27B-1225-BuildPair-Build-2ep
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset referenciado (privado): https://huggingface.co/datasets/hwanchang00/data_ablation_1225
