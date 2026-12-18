# jancirnodziewiaty/Vesper-31B-Nocturne-exl3-mtp

## Resumen

Vesper 31B Nocturne - exl3 + MTP es una cuantizacion en formato EXL3 del modelo base ReadyArt/Vesper-31B-Nocturne, publicada por el usuario jancirnodziewiaty. El repositorio incluye los pesos cuantizados del modelo en dos variantes (4.0 y 2.5 bits por peso) junto con un drafter MTP (multi-token prediction) de 4 capas convertido tambien a EXL3, pensado para acelerar la decodificacion especulativa mediante exllamav3.

El objetivo del paquete es reducir los requisitos de VRAM de un modelo de 31.000 millones de parametros hasta niveles compatibles con GPUs de consumo: la variante de 4 bpw ocupa 17,7 GiB y la de 2,5 bpw ocupa 12,6 GiB, permitiendo ejecutar el modelo con contexto de aproximadamente 131.000 tokens en tarjetas de 24 GB y 16 GB respectivamente, siempre con el drafter MTP activado.

La relevancia de esta publicacion radica en que ofrece un shelf de cuantizacion listo para usar con exllamav3 sobre un finetune de la familia Gemma (el drafter proviene de google/gemma-4-31B-it-assistant), lo que facilita el despliegue local de un modelo de 31B con contexto largo en hardware asequible. No obstante, la model card no documenta arquitectura, datos de entrenamiento, licencia ni benchmarks del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el drafter MTP deriva de google/gemma-4-31B-it-assistant) |
| Parametros totales | 31B (segun el nombre del modelo base; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | ~131.000 tokens (con MTP drafting, segun la model card) |
| Tipos de cuantizacion | EXL3 a 4.0 bits por peso (scale mul 1) y 2.5 bits por peso (scale mul 1.25); drafter MTP en EXL3 |
| Idiomas soportados | no disponible |
| Licencia | no disponible (hereda la licencia del modelo base, no especificada) |
| Formato de pesos | safetensors en formato EXL3 (exllamav3); 4bpw: tres shards + indice (17,7 GiB); 2.5bpw: dos shards + indice (12,6 GiB); mtp-b4: 0,31 GiB |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Vesper-31B-Nocturne ni sobre su proceso de entrenamiento (datos, numero de tokens, composicion del dataset, RLHF/DPO). El unico dato tecnico relevante es que el drafter MTP incluido en `mtp-b4/` es una cabeza de prediccion multi-token de 4 capas convertida a EXL3, cuyo origen es google/gemma-4-31B-it-assistant. Segun la model card, este drafter es compartido entre las cuantizaciones basadas en Gemma de la misma serie y no se ajusta especificamente para cada finetune.

La innovacion tecnica principal del paquete es la combinacion de cuantizacion EXL3 (formato de exllamav3) con decodificacion especulativa mediante MTP, lo que permite mantener un contexto de ~131k tokens dentro de 24 GB (4 bpw) o 16 GB (2.5 bpw) de VRAM. El uso requiere cargar el modelo desde la carpeta de cuantizacion y adjuntar el drafter desde `mtp-b4/` con el cargador exllamav3.

## Capacidades

- Generacion de texto autoregresiva con decodificacion especulativa acelerada mediante el drafter MTP.
- Contexto largo de aproximadamente 131.000 tokens con MTP drafting activado.
- Capacidades especificas del finetune Vesper-31B-Nocturne: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Despliegue local de un modelo de 31B en GPU de consumo: la variante 2.5bpw (12,6 GiB) permite ejecutar el modelo con MTP en tarjetas de 16 GB, y la variante 4bpw (17,7 GiB) en tarjetas de 24 GB, habilitando inferencia local sin depender de servicios en la nube.
- Procesamiento de documentos largos: el contexto de ~131k tokens permite analizar contratos, informes o libros completos en una sola pasada sin fragmentar el texto, util para resumen y extraccion de informacion.
- Asistentes conversacionales de contexto extendido: mantener historiales de conversacion muy largos (multi-turno) sin truncar, gracias a la ventana de ~131k tokens y a la aceleracion MTP que reduce la latencia en generaciones largas.
- Investigacion sobre cuantizacion y decodificacion especulativa: el repositorio sirve como referencia reproducible para evaluar el impacto de EXL3 a 4.0 y 2.5 bpw y del drafter MTP en calidad y velocidad de inferencia.
- Entornos con VRAM limitada para prototipado: la variante 2.5bpw permite probar un modelo de 31B en estaciones de trabajo modestas antes de escalar a hardware mayor.
- Integracion en pipelines con exllamav3: al requerir exclusivamente el cargador exllamav3, encaja en flujos que ya usan este runtime para servir modelos cuantizados con baja latencia.
- Generacion de codigo o razonamiento: no se puede confirmar su idoneidad porque la model card no documenta capacidades especificas del finetune base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 17,7 GiB para la variante 4bpw (19,0 GB decimales) y 12,6 GiB para la 2.5bpw (13,5 GB decimales), mas 0,31 GiB del drafter MTP y el overhead de contexto KV.
- GPU recomendadas: tarjetas de 24 GB para 4bpw (por ejemplo RTX 3090, RTX 4090 o reparto con 24 GB de VRAM total) y tarjetas de 16 GB para 2.5bpw.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (4bpw) y en GPUs de 16 GB (2.5bpw), segun la model card.
- Opciones de despliegue: exllamav3 (unico runtime indicado; requiere cargar el modelo desde la carpeta de cuantizacion y adjuntar el drafter de `mtp-b4/`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la model card solo indica que el MTP drafting permite alcanzar ~131k de contexto en los tamanos de VRAM citados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Vesper 31B Nocturne exl3 (este repo) | 31B | ~131k (con MTP) | EXL3 4.0/2.5 bpw + drafter MTP | no disponible | Requiere exllamav3; 17,7 GiB (4bpw) / 12,6 GiB (2.5bpw) |
| ReadyArt/Vesper-31B-Nocturne | 31B | no disponible | safetensors (base) | no disponible | Modelo base del que derivan los pesos cuantizados |
| google/gemma-4-31B-it-assistant | no disponible | no disponible | no disponible | no disponible | Origen del drafter MTP de 4 capas incluido en `mtp-b4/` |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La model card no documenta la licencia del modelo base; el autor indica que los pesos heredan la licencia upstream, pero esta no se especifica, por lo que el uso comercial no puede confirmarse.
- No hay informacion sobre sesgos, idiomas soportados ni calidad del finetune base Vesper-31B-Nocturne.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni evaluaciones publicadas.
- La cuantizacion a 2.5 bpw puede degradar la calidad respecto a 4 bpw o al modelo base en precision completa; no se aportan mediciones.
- El paquete solo es utilizable con exllamav3; no se garantiza compatibilidad con otros runtimes (vLLM, llama.cpp, TGI).
- El drafter MTP no esta ajustado especificamente para este finetune, segun la propia model card, lo que puede limitar la tasa de aceptacion de la decodificacion especulativa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- La fecha de creacion del repositorio (diciembre de 2026) y la ausencia de documentacion adicional aconsejan verificar la integridad de los pesos antes de usarlos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/jancirnodziewiaty/Vesper-31B-Nocturne-exl3-mtp
- Modelo base: https://huggingface.co/ReadyArt/Vesper-31B-Nocturne
- Drafter MTP (origen): https://huggingface.co/google/gemma-4-31B-it-assistant
- Cargador exllamav3: https://github.com/turboderp-org/exllamav3
