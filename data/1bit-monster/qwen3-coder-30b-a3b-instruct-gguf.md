# 1bit-MONSTER/Qwen3-Coder-30B-A3B-Instruct-GGUF

## Resumen

Este repositorio es un re-host de la cuantizacion Q4_K_M en formato GGUF del modelo Qwen3-Coder-30B-A3B-Instruct, publicado por el usuario 1bit-MONSTER. No se trata de un modelo original ni de una cuantizacion propia: el autor indica explicitamente que redistribuye sin cambios los bytes generados por unsloth en la revision `b17cb02dd882d5b6ab62fc777ad2995f19668350`. El modelo subyacente es un MoE de Qwen con 30.532.122.624 parametros totales y aproximadamente 3B activos por token, orientado a generacion de codigo y tareas agente.

La relevancia de esta ficha es doble. Por un lado, documenta un artefacto de 18,6 GB que permite ejecutar un MoE de 30B en hardware de consumo o en equipos con aceleracion integrada. Por otro, el propio autor advierte que la calidad del fichero Q4_K_M queda por debajo de su umbral interno: 93,1 % de coincidencia en top-1 y KLD media de 0,0227 frente al BF16 del modelo base, medido sobre 16 ventanas de 512 tokens de wikitext-2 en CPU. Su criterio para una cuantizacion aceptable es del 95 %, por lo que recomienda usar Q8_0 o superior si la calidad es prioritaria.

El interes practico, por tanto, no esta en el modelo en si (cuyas capacidades hereda de Qwen3-Coder-30B-A3B-Instruct) sino en el ecosistema de despliegue que documenta: el motor 1bit, la ruta llama.cpp con backend GGUF y las mediciones realizadas en un equipo Strix Halo con Vulkan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer, segun tags del repositorio; detalles de capas y expertos no disponibles |
| Parametros totales | 30.532.122.624 |
| Parametros activos | aproximadamente 3B (el identificador A3B del modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado); el autor recomienda Q8_0 o superior para uso con calidad |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0, heredada del modelo base |
| Formato de pesos | GGUF (fichero `Qwen3-Coder-30B-A3B-Instruct-Q4_K_M.gguf`) |
| Tamano del repositorio | 18,6 GB |
| Metodo de cuantizacion | imatrix (segun tags) |
| Modelo base | Qwen/Qwen3-Coder-30B-A3B-Instruct |
| Fuente de la cuantizacion | unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF, revision b17cb02 |
| Descargas | 709 |
| Fecha de creacion | 2026-09-26 |
| Ultima actualizacion | 2026-12-02 |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente es un transformer con mezcla de expertos (MoE): 30.532.122.624 parametros totales con aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad representacional de un modelo de 30B. El repositorio no aporta detalles sobre numero de capas, numero de expertos, dimension oculta ni estrategia de enrutamiento, por lo que esos datos deben consultarse en la model card de Qwen/Qwen3-Coder-30B-A3B-Instruct.

Respecto al entrenamiento, esta ficha no dispone de informacion sobre volumen de tokens, composicion del dataset, fases de RLHF o DPO ni innovaciones tecnicas del modelo base. Lo unico documentado en este repositorio es el proceso de cuantizacion: se aplico cuantizacion de 4 bits con calibracion imatrix para producir el fichero Q4_K_M, sin conversion ni modificacion adicional por parte de 1bit-MONSTER. El autor publica una evaluacion de degradacion respecto a BF16 (16 ventanas de 512 tokens de wikitext-2, ejecucion en CPU, 2026-11-29) que arroja 93,1 % de coincidencia top-1 y KLD media de 0,0227.

## Capacidades

- Generacion de codigo: el modelo base esta especializado en tareas de programacion (tag `coder`), incluyendo generacion, completado y explicacion de codigo.
- Razonamiento multi-paso y uso como agente: el sufijo Instruct y la orientacion coder del modelo base apuntan a soporte de flujos agente, aunque la model card de este repositorio no detalla capacidades concretas de tool calling.
- Conversacion multi-turno: el tag `conversational` indica formato de chat; el formato exacto de plantilla no se especifica en la informacion disponible.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integracion con APIs de inferencia tipo OpenAI, sin detalle adicional.
- Capacidades multilingues: no disponibles.
- Vision, audio o modos de razonamiento extendido: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local de un asistente de codigo: el fichero Q4_K_M de 18,6 GB permite ejecutar un MoE de 30B en equipos con 24 GB de VRAM o en plataformas con memoria unificada, usando llama.cpp o el motor 1bit con la ruta GGUF.
- Prototipado en estaciones de trabajo Strix Halo: el autor documenta ejecucion mediante `1bit serve -m Qwen3-Coder-30B-A3B-Instruct-Q4_K_M.gguf --device hrx`, lo que facilita probar el modelo en hardware AMD con GPU integrada sin depender de CUDA.
- Evaluacion comparativa de cuantizaciones: al incluir metricas de KLD y coincidencia top-1 frente a BF16, el repositorio sirve como referencia para decidir entre Q4_K_M y Q8_0 en funcion del presupuesto de memoria y la tolerancia a degradacion.
- Generacion de codigo en pipelines internos: con licencia Apache 2.0 y pesos GGUF, puede integrarse en herramientas de CI/CD o revision de codigo siempre que se acepte la perdida de calidad del 4 bits.
- Reproduccion de benchmarks de cuantizacion: el metodo publicado (16 ventanas de 512 tokens de wikitext-2, CPU) es replicable para validar otras cuantizaciones del mismo modelo base.
- Base para fine-tuning o destilado posterior: aunque el fichero es GGUF y no safetensors, el modelo base original en BF16 esta disponible en el repositorio de Qwen para experimentos de ajuste.

## Benchmarks y rendimiento

Rendimiento medido por el autor en Strix Halo con backend Vulkan (septiembre de 2026; el backend fue retirado posteriormente y las cifras con la ruta HRX estan pendientes de remedicion):

| Metrica | Valor |
|---|---|
| pp512 (prefill) | 1321 tok/s |
| tg128 (generacion) | 76,8 tok/s |

Calidad de la cuantizacion frente a BF16 del modelo base (16 x 512 tokens de wikitext-2, CPU, 2026-11-29):

| Metrica | Valor | Umbral del autor |
|---|---|---|
| Coincidencia top-1 | 93,1 % | 95 % |
| KLD media | 0,0227 | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible para este repositorio.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa aproximadamente 18,6 GB, por lo que se necesitan al menos 20 GB de memoria disponible para cargarlo con margen para el contexto KV.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para el fichero Q4_K_M; en RTX 3090 (24 GB) tambien cabe con contexto moderado.
- GPU de consumo: si, en tarjetas de 24 GB (RTX 3090, 4090) y en plataformas de memoria unificada como Strix Halo, donde el autor realizo las mediciones.
- Opciones de despliegue: llama.cpp (ruta GGUF estandar), motor 1bit con `--device hrx`, y cualquier runtime compatible con GGUF (Ollama, llama-cpp-python). vLLM y TGI no soportan GGUF de forma nativa en el momento de redactar esta ficha.
- Latencia y throughput: 1321 tok/s en prefill y 76,8 tok/s en generacion sobre Strix Halo con Vulkan; no hay cifras publicadas para la ruta HRX ni para GPU dedicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|---|
| Qwen3-Coder-30B-A3B-Instruct (BF16) | 30,5B | ~3B | no disponible | Apache 2.0 | safetensors |
| Este repositorio (Q4_K_M GGUF) | 30,5B | ~3B | no disponible | Apache 2.0 | GGUF |
| unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF | 30,5B | ~3B | no disponible | Apache 2.0 | GGUF (multiples cuantizaciones) |

La comparativa con modelos de otros fabricantes (por ejemplo, alternativas coder de 30B de otras familias) no esta disponible en la informacion proporcionada. La diferencia clave frente a las otras dos filas es que este repositorio redistribuye un unico fichero Q4_K_M con mediciones de calidad publicadas, mientras que unsloth ofrece el conjunto completo de cuantizaciones y Qwen publica los pesos originales en BF16.

## Limitaciones y advertencias

- Calidad por debajo del umbral declarado: el propio autor califica el Q4_K_M como insuficiente para su criterio (93,1 % frente al 95 % exigido) y recomienda Q8_0 o superior para uso con calidad.
- No es una cuantizacion propia: el repositorio es un re-host sin modificaciones; cualquier problema de calidad o de formato proviene de la cuantizacion original de unsloth.
- Ausencia de datos de evaluacion en tareas: no hay benchmarks de HumanEval, MMLU ni similares en este repositorio, por lo que el rendimiento real en codigo debe validarse por el usuario.
- Contexto no documentado: se desconoce la ventana de contexto efectiva en este fichero GGUF, lo que impide planificar cargas de trabajo con documentos largos.
- Idiomas no especificados: la model card no detalla cobertura linguistica; no se puede asumir buen rendimiento en castellano sin pruebas.
- Formato GGUF: no apto para fine-tuning directo ni para runtimes que solo aceptan safetensors (vLLM, TGI en configuracion estandar).
- Backend de referencia retirado: las cifras de rendimiento se obtuvieron con un backend Vulkan que ya no existe en el motor 1bit, por lo que no son representativas de la ruta actual.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; deben asumirse los del modelo base Qwen3-Coder, no evaluados aqui.
- Licencia Apache 2.0: permite uso comercial, pero obliga a conservar avisos de licencia y atribucion al modelo base y a la cuantizacion original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3-Coder-30B-A3B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Cuantizacion original: https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Pagina de familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
