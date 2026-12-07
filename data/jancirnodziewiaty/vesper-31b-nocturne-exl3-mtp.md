# jancirnodziewiaty/Vesper-31B-Nocturne-exl3-mtp

## Resumen

Vesper-31B-Nocturne-exl3-mtp es un paquete de pesos cuantizados en formato exl3 para el modelo base ReadyArt/Vesper-31B-Nocturne, un ajuste fino de 31.000 millones de parametros construido sobre la familia Gemma. Lo publica el usuario jancirnodziewiaty y su proposito es ofrecer una version lista para ejecutar en hardware de consumo, concretamente en tarjetas graficas con 16 GB de VRAM, mediante una cuantizacion de 2,5 bits por peso.

El paquete incluye dos componentes: los pesos del modelo cuantizado (carpeta `exl3-2.5bpw/`, 12,6 GiB en dos shards) y un drafter MTP de cuatro capas (carpeta `mtp-b4/`, 0,31 GiB) derivado de google/gemma-4-31B-it-assistant, que habilita decodificacion especulativa multi-token. El conjunto ocupa 13,9 GB en el repositorio.

Es relevante para desarrolladores que quieran desplegar un modelo de 31B en una unica GPU consumer con contexto largo (hasta unos 131.000 tokens segun la model card) sin renunciar a tecnicas de aceleracion de inferencia. El unico runtime soportado es exllamav3, por lo que no es compatible con llama.cpp, Ollama ni vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma (familia Gemma 4 de 31B, segun el drafter de referencia); detalles exactos no disponibles |
| Parametros totales | 31.000 millones (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta ~131.000 tokens con MTP en 16 GB de VRAM (segun la model card) |
| Tipos de cuantizacion | exl3 a 2,5 bits por peso (scale mul 1.25) |
| Idiomas soportados | no disponible |
| Licencia | no disponible; hereda la licencia del modelo base ReadyArt/Vesper-31B-Nocturne |
| Formato de pesos | safetensors en formato exl3 (exllamav3), en dos shards mas indice; drafter MTP en exl3 |

## Arquitectura y entrenamiento

La model card no documenta el entrenamiento del modelo base: no se indican numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo unico deducible es que Vesper-31B-Nocturne es un ajuste fino de un modelo de la familia Gemma de 31B, dado que el drafter MTP procede de google/gemma-4-31B-it-assistant y la serie de cuantizaciones comparte ese mismo cabezal entre todos los ajustes basados en Gemma.

La innovacion tecnica del paquete es la combinacion de cuantizacion agresiva (2,5 bpw) con un drafter MTP de cuatro capas para decodificacion especulativa multi-token. El drafter no esta ajustado por finetune: es un cabezal generico convertido a exl3 y compartido en la serie. Esta combinacion es la que permite, segun el autor, mantener contexto de ~131k tokens en una GPU de 16 GB. El runtime exllamav3 es obligatorio; los pesos no son cargables en otros motores de inferencia.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Gemma 4 de 31B, aunque la model card no detalla capacidades concretas.
- Decodificacion especulativa multi-token mediante el drafter MTP incluido, que acelera la generacion.
- Contexto largo: hasta aproximadamente 131.000 tokens en configuracion de 16 GB con MTP.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponibles.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision, audio o modo thinking: no disponibles.
- Codigo y matematicas: no disponibles de forma explicita; dependen del modelo base, sin datos publicados aqui.

## Casos de uso

- Despliegue local en GPU consumer: el paquete esta disenado para caber en una tarjeta de 16 GB con contexto de ~131k tokens, lo que permite ejecutar un modelo de 31B en estaciones de trabajo sin GPUs de datacenter.
- Procesamiento de documentos largos: con ventana de ~131k tokens se pueden analizar contratos, informes o bases de codigo extensas en una sola pasada, siempre que el modelo base rinda bien en tareas de comprension long-context.
- Generacion asistida de texto en local: escritura, resumen y reescritura en entornos sin conexion o con requisitos de privacidad, gracias a que todo el pipeline corre en una sola GPU.
- Prototipado de aplicaciones con decodificacion especulativa: util para evaluar el impacto del drafter MTP en latencia antes de invertir en infraestructura mayor.
- Experimentacion e investigacion: comparar el rendimiento de un ajuste fino de 31B cuantizado a 2,5 bpw frente a versiones de mayor precision en tareas concretas.
- Base para pipelines de inferencia con exllamav3: integrable en servicios propios que ya usen este runtime y necesiten un modelo de 31B con contexto largo y baja huella de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,6 GiB para los pesos del modelo mas 0,31 GiB del drafter; en total unos 13 GiB, que dejan margen para cache KV en una GPU de 16 GB.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 4070 Ti Super y otras tarjetas de 16 GB o mas; en GPUs de datacenter (A100, H100) cabe con holgura y permite contextos mayores.
- Cabe en GPU consumer: si, en tarjetas de 16 GB con MTP y contexto de ~131k tokens segun el autor.
- Opciones de despliegue: exclusivamente exllamav3 (https://github.com/turboderp-org/exllamav3). No compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles; el drafter MTP esta pensado para reducir la latencia de decodificacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Runtime | Licencia |
|---|---|---|---|---|---|
| Vesper-31B-Nocturne-exl3-mtp | ~31B | ~131k (16 GB) | exl3 2,5 bpw | exllamav3 | no disponible (hereda del base) |
| ReadyArt/Vesper-31B-Nocturne | ~31B | no disponible | pesos completos | segun runtime | no disponible |
| google/gemma-4-31B-it-assistant | 31B (drafter) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bits por peso puede degradar la calidad respecto a los pesos originales del modelo base; no se publican evaluaciones que cuantifiquen esa perdida.
- Dependencia exclusiva de exllamav3: no hay soporte para otros motores, lo que limita la portabilidad y el despliegue en infraestructura estandar (vLLM, TGI).
- El drafter MTP es generico y compartido entre la serie de cuantizaciones; no esta ajustado especificamente para este finetune, por lo que la tasa de aceptacion de tokens especulativos puede variar.
- Licencia no declarada en el repositorio: hereda la del modelo base, que no se detalla; verificar antes de cualquier uso comercial.
- Idiomas soportados no documentados; no se puede asumir un rendimiento multilingue concreto.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, riesgo de alucinacion o sesgos.
- Repositorio sin descargas ni likes en el momento de la consulta; proyecto de autor individual sin validacion de la comunidad.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en produccion conviene validar las salidas y acotar el contexto efectivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jancirnodziewiaty/Vesper-31B-Nocturne-exl3-mtp
- Modelo base: https://huggingface.co/ReadyArt/Vesper-31B-Nocturne
- Origen del drafter MTP: https://huggingface.co/google/gemma-4-31B-it-assistant
- Runtime exllamav3: https://github.com/turboderp-org/exllamav3
