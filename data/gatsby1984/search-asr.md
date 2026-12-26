# Gatsby1984/Search-ASR

## Resumen

Search-ASR es un modelo de reconocimiento automático del habla (ASR) entrenado para resolver la ortografía de entidades emergentes y de cola larga mediante la búsqueda en la web durante la inferencia. Lo desarrolla el equipo QwenAudio (FunResearch) y parte del modelo base Qwen/Qwen3-Omni-30B-A3B-Instruct, sobre el que aplica un ajuste fino orientado a agentes de voz con capacidad de uso de herramientas.

El problema que aborda es concreto: los sistemas ASR habituales transcriben de forma literal nombres propios poco frecuentes (marcas, productos, entidades recién aparecidas) y cometen errores ortográficos que ningún paso posterior corrige. Search-ASR aprende a detectar esas incertidumbres, emitir consultas de búsqueda web, verificar la evidencia recuperada y transcribir la entidad de forma fiel al audio.

Su relevancia actual radica en que combina un modelo omni-modal MoE de aproximadamente 31.700 millones de parámetros totales (heredados del base) con un bucle de razonamiento multi-turno y uso de herramientas. El paper asociado reporta un 53,1 % menos de WER en inglés y un 25,5 % menos de CER en chino frente a Qwen3-Omni, medido sobre 498 enunciados en inglés y 395 en chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 Omni MoE (arquitectura del modelo base `qwen3_omni_moe`) con ajuste fino para agentes de búsqueda |
| Parametros totales | 31.719.205.488 (31,72 mil millones, segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio incluye el checkpoint final en BF16) |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache-2.0 (pesos y codigo); benchmarks CC BY 4.0 |
| Formato de pesos | safetensors (BF16), con tokenizer, chat template y configuracion incluidos |
| Tamano del repositorio | 63,5 GB |
| Pipeline declarado | no disponible |
| Descargas / likes | 30 / 1 |

## Arquitectura y entrenamiento

Search-ASR no es un modelo entrenado desde cero: es un ajuste fino del modelo Qwen3-Omni-30B-A3B-Instruct, un modelo omni-modal con arquitectura Mixture-of-Experts cuyos pesos suman 31,72 mil millones de parametros. El repositorio conserva la configuracion original del modelo base (`qwen3_omni_moe`), las etiquetas de vision y audio y el formato de pesos safetensors en BF16.

El entrenamiento se centra en una tarea nueva: el ASR consciente de entidades con búsqueda web. Segun la documentacion del proyecto, el modelo aprende a escuchar el audio, emitir consultas de busqueda para verificar la grafia de entidades inciertas y usar la evidencia recuperada para transcribir correctamente. El protocolo de evaluacion del paper indica un maximo de 7 turnos y hasta 3 llamadas por herramienta, con un modo opcional de RAG vacio (`legacy_empty_rag`) y busqueda web via Serper. No se publica el numero de tokens de entrenamiento ni la composicion del dataset: el autor indica explicitamente que los datos de entrenamiento, los plugins de recompensa, los pipelines de sintesis y el RAG interno no se incluyen en el repositorio. Tampoco se detalla si se empleo RLHF o DPO en esta fase de ajuste.

## Capacidades

- Transcripcion de voz a texto (ASR) en ingles y chino, con enfasis en precision ortografica de entidades.
- Busqueda web automatizada como herramienta durante la inferencia para verificar grafias dudosas.
- Razonamiento multi-turno y agente: hasta 7 turnos y hasta 3 llamadas por herramienta segun el protocolo del paper.
- Innovacion concreta documentada: un trayecto de ejemplo en el paper resuelve una consulta web de "Quin 3.8 Max" a la entidad correcta "Qwen 3.8-Max".
- Hereda del base Qwen3-Omni sus capacidades omni-modales (audio y vision), aunque la orientacion explicita del ajuste es ASR con busqueda.
- Salida unicamente en texto.
- La model card menciona su uso con un runtime de inferencia con herramientas habilitadas, con clave de Serper y una peticion de preflight facturable.

## Casos de uso

- Transcripcion de teleconferencias o podcast con marcas y productos recien lanzados: el modelo puede buscar en la web la grafia correcta de una entidad escuchada con baja confianza, cosa que un ASR puro no puede hacer.
- Generacion de subtitulos de producto y material tecnico: nombres de modelos, chips o librerias poco frecuentes se verifican antes de aparecer en el texto final, reduciendo errores que resultan caros de corregir en postproduccion.
- Actas y minutas de reuniones en sectores con jerga: nombres de proveedores, clientes o referencias legales poco comunes se transcriben con evidencia recuperada, no con el mejor candidato acustico.
- Sistemas de atencion al cliente con ASR de apoyo: el agente puede confirmar nombres de productos y codigos antes de responder, gracias al bucle de busqueda y verificacion.
- Pipelines de evaluacion de entidades en audio: la metrica `entity_strict_recall` documentada en el paper permite medir recall exacto de entidades en proyectos de ASR especializado.
- Investigacion en agentes de voz: sirve como punto de partida reproducible (checkpoint BF16, tokenizer, chat template) para estudiar uso de herramientas en tareas de reconocimiento de voz.
- Indexacion de archivos audiovisuales: transcripciones mas fieles de nombres propios mejoran la recuperacion posterior sobre el texto indexado.

## Benchmarks y rendimiento

La model card solo reporta el resumen de resultados del paper; no se publican tablas numericas completas en la informacion disponible.

| Metrica | Resultado reportado | Contexto |
|---|---|---|
| Reduccion de WER en ingles | 53,1 % menos frente a Qwen3-Omni | 498 enunciados en ingles |
| Reduccion de CER en chino | 25,5 % menos frente a Qwen3-Omni | 395 enunciados en chino |
| Metrica auxiliar | `entity_strict_recall` | Coincidencia exacta de subcadena, insensible a mayusculas, tras normalizacion; sin coincidencia difusa ni semantica |

Los resultados son del paper original y no se han vuelto a evaluar en esta subida. Los sistemas de codigo cerrado se evaluaron en septiembre de 2026 segun el texto del paper.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Con 31,72 mil millones de parametros en BF16, el peso en memoria ronda los 63 GB (coherente con el tamano del repositorio, 63,5 GB), sin contar activaciones ni el runtime de herramientas.
- GPU recomendadas: tarjetas con capacidad para alojar el checkpoint en BF16 (no se especifican modelos concretos en la informacion disponible).
- Compatibilidad con GPU de consumo: no es viable en configuracion completa; se requeriria cuantizacion, cuyos formatos no se detallan en la model card.
- Opciones de despliegue: el autor instruye descargar el modelo con `huggingface_hub` (`hf download Gatsby1984/Search-ASR --local-dir runtime/search-asr`) y ejecutarlo con un runtime de inferencia habilitado para herramientas; la busqueda web requiere una clave de Serper y una peticion de preflight facturable.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Search-ASR | 31,72 mil millones (dato de pesos del Hub) | no disponible | Apache-2.0 | ASR con busqueda web y uso de herramientas |
| Qwen3-Omni-30B-A3B-Instruct (base) | no disponible en la informacion | no disponible | no disponible | Modelo omni-modal instructivo general |
| Otros sistemas ASR comparables | no disponible | no disponible | no disponible | no disponible |

El paper, segun la model card, evaluo sistemas de codigo cerrado en septiembre de 2026, pero los nombres y cifras concretos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: el propio autor indica que los resultados de busqueda en vivo pueden variar o ser incorrectos, por lo que la salida del modelo depende de la calidad de la evidencia recuperada.
- Idiomas: la model card declara soporte unicamente de ingles y chino; otros idiomas no estan documentados.
- Restricciones de licencia: pesos y codigo bajo Apache-2.0, benchmarks bajo CC BY 4.0; los componentes de terceros incluidos conservan sus propias licencias.
- Reproducibilidad: los datos de entrenamiento privados, plugins de recompensa, pipelines de sintesis y RAG interno no se distribuyen con el modelo, por lo que el ajuste no es completamente reproducible.
- Produccion: requiere un runtime de inferencia con herramientas y una clave de Serper; el preflight de arranque genera coste facturable, y el protocolo del paper limita a 7 turnos y 3 llamadas por herramienta.
- Salida: el modelo solo genera texto, sin audio de salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gatsby1984/Search-ASR
- Paper (arXiv): https://arxiv.org/abs/2612.38649
- PDF del paper: https://arxiv.org/pdf/2612.38649v1
- Codigo: https://github.com/QwenAudio/FunResearch/tree/main/Search-ASR
- Ejemplos de despliegue: https://github.com/QwenAudio/FunResearch/tree/main/Search-ASR/examples/search_asr
- Modelo base: Qwen/Qwen3-Omni-30B-A3B-Instruct
