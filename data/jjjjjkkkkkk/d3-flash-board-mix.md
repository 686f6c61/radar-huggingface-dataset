# jjjjjkkkkkk/d3-flash-board-mix

## Resumen

D3-Flash-Board-Mix es un adaptador LoRA publicado por el usuario jjjjjkkkkkk sobre el modelo base `vllm-sr/d3-flash`. No es un modelo generativo de texto al uso: se presenta como un modelo de decision multimodal (vision decision model) que, a partir de una imagen y un prompt estructurado con opciones, produce probabilidades de eleccion mediante una cabeza de scoring entrenada por separado y leida en el ultimo token del prompt.

El repositorio, de solo 0,1 GB, no contiene los pesos base (se descargan de la revision fijada `67e03e1bc157961c582ee7c6a35d9b15fada3dec`), sino el adaptador LoRA (rango 16, alpha 32), la cabeza de scoring, los motores de inferencia y un subconjunto del entorno de evaluacion de la Decision Index. La documentacion declara un resultado de 71,74770295 en el indice publico de vision sobre 12.210 peticiones, todas completadas correctamente.

Su relevancia ahora es acotada pero concreta: es un ejemplo reciente (creado el 25 de diciembre de 2026) de adaptacion PEFT con empaquetado reproducible, con hashes de pesos, revision fijada del modelo base y limites de resolucion y tokens explicitados. Las descargas (34) y los likes (0) indican que se trata de un artefacto poco difundido, sin licencia declarada y con ambiguedades importantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre el modelo base `vllm-sr/d3-flash` (transformer con capas de atencion completa no causal en el modo de lectura); cabeza de scoring separada que lee el ultimo token del prompt |
| Parametros totales | No disponible (depende del modelo base; el adaptador usa rango 16 y alpha 32) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | Maximo de 32.768 tokens por peticion (limite de peticion declarado); longitud maxima del modelo base no disponible |
| Tipos de cuantizacion | No disponible; la evaluacion usa BF16 con atencion SDPA |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | No disponible para el adaptador; el modelo base incluye `LICENSE.base`, y las licencias de Swift y Decision Index se incluyen en sus directorios `vendor/`; los datos de entrenamiento y pesos derivados no tienen detalles |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) junto con la cabeza de scoring en JSON |

## Arquitectura y entrenamiento

El modelo extiende `vllm-sr/d3-flash` mediante un adaptador LoRA de rango 16 y alpha 32, entrenado conjuntamente en un esquema de decision: no se genera texto libre, sino que se leen probabilidades sobre las opciones del prompt. Para ello se usa la plantilla nativa de D3 (template nativo), capas de atencion completa no causal y una cabeza de scoring que consume el ultimo token del prompt. Las probabilidades de eleccion se calculan con los ajustes de temperatura definidos en `scoring_head.json`.

En inferencia se especifica precision BF16 con atencion SDPA. Las imagenes se procesan a resolucion nativa con un tope de 1.638.400 pixeles por imagen (maximo medido en la evaluacion de 1.638.400 pixeles y 3.200 tokens de imagen por peticion). Ademas, las peticiones se limitan a 4 imagenes y 32.768 tokens; las que exceden esos limites devuelven `unsupported`. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El repositorio excluye explicitamente las funciones de perdida, los entrenadores y el preprocesado de datos de entrenamiento de esta publicacion centrada en la inferencia.

## Capacidades

- Decision multimodal sobre imagen: dado un prompt con opciones y una o varias imagenes, devuelve probabilidades de eleccion por opcion.
- Modelo de scoring de opciones: la cabeza lee el ultimo token del prompt y aplica las temperaturas de `scoring_head.json` para producir la distribucion de probabilidad.
- Soporte de entrada multipagina: admite hasta 4 imagenes por peticion, con resolucion nativa hasta 1.638.400 pixeles por imagen.
- Ventana de hasta 32.768 tokens por peticion, penalizada en los 3.200 tokens de imagen por solicitud.
- Capacidad multilingue limitada al ingles y al chino.
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, tool calling, function calling, agentes ni modo de razonamiento ampliado.

## Casos de uso

- Clasificacion y seleccion de opciones sobre capturas o paneles de control: el modelo se usa como evaluador que recibe una captura y un conjunto de alternativas (por ejemplo, que elemento de la interfaz corresponde a un estado), y devuelve la distribucion de probabilidad sobre cada opcion.
- Evaluacion de modelos de vision en el pipeline de Decision Index: se despliega con el comando abitual de la Decision Index y se obtienen las probabilidades por opcion con los ajustes de temperatura del fichero de scoring, sin escribirlo como generador de texto.
- Filtrado previo en el control de calidad de imagenes: con el limite de 1.638.400 pixeles y 4 imagenes por peticion, sirve para confirmar criterios visuales explicitos en los que la decision se reduce a elegir entre opciones enumeradas.
- Sistemas de soporte a la decision en catálogo o inventario: cada peticion agrupa hasta 4 imagenes de producto en resolucion nativa, y el modelo puntua la opcion correcta frente a distractores.
- Investigacion comparativa de adaptadores en la Decision Index: el paquete incluye los motores de inferencia, las dependencias fijadas y los manifiestos de hashes, lo que permite reproducir la puntuacion publica de 71,74770295.
- Despliegue en lotes sobre GPU de centro de datos: la evaluacion oficial usa 8 GPU NVIDIA H20 con una réplica por GPU y una petición simultanea, suficiente para procesar 12.210 peticiones con cero fallos en una tanda completa.
- Laboratorio de PEFT: el adaptador de rango 16 y alpha 32 sirve como estudio de caso reproducible para investigar modos de lectura de la ultima posicion (last-token readout) en modelos de vision.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Public vision index | 71,74770295 |
| Peticiones | 12.210 |
| Peticiones correctas | 12.210 |
| Peticiones ausentes | 0 |
| Completo | true |
| Maximo de pixeles de imagen medidos | 1.638.400 |
| Maximo de tokens de imagen por peticion | 3.200 |

| Dato | Valor |
|---|---|
| Hardware de evaluacion | 8 GPU NVIDIA H20 (una réplica por GPU, una petición simultanea) |
| Commit de Decision Index | `25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d` |
| Evaluacion privada y latencia de cualificacion | Pendiente de valorar por los mantenedores del leaderboard (medicion prevista en una sola RTX PRO 6000) |
| Suites publicas de texto (MMLU, HumanEval, GSM8K) | No publicado |

## Requisitos de hardware

- La evaluacion oficial se realizo en 8 GPU NVIDIA H20, con una réplica del modelo por GPU y una petición simultanea; esto corresponde a la capacidad medida, no a un minimo necesario.
- La medicion prevista en una sola RTX PRO 6000 sugiere expectativa de ejecucion en GPU profesional de centro de datos de tarjeta unica.
- No hay datos de VRAM necesarios en la informacion disponible; los pesos de este repositorio son de 0,1 GB (adaptador y cabeza), pero la inferencia exige cargar el modelo base `vllm-sr/d3-flash`.
- Despliegue: existen motores de inferencia incluidos y dependencias fijadas en `requirements-resolved.txt`; el empaquetado es compatible con el formato PEFT. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se conoce el limite de recursos por peticion (4 imagenes, 32.768 tokens, 1.638.400 pixeles por imagen).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| D3-Flash-Board-Mix (`jjjjjkkkkkk`) | Adaptador LoRA rango 16 sobre `vllm-sr/d3-flash` | Max. 32.768 tokens por peticion | Indice publico de vision: 71,74770295 (12.210/12.210 peticiones) | No disponible para el adaptador; base con `LICENSE.base` | Hugging Face: 34 descargas, 0 likes |
| `vllm-sr/d3-flash` (modelo base) | No disponible | No disponible | No disponible (es la referencia sobre la que puntua el adaptador) | Incluida como `LICENSE.base` | Referencia en Hugging Face |
| Otros adaptadores PEFT sobre modelos de vision | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no declarada en la model card ni en los metadatos de Hugging Face: sin `LICENSE.base` revisada ni aclaracion sobre los derechos de los pesos derivados y de los datos de entrenamiento, no es posible confirmar el uso comercial.
- No es un modelo generativo: produce probabilidades de eleccion sobre opciones; usarlo para peticiones abiertas conlleva que la cabecera de scoring solo devuelve una distribucion sobre las opciones suministradas, y las peticiones por encima de 4 imagenes o 32.768 tokens devuelven `unsupported`.
- Ambiguedad en la documentacion: la card menciona capas de atencion completa no causal, mientras que los metadatos del repositorio incluyen la etiqueta `safetensors`, `vision`, `decision-index` y `lora`, pero no describen la arquitectura del modelo base.
- Limitacion de idioma: solo ingles y chino, sin soporte declarado de castellano ni otros idiomas.
- Riesgo de alucinacion: no evaluable directamente, al ser un modelo de seleccion de opciones; la salida es una probabilidad y debe interpretarse con umbrales.
- Sesgos: no se publica informacion sobre la composicion del dataset de entrenamiento ni de la cabeza de scoring, por lo que no es posible evaluar sesgos por dominio, origen o tipo de imagen.
- Evaluacion incompleta: solo se publica el indice publico de vision; no hay suites de texto ni evaluacion privada, y la latencia en RTX PRO 6000 esta pendiente de valorar por los mantenedores del leaderboard.
- Empaquetado: el repositorio contiene un subconjunto de solo inferencia del runtime Swift personalizado y del toolkit de Decision Index; los checks de empaquetado de la publicacion son separados de la ejecucion completa de la evaluacion.
- Reproducibilidad: exige la revision fijada del base (`67e03e1bc157961c582ee7c6a35d9b15fada3dec`) y las dependencias de `requirements-resolved.txt`; el SHA de Decision Index debe ser el indicado para obtener los mismos resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jjjjjkkkkkk/d3-flash-board-mix
- Modelo base: https://huggingface.co/vllm-sr/d3-flash
- Resultados completos y registros de entorno (dataset): https://huggingface.co/datasets/jjjjjkkkkkk/d3-flash-board-mix-vision-results/tree/4750bbf61cb710cb7f70486cb86f0181dddcc1a4/runs/d3-flash-board-mix-50089-official
- Puntuaciones publicas oficiales: https://huggingface.co/datasets/jjjjjkkkkkk/d3-flash-board-mix-vision-results/blob/4750bbf61cb710cb7f70486cb86f0181dddcc1a4/runs/d3-flash-board-mix-50089-official/vision-scores.json
- Reproduccion (REPRODUCE.md): https://huggingface.co/jjjjjkkkkkk/d3-flash-board-mix/blob/main/REPRODUCE.md
- Alcance de inferencia (INFERENCE-SCOPE.md): https://huggingface.co/jjjjjkkkkkk/d3-flash-board-mix/blob/main/INFERENCE-SCOPE.md
