# Carangueijo-Labs/Carangas-26B-GGUF

## Resumen

Carangas-26B-GGUF es la edicion cuantizada en formato GGUF de Carangas-26B, un modelo experimental desarrollado por Carangueijo Labs a partir del modelo base thinkingmachines/Inkling-2-Mini. Se trata de una arquitectura MoE con bucles (Looped MoE) de 26,4B parametros totales y 5,4B parametros activos por token, adaptada al portugues de Brasil (PT-BR) con un corpus curado propio y tecnicas de RLVR on-policy orientadas a eliminar bucles vacios en la generacion.

El modelo destaca por su enfoque 100% open-weight bajo licencia Apache-2.0, sin destilacion de modelos cerrados, y por una politica explicita anti-sobrerrechazo ("Lean anti-over-refusal"). Incluye versiones GGUF en cuantizaciones IQ3_S, Q3_K_S, Q4_K_M y q8_0, con tamanos que van de 11,7 GiB a 25,9 GiB, lo que permite ejecutarlo en equipos de consumo con llama.cpp, Ollama o LM Studio.

Es relevante ahora porque muestra un caso practico de adaptacion linguistica PT-BR con evaluacion en benchmarks regionales (ENEM, BLUEX) junto a benchmarks estandar (MMLU-Pro, HumanEval), y porque su receta de entrenamiento prioriza datos y profesores open-weight, algo poco comun en modelos de este tamano orientados a portugues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped MoE (Mezcla de Expertos con bucle) |
| Parametros totales | 26,4B |
| Parametros activos | 5,4B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S, Q3_K_S, Q4_K_M, q8_0 |
| Idiomas soportados | pt (PT-BR), en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

Tamano de los archivos GGUF publicados:

| Archivo | Tamano | Notas |
|---|---|---|
| Carangas-26B-IQ3_S.gguf | 11,7 GiB | Ultra-compacto para Macs de 16-18 GB |
| Carangas-26B-Q3_K_S.gguf | 11,7 GiB | Compacto Q3_K_S |
| Carangas-26B-Q4_K_M.gguf | 16,3 GiB | Equilibrio calidad/memoria (24-32 GB RAM) |
| Carangas-26B-q8_0.gguf | 25,9 GiB | Q8_0, practicamente sin perdida |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, una arquitectura Looped MoE con 26,4B parametros totales y 5,4B activos. El bucle (loop) implica que ciertas capas se ejecutan de forma iterativa, lo que reduce el coste computacional por token manteniendo capacidad representacional. Carangueijo Labs aplica sobre esa base una adaptacion al portugues de Brasil junto con RLVR (Reinforcement Learning with Verifiable Rewards) on-policy con un mecanismo anti-bucle, cuyo objetivo declarado es eliminar generaciones repetitivas o vacias (la model card reporta 0 bucles vacios en HumanEval).

La receta de entrenamiento declarada incluye un "Super-Corpus v3" de 44.531 ejemplos curados, con una composicion de 41,5% PT-BR y cultura brasilena, 34,1% codigo, 16,1% razonamiento y matematicas, y 8,2% tool calling. El autor indica que no se empleo destilacion de modelos cerrados y que todos los datos y profesores usados son open-weight bajo Apache-2.0. La model card menciona tambien una politica de "zero-slop" (sin guiones largos ni cliches artificiales) y "anti-over-refusal" con 4/4 en seguridad practica sin sermon. No se detalla el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de los porcentajes citados.

## Capacidades

- Generacion de texto conversacional en portugues de Brasil e ingles.
- Razonamiento y matematicas, con evaluacion en ENEM, BLUEX y MMLU-Pro.
- Generacion de codigo, evaluada con HumanEval pass@1 (78,05%).
- Soporte de tool calling (8,2% del corpus de entrenamiento dedicado a esta tarea).
- Capacidad de seguir instrucciones en modo instruct.
- Adaptacion cultural a contenido brasileno (corpus PT-BR/cultura brasilena).
- Politica anti-sobrerrechazo: respuestas directas en consultas sensibles sin sermon.
- Control de bucles de generacion mediante RLVR anti-loop on-policy.

## Casos de uso

- Atencion al cliente en portugues de Brasil: el modelo esta adaptado al PT-BR y a contexto cultural brasileno, lo que reduce respuestas forzadas o traducidas; su licencia Apache-2.0 permite despliegue comercial sin restricciones.
- Asistente de codigo en pipelines de desarrollo: con 78,05% en HumanEval pass@1 y soporte de tool calling, puede integrarse como asistente de autocompletado o generacion de funciones en entornos con llama.cpp o servidor OpenAI-compatible.
- Tutoria educativa para examenes brasilenos (ENEM): el modelo obtiene 67,18% en ENEM completo, lo que lo hace util para generar explicaciones y practicas alineadas con el curriculo de bachillerato brasileno.
- Generacion de codigo en produccion con requisitos de privacidad: al ser open-weight y ejecutable en local via GGUF, permite procesar codigo propietario sin enviar datos a servicios externos.
- Evaluacion y prototipado de agentes con tool calling: el entrenamiento incluye un 8,2% de ejemplos de tool calling, adecuado para probar flujos de function calling en entornos controlados.
- Despliegue en estaciones de trabajo con RAM limitada: la version Q4_K_M (16,3 GiB) cabe en equipos con 24-32 GB de RAM y permite inferencia local sin GPU dedicada de gran capacidad.
- Investigacion en adaptacion linguistica de modelos MoE: sirve como referencia reproducible de una receta Looped MoE + RLVR on-policy con datos 100% open-weight.

## Benchmarks y rendimiento

Resultados publicados por el autor (modo instruct, splits completos):

| Modelo | Parametros (activos) | ENEM Full (1.432) | BLUEX Full (812) | MMLU-Pro (500) | HumanEval pass@1 (164) | Media |
|---|---|---:|---:|---:|---:|---:|
| Carangueijo-Labs/Carangas-4B | 4,2B dense (2,74 GB Q4) | 76,68% | 67,00% | 48,60% | 76,83% (126/164) | 67,28% |
| Carangueijo-Labs/Carangas-26B | 26,4B Looped MoE (5,4B act) | 67,18% | 65,64% | 55,00% | 78,05% (128/164) | 66,47% |
| maritaca-ai/S5-nano (ref 4B) | 4,2B dense | 79,50% | 69,50% | 45,80% | 65,80% (108/164) | 65,15% |
| Polygl0t/Tucano3-4B-Instruct (ref 4B) | 4B dense | 74,49% | 65,39% | 29,60% | 49,39% (81/164) | 54,72% |
| Carangueijo-Labs/Carangas-0.8B | 0,75B dense (535 MB Q4) | 52,30% | 45,07% | 25,00% | 37,20% (61/164) | 39,89% |
| Qwen/Qwen3.5-0.8B (base <1B) | 0,75B dense | 40,71% | 36,33% | 26,60% | 32,93% (54/164) | 34,14% |
| Polygl0t/Tucano3-0.5B-Instruct (ref <1B) | 0,5B dense | 52,34% | 40,91% | 15,80% | 14,02% (23/164) | 30,77% |

Nota: los resultados de esta tabla corresponden al modelo Carangas-26B sin cuantizar o en la evaluacion del autor; la model card no especifica si los benchmarks se ejecutaron sobre los archivos GGUF concretos. No hay datos de benchmark comparativos adicionales para la version GGUF especifica.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun archivo GGUF:
  - IQ3_S o Q3_K_S: aproximadamente 11,7 GiB de pesos; en torno a 13-14 GB de memoria total con overhead de contexto.
  - Q4_K_M: aproximadamente 16,3 GiB de pesos; en torno a 18-20 GB de memoria total.
  - q8_0: aproximadamente 25,9 GiB de pesos; en torno a 28-30 GB de memoria total.
- GPU recomendadas: no especificadas por el autor. Por tamano de pesos, una RTX 4090 (24 GB) puede alojar Q4_K_M o IQ3_S/Q3_K_S en GPU; q8_0 requiere GPU con 32 GB o mas (A100 40GB, H100, RTX A6000, o similar).
- Cabe en GPU de consumo: si, con las cuantizaciones IQ3_S, Q3_K_S y Q4_K_M en tarjetas de 16-24 GB. La model card menciona explicitamente Macs de 16-18 GB para IQ3_S y equipos con 24-32 GB de RAM para Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-server con API compatible con OpenAI, llama-cli), Ollama, LM Studio. No se mencionan vLLM ni TGI para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros (activos) | Contexto | ENEM | BLUEX | MMLU-Pro | HumanEval | Licencia |
|---|---|---|---|---:|---:|---:|---:|---|
| Carangas-26B (GGUF) | 26,4B (5,4B) | no disponible | 67,18% | 65,64% | 55,00% | 78,05% | Apache-2.0 |
| Carangas-4B | 4,2B dense | no disponible | 76,68% | 67,00% | 48,60% | 76,83% | Apache-2.0 |
| maritaca-ai/S5-nano | 4,2B dense | no disponible | 79,50% | 69,50% | 45,80% | 65,80% | no disponible |
| Polygl0t/Tucano3-4B-Instruct | 4B dense | no disponible | 74,49% | 65,39% | 29,60% | 49,39% | no disponible |

Observaciones: frente a los modelos densos de 4B de la comparativa, Carangas-26B obtiene la mejor puntuacion en MMLU-Pro (55,00%) y en HumanEval (78,05%), pero queda por debajo en ENEM y BLUEX. El dato de contexto no esta publicado para ninguno de los modelos comparados en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta orientado a portugues de Brasil e ingles; no hay evaluacion publicada en otros idiomas.
- La longitud de contexto no esta especificada en la model card, lo que impide planificar aplicaciones con ventanas largas sin verificacion adicional.
- Los benchmarks publicados son del autor del modelo y no se indica si se ejecutaron sobre los archivos GGUF cuantizados; las cuantizaciones IQ3_S y Q3_K_S pueden degradar el rendimiento respecto a los valores reportados.
- La adaptacion PT-BR y la politica anti-sobrerrechazo pueden implicar un sesgo hacia respuestas directas en temas sensibles; conviene validar en dominios regulados.
- No se detalla la composicion completa del corpus de entrenamiento ni el numero total de tokens, lo que limita la reproducibilidad.
- El modelo es experimental ("edicion experimental" segun la model card) y no cuenta con un historial de validacion en produccion.
- Riesgo de alucinacion: no se reportan datos especificos de tasas de alucinacion; como en cualquier LLM, debe usarse con verificacion en tareas factuales.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion, sin restricciones adicionales conocidas.

## Enlaces

- Hugging Face: https://huggingface.co/Carangueijo-Labs/Carangas-26B-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de llama.cpp (despliegue recomendado): https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
