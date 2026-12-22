# bilalrana351/qwen2.5-0.5b-urdu-english-enhanced

## Resumen

`bilalrana351/qwen2.5-0.5b-urdu-english-enhanced` es una variante afinada de Qwen2.5-0.5B orientada a traduccion y comprension bilingue urdu-ingles. Lo desarrolla bilalrana351 como proyecto del curso CS 417 (Large Language Models) de NUST SEECS, y se publica como alternativa mejorada del modelo `qwen2.5-0.5b-urdu-english` del mismo autor. El problema que aborda es la degradacion del urdu en modelos pequenos: Qwen2.5-0.5B-Instruct obtiene chrF++ de 11,6 en FLORES en→ur, mientras que esta variante alcanza 30,0.

La receta combina tres pasos: preentrenamiento continuado del checkpoint base sobre 102 millones de tokens de urdu con un 30 % de repeticion en ingles, ajuste de instrucciones sobre un conjunto aumentado con 10.000 pares paralelos ingles-urdu (5.000 por direccion, 68 % traducidos por humanos) y una fusion tipo chat vector que suma la mitad de la diferencia entre `Qwen2.5-0.5B-Instruct` y `Qwen2.5-0.5B` a todos los pesos salvo la matriz de embeddings.

Con 494 millones de parametros y licencia Apache 2.0 en los pesos, es un modelo pequeno pensado para experimentacion e investigacion en traduccion urdu-ingles, no para tareas de conocimiento factual ni para produccion comercial sin revisar las licencias de los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen2 |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; pesos en safetensors aptos para cuantizacion posterior |
| Idiomas soportados | Urdu (ur) e ingles (en) |
| Licencia | Apache 2.0 (pesos); datos de entrenamiento con licencias mixtas, ver limitaciones |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 2,0 GB |
| Modelo base | Qwen/Qwen2.5-0.5B |
| Plantilla de chat | ChatML, sin system prompt |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`, un transformer decoder-only denso de 0,5B parametros. El entrenamiento se estructura en tres fases documentadas por el autor. Primero, preentrenamiento continuado sobre 102 millones de tokens de texto en urdu con un 30 % de replay en ingles, dando lugar al checkpoint `qwen2.5-0.5b-urdu-cpt`. Segundo, ajuste de instrucciones con la misma receta que el modelo original publicado (ChatML, 2 epocas, learning rate 2e-5, 55.145 ejemplos), pero sustituyendo 10.000 ejemplos generales por pares paralelos ingles-urdu, 5.000 por direccion, de los cuales el 68 % son traducciones humanas (SMOL, Tatoeba, Global Voices, TED); los pares minados solo se usan cuando el ingles es el idioma destino. Este modelo intermedio se guarda en la carpeta `sft_tr_cpt_u70/`.

Tercero, se aplica una fusion tipo chat vector: a cada peso excepto la matriz de embeddings se le suma la mitad de la diferencia entre `Qwen2.5-0.5B-Instruct` y `Qwen2.5-0.5B`, es decir, `weights = sft_tr + 0.5 * (instruct - base)`. El objetivo es recuperar la comprension del ingles que se pierde en el paso 2. El archivo `merge_info.json` del repositorio registra las entradas exactas de la fusion. No se menciona uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Traduccion bidireccional ingles-urdu y urdu-ingles, con mejoras medidas en FLORES-200.
- Generacion de texto conversacional en formato ChatML, sin system prompt.
- Resumen de texto en urdu (evaluado en XL-Sum Urdu).
- Respuesta a preguntas en urdu (evaluado en UQA).
- Comprension lectora en urdu e ingles (evaluado en Belebele).
- Ajuste de instrucciones en dos idiomas, con comprension del ingles recuperada parcialmente mediante chat vector.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion automatica ingles-urdu en pipelines de contenido: el modelo obtiene 30,0 chrF++ en FLORES en→ur con decodificacion greedy y gana 7,0 puntos con beam search de 4 haces frente al modelo publicado, lo que lo hace util para pre-traducir articulos o documentacion antes de revision humana.
- Traduccion urdu-ingles para ingesta de datos: con 38,1 chrF++ en FLORES ur→en, sirve para normalizar textos en urdu hacia ingles en procesos de analisis o busqueda.
- Resumen de noticias y articulos en urdu: evaluado en XL-Sum Urdu con ROUGE-L de 25,5, adecuado para generar resumenes preliminares en un corpus urdu.
- Respuesta a preguntas sobre textos en urdu: con F1 de 47,5 en UQA, puede usarse en sistemas de QA extractivo o de lectura comprensiva en ese idioma.
- Investigacion academica en NLP de bajos recursos: el repositorio incluye pipeline de datos, codigo y resultados, lo que lo convierte en una referencia reproducible para estudiar preentrenamiento continuado y fusion de modelos en urdu.
- Evaluacion comparativa de tecnicas de merging: al documentar el chat vector y el checkpoint intermedio `sft_tr_cpt_u70/`, permite aislar el efecto de cada fase sobre traduccion y comprension.
- Prototipado de asistentes bilingues urdu-ingles en entornos de bajo presupuesto: con 0,5B parametros puede ejecutarse en hardware modesto para demos conversacionales, siempre que no se requiera precision factual.

## Benchmarks y rendimiento

Subconjunto principal (FLORES-200 devtest 500 frases, XL-Sum Urdu 300, UQA 500, Belebele 900), decodificacion greedy con penalizacion de repeticion 1,1:

| Modelo | FLORES en→ur chrF++ | FLORES ur→en chrF++ | XL-Sum ur ROUGE-L | UQA F1 | Belebele ur acc. | Belebele en acc. |
|---|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct | 11,6 | 20,4 | 9,3 | 10,1 | 33,0 | 54,2 |
| Modelo publicado | 27,3 | 35,9 | 25,0 | 45,6 | 33,1 | 43,3 |
| Solo paso 2 (`sft_tr_cpt_u70/`) | 30,1 | 38,3 | 25,9 | 47,4 | 32,8 | 38,2 |
| Este modelo | 30,0 | 38,1 | 25,5 | 47,5 | 34,6 | 42,3 |

Elementos reservados (no usados para ninguna decision), diferencia emparejada frente al modelo publicado con intervalo bootstrap del 95 %:

| Configuracion | FLORES en→ur chrF++ | FLORES ur→en chrF++ | XL-Sum ur ROUGE-L | UQA F1 |
|---|---|---|---|---|
| Este modelo, greedy | +2,8 [+2,1; +3,3] | +1,8 [+1,0; +2,6] | −0,6 [−1,6; +0,4] | −0,5 [−3,7; +3,1] |
| Este modelo, beam search (4 haces) | +7,0 [+6,3; +7,6] | +4,1 [+3,3; +4,9] | +1,5 [+0,4; +2,6] | −0,7 [−4,1; +2,8] |

En 60 prompts escritos a mano y puntuados por un juez LLM, este modelo y el publicado promedian 2,68 sobre 5 (diferencia 0,00, intervalo del 95 % de −0,30 a +0,32); el autor indica que la muestra es demasiado pequena para detectar un cambio de ese tamano.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1 GB para los pesos mas el overhead de activaciones y cache KV; en cuantizacion de 8 bits o 4 bits el peso baja a unos 0,5 GB y 0,25 GB respectivamente (estimacion basada en 494M parametros; no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter como A100 o H100 pueden ejecutarlo sin problemas.
- Cabe en GPU consumer de gama baja e incluso en CPU con llama.cpp u Ollama, aunque el formato publicado es safetensors para transformers.
- Opciones de despliegue: transformers (codigo de ejemplo en la model card), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; no se documentan conversiones a GGUF ni a formatos de Ollama en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Rendimiento destacado |
|---|---|---|---|---|---|
| Este modelo | 494M | No disponible | Apache 2.0 (pesos) | Urdu-ingles, traduccion | FLORES en→ur 30,0 chrF++; ur→en 38,1 chrF++ |
| Qwen2.5-0.5B-Instruct | 494M | No disponible | Apache 2.0 | Instrucciones generales | FLORES en→ur 11,6 chrF++; Belebele en 54,2 |
| `qwen2.5-0.5b-urdu-english` (modelo publicado) | 494M | No disponible | Apache 2.0 (pesos) | Urdu-ingles, base | FLORES en→ur 27,3 chrF++; UQA F1 45,6 |
| Checkpoint intermedio `sft_tr_cpt_u70/` | 494M | No disponible | Apache 2.0 (pesos) | Urdu-ingles, sin chat vector | FLORES en→ur 30,1 chrF++; Belebele en 38,2 |

El modelo sacrifica alrededor de un punto de comprension lectora en ingles frente al modelo publicado (42,3 frente a 43,3 en Belebele en) y queda muy por debajo de Qwen2.5-0.5B-Instruct en esa misma tarea (54,2), a cambio de una mejora sustancial en traduccion.

## Limitaciones y advertencias

- La mejora se concentra en traduccion; resumen y respuesta a preguntas quedan sin cambios dentro del ruido estadistico.
- La comprension lectora en ingles es aproximadamente un punto inferior al modelo publicado (no significativo) y muy inferior a Qwen2.5-0.5B-Instruct.
- Al ser un modelo de 0,5B, las respuestas a preguntas factuales son frecuentemente incorrectas en ambos idiomas; riesgo alto de alucinacion en conocimiento del mundo.
- Beam search mejora traduccion y resumen pero reduce ligeramente el exact-match en preguntas cortas; conviene elegir la estrategia de decodificacion segun la tarea.
- Partes de los datos paralelos anadidos tienen licencias no comerciales o no declaradas: TED (CC BY-NC-ND), OpenSubtitles y CCMatrix (no declaradas). El autor recomienda tratar el modelo como artefacto de investigacion y revisar estas restricciones antes de cualquier uso comercial.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales.
- La longitud de contexto no se especifica en la model card; debe asumirse la del modelo base Qwen2.5-0.5B y verificarse antes de usarlo con entradas largas.
- El modelo usa ChatML sin system prompt; introducir uno puede degradar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bilalrana351/qwen2.5-0.5b-urdu-english-enhanced
- Modelo publicado original: https://huggingface.co/bilalrana351/qwen2.5-0.5b-urdu-english
- Checkpoint de preentrenamiento continuado: https://huggingface.co/bilalrana351/qwen2.5-0.5b-urdu-cpt
- Codigo, pipeline de datos y resultados: https://github.com/bilalrana351/urdu-english-qwen
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
