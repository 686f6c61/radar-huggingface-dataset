# junmo-k/GLM-5.3-Flash-UNCENSORED-JK-oQ3.5h

## Resumen

GLM-5.3-Flash-UNCENSORED-JK-oQ3.5h es una cuantizacion de precision mixta del modelo multimodal GLM-5.3-Flash en su variante "uncensored/abliterated" (sin rechazos por alineacion), publicada por el usuario junmo-k. Parte de dealignai/GLM-5.3-Flash-UNCENSORED-FP8 (revision `d5822b06`), que a su vez es una version sin censura a nivel de pesos de zai-org/GLM-5.3-Flash. Esta ficha concreta re-codifica los expertos MoE en formato trellis `oQh` de oMLX, reduciendo el peso en disco a 143,9 GiB frente a los 158,2 GiB de la variante JK v4.

El modelo conserva la arquitectura `glm5_next` del original: atencion hibrida (lineal y MLA dispersa), hyper-connections, indice DSA y cabeza MTP para decodificacion especulativa, ademas de torre de vision. El objetivo es ejecutar un modelo MoE de gran tamano en Apple Silicon con memoria unificada, manteniendo la calidad del checkpoint de referencia con una mejora medida del 1,40 % en NLL retenido y alrededor de un 4 % mas de velocidad de decodificacion.

Su relevancia es acotada pero clara: es un ejemplo de cuantizacion avanzada (trellis oQh con busqueda guiada por matrices de Gram) aplicada a un MoE multimodal, y permite estudiar el equilibrio entre compresion, calidad y velocidad en hardware Apple. No es un modelo de proposito general para produccion en GPU NVIDIA, ya que requiere oMLX con soporte de formato oQh 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido `glm5_next`: atencion lineal + MLA dispersa, hyper-connections, indice DSA, cabeza MTP |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han probado prompts de 95K tokens) |
| Tipos de cuantizacion | Trellis oQh (`t3p5`, `t4`, `t6`) en expertos MoE; afin 3/4/6/8 bits en atencion, MLPs densos, `lm_head`, embeddings e indice DSA; BF16 en torre de vision y `eh_proj` de MTP |
| Idiomas soportados | en, ko, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria MLX, formato oQh 2 de oMLX) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `glm5_next` de GLM-5.3-Flash: un transformer con mezcla de expertos (MoE) de 42 capas MoE, atencion hibrida que combina atencion lineal con MLA dispersa, hyper-connections, un indice DSA (indexador disperso de atencion) y una cabeza MTP (multi-token prediction) que actua como borrador para decodificacion especulativa. Incluye torre de vision, por lo que el pipeline es `image-text-to-text`.

Esta variante concreta no se ha entrenado desde cero: es una cuantizacion. Los pesos de los expertos se decodifican directamente desde la fuente FP8 (no desde JK v4) y se buscan codigos trellis por experto usando la matriz de Gram de las entradas realmente enrutadas a ese experto. Esas entradas provienen de las ventanas de calibracion GPTQ de JK v4 (1.024 ventanas x 512 tokens), propagadas capa por capa para que cada capa vea la distribucion producida por las capas cuantizadas superiores. `down_proj` usa la Gram de la salida SwiGLU calculada a partir de `gate_proj`/`up_proj` fuente. Los expertos compartidos usan la Gram de todos los tokens que entran en el bloque MoE. Solo entran estadisticas de segundo orden agregadas; no se almacena texto en los pesos. Todo lo que queda fuera de los expertos MoE es identico byte a byte a JK v4, incluida la vision y la cabeza MTP.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, coreano y chino.
- Entrada de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento y generacion de codigo (la evaluacion de NLL muestra mejoras notables en codigo).
- Formato JSON y tareas estructuradas (aunque con ligero empeoramiento frente a JK v4).
- Decodificacion especulativa mediante cabeza MTP, con aceptacion de borrador del 78,5 %.
- Modo thinking controlable mediante la plantilla de chat (con etiquetas think), con `clear_thinking` configurable.
- Variante "uncensored/abliterated": pesos modificados para eliminar rechazos de contenido.
- No se confirma soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Inferencia local en Apple Silicon de gran memoria: el modelo esta pensado para ejecutarse con oMLX en equipos como un M5 Ultra de 256 GB, con un pico de memoria MLX medido de 141,6 GiB. Es adecuado para quien quiera un MoE grande sin GPU NVIDIA.
- Investigacion sobre cuantizacion trellis: permite comparar directamente JK oQ3.5h frente a JK v4 en NLL retenido y velocidad, con intervalos bootstrap publicados, para estudiar el impacto de oQh en calidad.
- Evaluacion de modelos sin alineacion: al ser una variante abliterated, sirve para estudiar sesgos, seguridad y comportamiento de modelos sin rechazos en entornos de investigacion controlados.
- Procesamiento multimodal de documentos en ingles, coreano o chino: la torre de vision permite extraer y razonar sobre contenido de imagenes junto con texto, con contexto largo (se han probado prompts de 95K tokens).
- Generacion de codigo asistida en local: la mejora de NLL en codigo (-3,516 %) sugiere buen comportamiento en tareas de codigo conocidas, util para autocompletado o revision en un entorno de desarrollo personal.
- Servidor local con decodificacion especulativa: con MTP activo y `omlx serve` se alcanzan 93,1 tok/s en contexto corto y 103 tok/s con prompt de 95K, adecuado para uso interactivo en una sola maquina.
- Analisis de JSON y datos estructurados: aunque el NLL en JSON empeora ligeramente (+0,166 %), sigue siendo funcional para extraccion y transformacion de datos en los idiomas soportados.

## Benchmarks y rendimiento

Los datos publicados son de NLL retenido (110.592 tokens objetivo: codigo, JSON y coreano) y mediciones de servidor, no de benchmarks estandar como MMLU o HumanEval.

| Metrica | Resultado |
|---|---|
| NLL retenido agregado vs JK v4 | -1,396 % (limite superior unilateral 95 %: -1,002 %) |
| NLL en codigo | -3,516 % (limite superior: -2,569 %) |
| NLL en JSON | +0,166 % (limite superior: +0,356 %) |
| NLL en coreano | -0,413 % (limite superior: +0,094 %) |
| Cohorte mas reciente (todos los bundles) | -2,079 % (limite superior: -1,484 %) |
| Decodificacion, contexto corto (4 prompts x 512 tokens) | 93,1 tok/s frente a 89,8 tok/s de JK v4 (+3,7 %) |
| Decodificacion, prompt de 95K tokens | 103,3 / 103,0 tok/s frente a 80,4 / 95,0 tok/s de JK v4 |
| Prefill, prompt de 95K tokens | 2.231 / 2.336 tok/s frente a 2.176 / 2.271 tok/s de JK v4 |
| Aceptacion de borrador MTP | 78,5 % frente a 76,7 % de JK v4 |
| Huella de proceso (actual / pico) | 146 / 151 GB frente a 160 / 164 GB de JK v4 |
| Pico de memoria MLX en evaluacion | 141,6 GiB frente a 154,9 GiB de JK v4 |
| Comprobaciones funcionales (3 codigo, 3 JSON, 3 coreano) | 9/9 en ambos checkpoints |
| Fugas de tokens especiales en 316 prompts | 1 acierto frente a 2 de JK v4 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: pico de memoria MLX medido de 141,6 GiB durante la evaluacion; huella de proceso de 146 GB actual y 151 GB pico en servidor. El repo ocupa 154,5 GB y el checkpoint 143,9 GiB en disco.
- Hardware probado: Apple Silicon M5 Ultra con 256 GB de memoria unificada.
- No cabe en GPUs de consumo (RTX 4090, etc.) ni en A100/H100 de 80 GB sin un esquema de descarga en disco distinto del probado.
- Despliegue: requiere oMLX con soporte de formato oQh 2 (probado en main `cfb5c536`, version 0.8.6rc2, con MLX 0.32.5; tambien carga en `ac72c2f8`, version 0.8.7). Las versiones anteriores de oMLX no pueden cargar el checkpoint.
- No se ha verificado soporte en `mlx-lm` ni `mlx-vlm` estandar, ni en vLLM, llama.cpp, Ollama o TGI.
- Rendimiento: 93,1 tok/s de decodificacion en contexto corto y 103 tok/s con prompt de 95K; prefill de 2.231-2.336 tok/s con 95K tokens; MTP activo con 78,5 % de aceptacion.

## Comparativa con modelos similares

| Modelo | Formato / cuantizacion | Tamano en disco | NLL vs JK v4 | Decodificacion (corto) | Licencia |
|---|---|---|---|---|---|
| JK oQ3.5h (este) | Trellis oQh (`t3p5`/`t4`/`t6`) | 143,9 GiB | -1,396 % | 93,1 tok/s | MIT |
| JK v4 (oQ3.5e) | Afin 3/4/6/8 bits | 158,2 GiB | referencia | 89,8 tok/s | MIT (heredada) |
| dealignai/GLM-5.3-Flash-UNCENSORED-FP8 | FP8 | no disponible | no disponible | no disponible | no disponible |
| zai-org/GLM-5.3-Flash | Original (BF16/FP8) | no disponible | no disponible | no disponible | no disponible |

La comparativa directa solo esta disponible frente a JK v4, del que este modelo es una re-codificacion de expertos. Frente al modelo base sin censura y al original de Z.AI no hay datos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere oMLX con soporte de formato oQh 2; no funciona en versiones anteriores ni se ha verificado en `mlx-lm`/`mlx-vlm` estandar. Esto limita fuertemente su portabilidad.
- Solo se ha probado en Apple Silicon (M5 Ultra, 256 GB); no hay evidencia de funcionamiento en GPU NVIDIA.
- El modelo es una variante "uncensored/abliterated": los pesos estan modificados para eliminar rechazos, lo que implica riesgos de contenido inapropiado o danino y responsabilidad del operador.
- La mejora en codigo se debe en gran parte a archivos de la biblioteca estandar de CPython probablemente presentes en el pretraining, por lo que mide recuerdo mas que capacidad general de programacion.
- El rendimiento en JSON empeora ligeramente (+0,166 % de NLL) y el coreano es mixto.
- Solo soporta ingles, coreano y chino; no hay datos sobre otros idiomas.
- La longitud de contexto no esta especificada; las pruebas llegan a 95K tokens pero no se declara el maximo.
- El recuento de parametros no esta verificado y no se debe inferir tamano de pesos ni VRAM a partir de el.
- La licencia MIT se hereda de la cadena de modelos base; conviene revisar las condiciones de los modelos originales de Z.AI y dealignai antes de uso comercial.
- No esta afiliado a Z.AI ni a dealignai.
- Las mediciones de servidor provienen de una sola sesion, no de un benchmark prolongado; las proporciones por prompt oscilaron entre 0,96 y 1,10.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/junmo-k/GLM-5.3-Flash-UNCENSORED-JK-oQ3.5h
- Modelo base (FP8 sin censura): https://huggingface.co/dealignai/GLM-5.3-Flash-UNCENSORED-FP8
- Modelo original de Z.AI: https://huggingface.co/zai-org/GLM-5.3-Flash
- Variante JK v4 (oQ3.5e): https://huggingface.co/junmo-k/GLM-5.3-Flash-UNCENSORED-JK-oQ3.5e
- Repositorio oMLX: https://github.com/jundot/omlx
