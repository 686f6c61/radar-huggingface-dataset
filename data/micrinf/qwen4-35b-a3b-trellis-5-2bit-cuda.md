# Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Cuda

## Resumen
Qwen4-35B-A3B-Trellis-5.2bit-Cuda es una cuantizacion de alta calidad del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. La cuantizacion la firma Micrinf (autor guswns531) y aplica una codificacion trellis de aproximadamente 5,2 bits por peso en las capas de expertos, manteniendo el resto de capas en INT8. El objetivo es reducir el peso del modelo de forma sustancial sin alejarse demasiado de la distribucion de probabilidad del modelo original en BF16, lo que permite ejecutarlo en hardware con memoria limitada como Jetson Thor o GPUs de consumo con offload a RAM.

El modelo base tiene 35.000 millones de parametros totales con 3.000 millones activos por token (de ahi la nomenclatura A3B), lo que lo situa en la categoria de MoE eficiente en inferencia. Esta version cuantizada ocupa unos 49 GB de descarga total, con 22,17 GB en el almacen de expertos y 25,6 GB en el cuerpo del modelo sin contar la tabla n-gram ni el modulo MTP. Es relevante ahora porque demuestra que es posible servir un MoE de 35B en dispositivos de borde con memoria unificada, a costa de depender de un runtime especifico.

La ficha describe exclusivamente la version cuantizada. Cualquier dato sobre el modelo base que no aparezca en la informacion proporcionada se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B, segun nomenclatura del modelo base) |
| Parametros activos | 3.000 millones (3B, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis ~5,2 bits en expertos; INT8 en capas densas; tabla n-gram en FP8 |
| Idiomas soportados | Coreano (ko) e ingles (en); tokens de chino y japones bloqueados en salida |
| Licencia | Apache 2.0 |
| Formato de pesos | Propietario de Micrinf (runtime trellis); no compatible con safetensors estandar ni GGUF |
| Tamano de descarga | ~49 GB total; expertos 22,17 GB; cuerpo 25,6 GB |
| Runtime requerido | Micrinf v0.1.2 o superior, Linux + CUDA |
| Modalidad | Solo texto |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer con capas de mezcla de expertos: 35B parametros totales de los que solo 3B se activan por token, lo que reduce el coste computacional por paso de decodificacion. La cuantizacion de Micrinf no reentrena el modelo; actua solo sobre los pesos. Concretamente, aplica una codificacion trellis de aproximadamente 5,2 bits de media a las capas de expertos, deja las capas densas, lm_head y tokenizer en INT8 o sin cambios, e incorpora una tabla n-gram en FP8 y un modulo MTP (multi-token prediction) heredados de la version de 3,8 bits.

La innovacion tecnica principal es el esquema trellis, que agrupa pesos y los codifica de forma estructurada para aproximar mejor la distribucion original que una cuantizacion escalar uniforme. El autor publica metricas de divergencia KL frente al BF16 original medidas en Jetson Thor: 0,035 en coreano, 0,018 en ingles, 0,007 en codigo y 0,032 en WikiText-2. Frente a la variante de 3,8 bits, la mejora es de aproximadamente un 28 % en coreano, un 35 % en ingles, un 40 % en codigo y un 28 % en WikiText-2. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades
- Generacion de texto en coreano e ingles, con bloqueo explicito de tokens chinos y japoneses en la salida.
- Razonamiento y generacion de codigo, con divergencia KL especialmente baja en codigo (0,007), lo que sugiere buena fidelidad en ese dominio.
- Capacidad de prediccion multi-token mediante el modulo MTP incluido en el paquete.
- Servidor compatible con las APIs de OpenAI y Anthropic a traves del comando `micrinf serve`, lo que facilita la integracion con clientes existentes.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio o multimodalidad: no disponible; el modelo es solo texto.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso
- Despliegue en dispositivos de borde con memoria unificada: en Jetson Thor el modelo completo cabe en memoria, lo que permite servir un MoE de 35B en local sin GPU de datacenter. Es adecuado por su tamano de descarga de 49 GB y su runtime optimizado para CUDA.
- Asistentes conversacionales en coreano e ingles: el modelo mantiene una divergencia KL baja en ambos idiomas (0,035 y 0,018), lo que lo hace util para atencion al cliente o asistentes internos donde la fidelidad al modelo original importa.
- Generacion de codigo en entornos con recursos limitados: la KL de 0,007 en codigo indica que la cuantizacion preserva bien la distribucion en ese dominio, por lo que puede usarse para autocompletado o generacion de fragmentos en pipelines locales.
- Sustitucion de API en la nube por inferencia local: al exponer una API compatible con OpenAI y Anthropic, se puede apuntar un cliente existente al servidor Micrinf sin reescribir la integracion.
- Experimentacion e investigacion en cuantizacion: el paquete incluye metricas de KL comparativas con las variantes de 3,8 y 4 bits, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantizacion trellis.
- Procesamiento de documentos largos en coreano o ingles: aunque la longitud de contexto no esta disponible, el modelo base esta pensado para contextos amplios; conviene validar el limite real antes de usarlo en produccion.
- Prototipado en estaciones de trabajo con RTX y 48 GB o mas de RAM: el modo offload mantiene el almacen de expertos en RAM, lo que permite ejecutar el modelo sin GPU de gran memoria.

## Benchmarks y rendimiento
El autor no ha publicado resultados de benchmarks de tareas (KMMLU-Pro, GSM8K, etc.) para esta variante; indica que estan en medicion. Los unicos datos publicados son las divergencias KL frente al BF16 original:

| Metrica | 3,8 bits | 4 bits | 5,2 bits |
|---|---|---|---|
| KL coreano | 0,048 | 0,041 | 0,035 |
| KL ingles | 0,028 | 0,027 | 0,018 |
| KL codigo | 0,012 | 0,011 | 0,007 |
| KL WikiText-2 | 0,044 | 0,040 | 0,032 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible. La velocidad de generacion tampoco esta medida; el autor anticipa que sera algo inferior a la variante de 3,8 bits porque cada token lee expertos de mayor tamano.

## Requisitos de hardware
- VRAM o memoria unificada: el modelo completo ocupa unos 25,6 GB de cuerpo mas 22,17 GB de expertos, es decir, en torno a 49 GB de descarga. En Jetson Thor cabe entero en memoria unificada.
- En RTX con offload, el almacen de expertos se mantiene en RAM: se recomiendan 48 GB o mas de RAM del sistema; con 32 GB el margen es escaso.
- GPU recomendadas: Jetson Thor (caso de uso principal segun el autor); en RTX se puede ejecutar en modo offload, pero no se especifican modelos concretos.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras GPU de 24 GB sin offload; el modelo no cabe en VRAM de consumo por si solo.
- Opciones de despliegue: exclusivamente el runtime Micrinf v0.1.2 o superior en Linux con CUDA. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos en la informacion disponible. El autor solo indica que la generacion puede ser algo mas lenta que la variante de 3,8 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Trellis-5.2bit-Cuda | 35B totales / 3B activos | no disponible | Trellis ~5,2 bits + INT8 | Apache 2.0 | Micrinf |
| Qwen4-35B-A3B-Trellis-3.8bit-Cuda | 35B totales / 3B activos | no disponible | Trellis ~3,8 bits + INT8 | Apache 2.0 | Micrinf |
| Qwen/Qwen4-35B-A3B (original BF16) | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | vLLM, TGI y otros |

La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada. Frente al original, la variante de 5,2 bits reduce el peso de 49 GB a un tamano manejable en dispositivos de borde, a cambio de una ligera perdida de fidelidad medida en KL y de la dependencia del runtime propietario.

## Limitaciones y advertencias
- Dependencia total del runtime Micrinf: los pesos no se abren en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y crea un riesgo de dependencia de un unico proveedor.
- Solo texto y solo coreano e ingles: los tokens de chino y japones se bloquean en la salida, lo que impide su uso en esos idiomas aunque el modelo base pudiera soportarlos.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion anade una divergencia adicional respecto al BF16, cuantificada en las metricas KL pero no evaluada en tareas.
- No hay benchmarks de tareas publicados para esta variante, por lo que el rendimiento real en razonamiento, matematicas o codigo no esta verificado de forma independiente.
- Longitud de contexto no documentada: conviene validar el limite efectivo antes de usarlo con documentos largos.
- En RTX con offload, el rendimiento depende del ancho de banda de la RAM del sistema y de la velocidad de transferencia PCIe; con 32 GB de RAM el margen es muy reducido.
- Licencia Apache 2.0, que permite uso comercial, pero la licencia del runtime Micrinf debe revisarse por separado.
- La velocidad de generacion no esta medida; no se debe asumir un throughput concreto en produccion sin pruebas previas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Cuda
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante de 3,8 bits: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Cuda
- Repositorio del runtime: https://github.com/Micrinf/micrinf
- Documentacion de CUDA: https://github.com/Micrinf/micrinf/blob/main/docs/cuda.md
- Perfil del autor: https://github.com/guswns531
