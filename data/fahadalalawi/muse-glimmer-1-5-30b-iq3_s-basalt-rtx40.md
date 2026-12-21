# FahadAlAlawi/Muse-Glimmer-1.5-30B-IQ3_S-Basalt-RTX40

## Resumen

Muse-Glimmer-1.5-30B-IQ3_S-Basalt-RTX40 es una cuantizacion IQ3_S de un modelo de 30.000 millones de parametros (Muse Glimmer 1.5 30B), empaquetada en el formato propietario `.basalt` para el runtime Basalt-RTX40, un motor de inferencia orientado a GPU de consumo NVIDIA. El repositorio lo mantiene FahadAlAlawi y deriva de los pesos GGUF publicados por AtomicChat, con el drafter oficial DFlash 2 de Meta y, en la variante de vision, el tower visual del checkpoint NVFP4 de Meta.

El paquete resuelve un problema concreto: ejecutar un modelo de 30B con contexto de hasta 262.144 tokens sobre una RTX 4080 de 16 GB, algo inviable con pesos en bf16 (que exigirian unos 60 GB) o con cuantizaciones de mayor precision. La cuantizacion IQ3_S reduce el peso a 14,41 GB en la variante de solo texto y 16,15 GB en la variante texto + vision, y el motor aplica KV cache en NVFP4 junto con decodificacion especulativa (`--spec 8`) para compensar la perdida de calidad de una cuantizacion de 3 bits.

Es relevante porque combina tres piezas poco frecuentes en un mismo paquete: cuantizacion de muy baja precision, decodificacion especulativa con drafter oficial del proveedor del modelo base y soporte multimodal con entrada de imagen y video. La licencia declarada es Apache-2.0 sobre el modelo base de Meta, con la advertencia de revisar los terminos de los pesos IQ3_S de AtomicChat antes de redistribuir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer; el detalle no aparece en la informacion proporcionada) |
| Parametros totales | 30B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (valor configurado en el comando de servicio con `--max-context 262144`) |
| Tipos de cuantizacion | IQ3_S (pesos); KV cache en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (modelo base de Meta); pesos IQ3_S de AtomicChat, revisar terminos de origen |
| Formato de pesos | `.basalt` (formato propietario de Basalt-RTX40); pesos de origen en GGUF |
| Tamano de ficheros | 14,41 GB (13,42 GiB) solo texto; 16,15 GB (15,04 GiB) texto + vision |
| Modelo base | AtomicChat/Muse-Glimmer-1.5-30B-GGUF |
| Drafter | DFlash 2 oficial de Meta (meta-models/Muse-Glimmer-1.5-30B-GGUF) |
| Tower visual | meta-models/Muse-Glimmer-1.5-30B-NVFP4 |
| Libreria / runtime | basalt (Basalt-RTX40) |
| Tamano del repositorio | 45,0 GB |
| Fecha de creacion | 2026-12-20 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Muse Glimmer 1.5 30B: no se indica si es un transformer denso, un MoE o una arquitectura hibrida, ni se detallan datos de entrenamiento, numero de tokens, composicion del dataset o si hubo fases de RLHF o DPO. Lo unico confirmable es el tamano de 30.000 millones de parametros y la existencia de una torre de vision separada, lo que implica un modelo multimodal con codificador visual adicional al decodificador de texto.

El componente tecnico destacable de este paquete no es el modelo en si, sino el pipeline de inferencia. El runtime Basalt-RTX40 incorpora decodificacion especulativa mediante el drafter DFlash 2 de Meta, configurada con `--spec 8` (ocho tokens especulados por paso), cache KV cuantizada en NVFP4 y, en la variante multimodal, un modo `--vision dynamic` que admite entrada de imagen y video. La cuantizacion IQ3_S es un esquema de 3 bits con escalas por bloque orientado a minimizar el error de reconstruccion en pesos, lo que explica que un modelo de 30B quepa en 14,41 GB frente a los aproximadamente 60 GB de una version bf16.

## Capacidades

- Generacion de texto en un unico fichero `.basalt` de 14,41 GB, con contexto configurable hasta 262.144 tokens.
- Razonamiento y generacion de codigo: no hay evaluacion publicada en la informacion disponible, pero el modelo base es de proposito general.
- Vision en la variante texto + vision: soporte de entrada de imagen y video mediante `--vision dynamic`.
- Decodificacion especulativa con drafter DFlash 2 oficial de Meta, activada con `--spec 8`.
- Decodificacion restringida por gramatica (`--grammar`), util para salidas estructuradas tipo JSON.
- Servidor con API compatible con OpenAI y con Anthropic, mas consola web local.
- Parametros de muestreo recomendados por el autor: `temperature 0.4`, `top-p 0.95`, `top-k 20`.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Inferencia local de un modelo de 30B en una GPU de 16 GB: el caso de uso principal del paquete. Con 14,41 GB de pesos y KV cache en NVFP4, el modelo cabe en una RTX 4080 16 GB y evita depender de GPUs de centro de datos o de APIs externas.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite pasar contratos, informes o bases de codigo completas en una sola peticion sin trocear el contexto, algo relevante en analisis legal, auditoria tecnica o resumen de documentacion extensa.
- Analisis de imagen y video: la variante de 16,15 GB con `--vision dynamic` sirve para tareas de descripcion de contenido, extraccion de informacion de capturas o revision de fotogramas de video en un flujo local.
- Salidas estructuradas para integracion con sistemas: la opcion `--grammar` restringe la generacion a una gramatica concreta, lo que permite producir JSON validos para pipelines de extraccion de datos o formularios sin post-procesado fragil.
- Servicio compatible con OpenAI y Anthropic: el servidor expone APIs compatibles, de modo que se puede sustituir un endpoint en la nube por uno local sin reescribir el cliente, util en entornos con requisitos de confidencialidad de datos.
- Prototipado y evaluacion de modelos con decodificacion especulativa: el paquete permite medir el efecto real del drafter DFlash 2 sobre un modelo de 30B cuantizado a 3 bits, con throughput de referencia de 131,3 tok/s en decodificacion.
- Despliegue en estaciones de trabajo con Windows o Linux: el runtime se distribuye como binario con `uv sync` y comandos `basalt.exe` o `basalt`, lo que simplifica la puesta en marcha en maquinas de desarrollo individuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento medido es de velocidad, tomado con la cuantizacion IQ3_S de referencia:

| Metrica | Valor | Hardware |
|---|---|---|
| Decodificacion maxima | 131,3 tok/s | NVIDIA GeForce RTX 4080 16 GB, 64 GB de RAM de sistema |
| Prefill maximo | 2199 tok/s | NVIDIA GeForce RTX 4080 16 GB, 64 GB de RAM de sistema |

## Requisitos de hardware

- VRAM para la variante solo texto: 14,41 GB de pesos, por lo que encaja en una GPU de 16 GB con KV cache en NVFP4 y reserva de VRAM a cero (`--vram-reserve-mib 0`).
- VRAM para la variante texto + vision: 16,15 GB de pesos, lo que exige una GPU de 16 GB al limite o, preferiblemente, 24 GB en adelante.
- GPU recomendada segun la medicion del autor: NVIDIA GeForce RTX 4080 de 16 GB, con 64 GB de RAM de sistema.
- Otras GPU compatibles: no disponible en la informacion proporcionada; el nombre del runtime (Basalt-RTX40) sugiere soporte especifico para la familia RTX 40, pero no se enumeran modelos concretos.
- Requisitos de software: controlador NVIDIA, CUDA Toolkit 13, Python 3.12 o superior y `uv`.
- Opciones de despliegue: exclusivamente el runtime Basalt-RTX40, distribuido como releases en GitHub. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato `.basalt` no es un GGUF estandar, por lo que esas herramientas no cargaran estos ficheros directamente.
- Throughput medido: 131,3 tok/s de decodificacion y 2199 tok/s de prefill en RTX 4080 16 GB.
- Latencia: no disponible.

## Comparativa con modelos similares

No se dispone de datos de calidad ni de especificaciones completas de los modelos comparables en la informacion proporcionada. La comparativa se limita a los artefactos que si aparecen citados en la model card:

| Modelo / artefacto | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-IQ3_S-Basalt-RTX40 (solo texto) | Cuantizacion IQ3_S en `.basalt` | 14,41 GB | 262.144 tokens | Apache-2.0 (base) | Hugging Face, runtime Basalt-RTX40 |
| Muse-Glimmer-1.5-30B-IQ3_S-Vision-Basalt-RTX40 | Cuantizacion IQ3_S multimodal en `.basalt` | 16,15 GB | 262.144 tokens | Apache-2.0 (base) | Hugging Face, runtime Basalt-RTX40 |
| AtomicChat/Muse-Glimmer-1.5-30B-GGUF | Pesos GGUF de origen | no disponible | no disponible | no disponible | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-GGUF | Pesos GGUF de Meta (incluye drafter DFlash 2) | no disponible | no disponible | no disponible | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | Pesos NVFP4 de Meta (incluye tower visual) | no disponible | no disponible | no disponible | Hugging Face |

No se han identificado en la informacion disponible modelos de terceros comparables en parametros, contexto y rendimiento.

## Limitaciones y advertencias

- La cuantizacion IQ3_S degrada la calidad respecto a los pesos originales; no hay evaluaciones publicadas que cuantifiquen esa perdida en tareas de razonamiento, codigo o matematicas.
- El formato `.basalt` es propietario y solo lo carga el runtime Basalt-RTX40; no es portable a llama.cpp, Ollama, vLLM ni TGI.
- La variante multimodal ocupa 16,15 GB, muy cerca del limite de una GPU de 16 GB, por lo que puede provocar errores de memoria fuera de memoria en tarjetas de esa capacidad.
- El contexto de 262.144 tokens es una configuracion del servidor, no una garantia de calidad: el rendimiento en ventanas muy largas no esta evaluado en la informacion disponible.
- La licencia Apache-2.0 corresponde al modelo base de Meta, pero los pesos IQ3_S provienen de AtomicChat; el propio autor advierte de revisar los terminos de origen antes de redistribuir.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de este modelo.
- El repositorio no registra descargas ni likes en el momento de la consulta y no tiene pipeline declarado, lo que indica un artefacto reciente y sin validacion comunitaria.
- El rendimiento medido (131,3 tok/s) corresponde a una RTX 4080 con 64 GB de RAM de sistema; en GPU con menos memoria de sistema o distinta arquitectura las cifras pueden variar.
- El runtime exige CUDA Toolkit 13 y Python 3.12 o superior, lo que puede no estar disponible en entornos con versiones antiguas de controladores.

## Enlaces

- Hugging Face: https://huggingface.co/FahadAlAlawi/Muse-Glimmer-1.5-30B-IQ3_S-Basalt-RTX40
- Repositorio Basalt-RTX40: https://github.com/FahadAlAlawi/basalt-RTX40
- Releases de Basalt-RTX40: https://github.com/FahadAlAlawi/Basalt-RTX40/releases/latest
- Pesos GGUF base (AtomicChat): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF
- Pesos GGUF de Meta (drafter DFlash 2): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Pesos NVFP4 de Meta (tower visual): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Guia de instalacion de uv: https://docs.astral.sh/uv/getting-started/installation/
