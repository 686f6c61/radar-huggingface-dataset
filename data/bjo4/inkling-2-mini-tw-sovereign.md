# bjo4/Inkling-2-Mini-TW-Sovereign

## Resumen

Inkling-2-Mini-TW-Sovereign es un adaptador LoRA (PEFT) publicado por el usuario bjo4 sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer disperso de tipo MoE con 26,4 mil millones de parametros totales y 24 capas de pesos. El adaptador especializa el modelo base en chino tradicional (zh-TW) y conocimiento soberano de Taiwan: normativa legal, examenes nacionales, pruebas de acceso a la universidad (GSAT/AST) y conocimiento civico cotidiano.

El modelo base emplea una arquitectura de transformer con bucle ("looped transformer"): las 12 capas centrales se ejecutan tres veces, lo que da lugar a 48 operaciones de capa por forward pass. Cada capa dispone de 128 expertos de los que se activan 8. El forward pass activa 3,4 mil millones de parametros, con 5,4 mil millones de parametros activos efectivos. El adaptador se entreno con QLoRA (load_in_4bit=True, r=16, alpha=32) sobre una unica NVIDIA GeForce RTX 5090 de 32 GB, con 405.110.784 parametros entrenables (1,51 % del total), en aproximadamente 94,2 minutos de entrenamiento puro.

La relevancia del proyecto reside en su enfoque de "IA soberana" de bajo coste: demuestra que un modelo MoE de 26,4B puede adaptarse a un dominio linguistico y regulatorio muy especifico con un presupuesto de hardware consumer y menos de dos horas de computo. El autor publica ademas un estudio de ablacion con 1.058 preguntas que compara SFT, DPO, RLVR/GRPO, RAFT y recuperacion BM25, y documenta que el SFT con datos locales y la recuperacion legal son las palancas efectivas, mientras que DPO y RLVR con muestras pequenas no aportan mejoras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (looped transformer): 24 capas de pesos, 128 expertos por capa con 8 activos, 12 capas centrales repetidas 3 veces (48 operaciones de capa) |
| Parametros totales | 26,4B (modelo base); adaptador LoRA con 405.110.784 parametros entrenables (1,51 %) |
| Parametros activos | 3,4B por forward pass; 5,4B activos efectivos |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA 4 bits durante el entrenamiento (load_in_4bit=True); no se documentan cuantizaciones de inferencia |
| Idiomas soportados | zh (chino tradicional, zh-TW) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se carga en bfloat16 |

## Arquitectura y entrenamiento

El modelo base es un transformer disperso de mezcla de expertos con una innovacion estructural: un esquema de capas en bucle en el que las 12 capas centrales se ejecutan tres veces, acumulando 48 operaciones de capa por forward pass. Cada capa contiene 128 expertos y enruta cada token a 8 de ellos. El resultado es un modelo de 26,4B parametros totales con solo 3,4B activos por token (5,4B activos efectivos considerando el bucle), lo que reduce el coste de inferencia frente a un modelo denso de tamano equivalente.

El adaptador se entreno en tres fases sobre una RTX 5090 de 32 GB con QLoRA (r=16, alpha=32, 4 bits). La Phase 1 aplico SFT de 300 pasos y elevo la precision global en el conjunto de 1.058 preguntas del 52,27 % al 62,57 %. La Phase 2 aplico 160 pasos adicionales de SFT y alcanzo el 66,73 %, el mejor resultado en modo cerrado (sin recuperacion). La Phase 3 combino los adaptadores de SFT de las fases 1 y 2 mediante media ponderada de las matrices LoRA A y B (0,65 de Phase 2 y 0,35 de Phase 1) y se evaluo con recuperacion BM25 Top-3 sobre un corpus de 21.729 fragmentos legales y apuntes, alcanzando el 68,53 % global.

El autor documenta experimentos con DPO (80-120 pares) y RLVR con GRPO (20-30 preguntas, 4 muestras por pregunta) que no mejoraron el rendimiento e incluso lo degradaron: en la Phase 2, tras DPO y RLVR el total bajo de 66,73 % a 65,31 %. En el caso de RLVR, la recompensa media cayo de 0,856 en los primeros 10 pasos a 0,550 en los ultimos 10. La conclusion del autor es que, con muestras tan pequenas, el SFT con datos locales y la recuperacion legal son las palancas efectivas.

## Capacidades

- Generacion de texto conversacional en chino tradicional (zh-TW).
- Razonamiento con cadena de pensamiento (chain-of-thought) y modo de pensamiento, segun las etiquetas de la model card.
- Conocimiento especializado en normativa y legislacion de Taiwan, con soporte para aumento por recuperacion (RAFT) mediante BM25 Top-3.
- Resolucion de preguntas de examenes nacionales y pruebas de acceso a la universidad (GSAT/AST) en 20 asignaturas.
- Conocimiento civico y cotidiano de Taiwan (geografia, instituciones, cultura).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a chino tradicional; no se documentan otros idiomas.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistencia juridica de primera linea en Taiwan: el modelo responde consultas sobre normativa con recuperacion BM25 Top-3 sobre el corpus legal, alcanzando un 61,24 % de precision en el benchmark legal frente al 28,71 % del modelo base. Es adecuado para orientacion preliminar que un profesional revisa despues.
- Preparacion de examenes nacionales y de acceso a la universidad: con un 76,00 % en el benchmark CEEC-300 y un 65,50 % en TMMLU+ (20 asignaturas), sirve como tutor de repaso que explica razonamientos paso a paso.
- Atencion al ciudadano en administraciones publicas: responde preguntas sobre tramites, derechos y servicios con conocimiento local, desplegable en hardware modesto gracias a los 3,4B parametros activos.
- Generacion de material didactico en chino tradicional: redaccion de apuntes, preguntas de practica y explicaciones para estudiantes taiwaneses, aprovechando el entrenamiento con datos de examenes reales.
- Sistemas de recuperacion aumentada (RAG) para documentacion legal interna: el autor demuestra que el modelo esta entrenado con RAFT y funciona mejor con contexto recuperado, por lo que encaja como generador en pipelines RAG con BM25 o busqueda vectorial.
- Investigacion sobre IA soberana y adaptacion de bajo coste: el proyecto documenta un flujo completo de QLoRA en una RTX 5090 con ablaciones de SFT, DPO, RLVR y RAFT, util como referencia metodologica para equipos que adapten modelos a dominios regulatorios locales.
- Prototipado de asistentes conversacionales en zh-TW: el modelo base y el adaptador se cargan con transformers y PEFT en bfloat16, lo que facilita iteracion rapida en entornos de desarrollo con una sola GPU.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre el conjunto de 1.058 preguntas de retencion (Formosa-bench 349 + tw-legal-v1 209 + TMMLU+ 200 + CEEC 300):

| Version | Modo | Formosa-bench (349) | tw-legal-v1 (209) | TMMLU+ (200) | CEEC (300) | Total 1.058 |
|---|---|---|---|---|---|---|
| Stage 0 (modelo base) | Cerrado | 56,73 % (198) | 28,71 % (60) | 53,00 % (106) | 63,00 % (189) | 52,27 % (553) |
| Phase 1 (SFT 300 pasos) | Cerrado | 67,34 % (235) | 40,67 % (85) | 61,50 % (123) | 73,00 % (219) | 62,57 % (662) |
| Phase 2 (SFT 160 pasos) | Cerrado | 70,77 % (247) | 49,76 % (104) | 63,50 % (127) | 76,00 % (228) | 66,73 % (706) |
| Phase 2 + DPO 80 pares + RLVR 20 | Cerrado | 69,05 % (241) | 47,85 % (100) | 62,50 % (125) | 75,00 % (225) | 65,31 % (691) |
| Phase 3 | Cerrado | 66,19 % (231) | 47,85 % (100) | 60,50 % (121) | 73,67 % (221) | 63,61 % (673) |
| Phase 3 | Abierto (BM25 Top-3) | 68,48 % (239) | 61,24 % (128) | 65,50 % (131) | 75,67 % (227) | 68,53 % (725) |

Notas del autor sobre metodologia: el conjunto CEEC-300 se extrajo aleatoriamente de 5.769 preguntas historicas y comparte examen y grupos de lectura con el entrenamiento; la deduplicacion solo comparo los primeros 20 caracteres chinos normalizados del enunciado; y no se midio por separado el modelo base con recuperacion ni la Phase 2 con recuperacion, por lo que no se aisla la contribucion de RAFT frente a la recuperacion pura.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 26,4B parametros totales en bfloat16 el peso ronda los 52,8 GB, por lo que no cabe en GPU consumer sin cuantizacion; con cuantizacion de 4 bits el peso se reduce a unos 13-14 GB y cabria en tarjetas de 16-24 GB.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA GeForce RTX 5090 (32 GB) con QLoRA a 4 bits. Para inferencia en precision completa se requiere una A100 80 GB o H100; con cuantizacion, una RTX 4090, RTX 5090 o similar.
- Cabe en GPU consumer: si, con cuantizacion de 4 bits en tarjetas de 16 GB o mas; el entrenamiento LoRA cabe en una RTX 5090 de 32 GB.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el modelo base), vLLM, TGI, llama.cpp y Ollama no estan documentados en la informacion disponible. El flujo documentado es AutoModelForCausalLM + PeftModel con trust_remote_code=True.
- Latencia y throughput estimados: no disponibles. El entrenamiento QLoRA completo de las tres fases consumio aproximadamente 94,2 minutos en una RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-TW-Sovereign | 26,4B totales / 3,4B activos (base) + LoRA | no disponible | apache-2.0 | Hugging Face (adaptador PEFT) | Especializado en zh-TW y Taiwan; 68,53 % en el benchmark propio de 1.058 preguntas |
| thinkingmachines/Inkling-2-Mini | 26,4B totales / 3,4B activos | no disponible | no disponible | Hugging Face | Modelo base sin adaptacion a Taiwan; 52,27 % en el mismo benchmark |
| Modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados en la informacion proporcionada |

La comparativa con alternativas de terceros no esta disponible en la informacion suministrada. La unica comparacion documentada es contra el modelo base, sobre el que el adaptador mejora 16,26 puntos porcentuales en el total del benchmark (52,27 % a 68,53 %) y 32,53 puntos en el benchmark legal.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles de forma explicita. El modelo esta entrenado exclusivamente con datos de Taiwan y chino tradicional, por lo que su conocimiento fuera de ese dominio es limitado.
- Riesgo de alucinacion: el autor advierte que en tareas legales el modelo base solo acierta un 28,71 % sin recuperacion; sin BM25 el rendimiento legal cae al 47,85 %, por lo que no debe usarse como fuente de verdad legal sin verificacion profesional.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el unico idioma soportado es chino tradicional (zh-TW).
- Restricciones de licencia: licencia apache-2.0 en el adaptador; debe verificarse la licencia del modelo base thinkingmachines/Inkling-2-Mini, que no aparece en la informacion proporcionada.
- Caveats de produccion: el propio autor reconoce que el benchmark CEEC-300 tiene solapamiento con el entrenamiento (preguntas del mismo examen y grupos de lectura), que la deduplicacion fue laxa (solo 20 caracteres iniciales) y que no se aislo la contribucion de RAFT frente a la recuperacion BM25.
- DPO y RLVR con muestras pequenas degradaron el rendimiento en los experimentos del autor, por lo que no se recomienda replicar esas fases sin aumentar el volumen de datos.
- La media ponderada de matrices LoRA A y B en la Phase 3 introduce terminos cruzados que podrian explicar el retroceso en modo cerrado (63,61 % frente al 66,73 % de la Phase 2).
- Los resultados de benchmark son declarados por el autor y no estan verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bjo4/Inkling-2-Mini-TW-Sovereign
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Articulo tecnico del autor: https://www.kuroshimae.cc/research/inkling-2-mini-tw-finetune
- PDF del articulo academico: https://huggingface.co/bjo4/Inkling-2-Mini-TW-Sovereign/resolve/main/Inkling_2_Mini_TW_Sovereign_Academic_Paper.pdf
- Vista previa del PDF: https://huggingface.co/bjo4/Inkling-2-Mini-TW-Sovereign/blob/main/Inkling_2_Mini_TW_Sovereign_Academic_Paper.pdf
- Dataset TMMLU+: https://huggingface.co/datasets/ikala/tmmluplus
- Dataset tw-instruct-500k: https://huggingface.co/datasets/yiting/tw-instruct-500k
- Dataset tw-legal-chat: https://huggingface.co/datasets/lianghsun/tw-legal-chat
- Dataset tw-legal-benchmark-v1: https://huggingface.co/datasets/lianghsun/tw-legal-benchmark-v1
- Dataset tw-exam-bench: https://huggingface.co/datasets/OpenTWBench/tw-exam-bench
- Dataset tw-formosa-bench: https://huggingface.co/datasets/OpenTWBench/tw-formosa-bench
