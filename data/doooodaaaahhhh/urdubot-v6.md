# doooodaaaahhhh/UrduBot-V6

## Resumen

UrduBot-V6 es un adaptador LoRA de 70,4 MB para el modelo base Qwen2.5-0.5B, desarrollado por Abdullah Farooq (team lead) y Huzaifa Ali Satti. No es un modelo completo, sino un adaptador PEFT que se carga sobre el checkpoint base de Qwen2.5-0.5B (no sobre el checkpoint Instruct, que usa pesos distintos). El objetivo es dotar a un modelo de 0,5B de parametros de capacidades de traduccion bidireccional urdu-ingles, respuesta a preguntas y resumen en peticiones cortas de un solo turno.

Es relevante como ejemplo de destilado de capacidades linguisticas en modelos muy pequenos mediante entrenamiento continuado (CPT) seguido de ajuste por instrucciones (SFT) y refinamiento especifico de traduccion, todo sobre dos Tesla T4. El adaptador tiene rango 32, alpha 64, dropout 0 y 17.596.416 parametros entrenables con la base congelada. El repositorio ocupa 0,1 GB y contiene unicamente el adaptador y su configuracion, sin redistribuir los pesos base.

La propuesta es de investigacion y uso academico: el propio autor advierte que no se ha validado el uso en produccion, el dialogo multi-turno ni la seguridad del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen2 (decoder-only) |
| Parametros totales | 17.596.416 parametros entrenables en el adaptador; el modelo base Qwen2.5-0.5B no se redistribuye |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-0.5B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el ejemplo de inferencia usa float16 en GPU y float32 en CPU |
| Idiomas soportados | Urdu (ur) e ingles (en) |
| Licencia | No disponible para el adaptador; el modelo base Qwen2.5-0.5B declara Apache-2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones de atencion y feed-forward del transformer Qwen2 de Qwen2.5-0.5B, con configuracion LoRA de rango 32, alpha 64 y dropout 0. El entrenamiento consta de tres fases documentadas por los autores:

- **Preentrenamiento continuado (CPT).** Se combinaron 194,86 M de tokens en urdu procedentes de un corpus de curso depurado (Wikipedia en urdu, FineWeb-2 Urdu y UFAL) con 83,52 M de tokens en ingles de WikiText-103. Tras 27.186 actualizaciones, la perplejidad en validacion cayo de 16,59 a 5,11 en urdu y de 15,82 a 11,59 en ingles (medida previa al SFT).
- **Ajuste por instrucciones (SFT).** 2.722 actualizaciones sobre 43.535 ejemplos en dos pasadas, con datos de Urdu Instruct, MASSIVE, PIB Parallel, Dolly, Aya y patrones generados por el proyecto.
- **Refinamiento de traduccion.** 18.000 pares filtrados con LaBSE procedentes de TED2020, OpenSubtitles, GlobalVoices y Tatoeba en ambos sentidos, mas 7.387 ejemplos de replay. El paso 1.808 minimizo la perdida media de validacion de traduccion e instrucciones.

Ambas etapas supervisadas se ejecutaron en dos Tesla T4. V6 utiliza el adaptador CPT completo seguido de las recetas supervisadas de V3 y V4, y no continua desde los pesos SFT de V5. No se documenta RLHF ni DPO en la informacion disponible.

## Capacidades

- Traduccion bidireccional urdu-ingles en peticiones cortas de un solo turno, con prompts explicitos del tipo "Translate into English. Return only the translation.".
- Generacion de texto y respuesta a preguntas (QA) en ingles y urdu.
- Resumen de texto en el par de idiomas.
- Ajuste por instrucciones en formato ChatML, con prefijo explicito de usuario y turno del asistente.
- Inferencia determinista recomendada por el autor: `do_sample=False`, `repetition_penalty=1.08`, `max_new_tokens=160`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modalidades de vision o audio, ni modo de pensamiento.

## Casos de uso

- Traduccion de notas y mensajes academicos del urdu al ingles: el adaptador reconoce instrucciones directas de traduccion y devuelve solo la traduccion, adecuado para ejercicios y demostraciones en un aula.
- Traduccion inversa de frases cortas del ingles al urdu: util para materiales de practica de idiomas donde se necesita un modelo pequeno y ejecutable en local.
- Responder preguntas factuales breves en urdu o ingles como asistente de estudio: con 0,5B de parametros y en peticiones de un solo turno, funciona como demostracion de destilado linguistico mas que como herramienta de produccion.
- Resumen de parrafos cortos en ingles o urdu dentro de trabajos de asignatura y prototipos de NLP bilingue.
- Experimento de investigacion sobre preentrenamiento continuado y LoRA en modelos de menos de 1B: el repositorio documenta la comparativa entre SFT directo, CPT+SFT y versiones V3 a V6 con metricas chrF++ y evaluacion con juez externo.
- Base para la construccion de adaptadores especificos de dominio en urdu: al congelar el modelo base y ocupar solo 70,4 MB, el coste de almacenamiento y de carga es minimo en entornos docentes con GPU modestas.
- Evaluacion de sistemas de traduccion en condiciones de recursos limitados: se ejecuta en CPU en float32 o en GPU de gama baja en float16, lo que permite replicar las metricas de chrF++ publicadas.

## Benchmarks y rendimiento

Los datos publicados por el autor miden chrF++ de corpus con SacreBLEU 2.5.1 sobre 100 oraciones procedentes de NTREX-128 (una por documento), invirtiendo los mismos pares para direccion inversa, y una valoracion por juez (Qwen3-4B-Instruct-2507) sobre 60 respuestas anonimizadas por sistema:

| Sistema | Ingles -> Urdu chrF++ | Urdu -> Ingles chrF++ | Juez / 4 |
|---|---:|---:|---:|
| Qwen2.5-0.5B Base | 5,79 | 9,81 | 0,73 |
| Qwen2.5-0.5B Instruct | 8,42 | 18,80 | 1,32 |
| V3 SFT directo | 21,62 | 26,34 | 2,13 |
| V3 CPT + SFT | 22,72 | 27,47 | 2,20 |
| V4 | 23,82 | 32,42 | 2,42 |
| V5 | 21,19 | 33,06 | 2,08 |
| V6 | 25,40 | 35,26 | 2,35 |

En diez prompts cotidianos de ingles a urdu, V6 obtuvo 33,09 frente a 35,30 de V4. El juez paso cinco de seis controles, y la diferencia media entre V6 y V4 se considero no concluyente. Cada configuracion se entreno una sola vez y se reutilizaron los diagnosticos. Las metricas son de solapamiento con referencia, no de calidad absoluta.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen2.5-0.5B en float16 ocupa aproximadamente 1 GB de pesos; el adaptador anade unos 70 MB. En la practica, menos de 4 GB de VRAM son suficientes para inferencia.
- Ejecucion en CPU: el ejemplo oficial soporta `device="cpu"` en float32, viable para demostraciones puntuales.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM, como GTX 1650, RTX 3060, RTX 4090 o T4; entra sobradamente en tarjetas consumer.
- Frameworks de despliegue: el autor proporciona codigo con `transformers` 4.56.2, `peft` 0.17.1, `accelerate` 1.10.1 y `torch` 2.8.0, con `attn_implementation="sdpa"`. El despliegue con vLLM, llama.cpp, Ollama o TGI no esta documentado para este adaptador.
- Latencia y throughput: no disponible en la informacion proporcionada. Con 0,5B de parametros y generacion codiciosa de hasta 160 tokens nuevos, la latencia esperada es baja, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UrduBot-V6 (adaptador) | 17,6 M entrenables sobre base de 0,5B | No disponible | chrF++ 25,40 (en->ur) y 35,26 (ur->en) | No disponible (base Apache-2.0) | Hugging Face, repo de 0,1 GB |
| Qwen2.5-0.5B Base | 0,5B | Heredada del base | chrF++ 5,79 y 9,81 | Apache-2.0 | Hugging Face oficial |
| Qwen2.5-0.5B Instruct | 0,5B | Heredada del base | chrF++ 8,42 y 18,80 | Apache-2.0 | Hugging Face oficial |
| UrduBot V4 (version previa del autor) | No disponible | No disponible | chrF++ 23,82 y 32,42; juez 2,42 | No disponible | Referenciado en el repo del proyecto |

La comparativa muestra que V6 mejora el chrF++ frente a todas las versiones previas, aunque V4 obtiene mejor puntuacion media del juez y mejor resultado en los diez prompts cotidianos de ingles a urdu. No se dispone de datos comparables de otros adaptadores publicos de urdu-ingles en la informacion suministrada.

## Limitaciones y advertencias

- El propio autor documenta errores factuales concretos: cambio "80 rupees" por "80 dollars" en una respuesta de urdu a ingles y resta incorrecta de tres al responder sobre la edad.
- Riesgo de alucinacion alto por el tamano del modelo (0,5B) y por el mezclado de datos sinteticos y filtrados automaticamente, cuyos sesgos y errores pueden reproducirse.
- No esta validado para dialogos multi-turno; el formato esperado es peticion corta de un solo turno con prefijo ChatML explicito.
- No se ha validado la seguridad del modelo ni el uso en produccion; los autores recomiendan revision humana para cualquier afirmacion factual y traduccion.
- El modelo base debe cargarse por separado: usar el checkpoint Instruct de Qwen2.5-0.5B produce resultados distintos porque los pesos son diferentes.
- La licencia del adaptador no esta declarada; el modelo base Qwen2.5-0.5B figura como Apache-2.0. Hay que consultar la procedencia de los datos y las condiciones de uso antes de emplearlo comercialmente.
- El alcance linguistico queda restringido a urdu e ingles; no hay capacidades de codigo, matematicas avanzadas, tool calling ni agentes documentadas.
- Las evaluaciones se basaron en un entrenamiento unico por configuracion y 60 respuestas anonimizadas, sin intervalos de confianza publicados para la mayoria de metricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doooodaaaahhhh/UrduBot-V6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Codigo fuente y notebooks ejecutados: https://github.com/Abdullah-Farooq-5/UrduBot
- Informe tecnico (PDF): https://github.com/Abdullah-Farooq-5/UrduBot/blob/main/report/UrduBot.pdf
- Experimentos y limitaciones (V6): https://github.com/Abdullah-Farooq-5/UrduBot/blob/main/docs/experiments.md#v6-results
- Notas de procedencia de datos: https://github.com/Abdullah-Farooq-5/UrduBot/blob/main/docs/experiments.md
- NTREX-128: https://github.com/MicrosoftTranslator/NTREX
- SHA-256 del adaptador: `0912d250c99c5470e1f19e9505ebc8e00b0829aa070e63df1a3954cd0c71694c`
