# FahadAlAlawi/Muse-Glimmer-1.5-30B-Uncensored-IQ3_S-Basalt-RTX40

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-IQ3_S-Basalt-RTX40 es un paquete de pesos cuantizados en formato propietario `.basalt` (librería `basalt`) que empaqueta el modelo base Muse-Glimmer 1.5 30B Uncensored de AtomicChat, en cuantización IQ3_S, junto con el drafter oficial DFlash 2 de Meta para decodificación especulativa. Lo publica el usuario FahadAlAlawi como artefacto listo para ejecutarse con su runtime Basalt-RTX40, orientado a GPUs NVIDIA de consumo de la familia RTX 40.

El modelo resuelve el problema de ejecutar un LLM multimodal de 30 000 millones de parámetros en una GPU de 16 GB de VRAM (RTX 4080) manteniendo una ventana de contexto de hasta 262 144 tokens mediante KV cache en NVFP4 y decodificación especulativa con `--spec 8`. Se distribuyen dos variantes: una solo texto (14,41 GB / 13,42 GiB) y otra texto + visión (16,15 GB / 15,04 GiB), esta última con torre de visión tomada de los pesos NVFP4 de Meta.

Es relevante porque combina tres técnicas poco habituales en un único artefacto: cuantización agresiva IQ3_S, KV cache en NVFP4 y un drafter DFlash 2 integrado, con un servidor compatible con APIs de OpenAI y Anthropic. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Muse-Glimmer; detalles internos no disponibles) |
| Parametros totales | 30B (nominal, segun nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262 144 tokens (configurado con `--max-context 262144` en Basalt-RTX40) |
| Tipos de cuantizacion | IQ3_S para pesos; KV cache en NVFP4; torre de vision en NVFP4 (variante vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (runtime Basalt-RTX40); pesos base en GGUF (AtomicChat) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Muse-Glimmer 1.5 30B (numero de capas, dimensiones, tipo de atencion, composicion del dataset o proceso de alineacion). Lo unico confirmado por la model card es que se trata de un modelo de 30B con soporte de texto y vision, y que la variante publicada aqui es una cuantizacion IQ3_S de los pesos GGUF de AtomicChat, con la torre de vision extraida de los pesos NVFP4 oficiales de Meta.

La innovacion tecnica destacable de este empaquetado es la integracion de tres componentes en un solo archivo `.basalt`: los pesos cuantizados IQ3_S, un drafter DFlash 2 oficial de Meta para decodificacion especulativa (activado con `--spec 8`) y, en la variante vision, la torre de vision. El runtime Basalt-RTX40 aplica KV cache en NVFP4 para reducir el coste de memoria del contexto largo y expone un servidor compatible con OpenAI y Anthropic. No se especifica si el modelo base empleo RLHF, DPO u otra tecnica de alineacion; el sufijo "Uncensored" sugiere que se ha reducido o eliminado el filtrado de seguridad, pero no se documenta el metodo.

## Capacidades

- Generacion de texto en castellano y otros idiomas (idiomas exactos no disponibles).
- Razonamiento y generacion de codigo (no se detalla el rendimiento).
- Capacidad de vision en la variante `Vision`: entrada de imagen y video con `--vision dynamic`.
- Contexto largo de hasta 262 144 tokens, habilitado por KV cache NVFP4.
- Decodificacion especulativa con drafter DFlash 2 integrado (`--spec 8`), orientada a aumentar el throughput de generacion.
- Servidor con API compatible con OpenAI y Anthropic, lo que permite integrarlo con clientes y frameworks existentes.
- Soporte de gramatica restringida (`--grammar`) para salidas estructuradas.
- Modo "uncensored": menor rechazo de peticiones, sin documentacion sobre el alcance exacto.
- No se documenta soporte explicito de tool calling, agentes o modo thinking.

## Casos de uso

- Asistente local de contexto largo: analisis de documentos extensos (contratos, informes, codebases) de hasta 262 144 tokens en una unica pasada, aprovechando la KV cache NVFP4 para mantener el contexto en 16 GB de VRAM.
- Generacion de codigo asistida en estacion de trabajo: el servidor expone API compatible con OpenAI, por lo que puede conectarse a extensiones de IDE o a clientes tipo chat sin adaptadores adicionales.
- Procesamiento de imagenes y video en local (variante Vision): descripcion de capturas, extraccion de informacion de documentos escaneados o analisis de fotogramas con `--vision dynamic`, sin enviar datos a la nube.
- Salidas estructuradas para pipelines: con `--grammar` se pueden forzar formatos JSON o esquemas concretos, util para extraccion de datos y validacion en procesos automatizados.
- Despliegue en equipos con RTX 4080/4090 de 16-24 GB: el paquete esta pensado para hardware de consumo, permitiendo inferencia privada de un modelo de 30B sin servidores dedicados.
- Prototipado rapido de aplicaciones con API Anthropic: al ser compatible con ese protocolo, se puede sustituir un endpoint remoto por el servidor local con cambios minimos en el cliente.
- Investigacion sobre cuantizacion y decodificacion especulativa: el artefacto permite medir el impacto de IQ3_S + KV NVFP4 + DFlash 2 sobre calidad y velocidad en un entorno reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Si se documenta un benchmark de velocidad de referencia medido en una NVIDIA GeForce RTX 4080 de 16 GB con 64 GB de RAM de sistema:

| Metrica | Valor |
|---|---|
| Decodificacion maxima | 131,3 tok/s |
| Prefill maximo | 2199 tok/s |
| Hardware de referencia | RTX 4080 16 GB, 64 GB RAM |
| Cuantizacion | IQ3_S + KV NVFP4 + `--spec 8` |

## Requisitos de hardware

- VRAM estimada: 14,41 GB (13,42 GiB) para la variante solo texto y 16,15 GB (15,04 GiB) para la variante texto + vision, segun los tamanos de archivo publicados.
- GPU recomendadas: RTX 4080 16 GB es el hardware de referencia del benchmark; RTX 4090 24 GB da margen adicional para contexto y vision. No se documentan requisitos para A100, H100 u otras GPUs de datacenter.
- Cabe en GPU de consumo: si, en la familia RTX 40 (16 GB o mas); en tarjetas de 12 GB o menos no cabe con los tamanos indicados.
- Opciones de despliegue: runtime propietario Basalt-RTX40 (servidor con API compatible OpenAI/Anthropic). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI para el formato `.basalt`.
- Requisitos de software: driver NVIDIA, CUDA Toolkit 13, Python 3.12 o superior y `uv`.
- Latencia y throughput: 131,3 tok/s de decodificacion y 2199 tok/s de prefill en RTX 4080 16 GB con 64 GB de RAM, segun el benchmark de referencia.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de sus alternativas en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas objetivas.

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer 1.5 30B Uncensored IQ3_S (Basalt-RTX40) | 30B | 262 144 | `.basalt` / Basalt-RTX40 | Apache-2.0 | Incluye drafter DFlash 2 y KV NVFP4 |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF | 30B | no disponible | GGUF | no disponible | Pesos base de esta cuantizacion |
| meta-models/Muse-Glimmer-1.5-30B-GGUF | 30B | no disponible | GGUF | no disponible | Incluye el drafter DFlash 2 oficial |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | no disponible | NVFP4 | no disponible | Origen de la torre de vision |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta evaluaciones de sesgo.
- Riesgo de alucinacion: no cuantificado; la cuantizacion IQ3_S puede degradar la calidad respecto a los pesos originales, y la variante "Uncensored" reduce los rechazos, lo que aumenta el riesgo de respuestas no verificadas.
- Limitaciones de contexto o idioma: el contexto maximo anunciado es de 262 144 tokens, pero no hay datos sobre su calidad efectiva a longitudes extremas; los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache-2.0 para el modelo base, pero los pesos IQ3_S provienen de AtomicChat y la model card advierte de revisar los terminos de origen antes de redistribuir.
- Caveats de produccion: el formato `.basalt` y el runtime Basalt-RTX40 son propietarios y no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el despliegue queda atado al proyecto del autor. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion. La fecha de creacion indicada es 2026-12-20, lo que conviene verificar. No se documenta soporte de tool calling ni de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FahadAlAlawi/Muse-Glimmer-1.5-30B-Uncensored-IQ3_S-Basalt-RTX40
- Pesos base (GGUF): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Drafter DFlash 2 (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Torre de vision (NVFP4, Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Runtime Basalt-RTX40 (repositorio): https://github.com/FahadAlAlawi/basalt-RTX40
- Releases de Basalt-RTX40: https://github.com/FahadAlAlawi/Basalt-RTX40/releases/latest
- Instalacion de uv: https://docs.astral.sh/uv/getting-started/installation/
