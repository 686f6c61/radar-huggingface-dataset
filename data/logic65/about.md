# logic65/about

## Resumen

Whittle-Qwen-3.8-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por David Aylward (usuario `logic65`), un investigador independiente que trabaja en Sudafrica con dos GPU de consumo de 8 GB y alquila horas de A100 para el entrenamiento. El modelo tiene 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, y sigue el formato de Qwen3.8-Flash-Next. Se obtiene por destilacion a partir de Qwen3.8-27B y pertenece a la estirpe de Whittle-Next-27B-A3B, cuya base es Qwen3.6-35B-A3B podado de 256 a 180 expertos.

La relevancia de este modelo radica en su enfoque de investigacion abierta: todos los pesos, mediciones, errores y scripts se publican. El checkpoint raiz corresponde al paso 32010 de la fase 2 y se publico el 30 de septiembre de 2026. Incorpora una memoria de n-gramas de 10.000 millones de parametros, una innovacion que el autor presenta como parte del diseno del modelo.

Se trata de un research preview orientado a experimentacion y evaluacion, no a produccion directa. La informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada, por lo que esta ficha refleja unicamente lo que el autor documenta en su model card y repositorios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) en formato Qwen3.8-Flash-Next |
| Parametros totales | 35B |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (disponibles en el repositorio Whittle-Qwen-3.8-35B-A3B-GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors y GGUF |
| Memoria adicional | Memoria de n-gramas de 10B |
| Checkpoint publicado | Fase 2, paso 32010 (30 de septiembre de 2026) |
| Linaje | Whittle-Next-27B-A3B; base Qwen3.6-35B-A3B podado 256→180 expertos |
| Destilacion | Desde Qwen3.8-27B |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que permite una inferencia comparativamente ligera para su tamano total. Sigue el formato de Qwen3.8-Flash-Next y deriva de una poda de expertos sobre Qwen3.6-35B-A3B, reduciendo de 256 a 180 expertos, seguida de un proceso de destilacion desde Qwen3.8-27B. El autor anade una memoria de n-gramas de 10.000 millones de parametros, un componente poco habitual que presumiblemente complementa el mecanismo de atencion con recuperacion basada en n-gramas.

El entrenamiento se realizo en horas alquiladas de A100, con mediciones y evaluaciones ejecutadas en un Ryzen 2700X con una RTX 4060 y una RTX 3050. El checkpoint raiz publicado corresponde al paso 32010 de la fase 2. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor documenta abiertamente los errores y callejones sin salida del proceso en las model cards, lo que constituye parte del valor cientifico del proyecto.

## Capacidades

- Generacion de texto y razonamiento general, heredados de la linea Qwen3.8 mediante destilacion.
- Destilado desde Qwen3.8-27B, lo que sugiere capacidades de codigo y matematicas propias de esa familia, aunque no se documentan explicitamente.
- Memoria de n-gramas de 10B que podria mejorar la coherencia en secuencias largas y la recuperacion de patrones repetidos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada. La model card no menciona etiquetas think.
- Distribucion en GGUF, lo que facilita su ejecucion en entornos con recursos limitados.

## Casos de uso

- Experimentacion en investigacion sobre MoE y poda de expertos: el modelo permite estudiar el efecto de reducir de 256 a 180 expertos y de la destilacion desde un modelo denso de 27B, con pesos y mediciones publicos para replicar el analisis.
- Evaluacion de memorias de n-gramas: la incorporacion de una memoria de 10B permite investigar como este componente afecta a la perplejidad y a la coherencia en tareas de generacion larga, comparando con el modelo base.
- Inferencia en hardware de consumo: con ~3B parametros activos y versiones GGUF, puede ejecutarse en GPU de 8 GB como la RTX 4060 o la RTX 3050, lo que lo hace adecuado para prototipado local y docencia.
- Generacion de texto asistida en local: para desarrolladores que quieran un modelo de gran tamano total pero bajo coste de inferencia por token, util en tareas de redaccion, resumen y reescritura sin depender de la nube.
- Reproduccion de experimentos de destilacion: sirve como caso de estudio para quienes investigan la transferencia de capacidades de modelos densos a arquitecturas MoE mas eficientes.
- Benchmarking de tecnicas de poda: al publicarse el artefacto sin reparar (Qwen3.8-p44w75-16.8B-unrepaired) y el modelo reparado, se puede comparar el perfil de dano de la poda y el efecto de la curacion posterior.
- Prototipado de pipelines de inferencia con vLLM o llama.cpp: las versiones GGUF permiten probar configuraciones de despliegue y medir latencia y throughput en entornos modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona, para el modelo anterior Qwen3.8-Whittle-16B, una puntuacion de 36/39 en la "field battery" a 20 tok/s en GPU de consumo, pero no se ofrecen resultados equivalentes para Whittle-Qwen-3.8-35B-A3B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con ~3B parametros activos, una cuantizacion GGUF de 4 bits del total de 35B requeriria del orden de 18-20 GB, mientras que las versiones de menor calidad podrian reducirse, aunque estos calculos no estan confirmados por el autor.
- GPU recomendadas: el autor entrena en A100 alquiladas; para inferencia se mencionan RTX 4060 y RTX 3050 (8 GB) en el contexto de sus mediciones, aunque no se especifica que el modelo completo quepa en ellas.
- Cabe en GPU de consumo: probablemente solo con cuantizaciones agresivas y descarga parcial de capas a CPU; no confirmado.
- Opciones de despliegue: llama.cpp y otros runners compatibles con GGUF (los GGUFs estan publicados en el repositorio Whittle-Qwen-3.8-35B-A3B-GGUF). vLLM y TGI no estan confirmados.
- Latencia y throughput estimados: no disponible para este modelo. El autor reporta 20 tok/s para el modelo anterior de 16B en GPU de consumo, dato no extrapolable directamente.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whittle-Qwen-3.8-35B-A3B | 35B | ~3B | no disponible | no disponible | Pesos safetensors y GGUF en Hugging Face |
| Qwen3.6-35B-A3B (base del linaje) | 35B | ~3B | no disponible | no disponible | Repositorio Qwen en Hugging Face |
| Qwen3.8-27B (fuente de destilacion) | 27B | 27B (denso) | no disponible | no disponible | Repositorio Qwen en Hugging Face |
| Qwen3.8-Whittle-16B (trabajo previo del autor) | 16,8B | 16,8B (denso) | no disponible | no disponible | Hugging Face (logic65) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion en fase preview: el autor lo describe como parte de un proceso abierto con errores y callejones sin salida documentados, por lo que no esta validado para produccion.
- Licencia no especificada: no se puede confirmar el uso comercial ni las restricciones de redistribucion. Es imprescindible contactar con el autor o revisar el repositorio antes de cualquier uso comercial.
- Idiomas soportados no documentados: se desconoce el rendimiento en castellano y en otros idiomas distintos del ingles.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones o documentos largos.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin evaluaciones publicadas no hay datos sobre su magnitud en este checkpoint.
- Sesgos conocidos: no documentados. Al derivar de la familia Qwen, podria heredar sesgos de sus datos de entrenamiento, pero no hay informacion al respecto.
- Procedencia de la destilacion: al destilarse desde Qwen3.8-27B, las condiciones de uso del modelo fuente podrian afectar a la distribucion del derivado; no se detalla.
- Soporte limitado: proyecto mantenido por una sola persona con recursos economicos limitados; no hay garantias de soporte, actualizaciones ni correccion de errores.
- Cuantizaciones GGUF disponibles, pero sin garantia de que el modelo completo quepa en GPU de 8 GB; verificar requisitos reales antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/logic65/Whittle-Qwen-3.8-35B-A3B
- Repositorio GGUF: https://huggingface.co/logic65/Whittle-Qwen-3.8-35B-A3B-GGUF
- Modelo previo Qwen3.8-Whittle-16B: https://huggingface.co/logic65/Qwen3.8-Whittle-16B
- Artefacto sin reparar: https://huggingface.co/logic65/Qwen3.8-p44w75-16.8B-unrepaired
- Pagina de autor: https://huggingface.co/logic65/about
- Apoyo al proyecto: https://ko-fi.com/davida81328
