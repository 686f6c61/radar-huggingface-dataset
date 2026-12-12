# Eluntra/commands

## Resumen

Eluntra commands es un modelo compacto de llamada a funciones (function calling) disenado para ejecutarse integramente en el dispositivo, desarrollado por Eluntra como componente del lanzador de Android del mismo nombre. Su tarea es acotada y concreta: convertir una frase corta escrita en el buscador del lanzador en una de cuatro llamadas predefinidas (`remind`, `add_note`, `switch_mode`, `schedule_mode`) o determinar que la frase no es un comando. Deriva del modelo base google/functiongemma-270m-it mediante un ajuste fino supervisado y se distribuye en formato LiteRT-LM con pesos int8.

La relevancia del modelo reside en su enfoque de privacidad y despliegue: toda la inferencia ocurre en el telefono, sin enviar las frases a ningun servidor, y el lanzador descarga el fichero una sola vez verificando su SHA-256. Con 270 millones de parametros y una cache KV de 1280 tokens, esta pensado para CPU movil, no para GPUs de centro de datos. Soporta ruso, kazajo e ingles.

Se trata de un modelo muy especializado y de nicho, no de un modelo de proposito general: su utilidad esta ligada al lanzador Eluntra y a su conjunto cerrado de funciones. La informacion publica disponible es limitada (sin pipeline declarado, sin benchmarks estandar y con cero descargas en el momento de la consulta), por lo que esta ficha refleja exclusivamente los datos de la model card y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de google/functiongemma-270m-it); detalles internos no disponibles |
| Parametros totales | 270M (segun el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Cache KV de 1280 tokens (segun la model card) |
| Tipos de cuantizacion | int8 (pesos del fichero distribuido) |
| Idiomas soportados | Ruso (ru), kazajo (kk), ingles (en) |
| Licencia | Gemma (Gemma Terms of Use y Gemma Prohibited Use Policy) |
| Formato de pesos | LiteRT-LM (`.litertlm`) |
| Tamano del fichero | 284 118 752 bytes (~0,3 GB) |
| Runtime | LiteRT-LM 0.20.1 sobre CPU |
| SHA-256 | `e7e0b91d314fc0aea5aaee1132d12c233292df036b89a95ee6779b157c1329c8` |

## Arquitectura y entrenamiento

El modelo parte de google/functiongemma-270m-it, un modelo Gemma de 270 millones de parametros orientado a function calling. El autor realizo un ajuste fino completo (full fine-tune) con la tabla de embeddings congelada, durante una sola epoca, sobre 4060 ejemplos generados sinteticamente. Posteriormente convirtio los pesos con litert-torch al formato LiteRT-LM en int8 para su ejecucion en CPU movil. No se detalla la composicion exacta del dataset generado ni si se aplicaron tecnicas de RLHF o DPO; la model card solo indica ajuste supervisado sobre ejemplos generados.

La innovacion principal no es arquitectonica sino de despliegue: el modelo se empaqueta como un artefacto LiteRT-LM verificado por hash que el lanzador descarga bajo demanda y ejecuta localmente, con una cache KV de 1280 tokens suficiente para frases cortas de busqueda. La evaluacion reportada por el autor sobre un conjunto reservado de 53 frases reales arroja 49/53 totalmente correctas (frente a 8/53 del modelo base) y la funcion correcta en 52/53 casos.

## Capacidades

- Clasificacion de intencion y function calling sobre un conjunto cerrado de cuatro funciones: `remind`, `add_note`, `switch_mode` y `schedule_mode`.
- Deteccion de frases que no constituyen un comando (respuesta de rechazo).
- Procesamiento multilingue de frases cortas en ruso, kazajo e ingles.
- Inferencia totalmente local en el dispositivo, sin llamadas a red.
- Ejecucion en CPU mediante LiteRT-LM 0.20.1.
- No se documentan capacidades de generacion libre, razonamiento multi-paso, agentes, vision ni audio.

## Casos de uso

- Creacion de recordatorios desde el buscador del lanzador: el usuario escribe una frase como "recuerdame llamar al medico" y el modelo la mapea a la llamada `remind` con los argumentos correspondientes, ejecutandose en el telefono sin enviar texto a ningun servidor.
- Toma rapida de notas: frases cortas se transforman en llamadas `add_note`, aprovechando la latencia baja de un modelo de 270M en CPU para una experiencia casi instantanea.
- Cambio de modo del dispositivo por voz o texto: el modelo resuelve `switch_mode` para alternar perfiles del telefono (por ejemplo, silencio o trabajo) a partir de una frase breve.
- Programacion de modos: la funcion `schedule_mode` permite al lanzador activar un modo en un momento futuro a partir de una instruccion en lenguaje natural.
- Desambiguacion de comandos frente a busquedas: el modelo distingue cuando una frase es un comando y cuando es una busqueda normal, evitando acciones erroneas en el lanzador.
- Despliegue en dispositivos de gama baja y sin conectividad: al requerir solo CPU y ~0,3 GB de almacenamiento, es adecuado para telefonos modestos y escenarios sin red, manteniendo la privacidad de las frases del usuario.
- Integracion en el lanzador Eluntra: el modelo se descarga bajo demanda desde los ajustes y se verifica por SHA-256, lo que facilita su distribucion controlada dentro de la aplicacion.

## Benchmarks y rendimiento

| Evaluacion | Eluntra commands | Modelo base (functiongemma-270m-it) |
|---|---|---|
| Frases totalmente correctas (conjunto reservado de 53 frases reales) | 49/53 | 8/53 |
| Funcion correcta identificada | 52/53 | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU movil (Android); el modelo esta empaquetado para LiteRT-LM 0.20.1 y no requiere GPU.
- Almacenamiento: aproximadamente 0,3 GB para el fichero `.litertlm`.
- Memoria: no se especifica el consumo de RAM; con 270M parametros en int8 y una cache KV de 1280 tokens, el requisito es modesto, aunque el dato exacto no esta disponible.
- No esta pensado para A100, H100 ni RTX 4090; su destino es el telefono.
- Opciones de despliegue: runtime LiteRT-LM (no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| Eluntra commands | 270M | Cache KV 1280 tokens | ru, kk, en | Gemma | LiteRT-LM (int8) | Function calling cerrado en dispositivo |
| google/functiongemma-270m-it | 270M | No disponible | No disponible | Gemma | No disponible | Function calling general (modelo base) |
| Modelos de function calling de mayor tamano | No disponible | No disponible | No disponible | No disponible | No disponible | Function calling general |

La comparacion mas directa es con su modelo base, sobre el que mejora de forma marcada en el conjunto reservado (49/53 frente a 8/53). No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito muy restringido: solo reconoce cuatro funciones y la ausencia de comando; no es un modelo de proposito general.
- Entrenado sobre 4060 ejemplos generados sinteticamente, lo que puede limitar la cobertura de formulaciones reales no vistas.
- Evaluacion basada en un conjunto reservado pequeno (53 frases), por lo que las cifras de acierto tienen alta varianza.
- Idiomas limitados a ruso, kazajo e ingles; no se documenta soporte de castellano.
- Riesgo de clasificacion erronea de comandos o de rechazo indebido; en produccion conviene validar argumentos antes de ejecutar acciones.
- No se documentan sesgos especificos, pero al derivar de Gemma puede heredar sesgos del modelo base.
- Licencia Gemma: el uso comercial esta sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; es necesario revisarlos antes de integrarlo en productos.
- Dependencia del runtime LiteRT-LM 0.20.1 y del ecosistema del lanzador Eluntra; no se documenta portabilidad a otros runtimes.
- Sin descargas ni likes en el momento de la consulta, lo que implica poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eluntra/commands
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
