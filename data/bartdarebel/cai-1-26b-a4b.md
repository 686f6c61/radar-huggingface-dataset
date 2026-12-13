# bartdarebel/cai-1-26b-a4b

## Resumen

CAI-1-26B-A4B es un modelo multimodal de tipo Mixture-of-Experts (MoE) especializado en ingenieria industrial, desarrollado por el usuario bartdarebel sobre la base de `google/gemma-4-26B-A4B-it`. Su proposito es leer y digitalizar diagramas de tuberias e instrumentacion (P&ID), extraer simbolos, etiquetas (tags) y conexiones de tuberias, y exportar la informacion resultante a XML en estilo DEXPI, ademas de razonar sobre grafos de planta multi-hoja y sobre datos de SCADA/DCS.

El modelo conserva la arquitectura MoE del Gemma base (aproximadamente 25.200 millones de parametros totales y unos 4.000 millones activos por token, con 128 expertos y top-8) y anade un post-entrenamiento en dos fases: SFT sobre datos sinteticos de P&ID y trayectorias de herramientas, seguido de GRPO offline conjunto con politicas de seguridad industrial. Fue entrenado para la competicion White Circle Halo (pista `ft-gemma`) usando la herramienta Halo 1.3.0.

Su relevancia actual radica en que aborda una tarea de nicho con muy pocos modelos publicos especializados: la conversion automatica de documentacion de planta (P&ID en papel o PDF) a grafos de planta estructurados y exportables. El autor reporta mejoras sustanciales frente al modelo base en benchmarks de vision de P&ID y de razonamiento de ingenieria, con un coste de inferencia reducido gracias a sus ~4B parametros activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer multimodal (Gemma 4), 128 expertos, top-8 |
| Parametros totales | 25.805.936.206 (~25,8B) |
| Parametros activos | ~4B por token (segun model card, ~25,2B totales / ~4B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer multimodal con capa de mezcla de expertos (MoE) de 128 expertos y enrutamiento top-8, que activa aproximadamente 4.000 millones de parametros por token sobre un total de unos 25.200 millones. La modalidad es image-text-to-text, lo que permite introducir imagenes (recortes de diagramas, hojas de P&ID) junto con texto y obtener respuestas estructuradas.

El post-entrenamiento se realizo en dos etapas. La primera (Stage 1 y 1.5, SFT) uso la herramienta Halo 1.3.0 sobre infraestructura Modal H200 con datos sinteticos: teselas de mini-grafos de P&ID (GraphML y XML DEXPI), trayectorias multi-hoja con comprobaciones aritmeticas explicitas, analisis de causa raiz de avalanchas de alarmas y replay de datos generales. La segunda etapa (Stage 2) aplico GRPO offline conjunto con White Circle sobre 1.280 episodios multi-turno en 120 plantas excluidas del SFT; 708 de 720 completaciones fueron puntuadas por politicas de seguridad industrial en vivo, con 121 violaciones de seguridad o protocolo penalizadas. No se detalla el volumen total de tokens de entrenamiento.

## Capacidades

- Lectura de diagramas P&ID: deteccion de simbolos, etiquetas (tags) y tuberias sobre recortes de imagen.
- Extraccion estructurada: generacion de mini-grafos y exportacion a XML en estilo DEXPI (el autor reporta XML bien formado en el 100% de los recortes evaluados).
- Razonamiento sobre grafos de planta multi-hoja mediante uso de herramientas (tool calling) y trayectorias multi-paso.
- Razonamiento de ingenieria general: respuestas sobre mecanica, energia y potencia (evaluado en MMMU-Engineering).
- Analisis de causa raiz de avalanchas de alarmas (alarm-flood RCA) en plantas no vistas.
- Correspondencia SCADA/DCS: emparejamiento de datos de control con elementos de planta.
- Capacidad de absteccion: devuelve `{"abstain": true, "answer": "INSUFFICIENT_DATA"}` cuando falta evidencia.
- Modalidad multimodal image-text-to-text (vision + texto).
- No se documentan capacidades de audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Digitalizacion de P&ID heredados: introducir recortes de diagramas en PDF o escaneados y obtener tags, simbolos y conexiones en XML DEXPI para migrar documentacion a un sistema de gestion de activos. El modelo logra 64,5% de Tag F1 y 72,4% de BBox F1 en mini-grafos, adecuado para un primer pase con revision humana.
- Construccion de grafos de planta multi-hoja: usar el tool calling y las trayectorias multi-paso para enlazar hojas de un mismo proyecto y generar un grafo de planta coherente (84,4% en la Gate 2 de OPEN100 frente al 52,6% del base).
- Auditoria de correspondencia SCADA/DCS: verificar que las senales de control documentadas coinciden con los instrumentos del P&ID; el modelo alcanza 100,0% en la Gate 3 de SCADA/DCS Match.
- Analisis de causa raiz de avalanchas de alarmas: procesar secuencias de alarmas de planta y proponer causas probables en modo lectura, con absteccion cuando faltan datos.
- Copiloto de ingenieria en modo lectura: asistente que responde consultas tecnicas sobre diagramas y datos de planta, integrable en herramientas internas mediante la API de transformers, sin conexion directa a PLC/SIS.
- Formacion y traspaso de conocimiento: generar explicaciones estructuradas de diagramas para ingenieros junior, apoyandose en la mejora de +11,3 pp en MMMU-Engineering frente al base.
- Preprocesado en pipelines de migracion documental: extraer entidades de cientos de hojas y volcarlas a GraphML/XML para su validacion posterior por ingenieria.

## Benchmarks y rendimiento

Resultados reportados por el autor (el conjunto OPEN100 se uso como conjunto de desarrollo, no como test intacto; Gates 1 a 4 con 3 semillas, Gate 1B, Gate 5, MMMU y jueces con una sola semilla):

| Benchmark | Base `gemma-4-26B-A4B-it` | CAI-1-26B-A4B | Cambio |
|---|---:|---:|---:|
| OPEN100 Plant Graph (Gate 2) | 52,6% (35,4% no-abs) | 84,4% (78,8% no-abs) | +31,8 pp |
| OPEN100 P&ID Vision (Gate 1, BBox / Tag F1) | 12,03 / 12,03 | 57,83 / 53,00 | +45,80 / +40,97 |
| OPEN100 Mini-Graph (Gate 1B, BBox / Tag / Edge F1) | no medido | 72,4 / 64,5 / 26,7 | XML DEXPI bien formado 100% |
| SCADA/DCS Match (Gate 3) / General (Gate 4) | 81,7% / 97,5% | 100,0% / 96,7% | +18,3 / -0,8 pp |
| Zero-Shot MMMU-Engineering (n=106) | 41,5% | 52,8% | +11,3 pp |
| MMMU Mechanical / Energy & Power (n=30 cada uno) | 23,3% / 36,7% | 46,7% / 53,3% | +23,3 / +16,7 pp |
| Jueces ciegos Nebius (255 veredictos) | 9,0% victorias | 91,0% victoria o empate | 0,0% falso-confidente |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 52 GB solo para pesos (el repositorio ocupa 51,6 GB), mas memoria para activaciones y cache KV; se recomienda al menos 80 GB para inferencia comoda.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200; el autor entreno sobre Modal H200.
- No cabe en GPU de consumo en precision completa; requeriria cuantizacion (no publicada en el repositorio) para intentar caber en RTX 4090 (24 GB), lo que no esta garantizado.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `device_map="auto"` (quickstart oficial); vLLM, TGI, llama.cpp u Ollama no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles.
- Al ser MoE con ~4B parametros activos, el coste computacional por token es menor que el de un modelo denso de 26B, pero la huella de memoria sigue siendo la de los pesos totales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAI-1-26B-A4B | ~25,8B totales / ~4B activos | no disponible | P&ID, DEXPI, SCADA/DCS | Apache 2.0 | Hugging Face |
| `google/gemma-4-26B-A4B-it` (base) | ~25,2B totales / ~4B activos | no disponible | Multimodal general | Gemma (terminos de Google) | Hugging Face |
| CAI-1-E4B | no disponible | no disponible | P&ID, voz, RCA de alarmas | no disponible | Hugging Face |
| Modelos densos generales de ~7-13B | 7-13B | variable | Proposito general | variable | Hugging Face |

La comparativa mas directa es con su modelo base, sobre el que mejora de forma clara en tareas de ingenieria (+31,8 pp en Gate 2, +45,8 en BBox F1, +11,3 pp en MMMU-Engineering). Frente a modelos densos generales de tamano similar, el CAI-1 ofrece especializacion vertical pero carece de datos publicos de contexto y de benchmarks generales que permitan una comparacion amplia. El autor recomienda CAI-1-E4B para despliegue en el borde y voz.

## Limitaciones y advertencias

- Copiloto de ingenieria en modo lectura: el autor advierte explicitamente de no conectar las salidas directamente a actuadores PLC/SIS sin validacion humana.
- Riesgo de alucinacion: aunque el modelo puede abstenerse con `INSUFFICIENT_DATA`, no se han publicado tasas de alucinacion fuera de los conjuntos evaluados.
- Sesgos: no documentados; al derivar de Gemma 4, puede heredar sesgos del modelo base.
- Contaminacion: el autor reconoce que OPEN100 se uso como conjunto de desarrollo y que no ejecuto una comprobacion automatica de contaminacion para MMMU.
- Rendimiento en Edge F1 bajo (26,7%) en mini-grafos, lo que limita la extraccion fiable de conexiones.
- Idiomas soportados no documentados; la especializacion es en terminologia tecnica de P&ID, presumiblemente en ingles.
- Longitud de contexto no disponible, lo que impide planificar tareas de documento completo sin troceado.
- Licencia Apache 2.0 sobre un base Gemma: conviene revisar los terminos de uso de Gemma de Google para uso comercial.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bartdarebel/cai-1-26b-a4b
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Informe tecnico (PDF): https://raw.githubusercontent.com/bartex/halo/work/projects/cai1/paper/CAI1_Technical_Report.pdf
- Codigo: https://github.com/bartex/halo/tree/work/projects/cai1
- Herramienta White Circle Halo: https://github.com/whitecircle/halo
- Modelo hermano CAI-1-E4B: https://huggingface.co/bartdarebel/cai-1-e4b
