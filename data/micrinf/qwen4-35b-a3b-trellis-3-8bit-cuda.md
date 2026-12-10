# Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Cuda

## Resumen

Qwen4-35B-A3B-Trellis-3.8bit-Cuda es una cuantizacion del modelo Qwen/Qwen4-35B-A3B (arquitectura MoE, 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token) publicada por el usuario Micrinf. Se trata de una version comprimida mediante la tecnica Trellis, con una media de aproximadamente 3,8 bits por peso de experto, cuyo objetivo es ejecutar un modelo de gran tamano en hardware modesto: NVIDIA Jetson Thor y GPUs GeForce de gama de 10 GB de VRAM, como la RTX 3080.

El modelo resuelve el problema clasico de VRAM: un MoE de 35B no cabe en una GPU de consumo, pero al mantener solo los expertos mas usados en VRAM y el resto en RAM del sistema, el autor reporta velocidades de generacion de aproximadamente 80 tok/s en una RTX 3080 y de 65 tok/s (83 tok/s con MTP) en Jetson Thor, con un contexto por defecto de 128K tokens ampliable a 256K.

Es relevante ahora porque demuestra que tecnicas de cuantizacion agresiva combinadas con un runtime especializado permiten servir modelos MoE de gran tamano en equipos de borde y estaciones de trabajo economicas. La contrapartida es que solo funciona con el runtime propietario Micrinf (v0.1.2 o superior), no con vLLM ni llama.cpp, y que es un modelo exclusivamente de texto en coreano e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 35.000 millones (aproximado, segun el nombre del modelo) |
| Parametros activos | aproximadamente 3.000 millones (A3B) |
| Longitud de contexto | 128K por defecto, hasta 256K |
| Tipos de cuantizacion | Trellis, aproximadamente 3,8 bits por peso de experto (media) |
| Idiomas soportados | Coreano (ko) e ingles (en); tokens de chino y japones bloqueados en la salida |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario Trellis (no compatible con safetensors, GGUF ni otros formatos estandar) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que permite un coste de computo por token mucho menor que un modelo denso del mismo tamano. La model card de esta version cuantizada no proporciona detalles sobre el dataset de entrenamiento del modelo base, el numero de tokens procesados ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card original de Qwen, no incluida en la informacion disponible.

La innovacion tecnica de esta publicacion es la cuantizacion Trellis a aproximadamente 3,8 bits por peso de experto, junto con un esquema de gestion de memoria que detecta automaticamente el hardware (VRAM, RAM, soporte AVX2) y decide la estrategia de ejecucion y el reparto de memoria. Los expertos usados con frecuencia se cachean en VRAM mientras el resto reside en RAM del sistema. El runtime Micrinf implementa ademas MTP (multi-token prediction) para acelerar la decodificacion, y expone una API compatible con OpenAI y Anthropic.

## Capacidades

- Generacion de texto en coreano e ingles, con bloqueo explicito de tokens de chino y japones en la salida.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades especificas en la model card de la cuantizacion).
- Servicio mediante API compatible con OpenAI y Anthropic a traves del runtime Micrinf.
- Procesamiento de contexto largo: 128K tokens por defecto, hasta 256K.
- Soporte de peticiones concurrentes: el autor reporta aproximadamente 230 tok/s agregados con 32 peticiones simultaneas en Jetson Thor.
- Decodificacion acelerada con MTP (multi-token prediction) en Jetson Thor.
- No dispone de vision, audio ni otras modalidades: es un modelo exclusivamente de texto.

## Casos de uso

- Inferencia en dispositivos de borde con Jetson Thor: el modelo se mantiene completamente residente en memoria unificada y genera a unos 65 tok/s, lo que permite desplegar un MoE de 35B en robótica o estaciones embebidas sin conexion a la nube.
- Estaciones de trabajo con GPU de 10 GB: en una RTX 3080 con 32 GB o mas de RAM se puede servir el modelo a unos 80 tok/s, adecuado para asistentes de codigo locales en equipos de desarrollo sin GPU de datacenter.
- Procesamiento de documentos largos en coreano e ingles: con 128K-256K tokens de contexto se pueden resumir o analizar contratos, informes y expedientes completos en una sola pasada.
- Servicio de chat multiusuario en local: la API compatible con OpenAI y Anthropic permite conectar clientes existentes y atender hasta 32 peticiones concurrentes con un throughput agregado de unos 230 tok/s en Jetson Thor.
- Asistencia de redaccion y traduccion coreano-ingles: el modelo esta restringido a estos dos idiomas, lo que lo hace apropiado para flujos de trabajo bilingues entre ambos.
- Prototipado y evaluacion de modelos MoE de gran tamano sin infraestructura de datacenter: util para investigadores que quieran estudiar el comportamiento de un MoE de 35B en hardware asequible antes de escalar a GPUs profesionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de benchmarks se anadiran mas adelante. Los unicos datos de rendimiento publicados son de velocidad de inferencia:

| Metrica | Jetson Thor | RTX 3080 (10 GB) + PC |
|---|---|---|
| Generacion | aproximadamente 65 tok/s (aproximadamente 83 con MTP) | aproximadamente 80 tok/s |
| Throughput agregado (32 peticiones) | aproximadamente 230 tok/s | no disponible |
| Contexto | 128K por defecto, hasta 256K | 128K por defecto, hasta 256K |

## Requisitos de hardware

- VRAM: aproximadamente 10 GB para la RTX 3080; en Jetson Thor todo el modelo reside en memoria unificada.
- RAM del sistema: 32 GB o mas recomendados en el caso de PC con GPU de 10 GB, ya que los expertos no cacheados en VRAM se mantienen en RAM.
- Espacio en disco: aproximadamente 43 GB (tamano del repositorio).
- GPU recomendadas: NVIDIA Jetson Thor y GPUs GeForce de 10 GB como la RTX 3080. No se documentan otros modelos, aunque cualquier GPU CUDA con suficiente VRAM y RAM podria ser candidata segun la deteccion automatica del runtime.
- Requisitos de software: Linux, driver de NVIDIA, Docker (recomendado) y runtime Micrinf v0.1.2 o superior con soporte CUDA.
- Opciones de despliegue: exclusivamente el runtime Micrinf (`micrinf serve`); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 80 tok/s en RTX 3080 y aproximadamente 65 tok/s (83 con MTP) en Jetson Thor, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Trellis-3.8bit-Cuda | 35B totales / 3B activos | 128K-256K | Apache 2.0 | Micrinf (exclusivo) | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible en la informacion | no disponible en la informacion | Estandar (vLLM, etc.) | Hugging Face |
| Qwen4-35B-A3B-Trellis-3.8bit-Mac | 35B totales / 3B activos | 128K-256K | Apache 2.0 | Micrinf (macOS) | Hugging Face |

La comparativa con alternativas de otros desarrolladores no esta disponible en la informacion proporcionada. Frente al modelo base, esta version sacrifica precision (cuantizacion a aproximadamente 3,8 bits) a cambio de reducir drasticamente los requisitos de memoria; frente a la variante Mac, comparte cuantizacion pero difiere en plataforma (CUDA frente a macOS).

## Limitaciones y advertencias

- Modelo exclusivamente de texto: no soporta vision, audio ni otras modalidades.
- Solo coreano e ingles: los tokens de chino y japones se bloquean en la salida, lo que limita su uso en otros idiomas, incluido el castellano.
- La cuantizacion a aproximadamente 3,8 bits puede degradar la calidad respecto al modelo base; no se han publicado benchmarks que cuantifiquen esa perdida.
- Dependencia total del runtime Micrinf: no funciona con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y ata el despliegue a un proyecto de un unico autor.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan medidas especificas de mitigacion en esta cuantizacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; habria que consultar la model card del modelo base.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del runtime Micrinf por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 10 de diciembre de 2026: madurez y soporte comunitario muy limitados.
- El rendimiento reportado (tok/s) proviene del autor y no ha sido verificado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Cuda
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante para Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Mac
- Repositorio del runtime Micrinf: https://github.com/Micrinf/micrinf
- Documentacion de instalacion en CUDA: https://github.com/Micrinf/micrinf/blob/main/docs/cuda.md
- Perfil del autor: https://github.com/guswns531
