# minseo25/2dsd-dory1.0-4b-dflash-drafter

## Resumen

`2dsd-dory1.0-4b-dflash-drafter` es un modelo borrador (*drafter*) de 5 capas Transformer disenado para decodificacion especulativa en dos dimensiones (2DSD) sobre el modelo objetivo NVIDIA Nemotron Labs Dory1.0-4B, un modelo de lenguaje con bucle (*looped LM*) de 4 iteraciones. Lo publica el usuario de Hugging Face `minseo25`, en el marco del proyecto SqueezeAILab/2DSD, y acompana al articulo arXiv:2612.35772 "2DSD: Two-Dimensional Speculative Decoding for Looped Language Models".

El modelo no genera respuestas por si solo: propone bloques de 16 tokens que el modelo objetivo verifica. Su aportacion clave es que un unico borrador sirve para todos los niveles de bucle r = 1, ..., R (R = 4), combinando caracteristicas del bucle R de los tokens ya confirmados con caracteristicas del bucle r de los tokens en curso, extraidas de cinco subcapas del objetivo. Con esto se obtienen aceleraciones de 3,68x a 5,72x en velocidad de decodificacion (media geometrica 4,49x, de 86,8 a 389,7 tok/s), manteniendo la distribucion de muestreo del modelo objetivo.

El checkpoint pesa 1,5 GB (774.668.800 parametros en los metadatos del Hub), usa `safetensors` y se distribuye bajo la licencia OpenMDW 1.1, la misma del modelo base. Es relevante para quienes despliegan Dory1.0-4B en produccion y necesitan reducir la latencia de decodificacion sin cambiar la calidad de las salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas, anchura oculta 2560 (la del objetivo), tamano de bloque k = 16 |
| Parametros totales | 774.668.800 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limitada por la del modelo objetivo, Dory1.0-4B) |
| Tipos de cuantizacion | no disponible (el repo publica safetensors; no se documenta una version GGUF) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (licencia del modelo base Dory1.0-4B) |
| Formato de pesos | safetensors (incluye `lm_head.weight` y `target_head_scale.pt`) |

## Arquitectura y entrenamiento

El borrador es un Transformer de 5 capas con anchura oculta 2560 y tamano de bloque k = 16. Recibe como entrada las caracteristicas de contexto del bucle extraidas de cinco subcapas del modelo objetivo (asulayeras fisicas con indices base 0: 3, 19, 35, 51 y 67 de 72), combinando las caracteristicas del bucle R de los tokens ya confirmados con las del bucle r de los tokens en curso. Comparte con el objetivo sus embeddings congelados y su cabeza de lenguaje (LM head), incluida la escala de logits por entrada de vocabulario; el mask embedding si es aprendido. Un solo borrador sirve para todos los niveles r = 1, 2, 3 y 4.

Se entreno sobre rollouts de 13.000 prompts durante seis epocas con tamanos de bloque de 16, muestreando las profundidades de entrenamiento r en {1, 2, 3, 4} con probabilidades (0,5, 0,125, 0,125, 0,25). La decodificacion es voraz por defecto; con `--temperature 0.6 --top-p 0.95` se muestrea. La verificacion de 2DSD se realiza con el ultimo bucle, por lo que conserva las salidas voraces y la distribucion de muestreo del modelo objetivo. El borrador convive con el objetivo en dos configuraciones: Dory1.0-4B con comparticion de KV del ultimo bucle (W = 64, sin adaptacion) o con KV por bucle (`--target original`).

## Capacidades

- Decodificacion especulativa en bloque: propone 16 tokens por paso que el modelo objetivo verifica.
- Aceleracion de inferencia para modelos con bucles: un unico borrador cubre todos los niveles r = 1,...,4.
- Preserva la distribucion de muestreo y las salidas voraces del modelo objetivo (verificacion con el ultimo bucle).
- Compatible con dos modos del objetivo: comparticion de KV del ultimo bucle (W = 64) y KV por bucle.
- Reutiliza los embeddings y la LM head del objetivo Dory1.0-4B; no dispone de capacidades generativas propias fuera del ciclo de decodificacion especulativa.
- Soporte de tool calling, agentes, vision o audio: no disponible (no aplica al borrador; depende del modelo objetivo).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servicio de razonamiento matematico en produccion: con Dory1.0-4B (R = 4) sobre H100 NVL se pasa de 87,4 a 439,8 tok/s en GSM8K y de 87,1 a 431,2 tok/s en MATH-500, lo que reduce la latencia de respuestas extensas en asistentes de calculo paso a paso.
- Generacion de codigo asistida en IDE: HumanEval+ pasa de 88,4 a 505,4 tok/s (5,72x); el borrador permite servir completaciones de codigo manteniendo las salidas voraces del objetivo.
- Evaluacion de agentes con planes largos: en tareas de resolucion de problemas tipo OlympiadBench (85,5 -> 333,6 tok/s) y AIME24/25 (85,2 -> 345,1 tok/s) se reduce el coste por trace sin modificar la distribucion de generacion.
- Investigacion sobre decodificacion especulativa: el codigo de SqueezeAILab/2DSD permite reproducir el resultado sobre Dory1.0-4B e intercambiar entre el borrador DFlash y el DFlash-2 para comparar politicas de verificacion.
- Despliegue con requisitos de reproducibilidad: al corregir el borrador con el ultimo bucle del objetivo, se garantiza que las salidas greedy son identicas a las del modelo base; util para entornos donde ya se han validado las respuestas de Dory1.0-4B.
- Servicio de preguntas cientificas cortas: GPQA-Diamond pasa de 85,5 a 314,6 tok/s, lo que abarata pilotos de evaluacion QA en dominios tecnicos con carga concurrente baja (concurrencia 1 medida).
- Integracion en pipelines de generacion con vLLM como referencia: el autor compara contra el modelo base con KV por bucle en vLLM (86,8 tok/s de media), lo que sirve de linea base para decidir si compensa anadir el borrador.

## Benchmarks y rendimiento

Rendimiento de decodificacion en tok/s de salida (aceleracion frente a autorregresivo), filtrado de respuestas repetitivas, media geometrica de siete tareas, concurrencia 1, decodificacion voraz, R = 4, sobre H100 NVL:

| Tarea | Autorregresivo | 2DSD |
|---|---:|---:|
| GSM8K | 87,4 | 439,8 (5,03x) |
| MATH-500 | 87,1 | 431,2 (4,95x) |
| HumanEval+ | 88,4 | 505,4 (5,72x) |
| MBPP+ | 88,6 | 393,2 (4,44x) |
| AIME24/25 | 85,2 | 345,1 (4,05x) |
| GPQA-Diamond | 85,5 | 314,6 (3,68x) |
| OlympiadBench | 85,5 | 333,6 (3,90x) |
| Media | 86,8 | 389,7 (4,49x) |

La linea base autorregresiva es el modelo base con KV por bucle en vLLM; 2DSD se ejecuta con comparticion de KV del ultimo bucle, r1 = 1 y r2 = 2. Con KV por bucle (`--target original`) la media es de 366,2 tok/s (4,22x). No se han publicado resultados de calidad (MMLU, HumanEval, GSM8K como metrica de acierto) en la informacion disponible para el borrador; los datos anteriores son de velocidad.

## Requisitos de hardware

- VRAM estimada para el borrador: el repo ocupa 1,5 GB en safetensors; los parametros declarados son 774.668.800, lo que en BF16 supone del orden de 1,5 GB de pesos. El modelo objetivo Dory1.0-4B (4B) representa la mayor parte del consumo.
- GPU recomendadas: las mediciones se realizaron en H100 NVL; no se documentan resultados en A100, RTX 4090 u otras.
- Cabe en GPU de consumo: no disponible (no se han publicado pruebas en GPU consumer).
- Opciones de despliegue: el repositorio oficial SqueezeAILab/2DSD (`scripts/generate.py --model dory1.0-4b --drafter-type dflash`); la linea base usa vLLM con KV por bucle. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 389,7 tok/s de media (4,49x) con concurrencia 1, greedy, R = 4, H100 NVL; 366,2 tok/s (4,22x) con KV por bucle. No hay datos de concurrencia > 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tok/s en H100 NVL, media) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| 2dsd-dory1.0-4b-dflash-drafter | 774,7 M | no disponible | 389,7 (4,49x) | OpenMDW 1.1 | Hugging Face, repo 2DSD |
| 2dsd-dory1.0-4b-dflash2-drafter | no disponible | no disponible | el README lo describe como el borrador mas reciente del mismo objetivo; sin cifras | no disponible en la informacion | Hugging Face |
| Dory1.0-4B (objetivo, autorregresivo) | 4 B (base) | no disponible | 86,8 (base 1,0x) | OpenMDW 1.1 | Hugging Face (nvidia) |

No se dispone de datos en la informacion proporcionada sobre otros borradores especulativos comparables (por ejemplo, modelos tipo EAGLE o Medusa) aplicados a este objetivo.

## Limitaciones y advertencias

- El borrador no es autonomo: requiere emparejarse con Dory1.0-4B y con la implementacion 2DSD; el README indica explicitamente que se ejecuta con el repositorio SqueezeAILab/2DSD.
- Las ventajas de velocidad se midieron con concurrencia 1 y decodificacion voraz; no hay datos de latencia con batching, concurrencia superior o cuantizacion.
- Las metricas son de velocidad, no de calidad; el borrador conserva las salidas del objetivo al verificar con el ultimo bucle, pero no se aportan evaluaciones de calidad propias.
- El repo incluye copias sin modificar de `lm_head.weight` y de la escala de logits del modelo Dory1.0-4B, por lo que las obligaciones de la licencia OpenMDW 1.1 del objetivo se trasladan al uso conjunto.
- La licencia figura como `other` en el Hub con nombre `openmdw-1.1`; conviene revisar el acuerdo para usos comerciales antes de desplegar.
- No se documentan idiomas soportados ni sesgos conocidos del borrador; cualquier limitacion de idioma o alucinacion procede del modelo objetivo.
- Las etiquetas de prompt o de formato de chat no estan documentadas para el borrador.
- El tamano de contexto util depende de Dory1.0-4B y de la comparticion de KV configurada (W = 64 en el modo por defecto), no del borrador en si.

## Enlaces

- Hugging Face: https://huggingface.co/minseo25/2dsd-dory1.0-4b-dflash-drafter
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Borrador DFlash-2 del mismo objetivo: https://huggingface.co/minseo25/2dsd-dory1.0-4b-dflash2-drafter
- Repositorio de codigo: https://github.com/SqueezeAILab/2DSD
- Paper: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf (arXiv:2612.35772)
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
