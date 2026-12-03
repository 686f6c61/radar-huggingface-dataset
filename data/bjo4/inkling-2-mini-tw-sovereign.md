# bjo4/Inkling-2-Mini-TW-Sovereign

## Resumen

Inkling-2-Mini-TW-Sovereign es un ajuste fino por QLoRA del modelo base `thinkingmachines/Inkling-2-Mini`, un transformer disperso de tipo MoE con 26,4 mil millones de parametros totales. El autor, identificado en Hugging Face como `bjo4`, lo ha especializado en chino tradicional de Taiwan (zh-TW) mediante instrucciones, derecho taiwanes, examenes nacionales y conocimiento civico local, con el objetivo declarado de construir un modelo de "IA soberana" para Taiwan. El entrenamiento se realizo en una unica GPU de consumo, una NVIDIA GeForce RTX 5090 de 32 GB, con un tiempo de computo declarado de aproximadamente 94,2 minutos.

El modelo resuelve el problema de la escasa cobertura del chino tradicional taiwanes y del ordenamiento juridico de Taiwan en los modelos fundacionales multilingues, que suelen estar dominados por datos en chino simplificado y en ingles. Para ello combina SFT sobre datasets locales (TMMLU+, TW-Instruct-500K, TW-Legal-Chat), con una fase de recuperacion aumentada (RAFT) apoyada en un indice BM25 de 21.729 fragmentos normativos, y evalua el resultado sobre un conjunto de 1.058 preguntas de retencion propio.

La relevancia actual del modelo reside en su enfoque metodologico: documenta de forma transparente un pipeline completo de adaptacion regional de un MoE grande sobre hardware de consumo, incluyendo ablaciones por fase (SFT, DPO, RLVR) y una comparativa entre modo cerrado y modo abierto con recuperacion. No obstante, el autor reconoce limitaciones metodologicas importantes en la evaluacion, como solapamiento parcial entre entrenamiento y test en el subconjunto CEEC y criterios de deduplicacion laxos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con "looped transformer" (24 capas de pesos, 128 expertos por capa con 8 activos; las 12 capas centrales se ejecutan 3 veces, totalizando 48 operaciones de capa) |
| Parametros totales | 26,4 mil millones (modelo base); adaptador LoRA entrenable de 405.110.784 parametros (1,51 % del total) |
| Parametros activos | 3,4 mil millones por forward; 5,4 mil millones efectivos por el bucle de capas |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA con `load_in_4bit=True` durante el entrenamiento; el adaptador se distribuye en safetensors (no se documentan otros formatos) |
| Idiomas soportados | Chino tradicional (zh-TW); etiqueta de idioma `zh` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base `thinkingmachines/Inkling-2-Mini` |

## Arquitectura y entrenamiento

El modelo base es un MoE disperso con 24 capas de pesos y 128 expertos por capa, de los cuales se activan 8 por token. La innovacion estructural es un esquema de capas repetidas ("looped transformer"): las 12 capas centrales se ejecutan tres veces, de modo que un forward completo realiza 48 operaciones de capa con solo 24 conjuntos de pesos. Esto eleva los parametros activos efectivos de 3,4 a 5,4 mil millones sin incrementar el almacenamiento de pesos. El ajuste se aplica como adaptador LoRA con rango 16 y alpha 32 sobre todas las proyecciones lineales relevantes, con 405.110.784 parametros entrenables.

El entrenamiento se organiza en tres fases. La fase 1 aplica SFT durante 300 pasos (758 preguntas, 28,5 minutos) sobre datos taiwaneses; la fase 2 aplica SFT durante 160 pasos adicionales (14,5 minutos); la fase 3 combina los adaptadores de ambas fases mediante media ponderada de las matrices LoRA A y B (0,65 de fase 2 y 0,35 de fase 1). Se probaron tambien DPO (120 pares en fase 1, 80 en fase 2) y RLVR con GRPO (30 y 20 preguntas respectivamente, 4 muestras por prompt), con resultados practicamente neutros o negativos. Los datasets empleados incluyen `ikala/tmmluplus`, `yiting/tw-instruct-500k`, `lianghsun/tw-legal-chat`, `lianghsun/tw-legal-benchmark-v1`, `OpenTWBench/tw-exam-bench` y `OpenTWBench/tw-formosa-bench`. La fase de recuperacion usa RAFT con un indice BM25 de 21.729 fragmentos de legislacion y apuntes, recuperando los tres primeros pasajes por consulta.

## Capacidades

- Generacion de texto conversacional en chino tradicional de Taiwan, con registro adaptado a la variante linguistica local.
- Razonamiento sobre conocimiento civico y cotidiano taiwanes (geografia, instituciones, cultura) segun el benchmark Formosa-bench.
- Respuesta a preguntas de examenes nacionales de Taiwan en 20 materias (TMMLU+).
- Razonamiento juridico sobre legislacion taiwanesa, con soporte para modo abierto mediante recuperacion BM25 de fragmentos normativos.
- Resolucion de preguntas de examenes de acceso a la universidad (GSAT y AST) y de oposiciones de abogacia.
- Generacion de cadenas de razonamiento (chain-of-thought) segun la etiqueta declarada en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al chino tradicional; no se documenta cobertura de otros idiomas.
- Capacidades especiales: modo de recuperacion aumentada integrado en el flujo de inferencia (opcional, externo al modelo).

## Casos de uso

- Atencion al ciudadano en Taiwan: el modelo puede responder consultas sobre tramites, normativa local y servicios publicos en chino tradicional, aprovechando el ajuste sobre Formosa-bench y el conocimiento civico inyectado en el SFT.
- Asistencia juridica de primer nivel: con el modo abierto y un indice BM25 de legislacion, puede recuperar y citar articulos relevantes antes de responder, lo que eleva la precision en el benchmark legal del 47,85 % al 61,24 % respecto al modo cerrado.
- Preparacion de oposiciones y examenes de abogacia: sirve como tutor de practica para preguntas de `tw-legal-benchmark-v1` y examenes CEEC, con capacidad de explicar el razonamiento detras de cada respuesta.
- Apoyo a estudiantes de bachillerato: genera explicaciones y resuelve preguntas tipo GSAT/AST en materias como matematicas, ciencias sociales o historia de Taiwan, con un 76 % de acierto en modo cerrado sobre el subconjunto CEEC-300.
- Despliegue en infraestructura local o soberana: al ser un adaptador LoRA sobre un MoE de 26,4 B con licencia Apache 2.0, puede alojarse en servidores propios sin dependencia de APIs externas, un requisito habitual en administraciones publicas taiwanesas.
- Investigacion en adaptacion regional de LLM: el repositorio documenta ablaciones por fase (SFT, DPO, RLVR, RAFT) y permite reproducir el pipeline completo con un solo adaptador de 405 M de parametros sobre una GPU de 32 GB.
- Generacion de material didactico en chino tradicional: redaccion de resumenes, preguntas de practica y explicaciones normativas para plataformas educativas locales, con la ventaja de la variante linguistica correcta frente a modelos entrenados principalmente en chino simplificado.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre un conjunto de retencion de 1.058 preguntas (349 de Formosa-bench, 209 de tw-legal-v1, 200 de TMMLU+ y 300 de CEEC):

| Evaluacion | Modo | Original (Stage 0) | Phase 1 (SFT) | Phase 2 (SFT, mejor cerrado) | Phase 2 + DPO/RLVR | Phase 3 (cerrado) | Phase 3 (abierto, BM25 Top-3) |
|---|---|---|---|---|---|---|---|
| Formosa-bench (349) | Cerrado / abierto | 56,73 % | 67,34 % | 70,77 % | 69,05 % | 66,19 % | 68,48 % |
| tw-legal-v1 (209) | Cerrado / abierto | 28,71 % | 40,67 % | 49,76 % | 47,85 % | 47,85 % | 61,24 % |
| TMMLU+ test (200) | Cerrado / abierto | 53,00 % | 61,50 % | 63,50 % | 62,50 % | 60,50 % | 65,50 % |
| CEEC (300) | Cerrado | 63,00 % | 73,00 % | 76,00 % | 75,00 % | 73,67 % | 75,67 % |
| Total 1.058 | Cerrado / abierto | 52,27 % (553) | 62,57 % (662) | 66,73 % (706) | 65,31 % (691) | 63,61 % (673) | 68,53 % (725) |

Observaciones del autor: el SFT sobre datos taiwaneses es el componente que aporta la mayor parte de la mejora; el DPO de pocos pares y el RLVR con GRPO resultaron practicamente neutros o contraproducentes. La recuperacion BM25 mejora de forma clara las preguntas legales (de 47,85 % a 61,24 %) y de TMMLU+ (de 60,50 % a 65,50 %), pero degrada las de conocimiento cotidiano (Formosa-bench pasa de 70,77 % a 68,48 %). Todos los resultados estan marcados como `verified: false` en el model-index.

## Requisitos de hardware

- Entrenamiento: una unica NVIDIA GeForce RTX 5090 de 32 GB con QLoRA en 4 bits, rango 16 y alpha 32; tiempo de computo declarado de 94,2 minutos.
- Inferencia con el modelo base en bf16: aproximadamente 52,8 GB solo para pesos (26,4 B a 2 bytes por parametro), mas cache KV y activaciones; requiere GPU de 80 GB (A100, H100) o multi-GPU.
- Inferencia en 4 bits: aproximadamente 13-15 GB para pesos, viable en RTX 4090 (24 GB), RTX 5090 (32 GB) o A6000 (48 GB) con margen para contexto.
- Inferencia en 8 bits: aproximadamente 26-28 GB, ajustado en RTX 5090 y holgado en A100 40 GB.
- El adaptador LoRA en si ocupa unos 3,3 GB en safetensors y se carga sobre el modelo base; no reduce los requisitos de memoria del base.
- Opciones de despliegue: el autor documenta `transformers` con `peft` (`PeftModel.from_pretrained`) y `trust_remote_code=True`. No se documenta soporte verificado de vLLM, llama.cpp, Ollama ni TGI; la combinacion de arquitectura MoE con capas repetidas y `trust_remote_code` puede requerir validacion adicional en estos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-TW-Sovereign | 26,4 B totales / 5,4 B activos efectivos | no disponible | Adaptacion regional zh-TW sobre MoE | Apache 2.0 | Hugging Face (adaptador PEFT) |
| thinkingmachines/Inkling-2-Mini | 26,4 B totales / 5,4 B activos efectivos | no disponible | Modelo base multilingue | no disponible | Hugging Face |
| Modelos zh-TW especializados de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados de benchmarks de modelos alternativos sobre los mismos conjuntos (Formosa-bench, tw-legal-v1, TMMLU+, CEEC), por lo que no es posible establecer una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Solapamiento en la evaluacion CEEC: las 300 preguntas de test se extrajeron aleatoriamente de un conjunto de 5.769 preguntas historicas, pero otras preguntas del mismo examen y ano, incluidas lecturas compartidas, si estan en el entrenamiento; el resultado del 76 % esta probablemente inflado.
- Deduplicacion laxa: el filtro entre el conjunto de entrenamiento y el de test solo compara los primeros 20 caracteres chinos normalizados del enunciado, lo que permite fugas de preguntas parafraseadas o con prefijos distintos.
- Contribucion no aislada del RAFT: no se midio por separado "modelo original + recuperacion" ni "Phase 2 + recuperacion", por lo que no puede atribuirse la mejora en modo abierto exclusivamente al entrenamiento RAFT frente a la simple recuperacion BM25.
- Media de adaptadores LoRA: la fase 3 promedia las matrices A y B de dos adaptadores por separado, lo que introduce terminos cruzados y podria explicar el retroceso en modo cerrado (63,61 % frente al 66,73 % de la fase 2).
- DPO y RLVR con muestras muy pequenas: 120 y 80 pares de preferencia, y 30 y 20 preguntas con 4 muestras por prompt, no son suficientes para extraer conclusiones generales sobre estas tecnicas; la recompensa media del RLVR cayo de 0,856 a 0,550 en las ultimas diez iteraciones.
- Cobertura limitada a chino tradicional: el modelo no esta pensado para otros idiomas y puede degradarse en chino simplificado o en ingles.
- Riesgo de alucinacion juridica: aunque el modo abierto mejora la precision legal hasta el 61,24 %, sigue errando casi el 39 % de las preguntas; no debe usarse como sustituto de asesoramiento juridico profesional.
- Dependencia de `trust_remote_code=True`: la carga del modelo base ejecuta codigo remoto, lo que exige revision de seguridad en entornos de produccion.
- Sesgos: no se documenta ninguna evaluacion de sesgos, toxicidad o equidad; el corpus de entrenamiento esta centrado en instituciones y normativa taiwanesas, lo que puede introducir sesgos de encuadre en temas politicamente sensibles.
- Resultados no verificados: todas las metricas del model-index estan marcadas como `verified: false` y proceden exclusivamente del autor.
- Uso comercial: la licencia Apache 2.0 del adaptador lo permite, pero debe verificarse la licencia del modelo base `thinkingmachines/Inkling-2-Mini`, no documentada en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bjo4/Inkling-2-Mini-TW-Sovereign
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper academico (PDF): https://huggingface.co/bjo4/Inkling-2-Mini-TW-Sovereign/resolve/main/Inkling_2_Mini_TW_Sovereign_Academic_Paper.pdf
- Visor del paper en Hugging Face: https://huggingface.co/bjo4/Inkling-2-Mini-TW-Sovereign/blob/main/Inkling_2_Mini_TW_Sovereign_Academic_Paper.pdf
- Articulo tecnico del autor: https://www.kuroshimae.cc/research/inkling-2-mini-tw-finetune
- Dataset TMMLU+: https://huggingface.co/datasets/ikala/tmmluplus
- Dataset TW-Instruct-500K: https://huggingface.co/datasets/yiting/tw-instruct-500k
- Dataset TW-Legal-Chat: https://huggingface.co/datasets/lianghsun/tw-legal-chat
- Dataset TW-Legal-Benchmark-v1: https://huggingface.co/datasets/lianghsun/tw-legal-benchmark-v1
- Dataset TW-Exam-Bench: https://huggingface.co/datasets/OpenTWBench/tw-exam-bench
- Dataset TW-Formosa-Bench: https://huggingface.co/datasets/OpenTWBench/tw-formosa-bench
