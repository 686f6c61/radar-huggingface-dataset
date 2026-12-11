# DuloVod/hw4-ucu-mamaylm-sft-a-uk-math-lora

## Resumen

MamayLM-SFT-A es un adaptador LoRA entrenado sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una variante de Gemma 3 de 4.000 millones de parametros ajustada para ucraniano por el INSAIT Institute. El adaptador lo publica el usuario DuloVod en el contexto de la asignatura "Ukrainian School Math with Small LLMs" (Homework 4, UCU AI 2026) y su objetivo es resolver problemas de matematicas de quinto grado del sistema educativo ucraniano mediante la estrategia program-of-thought: el modelo no responde con el resultado directamente, sino que escribe un pequeno programa Python que, al ejecutarse, produce la variable `answer` con la prediccion final.

La relevancia de esta ficha es acotada pero instructiva: se trata de un adaptador de investigacion docente, no de un modelo de proposito general. Demuestra como un modelo de 4B parametros, con un ajuste LoRA de rango 16 y solo 1.145 problemas supervisados filtrados por rejection sampling, puede alcanzar una precision de validacion del 97,39% en modo greedy y del 97,71% con self-consistency de 9 votos sobre un split estratificado de 306 problemas. El adaptador ocupa 0,3 GB en el repositorio y se distribuye bajo licencia Gemma.

Es importante subrayar que el modelo solo esta entrenado y evaluado para ucraniano y para un dominio muy concreto (aritmetica escolar de grado 5 con 29 habilidades definidas por plantillas). No es un modelo conversacional general ni sustituye al modelo base para otras tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 3 4B IT) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 3 4B, no declarada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el base admite las cuantizaciones habituales de Gemma 3, no verificadas aqui) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango r=16 y alpha=16 aplicado a todas las capas lineales del modelo de lenguaje del base MamayLM-Gemma-3-4B-IT-v1.0. El entrenamiento se realizo con Unsloth, con learning rate 2e-4, scheduler coseno, 3 epocas, batch de 16 y precision fp16 sobre una GPU Tesla T4. La perdida se calcula solo sobre las respuestas (loss on responses only), lo que es coherente con el formato de instruccion del prompt (reglas de sistema + tema + enunciado).

Los datos de entrenamiento combinan dos fuentes. La primera son 1.145 problemas con soluciones Python generadas por el profesor Qwen/Qwen3-4B-Instruct-2507, conservados unicamente si el resultado de ejecutar el programa coincide con la respuesta de referencia (rejection sampling). Solo se usan problemas del split de entrenamiento de `train.csv`. La segunda es un generador de plantillas propio que cubre 29 habilidades, con respuestas exactas en `Fraction`/`Decimal` y concordancia nominal en ucraniano; se eliminaron los problemas sinteticos que coincidian con enunciados de validacion o test. La innovacion tecnica principal es la estrategia program-of-thought: el modelo emite un bloque de codigo Python que se ejecuta externamente, lo que traslada la aritmetica al interprete y reduce errores de calculo del propio LLM.

## Capacidades

- Generacion de programas Python cortos a partir de enunciados de matematicas escolares en ucraniano.
- Razonamiento aritmetico mediante ejecucion externa (program-of-thought): la respuesta final se lee de la variable `answer`.
- Cobertura de 29 habilidades aritmeticas de grado 5 definidas por el generador de plantillas del autor.
- Concordancia nominal en ucraniano en los enunciados generados (aspecto linguistico, no solo matematico).
- Soporte de self-consistency: la model card reporta resultados con 9 votos, lo que implica que el modelo puede muestrearse multiples veces para agregar predicciones.
- No se declara soporte de tool calling generico, function calling, agentes multi-paso, vision, audio ni modo thinking explicito.
- Capacidad multilingue limitada: solo ucraniano segun la model card.

## Casos de uso

- Evaluacion academica de program-of-thought: usar el adaptador como referencia para comparar estrategias de razonamiento (cadena de pensamiento vs. programa ejecutable) en un benchmark controlado de matematicas escolares ucranianas.
- Generacion de material didactico en ucraniano: dado un tema y un enunciado, el modelo produce una solucion paso a paso en forma de codigo que un docente puede revisar y ejecutar para verificar el resultado.
- Tutor automatico con verificacion: integrar el adaptador en un pipeline que ejecute el bloque Python devuelto y solo muestre al alumno la respuesta si la ejecucion termina sin error, reduciendo alucinaciones aritmeticas.
- Investigacion sobre rejection sampling: el adaptador sirve como caso de estudio de como filtrar datos sinteticos por ejecucion (1.145 problemas conservados) afecta a la precision final.
- Prototipado de asistentes educativos de bajo coste: al ser un LoRA de 0,3 GB sobre un base de 4B, puede desplegarse en hardware modesto (la model card menciona entrenamiento en T4) para experimentos docentes.
- Benchmarking de modelos pequenos en ucraniano: usar el split estratificado de 306 problemas y las metricas reportadas (97,39% greedy, 97,71% self-consistency) como punto de comparacion para otros adaptadores.
- Generacion de problemas sinteticos con concordancia nominal: reutilizar el generador de plantillas del autor (29 habilidades, respuestas exactas en Fraction/Decimal) para aumentar datasets de matematicas en ucraniano.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son de validacion interna del autor, no de benchmarks estandar:

| Metrica | Valor |
|---|---|
| Precision en validacion (greedy) | 97,39% |
| Precision en validacion (self-consistency, 9 votos) | 97,71% |
| Split de validacion | 20% estratificado de train.csv (306 problemas) |
| Datos de entrenamiento | 1.145 problemas filtrados por rejection sampling |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB en safetensors; el modelo base Gemma 3 4B IT debe cargarse aparte.
- VRAM estimada para inferencia: no disponible de forma oficial; para un base de 4B en fp16 se necesitan aproximadamente 8-9 GB, y en cuantizacion de 4 bits puede caber en GPUs consumer de 8 GB o mas (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: la model card solo menciona una Tesla T4 para el entrenamiento; no se declaran requisitos de inferencia.
- Cabe en GPU consumer: probablemente si, con cuantizacion, pero no hay dato verificado en la informacion disponible.
- Opciones de despliegue: PEFT + transformers (libreria declarada), y por herencia del base las habituales para Gemma 3 (vLLM, llama.cpp, Ollama, TGI), aunque no se confirma compatibilidad del adaptador con cada una.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables en la informacion proporcionada. A modo de contexto estructural (sin cifras de rendimiento verificadas):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MamayLM-SFT-A (este) | LoRA sobre base 4B | no disponible | gemma | Hugging Face (27 descargas) |
| Base: MamayLM-Gemma-3-4B-IT-v1.0 | 4B | no disponible | gemma | Hugging Face (INSAIT-Institute) |
| Profesor: Qwen3-4B-Instruct-2507 | 4B | no disponible | no disponible en esta ficha | Hugging Face (Qwen) |

No se han publicado comparaciones de rendimiento con alternativas en la informacion disponible.

## Limitaciones y advertencias

- Dominio muy restringido: solo matematicas de grado 5 ucraniano y las 29 habilidades cubiertas por el generador de plantillas; fuera de ese ambito el comportamiento no esta evaluado.
- Idioma unico: la model card declara solo `uk`; no se garantiza calidad en castellano ni en otros idiomas.
- Dependencia de ejecucion externa: el pipeline requiere ejecutar el codigo Python generado, lo que introduce riesgos de seguridad (sandbox obligatorio) y fallos si el programa no termina o no define `answer`.
- Riesgo de alucinacion: aunque el rejection sampling reduce errores, el modelo puede generar programas sintacticamente validos pero logicamente incorrectos en problemas fuera de distribucion.
- Licencia Gemma: el uso comercial y la redistribucion estan sujetos a los terminos de la licencia Gemma, que impone restricciones adicionales a las de una licencia open source permisiva; revisar antes de produccion.
- Procedencia docente: es un trabajo de asignatura (Homework 4, UCU AI 2026) con 27 descargas y 0 likes; no hay evidencia de validacion externa ni mantenimiento.
- Sin datos de sesgos: no se han publicado analisis de sesgos en la informacion disponible.
- Contexto no declarado: se desconoce la longitud de contexto efectiva del adaptador y si el entrenamiento respeto el maximo del base.
- Fechas de creacion y actualizacion poco fiables (2026-12-08 y 2026-12-09), lo que sugiere metadatos inconsistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DuloVod/hw4-ucu-mamaylm-sft-a-uk-math-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Profesor usado para generar soluciones: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
- PEFT (libreria declarada): https://github.com/huggingface/peft
- Licencia Gemma: https://ai.google.dev/gemma/terms
