# EryriLabs/gemma-4-12b-cymraeg-v6

## Resumen

`gemma-4-12b-cymraeg-v6` es un adaptador LoRA de ajuste supervisado (SFT) publicado por EryriLabs sobre `google/gemma-4-12b-it`, orientado a conversacion en gales (cymraeg). El modelo parte de la version instruct de Gemma 4 de 12B, se somete a un preentrenamiento continuado sobre un corpus de texto gales de aproximadamente 307 millones de tokens (de un total de 336 millones) y despues recibe un ajuste supervisado conversacional. El resultado es un asistente que responde en gales natural en lugar de traducir desde el ingles sobre la marcha.

La relevancia de esta version radica en la cobertura del preentrenamiento continuado: se ejecuto en dos bloques complementarios (Block A y Block B) sobre mitades disjuntas del corpus, de modo que el segundo bloque parte del modelo fusionado tras el primero y solo consume filas no vistas previamente. El repositorio contiene unicamente el adaptador SFT y el registro de evaluacion; no incluye pesos fusionados en bf16 ni los adaptadores de preentrenamiento continuado, que residen en repositorios privados no publicados. Las builds cuantizadas GGUF se distribuyen por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, `gemma4_unified`), adaptado mediante LoRA/PEFT |
| Parametros totales | no disponible (el recuento del Hub no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (builds publicadas en `EryriLabs/gemma-4-12b-cymraeg-v6-GGUF`); adaptador en safetensors/PEFT |
| Idiomas soportados | Gales (cy) y ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo se construye en tres etapas sobre `google/gemma-4-12b-it`. Primero se aplica un adaptador LoRA de preentrenamiento continuado (CPT Block A) entrenado sobre la primera porcion del corpus, con la tabla de embeddings `embed_tokens` entrenable. Despues se aplica un segundo adaptador (CPT Block B) entrenado sobre la salida fusionada de base mas Block A, restringido a filas que Block A nunca vio, con la tabla de embeddings congelada. Finalmente se aplica el adaptador SFT conversacional que contiene este repositorio. El orden de aplicacion es relevante: Block B se entreno sobre base mas Block A, por lo que aplicarlo directamente sobre el modelo base original produciria un modelo distinto.

El corpus de preentrenamiento continuado cubre aproximadamente 307 millones de los 336 millones de tokens disponibles, e incluye el split completo de gales de MADLAD-400 junto con los corpus de techiaith (Universidad de Bangor) y del sector publico gales. La composicion del corpus se documenta en `corpus_manifest.json` y en los ficheros `DATA-CARD`, aunque el corpus en si no se publica. Los adaptadores CPT Block A y Block B se mantuvieron como repositorios privados y nunca se publicaron, por lo que la fusion descrita no es reproducible a partir de fuentes publicas.

## Capacidades

- Generacion de texto y conversacion multi-turno en gales natural, con ingles comprendido como segundo idioma.
- Ajuste de registro conversacional (tratamiento formal `chi` frente a informal `ti`) con una tasa de fallo de 5 por cada 100 respuestas segun la evaluacion del autor.
- Memoria entre turnos destacada en la prueba de dialogo de 14 turnos (puntuacion 4,34 frente a 3,74 del comparador).
- Respuestas conversacionales sin plantillas de asistente (0 apariciones de boilerplate en 100 respuestas evaluadas) y baja tasa de rechazos injustificados (1 de 100).
- Capacidades heredadas del modelo base Gemma 4 12B instruct (razonamiento, codigo, matematicas, tool calling, agentes), no documentadas de forma especifica en la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Atencion al cliente en gales: el modelo mantiene conversaciones multi-turno con memoria entre turnos fuerte (4,34 en la prueba de 14 turnos) y responde en gales natural sin traducir desde el ingles, lo que resulta adecuado para servicios publicos y empresas que operan en gales.
- Asistentes para el sector publico gales: el corpus de entrenamiento incluye datos del sector publico gales y de techiaith, lo que alinea el registro y el vocabulario con el lenguaje administrativo y de servicios ciudadanos.
- Educacion y tutoria en gales: el modelo puede responder preguntas y explicar conceptos en gales con un registro controlado (`ti`/`chi`), util en entornos escolares y universitarios.
- Generacion de contenido editorial en gales: redaccion de articulos, resumenes y respuestas de asistencia con calidad de frase pulida, aunque el autor reconoce que el comparador BangorAI 7B es mas fuerte en prosa larga.
- Integracion en pipelines con cuantizacion GGUF: las builds GGUF publicadas permiten desplegar el modelo en entornos con recursos limitados mediante llama.cpp u Ollama para tareas de asistencia en gales.
- Evaluacion y benchmarking de modelos galeses: el repositorio incluye el registro completo de evaluacion (CymraegBench v0.1, JSONL por respuesta, prompts y puntuaciones del juez) reutilizable para comparar otros modelos en gales.
- Investigacion en adaptacion de bajo rango (LoRA) para lenguas de bajos recursos: la metodologia de CPT en dos bloques disjuntos documentada en la model card sirve como referencia para experimentos similares en otras lenguas minoritarias.

## Benchmarks y rendimiento

Evaluacion conversacional ciega con juez LLM (Opus), 100 prompts nuevos de gales conversacional, sin solapamiento con conjuntos previos ni con datos de entrenamiento:

| Metrica | Este modelo | BangorAI 7B |
|---|---|---|
| Victorias en 100 prompts conversacionales | 66 (66,7 %, IC 95 % 56,9-75,2, p = 0,0012) | 33 (1 empate) |
| Dialogo de 14 turnos | 4,34 | 3,74 |
| Boilerplate de asistente por 100 respuestas | 0 | 25 |
| Rechazos de peticiones razonables | 1 | 17 |
| Fallos de registro ti/chi | 5 | 15 |
| Respuestas valoradas como listas para conversacion | 67 | 44 |
| Calidad de lengua (prosa larga, examen de 20 prompts) | 4,18 | 4,52 |
| Examen de categorias mixtas (20 prompts) | 7 | 13 |

El autor indica que el comparador BangorAI gana el examen de categorias mixtas (13 a 7) y es mas fuerte en prosa larga, mientras que este modelo domina en comportamiento conversacional. Los resultados de CymraegBench v0.1 estan en `eval/cymraegbench-v0.1/`, pero no se reproducen cifras concretas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros del Hub no esta verificado y el autor advierte explicitamente de no inferir tamano de pesos ni VRAM a partir de el. El tamano del repositorio es de 25,0 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; las builds GGUF publicadas en `EryriLabs/gemma-4-12b-cymraeg-v6-GGUF` estan pensadas para despliegue cuantizado, pero no se detallan requisitos.
- Opciones de despliegue: llama.cpp u Ollama mediante las builds GGUF; el adaptador PEFT requiere cargar el modelo base `google/gemma-4-12b-it` y aplicar los adaptadores en el orden documentado (Block A, Block B, SFT).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento en gales |
|---|---|---|---|---|---|
| `EryriLabs/gemma-4-12b-cymraeg-v6` | no disponible (base 12B) | no disponible | Apache 2.0 | Adaptador SFT + GGUF separado | 66,7 % victorias conversacionales; 4,34 en dialogo de 14 turnos |
| `BangorAI/Mistral-7B-Cymraeg-Welsh-v2` | 7B | no disponible | no disponible | Pesos publicados | 33 % victorias conversacionales; 4,52 en calidad de prosa larga; 13/20 en examen mixto |
| `google/gemma-4-12b-it` (base) | 12B | no disponible | Apache 2.0 | Pesos publicados | No evaluado en gales en la informacion disponible |

El comparador principal es `BangorAI/Mistral-7B-Cymraeg-Welsh-v2`, el unico modelo gales abierto de clase 7B citado por el autor. La diferencia es de comportamiento: el modelo de EryriLabs evita boilerplate y rechazos, mientras que BangorAI destaca en prosa larga y en el examen de categorias mixtas.

## Limitaciones y advertencias

- El repositorio no contiene pesos fusionados en bf16 ni los adaptadores de preentrenamiento continuado (CPT Block A y Block B), que son privados; la fusion no es reproducible desde fuentes publicas.
- El corpus de preentrenamiento continuado no se publica, solo su manifiesto de composicion.
- El juez de la evaluacion es un modelo de lenguaje (Opus), no un hablante nativo: el autor advierte que los hallazgos estructurales son fiables pero los juicios de estilo fino son menos fiables.
- El modelo es un asistente de proposito general y no sustituye asesoramiento profesional en ningun ambito.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base `google/gemma-4-12b-it` puede tener sus propios terminos que deben verificarse antes de produccion.
- El recuento de parametros del Hub no esta verificado; no se deben derivar requisitos de VRAM a partir del tamano del repositorio (25,0 GB).
- Cobertura idiomatica limitada a gales e ingles; no se documenta soporte para otras lenguas.
- La model card esta truncada en la seccion de evaluacion (tabla de 40 prompts en gales incompleta), por lo que faltan cifras de fluidez, gramatica y tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EryriLabs/gemma-4-12b-cymraeg-v6
- Builds GGUF: https://huggingface.co/EryriLabs/gemma-4-12b-cymraeg-v6-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Comparador BangorAI: https://huggingface.co/BangorAI/Mistral-7B-Cymraeg-Welsh-v2
