# beileng/rewrite4-medium-dflash2

## Resumen

`rewrite4-medium-dflash2` es un modelo borrador (draft model) de decodificación especulativa para el modelo principal `rewrite4-medium`, un modelo de 27B parámetros densos especializado en la reescritura de novelas web chinas y entrenado a partir de `Qwen/Qwen3.8-27B`. Lo desarrolla el usuario de Hugging Face `beileng` y su función no es generar texto de forma autónoma, sino acelerar la inferencia del modelo principal mediante decodificación especulativa con un cabezal MTP (multi-token prediction) reentrenado.

El artefacto es pequeño: 1.924.404.480 parámetros en formato safetensors, con un repositorio de 3,8 GB. Se publica bajo licencia Apache 2.0 y está etiquetado únicamente para el idioma chino (`zh`). Su relevancia es acotada: es una pieza de infraestructura de inferencia dentro del ecosistema `rewrite4`, no un modelo de propósito general.

La propia model card reconoce que la mejora de rendimiento es modesta: en FP8 y temperatura 1.0 alcanza unos 64,3 tok/s en una sola petición frente a los 58,9 tok/s del MTP nativo con k=2 (un 9 % más), y empeora a 8 peticiones concurrentes (261,4 tok/s frente a 318,6 tok/s del MTP nativo). El autor recomienda usar el MTP integrado del modelo principal en despliegues de alta concurrencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo borrador de decodificación especulativa con cabezal MTP) |
| Parametros totales | 1.924.404.480 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para este borrador (el modelo principal recomienda IQ4_XS GGUF y FP8 W8A8) |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa asociado al modelo principal `rewrite4-medium`, que a su vez es un transformer denso de 27B parámetros construido sobre `Qwen/Qwen3.8-27B`. El borrador incorpora un cabezal MTP entrenado mediante destilación KL on-policy, según indica la model card del autor. La familia `rewrite4` emplea LoRA estratificado por módulo según el rango efectivo, ajustado sobre el conjunto de datos `v15` (publicado como `beileng/rewrite-v15`).

El modelo principal se entrena para una tarea muy concreta: recibir texto de novela generado por un LLM con marcas de probabilidad de "estilo AI" (`jevnovel3 0.8B`, con formato `【0.xxx】` o `【NA】`), producir una cadena de pensamiento de edición que diagnostica clichés, calcos de traducción y problemas de ritmo, y después generar una reescritura que preserve la trama y los personajes. La versión DFlash2 añade un borrador externo para acelerar ese proceso, aunque el propio autor señala que la ganancia es limitada.

## Capacidades

- Decodificación especulativa como borrador del modelo `rewrite4-medium`: acelera la generación del modelo principal en lugar de producir texto de forma independiente.
- Cabezal MTP reentrenado con destilación KL on-policy para proponer tokens candidatos.
- Soporte de decodificación con `min_p` en vLLM y llama.cpp (según la model card del modelo principal).
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento autónomo para este borrador.
- Ámbito lingüístico restringido al chino.

## Casos de uso

- Aceleración de inferencia en una sola petición: desplegar el borrador junto al modelo principal para obtener aproximadamente 64,3 tok/s en FP8 frente a 58,9 tok/s del MTP nativo, útil en entornos interactivos de baja concurrencia.
- Servicio de reescritura de novelas web con latencia moderada: en configuraciones de 4 peticiones concurrentes el borrador aporta un 12 % (203,6 tok/s frente a 181,7 tok/s del MTP nativo), adecuado para plataformas pequeñas de edición asistida.
- Investigación sobre decodificación especulativa: sirve como caso de estudio de un borrador externo con cabezal MTP destilado sobre un modelo denso de 27B.
- Pruebas comparativas de estrategias de aceleración: permite medir el rendimiento del borrador externo frente al MTP integrado en distintos niveles de concurrencia.
- Despliegue en local con llama.cpp: el borrador puede cargarse junto al modelo principal cuantizado (por ejemplo IQ4_XS) para experimentar con decodificación especulativa en hardware de consumo.
- Evaluación de pipelines de reescritura de ficción: integrado en la cadena `rewrite4` para procesar textos con marcas JEV y conservar etiquetas HTML o barras de estado del frontend.

## Benchmarks y rendimiento

La model card proporciona datos de throughput del borrador frente al MTP nativo del modelo principal, en FP8 y temperatura 1.0:

| Configuracion | Borrador DFlash2 | MTP nativo (k=2) | Diferencia |
|---|---:|---:|---:|
| 1 peticion (tok/s) | 64,3 | 58,9 | +9 % |
| 4 peticiones concurrentes (tok/s) | 203,6 | 181,7 (implícito) | +12 % |
| 8 peticiones concurrentes (tok/s) | 261,4 | 318,6 | -18 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para este borrador en la informacion disponible.

## Requisitos de hardware

- VRAM para el borrador: el repositorio ocupa 3,8 GB en safetensors, por lo que requiere al menos ese espacio adicional sobre el modelo principal.
- El modelo principal `rewrite4-medium` (27B denso) necesita, según la model card, unos 14,4 GB en IQ4_XS GGUF (cabe en 16 GB de VRAM) o FP8 W8A8 para 32-48 GB de VRAM.
- GPU recomendadas: no especificadas para el borrador; para el modelo principal, el autor cita 16 GB (IQ4_XS) y 32/48 GB (FP8).
- Cabe en GPU de consumo junto al modelo principal cuantizado, siempre que se disponga de VRAM suficiente para ambos.
- Opciones de despliegue: vLLM y llama.cpp (con soporte de `min_p`), según la model card del modelo principal.
- Throughput estimado: 64,3 tok/s a 1 petición, 203,6 tok/s a 4 concurrentes y 261,4 tok/s a 8 concurrentes en FP8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rewrite4-medium-dflash2` (este) | 1,92 B (borrador) | No disponible | 64,3 tok/s (1 petición, FP8) | Apache 2.0 | Hugging Face |
| MTP nativo de `rewrite4-medium` | Integrado en el modelo principal | No disponible | 58,9 tok/s (1 petición); 318,6 tok/s a 8 concurrentes | Apache 2.0 | Incluido en el modelo principal |
| `rewrite4-flash` (checkpoint temprano) | No disponible | No disponible | No disponible | No disponible | Hugging Face (colección del autor) |

No se dispone de datos de otros borradores de decodificación especulativa comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor califica la mejora de rendimiento como "一般般" (modesta) y desaconseja su uso en alta concurrencia, donde el MTP nativo rinde mejor.
- No es un modelo generativo autónomo: depende del modelo principal `rewrite4-medium` y no puede usarse de forma aislada para producir texto.
- Solo soporta chino; no se documenta multilingüismo.
- La model card advierte de que el modelo principal está orientado a contenido NSFW y a la reescritura de ficción; su uso debe respetar la legalidad vigente.
- El conjunto de datos `v15` es anterior a la mejora de anclaje de personas de `v16+`, lo que puede provocar confusión de referencias en escenas con múltiples personajes.
- La decodificación requiere parámetros específicos (`min_p` entre 0,06 y 0,08, `top_p=1.0`, `top_k=-1`, `repetition_penalty=1.0`); el uso de `top_p`, `top_k` o penalizaciones de repetición degrada la calidad del texto generado.
- Riesgo de alucinación y sesgos: no documentado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo hereda las limitaciones del modelo base `Qwen3.8-27B` y del corpus de novelas web con el que se entrenó.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite4-medium-dflash2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/beileng/rewrite-v15
- Colección `rewrite4-flash`: https://huggingface.co/collections/beileng/rewrite4-flash-6b1d6649badee1f4161b53bb
