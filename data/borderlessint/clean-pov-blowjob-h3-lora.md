# borderlessint/Clean-POV-Blowjob-H3-LoRA

## Resumen

Clean-POV-Blowjob-H3-LoRA es un adaptador LoRA de tipo concepto para el modelo de generacion de video texto-a-video MiniMax H3, desarrollado por el usuario borderlessint bajo la marca Sint.fyi. El adaptador ensena al modelo base un concepto visual concreto (plano en primera persona, de pie, con camara de movil) activado mediante la palabra disparadora `oralsint`. Se publica como un unico archivo safetensors de 591 MB que se carga sobre MiniMax H3 en ComfyUI o se ejecuta en linea a traves de Civitai.

El modelo esta etiquetado como `not-for-all-audiences` y su contenido es explicito para adultos. La relevancia tecnica es limitada: se trata de un LoRA de nicho, sin resultados de benchmarks publicados, sin metricas de entrenamiento y sin documentacion sobre el dataset utilizado. Su interes practico se reduce a demostrar el flujo de adaptacion de concepto sobre MiniMax H3 mediante LoRA y a la integracion con ComfyUI.

La licencia es la MiniMax H3 Community License Agreement, que impone restricciones de uso aceptable (prohibicion de contenido con menores e impersonacion de personas reales sin consentimiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MiniMax H3, modelo base texto-a-video |
| Parametros totales | no disponible (adaptador de 591 MB en safetensors; el modelo base no se detalla) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (etiquetada como `other`) |
| Formato de pesos | safetensors (`clean-pov-blowjob-h3_h3-v1.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un adaptador de bajo rango que se superpone a los pesos del modelo base MiniMaxAI/MiniMax-H3 sin modificarlos. La model card no detalla el rango, el modulo objetivo (attention, MLP o ambos) ni la arquitectura interna del modelo base. La relacion con el modelo base se declara explicitamente como `adapter`.

No hay informacion sobre el numero de pasos de entrenamiento, el dataset, la resolucion de los clips, la duracion de los videos de entrenamiento ni si se aplico algun metodo de regularizacion o aumento de datos. La unica innovacion operativa documentada es el uso de una palabra disparadora (`oralsint`) y la capacidad de control temporal por marcas de tiempo dentro del prompt (por ejemplo, `At 00:00.000`, `At 00:02.000`, `At 00:04.000`), junto con campos de prompt especificos del modelo base como `overall_soundscape` y `non_diegetic_music`.

## Capacidades

- Generacion de video texto-a-video condicionada por el LoRA, con el concepto activado mediante la palabra disparadora `oralsint`.
- Control temporal por marcas de tiempo en el prompt, permitiendo definir acciones en instantes concretos del clip.
- Soporte de descripcion de paisaje sonoro mediante el campo `overall_soundscape` del prompt.
- Generacion de clips cortos (los ejemplos de la model card cubren aproximadamente 4 segundos).
- Capacidad multilingue: no disponible.
- Tool calling, function calling, agentes y razonamiento multi-paso: no aplicable (modelo de generacion de video).
- Modo thinking, vision o audio como entrada: no disponible.

## Casos de uso

- Prototipado de video generativo en ComfyUI: el LoRA se coloca en `models/loras` y se carga sobre MiniMax H3 para producir clips de concepto con control temporal por marcas de tiempo, util para validar flujos de trabajo de generacion de video antes de invertir en entrenamiento propio.
- Pruebas de integracion de adaptadores LoRA en pipelines de texto-a-video: sirve como caso de prueba para verificar la carga correcta de safetensors de 591 MB, la resolucion de la palabra disparadora y el comportamiento de los campos de prompt extendidos (`overall_soundscape`, `non_diegetic_music`).
- Generacion en linea sin instalacion: la model card ofrece ejecucion directa en Civitai, adecuada para evaluar la calidad del adaptador sin montar infraestructura local.
- Investigacion sobre control temporal en prompts de video: los ejemplos con marcas de tiempo a 0, 2 y 4 segundos permiten estudiar como el modelo base responde a instrucciones de accion secuenciales.
- Estudio de licenciamiento y moderacion de contenido: el caso ilustra como un adaptador de nicho hereda las restricciones de uso aceptable del modelo base y como se etiqueta el contenido sensible (`not-for-all-audiences`).
- Benchmarking cualitativo de LoRA de concepto: comparar la fidelidad del concepto `oralsint` frente a otros adaptadores del mismo modelo base para evaluar la eficacia del entrenamiento con prompts de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador pesa 591 MB, pero el requisito dominante es el del modelo base MiniMax H3, cuyas dimensiones no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (cargando el archivo en `models/loras` sobre MiniMax H3) y generacion en linea en Civitai. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de generacion de video.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clean-POV-Blowjob-H3-LoRA | LoRA sobre MiniMax H3 (texto-a-video) | no disponible (adaptador de 591 MB) | no disponible | MiniMax H3 Community License | Hugging Face y Civitai |
| MiniMaxAI/MiniMax-H3 | Modelo base texto-a-video | no disponible | no disponible | MiniMax H3 Community License | Hugging Face |
| Otros LoRA de concepto sobre MiniMax H3 | Adaptadores | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido explicito para adultos: el modelo esta etiquetado como `not-for-all-audiences` y genera material sexualmente explicito. No es apto para entornos de produccion generalistas ni para usuarios menores de edad.
- Restricciones de licencia: la MiniMax H3 Community License Agreement prohibe cualquier contenido que involucre a menores y la impersonacion de personas reales sin consentimiento. El uso comercial esta sujeto a los terminos de dicha licencia, cuyo texto completo no se reproduce en la informacion disponible.
- Riesgo de alucinacion y artefactos: no hay evaluaciones publicadas sobre coherencia temporal, consistencia de identidad o calidad de movimiento; los ejemplos de la model card son generados por el autor y no constituyen una evaluacion independiente.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no disponible.
- Ausencia de metricas: sin benchmarks, sin numero de pasos de entrenamiento y sin descripcion del dataset, la reproducibilidad del adaptador no puede verificarse.
- Dependencia del modelo base: el adaptador no funciona de forma autonoma; requiere MiniMax H3 y la version H3 V1 compatible.
- Popularidad nula en el momento de la consulta: 0 descargas y 0 likes en Hugging Face, lo que implica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/borderlessint/Clean-POV-Blowjob-H3-LoRA
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Pagina de Civitai (ejecucion en linea y muestras explicitas): https://civitai.red/models/3059955
- Licencia: archivo `LICENSE` en el repositorio de Hugging Face
