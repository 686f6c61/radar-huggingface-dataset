# lyric0126/SpecAct-Speculation-Router

## Resumen

SpecAct-Speculation-Router es un adaptador LoRA publicado por el usuario lyric0126 sobre el modelo base Qwen/Qwen3-VL-2B-Instruct, un modelo vision-language de 2.000 millones de parametros desarrollado por Alibaba Qwen. El adaptador no es un modelo generativo autonomo, sino un componente de enrutamiento binario dentro del pipeline SpecAct: emite una de dos etiquetas (envio de la propuesta a verificacion por el modelo objetivo, o derivacion al Action Router) para decidir el curso de una especulacion en un sistema de decodificacion o actuacion especulativa.

El repositorio contiene unicamente los pesos del adaptador (1.255.367.080 bytes, aproximadamente 1,3 GB) en formato safetensors junto con los ficheros de tokenizer, processor y configuracion PEFT necesarios para cargarlo. La licencia es Apache 2.0 y la relacion con el modelo base es de tipo adapter, por lo que requiere descargar y cargar Qwen3-VL-2B-Instruct para funcionar.

Su relevancia es acotada y experimental: se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card detallada ni benchmarks publicados. Resulta de interes para quienes replican el pipeline SpecAct y necesitan el enrutador de especulacion exacto, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer vision-language (Qwen3-VL-2B-Instruct) |
| Parametros totales | No disponible (pesos del adaptador: 1.255.367.080 bytes, ~1,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) con configuracion PEFT |

## Arquitectura y entrenamiento

El adaptador se implementa como LoRA (Low-Rank Adaptation) sobre Qwen3-VL-2B-Instruct, un transformer vision-language de la familia Qwen3. La model card no especifica el rango, alpha ni los modulos objetivo del adaptador, ni detalla el dataset de entrenamiento, el numero de tokens vistos o si se aplico RLHF o DPO. Tampoco se documenta el proceso de generacion de las etiquetas de enrutamiento.

La innovacion funcional es el enrutamiento binario de especulacion: el adaptador clasifica una propuesta con un umbral de 0,5 y emite una de dos etiquetas (una para enviar la propuesta a verificacion por el modelo objetivo y otra para derivar al Action Router). El sistema completo depende de los lanzadores de inferencia del repositorio SpecAct y de que el fichero de pesos se coloque en la ruta adapter_model.safetensors; los hashes SHA-256 se distribuyen en el fichero SHA256SUMS.

## Capacidades

- Clasificacion binaria de enrutamiento de especulacion con umbral fijo de 0,5.
- Emision de etiquetas de control para el pipeline SpecAct (envio a verificacion objetivo o derivacion al Action Router).
- Carga como adaptador PEFT sobre Qwen3-VL-2B-Instruct, heredando la modalidad vision-language del modelo base.
- Integracion con los lanzadores de inferencia del repositorio SpecAct.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni multilingues propias del adaptador.
- No se documenta modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Replicacion de experimentos SpecAct: cargar el adaptador como STAGE1_ADAPTER en el repositorio de inferencia para reproducir el enrutamiento de especulacion publicado por el autor.
- Investigacion sobre decodificacion especulativa: usar el enrutador como componente de decision para estudiar cuando una propuesta merece verificacion frente a derivacion.
- Evaluacion de adaptadores LoRA sobre modelos vision-language: emplear el artefacto como caso de estudio de adaptadores de enrutamiento de bajo rango sobre Qwen3-VL-2B.
- Integracion en pipelines de agentes experimentales: conectar la salida binaria del enrutador al Action Router para orquestar el flujo de acciones en prototipos de investigacion.
- Auditoria de artefactos PEFT: verificar la integridad de los pesos mediante los hashes SHA-256 de SHA256SUMS antes de desplegar el adaptador en entornos controlados.
- Docencia y formacion: ilustrar el diseno de adaptadores LoRA con proposito de clasificacion y su acoplamiento a un modelo base multimodal en un entorno reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; como referencia, el adaptador pesa ~1,3 GB y requiere cargar ademas Qwen3-VL-2B-Instruct, cuyo consumo depende de la precision y cuantizacion elegidas.
- GPU recomendadas: no especificadas por el autor; el modelo base de 2B es compatible con GPUs de consumo, aunque no se confirma en la documentacion.
- Compatibilidad con GPU de consumo: probable por el tamano del modelo base, sin confirmacion oficial.
- Opciones de despliegue: los lanzadores de inferencia del repositorio SpecAct; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SpecAct-Speculation-Router | Adaptador LoRA (~1,3 GB) sobre Qwen3-VL-2B | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Enrutador binario para pipeline SpecAct |
| Qwen3-VL-2B-Instruct | 2B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (modelo base) | Modelo vision-language de proposito general |
| Otros adaptadores LoRA de enrutamiento | Variable | Variable | Variable | Variable | No se dispone de comparables directos documentados |

No se dispone de modelos comparables directos con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: solo emite etiquetas de enrutamiento binario y depende del pipeline SpecAct para tener sentido.
- Requiere el modelo base Qwen3-VL-2B-Instruct y los lanzadores del repositorio SpecAct; no funciona de forma autonoma.
- Ausencia total de benchmarks, evaluaciones y documentacion de entrenamiento, lo que impide estimar su calidad o su comportamiento fuera del pipeline previsto.
- Cero descargas y cero likes en el momento de la consulta: artefacto sin validacion por parte de la comunidad.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma del adaptador; deben evaluarse sobre el modelo base.
- El umbral binario de 0,5 es fijo y no se documenta su calibracion.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y de evaluacion desaconseja su uso en produccion sin validacion propia.
- Verificar la integridad de los pesos con SHA256SUMS antes de cualquier despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/lyric0126/SpecAct-Speculation-Router
- Repositorio de inferencia SpecAct: https://github.com/lyric0126/SpecAct
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
