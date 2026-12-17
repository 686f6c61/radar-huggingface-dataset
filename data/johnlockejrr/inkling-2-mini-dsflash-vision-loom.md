# johnlockejrr/Inkling-2-Mini-DSFlash-vision-loom

## Resumen

Inkling-2-Mini-DSFlash-vision-loom es un paquete de inferencia multimodal publicado por el usuario johnlockejrr para el runtime hrx-loom (version 0.3.0), orientado a GPUs AMD Strix Halo. No es un modelo entrenado desde cero: empaqueta los pesos cuantizados de Jackrong/Inkling-2-Mini-DSFlash (un finetune con razonamiento en cadena, o CoT/DSFlash) en cuantizacion UD-Q4_K_XL, junto con el proyector multimodal `mmproj-F16.gguf` que aporta capacidad de vision.

El paquete incorpora decodificacion especulativa mediante un drafter (etiqueta `dflash`), una ruta de imagen implementada en inkling2v (ViT con token CLS, alineamiento por padding, fusion de parches 2x2 compatible con llama.cpp y proyector GELU-ERF) y un formato de chat con bloques `<|content_image|>` por parte e inyeccion de esfuerzo de razonamiento. Su relevancia es practica: permite servir un modelo multimodal con decodificacion especulativa en hardware AMD integrado con un rendimiento medido muy superior al de llama.cpp en el mismo equipo (hasta 2x en decodificacion y casi 10x en prefill).

El repositorio tiene un tamano declarado de 0.0 GB, 455 descargas y 1 like en el momento de la consulta, y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con ruta de vision: ViT con token CLS, alineamiento por padding, fusion de parches 2x2 (compatible con `build_patch_merge_permute` de llama.cpp) y proyector GELU-ERF; decodificacion especulativa con drafter (dflash) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la ficha; la comparativa de rendimiento usa `-c 32768` en llama.cpp (32768 tokens) |
| Tipos de cuantizacion | UD-Q4_K_XL (pesos de texto); proyector `mmproj-F16.gguf` en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (pesos de texto cuantizados y `mmproj-F16.gguf`), empaquetado para el runtime loom (`model.json`) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base Jackrong/Inkling-2-Mini-DSFlash, un finetune con razonamiento en cadena (CoT) y decodificacion especulativa (DSFlash). Sobre ese base, este paquete anade una torre de vision (inkling2v) que procesa imagenes mediante un ViT con token CLS, alineamiento por padding y fusion de parches 2x2 con la permutacion compatible con llama.cpp, seguida de un proyector GELU-ERF que mapea las representaciones visuales al espacio del modelo de lenguaje.

El formato de chat sigue la convencion de Inkling: bloques `<|content_image|>` por cada parte del mensaje e inyeccion de esfuerzo de razonamiento (thinking-effort). La decodificacion especulativa se apoya en un drafter incluido en el paquete. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el finetune empleo RLHF o DPO; el autor no detalla esos datos en la model card.

## Capacidades

- Generacion de texto con razonamiento en cadena (CoT) y control del esfuerzo de razonamiento mediante inyeccion de thinking-effort.
- Comprension de imagenes: la ruta de vision permite responder a entradas visuales; la prueba de humo del autor muestra identificacion correcta de colores solidos (rojo, verde y azul).
- Conversacion multimodal con imagen y texto por partes, usando bloques `<|content_image|>`.
- Decodificacion especulativa integrada (dflash) para acelerar la generacion.
- Servicio compatible con la API OpenAI (`POST /v1/chat/completions` con partes `image_url`) a traves de `loom-serve`.
- No se documenta soporte de tool calling, agentes, audio ni capacidades multilingues especificas.

## Casos de uso

- Servicio local de chat multimodal en Strix Halo: el paquete esta optimizado para hrx-loom 0.3.0 con backend `amdgpu://`, ofreciendo 48.9 tok/s de decodificacion frente a 24.9 de llama.cpp en el mismo equipo, lo que lo hace adecuado para asistentes interactivos en hardware AMD integrado.
- Procesamiento por lotes de imagenes con descripciones o preguntas: el prefill medido (2180.8 frente a 228.7 de llama.cpp) reduce drasticamente el tiempo de procesamiento de cada imagen en cargas con muchas entradas visuales.
- Asistencia con razonamiento paso a paso: el modo CoT y la inyeccion de esfuerzo de razonamiento permiten ajustar la profundidad del analisis en tareas que requieren justificacion.
- Despliegue de bajo consumo en un unico equipo: el autor recomienda servir un unico servidor vinculado a GPU en Strix Halo y usar `--pool_backing=fixed`, lo que encaja en estaciones de trabajo individuales o laboratorios pequenos.
- Evaluacion comparativa de runtimes: el paquete incluye metricas frente a llama.cpp (decodificacion, agregado de 4 streams y prefill), por lo que sirve para medir el impacto de la decodificacion especulativa y del runtime loom en un mismo modelo.
- Integracion en aplicaciones con API compatible con OpenAI: al exponer `/v1/chat/completions` con partes `image_url`, puede conectarse a clientes existentes que ya hablan ese protocolo sin cambios en el cliente.
- Prototipado de pipelines multimodales con cuantizacion agresiva: UD-Q4_K_XL reduce el espacio de memoria frente a pesos sin cuantizar, util para validar ideas antes de escalar a hardware mayor.

## Benchmarks y rendimiento

El autor publica metricas comparativas en Strix Halo entre llama.cpp (FA desactivado, `-c 32768 -np 4 --kv-unified`, UD sin procesar) y Loom:

| Metrica | llama.cpp (Strix) | Loom |
|---|---:|---:|
| Decodificacion (omp) | 24.9 | 48.9 |
| Agregado 4 streams (omp) | 49.3 | 106.2 (c4_steady) / 99.3 (omp x4) |
| Prefill (omp) | 228.7 | 2180.8 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica prueba funcional reportada es una prueba de humo: texto `4` y colores solidos rojo, verde y azul identificados como `Red`, `green` y `Blue`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos de texto estan en UD-Q4_K_XL (aproximadamente 4 bits por peso) mas el proyector `mmproj-F16.gguf` en F16, y la comparativa usa una ventana de 32768 tokens.
- Hardware objetivo: GPU AMD Strix Halo con backend `amdgpu://` de hrx-loom.
- GPU recomendadas: Strix Halo (objetivo declarado); no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en equipos con GPU integrada AMD Strix Halo; no hay datos para tarjetas consumer NVIDIA.
- Opciones de despliegue: hrx-loom >= 0.3.0 (`pipx install "hrx-loom[hf]>=0.3.0"`, `loom-fetch`, `loom-serve --model=./model.json --device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`); llama.cpp se usa como referencia comparativa, aunque el autor advierte que el `Q4_K_M` estandar de Jackrong no es el objetivo de la IR de Loom y recomienda el companero UD-Q4_K_XL.
- Latencia y throughput: en Strix Halo, 48.9 tok/s de decodificacion y 2180.8 tok/s de prefill con Loom, frente a 24.9 y 228.7 con llama.cpp.
- Nota de operacion: servir un unico servidor vinculado a GPU en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-DSFlash-vision-loom (este paquete) | no disponible | 32768 en la configuracion comparada | 48.9 tok/s decodificacion y 2180.8 tok/s prefill en Strix Halo | Apache-2.0 | Hugging Face, runtime loom |
| johnlockejrr/Inkling-2-Mini-DSFlash-GGUF (base del paquete) | no disponible | no disponible | no disponible | Apache-2.0 (heredada del base) | Hugging Face, GGUF |
| Jackrong/Inkling-2-Mini-DSFlash (modelo original) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Version solo texto `*-loom` | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face; el autor indica que este paquete no la sobrescribe |

No se dispone de datos comparativos con modelos de otros autores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta evaluaciones de sesgo.
- Riesgo de alucinacion: no cuantificado; el modo CoT con esfuerzo de razonamiento ajustable no elimina el riesgo, y se recomienda reservar `max_tokens` suficiente para razonamiento y respuesta.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados; la configuracion de referencia usa 32768 tokens de contexto, pero no se confirma que sea el maximo del modelo.
- Restricciones de licencia: Apache-2.0 en este paquete; conviene verificar la licencia del modelo base Jackrong/Inkling-2-Mini-DSFlash antes de uso comercial.
- Dependencia de un runtime especifico: requiere hrx-loom >= 0.3.0 y backend `amdgpu://`; `inference: false` en los metadatos indica que no se sirve con la libreria estandar de Hugging Face.
- Compatibilidad de cuantizacion: el `Q4_K_M` estandar de Jackrong no es el objetivo de la IR de Loom; hay que usar el UD-Q4_K_XL del repositorio de GGUF.
- Operacion en Strix Halo: servir un unico servidor vinculado a GPU; el rendimiento medido corresponde a ese hardware concreto y no se extrapola a otras GPUs.
- Madurez del repositorio: 455 descargas y 1 like, con un tamano de repo declarado de 0.0 GB; la validacion publica se limita a una prueba de humo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/johnlockejrr/Inkling-2-Mini-DSFlash-vision-loom
- Pesos GGUF base del paquete: https://huggingface.co/johnlockejrr/Inkling-2-Mini-DSFlash-GGUF
- Modelo original: https://huggingface.co/Jackrong/Inkling-2-Mini-DSFlash
- Apoyo al autor: https://ko-fi.com/johnlockejrr
