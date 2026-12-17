# jancirnodziewiaty/Swish-31B-Final-exl3-mtp

## Resumen

Swish-31B-Final-exl3-mtp es una cuantizacion en formato EXL3 (exllamav3) del modelo base ReadyArt/Swish-31B-Final, publicada por el usuario jancirnodziewiaty. El repositorio incluye dos variantes cuantizadas del modelo (4,0 bpw y 2,5 bpw) junto con un drafter MTP (multi-token prediction) de 4 capas convertido tambien a EXL3, pensado para acelerar la decodificacion especulativa con el motor exllamav3. El modelo base tiene 31B parametros y, segun la model card, es de arquitectura tipo Gemma (el drafter proviene de google/gemma-4-31B-it-assistant).

La relevancia de esta publicacion es practica: permite ejecutar un modelo de 31B en GPUs de consumo (24 GB para la variante 4bpw y 16 GB para la 2.5bpw) con ventanas de contexto de aproximadamente 131k tokens gracias a la decodificacion especulativa con el drafter MTP. No es un modelo nuevo, sino un paquete de pesos cuantizados listo para usar con exllamav3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base derivada de Gemma, segun el drafter asociado); cuantizacion EXL3 |
| Parametros totales | 31B (modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | ~131k tokens (con MTP drafting, segun la model card) |
| Tipos de cuantizacion | EXL3 4,0 bpw (scale mul 1) y EXL3 2,5 bpw (scale mul 1,25) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (hereda la licencia del modelo base, no especificada en la informacion) |
| Formato de pesos | safetensors en formato EXL3 (exllamav3), con shards e indice; drafter MTP en EXL3 |

Variantes del repositorio (tamano total del repo: 32,9 GB):

| Variante | Formato | Tamano | Notas |
|---|---|---|---|
| exl3-4bpw/ | EXL3, 4,0 bits por peso | 17,7 GiB (19,0 GB decimales) | Modelo, tres shards mas indice |
| exl3-2.5bpw/ | EXL3, 2,5 bits por peso | 12,6 GiB (13,5 GB decimales) | Modelo, dos shards mas indice |
| mtp-b4/ | EXL3 MTP drafter, cabeza de 4 capas | 0,31 GiB | Drafter para decodificacion especulativa |

## Arquitectura y entrenamiento

El modelo base es ReadyArt/Swish-31B-Final, un finetune de 31B parametros cuya arquitectura subyacente es de tipo Gemma (la model card indica que el drafter MTP esta "compartido entre los cuants basados en Gemma de esta serie"). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el finetune base.

La innovacion tecnica de este repositorio es el empaquetado para exllamav3: pesos cuantizados en EXL3 a dos tasas de bits (4,0 y 2,5 bpw) mas un drafter MTP de 4 capas derivado de google/gemma-4-31B-it-assistant y convertido a EXL3. El drafter se usa para decodificacion especulativa multi-token, lo que permite sostener contextos de ~131k tokens en GPUs de 16-24 GB. El drafter no esta ajustado por finetune: es generico para la serie de cuants basados en Gemma.

## Capacidades

- Generacion de texto autoregresiva con el modelo base de 31B.
- Decodificacion especulativa multi-token (MTP) mediante el drafter incluido en mtp-b4/, con ganancias de velocidad en generacion.
- Contexto largo de aproximadamente 131k tokens con MTP drafting activo.
- Capacidades de razonamiento, codigo y matematicas: no disponible en la informacion proporcionada (dependen del modelo base).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Inferencia local de un modelo de 31B en GPU de consumo: con la variante 2.5bpw (12,6 GiB) cabe en una GPU de 16 GB y con la 4bpw (17,7 GiB) en una de 24 GB, lo que permite desplegar un modelo grande en estaciones de trabajo sin GPU de datacenter.
- Asistentes de contexto largo: la combinacion de ~131k tokens de contexto con MTP drafting hace viable procesar documentos extensos (contratos, informes, codebases) en una sola pasada en hardware de gama alta de consumo.
- Generacion de codigo asistida en local: el modelo base de 31B puede usarse como copiloto en IDE o como backend de completado, con la ventaja de no enviar codigo a servicios externos; la cuantizacion 4bpw prioriza calidad sobre el ahorro de VRAM.
- Procesamiento por lotes en un unico servidor: exllamav3 permite cargar el modelo y el drafter y servir peticiones concurrentes; el drafter reduce la latencia por token, lo que mejora el throughput en cargas de generacion larga.
- Evaluacion y comparacion de cuantizaciones: el repositorio ofrece dos niveles de bpw del mismo modelo, lo que permite medir la degradacion de calidad entre 4,0 y 2,5 bpw sobre el mismo base para elegir el compromiso adecuado.
- Prototipado de pipelines de decodificacion especulativa: el drafter MTP en EXL3 sirve como banco de pruebas para integrar decodificacion especulativa en aplicaciones propias con exllamav3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~17,7 GiB para la variante 4bpw y ~12,6 GiB para la 2.5bpw, mas ~0,31 GiB del drafter MTP y el overhead de contexto KV cache (que crece con los ~131k tokens de contexto).
- GPU recomendadas: segun la model card, la 4bpw cabe en una tarjeta de 24 GB (o repartida con 24 GB de VRAM total) y la 2.5bpw en una de 16 GB, ambas con MTP drafting a ~131k de contexto. No se especifican modelos concretos (RTX 4090, A100, H100, etc.).
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (4bpw) y 16 GB (2.5bpw).
- Opciones de despliegue: exclusivamente exllamav3 (loader indicado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible (la model card solo indica que el MTP drafting permite sostener ~131k de contexto en los tamanos de VRAM citados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swish-31B-Final-exl3-mtp (este) | 31B | ~131k (con MTP) | EXL3 4,0 y 2,5 bpw + drafter MTP | no disponible (hereda del base) | Hugging Face, requiere exllamav3 |
| ReadyArt/Swish-31B-Final (base) | 31B | no disponible | pesos originales del finetune | no disponible | Hugging Face |
| google/gemma-4-31B-it-assistant (origen del drafter) | no disponible | no disponible | MTP head | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bpw implica una perdida de calidad frente a 4,0 bpw y frente a los pesos originales; no hay benchmarks publicados que cuantifiquen esa degradacion.
- El drafter MTP es generico para la serie de cuants basados en Gemma y no esta ajustado al finetune Swish-31B-Final, por lo que la tasa de aceptacion de tokens especulativos puede variar.
- La licencia no esta especificada en la informacion; la model card indica que los pesos heredan la licencia upstream del modelo base, que debe consultarse antes de cualquier uso comercial.
- El modelo solo es utilizable con exllamav3; no hay conversion a GGUF ni soporte documentado en otros motores, lo que limita la portabilidad.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni capacidades de tool calling; deben evaluarse contra el modelo base antes de usar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- El contexto de ~131k tokens con MTP drafting depende del presupuesto de VRAM; con contextos muy largos el KV cache puede exceder la VRAM disponible en tarjetas de 16-24 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jancirnodziewiaty/Swish-31B-Final-exl3-mtp
- Modelo base: https://huggingface.co/ReadyArt/Swish-31B-Final
- Origen del drafter MTP: https://huggingface.co/google/gemma-4-31B-it-assistant
- Loader exllamav3: https://github.com/turboderp-org/exllamav3
