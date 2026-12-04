# jucee/Amazon-Ergo-GGUF

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon, con 1,1 billones de parametros totales y aproximadamente 55.000 millones de parametros activos por token. Esta ficha concreta, publicada por el usuario `jucee`, no es el modelo original sino una cuantizacion en formato GGUF pensada para ejecutarse en Apple Silicon mediante la aplicacion Jucee, una app macOS de codigo abierto (Apache 2.0) orientada a inferencia local de modelos grandes.

La relevancia de esta publicacion radica en que demuestra la viabilidad de ejecutar un modelo de escala billonaria en hardware de consumo profesional: el autor reporta inferencia totalmente residente en un Mac Studio M5 Ultra de 256 GB combinado con un MacBook Pro M5 Max de 128 GB mediante Tensor Parallelism asimetrico sobre Thunderbolt 5 RDMA. El fichero principal, `Ergo-IQ2_XXS-Q2_K.gguf`, ocupa 342,83 GiB en disco y requiere unos 334,83 GiB de pesos residentes, con 8 GiB de embeddings en SSD.

Se trata de un artefacto de cuantizacion muy agresiva (IQ2_XXS / Q2_K) del modelo base `Amazon-FMR/Ergo`, originalmente cuantizado por Salvatore Sanfilippo (`antirez`) para su proyecto DwarfStar. La model card no documenta las capacidades del modelo base ni sus idiomas soportados, por lo que buena parte de las especificaciones funcionales quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer (detalles no disponibles) |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones (aproximado, segun la model card) |
| Longitud de contexto | Hasta 128K verificado en benchmarks del autor; maximo nativo no disponible |
| Tipos de cuantizacion | IQ2_XXS / Q2_K (fichero principal); Q8_0 para el modelo borrador DSpark; MXFP4 sharded GGUF anunciado como proximo |
| Idiomas soportados | no disponible |
| Licencia | Amazon Ergo Open-Weights License (incluye Exhibit A, Acceptable Use Policy) |
| Formato de pesos | GGUF |
| Tamano en disco | 342,83 GiB (fichero principal) |
| Pesos residentes en memoria | 334,83 GiB (8 GiB de embeddings en SSD) |
| Modelo base | Amazon-FMR/Ergo |

## Arquitectura y entrenamiento

La informacion disponible confirma que Amazon Ergo es un modelo mixture-of-experts con 1,1 billones de parametros totales y unos 55.000 millones activos por token, lo que situa la relacion de activacion en torno al 5 %. No se detalla en la model card proporcionada el numero de expertos, la estrategia de enrutamiento, la composicion del dataset de entrenamiento ni si se aplicaron fases de RLHF o DPO.

El aspecto tecnico mas destacado de esta publicacion es el soporte de decodificacion especulativa sin perdida mediante un modelo borrador denominado Ergo-DSpark en cuantizacion Q8_0, convertido desde `Amazon-FMR/Ergo-dspark`. Segun las mediciones del autor, el uso de DSpark eleva el decode de 17,3 tok/s en media (decode plano) a 32,8 tok/s en el rango de 8K a 128K de contexto. Tambien se menciona la implementacion de Tensor Parallelism asimetrico sobre Thunderbolt 5 RDMA para repartir el modelo entre dos maquinas Apple Silicon.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generacion de codigo: los benchmarks del autor distinguen explicitamente entre prompts de prosa y de codigo, lo que sugiere evaluacion en ambos dominios, aunque no se aportan metricas de calidad.
- Procesamiento de contexto largo: el autor verifica funcionamiento hasta 128K tokens en su configuracion de dos maquinas.
- Decodificacion especulativa con modelo borrador DSpark (aceleracion de inferencia, no capacidad funcional nueva).
- Soporte de tool calling, agentes y multilingue: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Inferencia local de un modelo de escala billonaria en estudio o laboratorio: un equipo con un Mac Studio de 512 GB o con dos Macs unidos por Thunderbolt 5 puede ejecutar el modelo de forma totalmente residente sin depender de la nube, util para experimentacion con privacidad de datos.
- Procesamiento de documentos largos en local: con contexto verificado de hasta 128K tokens, el modelo puede resumir o analizar contratos, informes o bases de codigo extensas sin enviar el contenido a un proveedor externo.
- Desarrollo y pruebas de aplicaciones sobre Apple Silicon: la integracion con Jucee (descarga, verificacion y lanzamiento automaticos desde el menu Models -> Downloads) facilita montar un entorno de pruebas reproducible para pipelines de generacion de texto.
- Evaluacion de tecnicas de decodificacion especulativa: el par Ergo + DSpark Q8 sirve como banco de pruebas realista para medir el impacto de la decodificacion especulativa sin perdida en modelos MoE de gran escala.
- Investigacion sobre cuantizacion extrema: el fichero IQ2_XXS / Q2_K permite estudiar la degradacion de calidad de un MoE de 1,1T al comprimirlo a unos 2 bits por peso, comparando con el modelo base en BF16.
- Clústeres de escritorio para prototipado: la configuracion de Tensor Parallelism asimetrico sobre RDMA es un caso de uso directo para equipos que quieran validar arquitecturas de inferencia distribuida en hardware no-datacenter.
- Generacion de codigo en local con contexto largo: los benchmarks de decode con prompts de codigo (hasta 36,0 tok/s con DSpark a 64K) indican un rendimiento usable para asistencia de programacion en entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones de velocidad de inferencia del autor en su configuracion de hardware (Mac Studio M5 Ultra 256 GB + MacBook Pro M5 Max 128 GB, Tensor Parallelism asimetrico sobre Thunderbolt 5 RDMA, KV cache en frio, 128 tokens de salida). No se aportan resultados de calidad (MMLU, HumanEval, GSM8K u otros).

| Contexto | Prefill prosa / codigo (tok/s) | Decode plano (tok/s) | Decode DSpark Q8 prosa / codigo (tok/s) |
|---|---|---|---|
| 8K | 612 / 592 | 18,6 | 24,3 / 32,7 |
| 32K | 464 / 548 | 18,3 | 45,8 / 35,4 |
| 64K | 465 / 428 | 17,0 | 18,8 / 36,0 |
| 128K | 418 / 351 | 15,2 | 39,0 / 30,3 |

Medias reportadas por el autor entre 8K y 128K: 485 tok/s de prefill, 17,3 tok/s de decode plano y 32,8 tok/s con Ergo-DSpark. No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 334,83 GiB de pesos residentes, mas 8 GiB de embeddings que pueden residir en SSD. El fichero en disco ocupa 342,83 GiB.
- Configuraciones verificadas por el autor: un unico Mac de 512 GB con el modelo totalmente residente; dos Macs en Tensor Parallelism por Thunderbolt 5 (por ejemplo, 256 GB + 128 GB); o Macs de 64 GB o mas con streaming desde SSD.
- GPU: no aplica en el sentido tradicional; el modelo esta orientado a Apple Silicon con Metal. No hay datos de ejecucion en A100, H100 o RTX 4090, y el tamano del modelo hace inviable su residencia en GPUs de consumo convencionales.
- Opciones de despliegue: aplicacion Jucee para macOS (descarga, verificacion y lanzamiento automaticos). El formato GGUF es compatible con el ecosistema llama.cpp, aunque la model card solo documenta y garantiza el flujo con Jucee.
- Latencia y throughput: prefill medio de 485 tok/s y decode de 17,3 tok/s (plano) o 32,8 tok/s (con DSpark) en la configuracion de dos maquinas descrita.

## Comparativa con modelos similares

No disponible. La model card no proporciona comparaciones con otros modelos de escala similar, y no se dispone de datos de calidad que permitan una comparacion rigurosa con alternativas MoE de gran tamano.

## Limitaciones y advertencias

- Cuantizacion muy agresiva: IQ2_XXS / Q2_K implica una perdida de calidad no cuantificada respecto al modelo base en BF16; no hay evaluaciones publicadas que midan esa degradacion.
- Licencia restrictiva: la Amazon Ergo Open-Weights License incluye una Acceptable Use Policy (Exhibit A) que puede limitar usos comerciales o determinados casos de uso; es necesario revisar `LICENSE.md` antes de desplegar en produccion.
- Requisitos de hardware extremos: el modelo no cabe en ninguna GPU de consumo ni en la mayoria de configuraciones de servidor convencionales; el uso practico queda restringido a Macs de gran capacidad o clústeres de escritorio.
- Idiomas soportados no documentados: no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos del ingles sin evaluacion propia.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo conversacional de gran escala, debe asumirse el riesgo habitual y validar las salidas en produccion.
- Sesgos: no documentados; la model card no incluye informacion sobre evaluaciones de sesgo o seguridad.
- Rendimiento variable con la longitud de contexto: el decode con DSpark muestra alta varianza entre contextos (de 18,8 a 45,8 tok/s en prosa), por lo que las cifras medias no deben tomarse como garantia por consulta.
- Artefacto de terceros: esta publicacion la mantiene un usuario independiente (`jucee`), no Amazon; la trazabilidad y el soporte dependen de ese mantenedor.
- Fecha de creacion inusual (2026-12-04) en los metadatos de Hugging Face; conviene verificar la integridad de los ficheros antes de usarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jucee/Amazon-Ergo-GGUF
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Modelo borrador DSpark (Jucee): https://huggingface.co/jucee/Amazon-Ergo-DSpark
- Modelo borrador DSpark (Amazon): https://huggingface.co/Amazon-FMR/Ergo-dspark
- Cuantizacion original de antirez: https://huggingface.co/antirez/ergo-gguf
- Repositorio DwarfStar: https://github.com/antirez/ds4
- Aplicacion Jucee: https://jucee.ai
- Releases de Jucee (DMG): https://github.com/bitnautlabs/jucee/releases/latest
- Codigo fuente de Jucee: https://github.com/bitnautlabs/jucee
