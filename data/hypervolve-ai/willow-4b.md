# hypervolve-ai/Willow-4B

## Resumen

Willow-4B es un checkpoint multimodal de 4.547.291.949 parametros desarrollado por hypervolve-ai como paso intermedio dentro de su bucle de investigacion autonomo M-RSI (Hypervolve M-RSI Researcher) orientado a modelos de decision multimodal. En lugar de generar texto libre, el modelo responde multiples preguntas sobre el mismo texto o imagen en un unico pase forward: elige entre opciones, asigna valoraciones y devuelve bounding boxes. Su pipeline declarado en el Hub es `feature-extraction`, con arquitectura de backbone compartido entre cabezas de decision y de grounding.

El experimento consistio en adaptar un backbone fusionado (merge) mientras se entrenaban simultaneamente las cabezas de decision y grounding, con el objetivo de explorar estrategias de mezcla de pesos y balance de datos texto/vision. Se trata de un modelo de investigacion con 142 descargas y 2 likes en el momento de la consulta, publicado el 7 de diciembre de 2026 y actualizado el 31 de diciembre de 2026, con un repositorio de 18,2 GB en safetensors y codigo personalizado (`custom-code`).

Su relevancia actual reside en que aparece evaluado en el Decision Index 0.4.1 con puntuaciones publicas de 70,31 en texto y 77,11 en vision, y en que documenta un caso poco habitual de entrenamiento gestionado por un agente de investigacion automatico (26 lineas experimentales, 96 checkpoints congelados en la trayectoria Samara-4B). No obstante, la ficha del modelo carece de licencia, idiomas y datos de arquitectura detallados, lo que limita su uso en produccion sin verificacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone multimodal con cabezas de decision y grounding sobre backbone compartido; detalles de la arquitectura base no disponibles |
| Parametros totales | 4.547.291.949 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Libreria | transformers (requiere `custom-code`) |
| Pipeline | feature-extraction |
| Tamano del repositorio | 18,2 GB |
| Estado | Checkpoint intermedio de investigacion |

## Arquitectura y entrenamiento

Willow-4B parte de un backbone multimodal fusionado a partir de dos modelos parentales, combinando sus pesos completos en una proporcion 75 % / 25 %. Sobre esa mezcla se aplico un ajuste fino de 512 actualizaciones de optimizador sobre 2.048 ejemplos distintos: 872 de texto y 1.176 multimodales. Las actualizaciones afectaron a las cabezas de decision y de grounding, a las capas de lenguaje 16-31, a los bloques de vision 16-23 y al merger visual, de modo que las caracteristicas visuales y las capas que las consumen se adaptaran conjuntamente.

La peculiaridad tecnica es el proceso: el M-RSI Researcher selecciono autonomamente checkpoints parentales, ajusto el balance de datos de texto y vision y probo estrategias de entrenamiento y de fusion. La model card documenta la trayectoria en el caso de estudio Samara-4B (26 lineas experimentales y 96 checkpoints congelados) y ofrece una reproduccion interactiva de la busqueda. Respecto a la metodologia de evaluacion, se usaron puntuaciones visibles del Decision Index para seleccion de modelo, y uno de los dos parentes tuvo una etapa de entrenamiento con coincidencias exactas verificadas frente a 407 peticiones publicas de texto y 410 de vision; el autor declara cero coincidencias exactas entre los 2.048 ejemplos de la etapa final y las 140.178 peticiones de texto y 12.210 de vision del conjunto publico, aunque la comprobacion no mide duplicados cercanos ni exposicion previa en el pretraining. No se detallan tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO.

## Capacidades

- Respuesta multiple a varias preguntas sobre el mismo texto o imagen en un unico pase forward.
- Seleccion entre opciones (clasificacion de alternativas).
- Asignacion de valoraciones o ratings.
- Localizacion de objetos mediante bounding boxes (cabeza de grounding).
- Extraccion de caracteristicas (`feature-extraction`) como pipeline principal.
- Procesamiento multimodal: texto e imagen.
- Toma de decisiones en entornos con estado estructurado (la model card describe el uso en juegos y tareas de tipo agente).
- Soporte de tool calling / function calling: no disponible.
- Modo de razonamiento explicito o etiquetas think: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades de audio o video nativas: no disponibles (los demos de video pertenecen al modelo hermano Samara-4B).

## Casos de uso

- Clasificacion y enrutado de documentos: en un unico pase, el modelo puede responder a varias preguntas de si/no o de seleccion multiple sobre el mismo documento, lo que reduce el numero de llamadas al modelo en tuberias de triaje documental.
- Extraccion de campos y localizacion en formularios: la combinacion de preguntas de opcion y de bounding boxes permite devolver el campo seleccionado y su region en la imagen, util en captura de documentos y verificacion de recibos.
- Control de calidad visual en linea de produccion: dado un fotograma o una imagen de producto, el modelo asigna una valoracion y elige entre categorias de defecto predefinidas, sin generar texto libre que requiera parseo posterior.
- Agentes para entornos con estado estructurado: la model card describe su uso en un juego de arena con estado (Boomerang Arena) donde el modelo decide atacar, esquivar o recuperar; el mismo esquema sirve para politicas de control en entornos simulados con observaciones tipadas.
- Seleccion de material audiovisual: como la familia Samara-4B demuestra en Video Cut, el modelo puede servir para elegir entre clips o planos candidatos y marcar puntos de corte segun un brief, valorando cada opcion en un mismo pase.
- Automatizacion de tareas de oficina sobre tablas y extractos: el gemelo Samara-4B muestra el llenado de hojas a partir de registros de recepcion y el emparejamiento de cabeceras con cifras; Willow-4B, con las mismas cabezas de decision y grounding, encaja en comprobaciones de correspondencia campo-valor.
- Moderacion y verificacion de contenido multimodal: al puntuar imagenes y texto contra criterios cerrados, es adecuado para bandejas de revision donde se necesita una puntuacion y una region senalada, no una explicacion extensa.

## Benchmarks y rendimiento

Resultados publicados en Decision Index 0.4.1 (fecha 2026-12-31):

| Panel | Full | Public | Componentes privados |
|---|---:|---:|---|
| Texto | 55,84 | 70,31 | Same Skills 59,27 · New Domains 39,35 |
| Vision | 69,06 | 77,11 | Privado 61,00 |

Notas de lectura: el Texto Full combina Same Skills (60 %) y New Domains (40 %) con equating, ponderaciones; la tabla muestra las puntuaciones brutas de cada componente. Vision Full da el mismo peso a Public y Private. La ejecucion original publica v0.3 registro 70,31 en texto y 77,05 en vision y completo las 140.178 peticiones de texto y 12.210 de vision.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.547.291.949 parametros, en BF16 se situa en torno a 9 GB de pesos mas activaciones; en FP16, similar; en una cuantizacion de 8 bits, aproximadamente 4,5-5 GB, y en 4 bits, unos 2,5-3 GB. No hay cuantizaciones publicadas en el repositorio.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para lotes grandes y mayor contexto; gama profesional con 16-24 GB (RTX 4090, RTX A6000) suficiente para inferencia en BF16 con lotes pequenos.
- Cabe en GPU de consumo: si, en BF16 cabria en RTX 4090/RX 7900 XTX de 24 GB y en tarjetas de 16 GB con margen ajustado; no se garantiza en GPUs de 8 GB sin cuantizacion.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via soportada por la libreria declarada; vLLM, llama.cpp, Ollama y TGI no estan confirmados y dependen de que el codigo personalizado exponga una interfaz compatible.
- Latencia y throughput estimados: no disponibles. El repositorio pesa 18,2 GB, muy por encima de los pesos puros, lo que apunta a inclusion de codigo y artefactos adicionales que conviene inspeccionar antes de planificar el despliegue.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Enfoque | Decision Index (texto/vision) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Willow-4B | 4.547.291.949 | No disponible | Decision y grounding multimodales en un pase | 55,84 full / 70,31 public (texto); 69,06 full / 77,11 public (vision) | No disponible | Hub: hypervolve-ai/Willow-4B |
| Samara-4B | No disponible | No disponible | Mismo enfoque, checkpoint hermano con demos publicadas | No disponible en la informacion proporcionada | No disponible | Hub: hypervolve-ai/Samara-4B |

No hay informacion de modelos comparables de terceros en el material proporcionado; la unica referencia util es el modelo hermano Samara-4B de la misma casa, sobre el que se montan el playground y los demos. Para comparar con stack VLM de proposito general (por ejemplo, familias de 4B) haria falta informacion no disponible en esta consulta.

## Limitaciones y advertencias

- Licencia no disponible: no se puede determinar si se permite uso comercial, redistribucion ni modificacion; cualquier uso en produccion requiere contacto con el autor.
- Idiomas no declarados: no hay garantias de cobertura multilingue, en particular para castellano.
- Es un checkpoint intermedio de investigacion, no un modelo final de producto; su rendimiento en tareas fuera del Decision Index es desconocido.
- Requiere `custom-code` y `trust_remote_code`: ejecuta codigo del autor fuera del nucleo de transformers, con riesgo de seguridad y de rotura de compatibilidad.
- Riesgo de sobreajuste a los bancos de evaluacion: el autor admite que uno de los parentes tuvo coincidencias exactas con 407 peticiones de texto y 410 de vision del conjunto publico, y que la comprobacion con la etapa final no cubre duplicados cercanos ni exposicion en pretraining. Las cifras publicas (70,31 texto / 77,11 vision) deben leerse con esa cautela; las puntuaciones privadas de componentes son notablemente mas bajas (New Domains 39,35; vision privada 61,00).
- La comprobacion de solapamiento descrita se basa en igualdad exacta de estado y pregunta, normalizando estados estructurados y sustituyendo rutas de imagen por hashes, lo que deja abiertos casos de parafrasis y variantes cercanas.
- No se documentan sesgos, datos de entrenamiento ni proceso de alineacion (RLHF/DPO), por lo que no hay informacion sobre alucinacion o comportamiento inseguro.
- Al no ser un modelo generativo de texto libre, no cabe esperar capacidades de redaccion, resumen o programacion; su interfaz esperada es de preguntas cerradas, opciones, puntuaciones y cajas.
- El tamano del repositorio (18,2 GB) frente a los ~9 GB de pesos en BF16 sugiere artefactos o copias adicionales; conviene revisar el contenido antes de descargarlo en entornos con cuota.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hypervolve-ai/Willow-4B
- Sitio del autor: https://hypervolve.ai/
- Blog tecnico M-RSI: https://hypervolve.ai/research/m-rsi
- Trayectoria de investigacion Samara-4B: https://hypervolve.ai/research/m-rsi#samara
- Playground interactivo Samara-4B: https://huggingface.co/spaces/hypervolve-ai/Samara-4B-Playground
- Entrada oficial en el leaderboard Decision Index 0.4.1: https://multimodalart-jev-decision-index.static.hf.space/index.html?model=willow-4b-adc0a49
- Resultados de texto (Decision Index 0.4.1): https://huggingface.co/spaces/multimodalart/jev-decision-index/blob/283911ef15a51189f1e4d31f7d9dfeba6b45622f/data/v03.json
- Resultados de vision (Decision Index 0.4.1): https://huggingface.co/spaces/multimodalart/jev-decision-index/blob/283911ef15a51189f1e4d31f7d9dfeba6b45622f/data/vision.json
- Revision original v0.3 Public (PR en decision-index): https://github.com/apolinario/decision-index/pull/604
- Reproduccion de la busqueda M-RSI: https://hypervolve.ai/publication/downstream-evolve/decision-model/release-replay.html?v=autoplay-2&legend=compact
- Demo Boomerang Arena: https://hypervolve.ai/arena/boomerang/
- Demo Video Cut: https://hypervolve-ai-samara-4b-playground.static.hf.space/playgrounds/decision-model/demos/cut/index.html?lang=en
- Demo Office Agent: https://hypervolve-ai-samara-4b-playground.static.hf.space/playgrounds/decision-model/workspace/index.html?office=receiving&lang=en
