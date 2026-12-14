# minseo25/2dsd-ouro-2.6b-thinking-shared-kv-dflash2-drafter

## Resumen

2DSD DFlash-2 drafter para Ouro-2.6B-Thinking es un modelo borrador (drafter) disenado especificamente para acelerar la decodificacion especulativa del modelo objetivo Ouro-2.6B-Thinking, un transformer con arquitectura de bucles (looped language model). Lo desarrolla el SqueezeAILab (Minseo Kim, Arnav Chavan, Minhyuk Seo y colaboradores) y se publica bajo licencia Apache 2.0. No es un modelo de proposito general: es un componente auxiliar que propone tokens candidatos que el modelo objetivo verifica, manteniendo exactamente la distribucion de salida del objetivo.

La innovacion clave es la decodificacion especulativa bidimensional (2DSD): el borrador predice no solo el siguiente token, sino tambien a traves de los distintos niveles de bucle (loop depths) del modelo objetivo. El borrador tiene unos 414,8 millones de parametros (0,8 GB en el repositorio) y utiliza un backbone DFlash de 5 capas Transformer con anchura oculta 2048, convoluciones causales dentro de bloque y un selector de candidatos de rango 256 (top 16 tokens), con tamano de bloque k = 16.

Su relevancia practica es el rendimiento: segun la model card, sobre H100 NVL y en decodificacion greedy con concurrencia 1, alcanza una media de 519,4 tok/s frente a 57,9 tok/s del modelo autorregresivo base, una aceleracion geometrica de 8,97x en siete tareas de razonamiento y codigo. Esto lo convierte en una pieza atractiva para servir Ouro-2.6B-Thinking en produccion sin alterar sus salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash: backbone de 5 capas Transformer con convoluciones causales dentro de bloque y selector de candidatos (rango 256, top 16 tokens); borrador de decodificacion especulativa |
| Parametros totales | 414.819.584 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repositorio no documenta GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | minseo25/2dsd-ouro-2.6b-thinking-shared-kv (objetivo Ouro-2.6B-Thinking con KV compartida, W = 64) |
| Tamano del repositorio | 0,8 GB |
| Tamano de bloque (k) | 16 |
| Profundidades de bucle soportadas | r = 1, 2, 3, 4 (R = 4) |

## Arquitectura y entrenamiento

El borrador emplea un backbone DFlash de 5 capas Transformer con la anchura oculta del objetivo (2048), convoluciones causales dentro de cada bloque y un mecanismo de seleccion de candidatos de rango 256 que filtra los 16 tokens mas probables por paso. Un unico borrador sirve para todas las profundidades de bucle r = 1...R (R = 4) del modelo objetivo, lo que evita mantener un borrador distinto por nivel de bucle. Las entradas de contexto de bucle provienen de cinco capas del objetivo por bucle (indices 0-based 1, 12, 23, 34 y 45 de 48): al proponer en el bucle r, el contexto combina caracteristicas del bucle R de los tokens ya confirmados con caracteristicas del bucle r de los tokens en vuelo. El borrador reutiliza los embeddings y la LM head congelados del objetivo; solo el mask embedding es aprendido.

El entrenamiento se realizo sobre rollouts de 13.000 prompts durante veinte epocas con tamano de bloque 16, muestreando las profundidades de entrenamiento r en {1, 2, 3, 4} con probabilidades (0,5; 0,125; 0,125; 0,25). La verificacion se hace con el ultimo bucle del objetivo, de modo que 2DSD conserva las salidas greedy y la distribucion de muestreo del modelo base. El modelo se deriva de Ouro-2.6B-Thinking (ByteDance), sobre cuyas salidas se entrena y del que incluye una copia de la LM head.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Ouro-2.6B-Thinking; no es un modelo autonomo de chat.
- Prediccion a traves de multiples profundidades de bucle (r = 1 a 4) con un unico borrador.
- Verificacion con el ultimo bucle del objetivo, preservando la distribucion greedy y de muestreo del modelo base.
- Soporte de decodificacion greedy y de muestreo (temperatura 0,6 y top-p 0,95 en los ejemplos de la model card).
- Razonamiento y codigo heredados del objetivo: las tareas evaluadas incluyen GSM8K, MATH-500, HumanEval+, MBPP+, AIME24/25, GPQA-Diamond y OlympiadBench.
- Sin soporte documentado de tool calling, agentes, vision ni audio (no disponible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia de Ouro-2.6B-Thinking con alto throughput: desplegar el objetivo junto con este borrador para multiplicar por cerca de 9x los tok/s en decodificacion greedy, adecuado para entornos con H100 NVL y concurrencia baja.
- Razonamiento matematico por lotes: procesar grandes volumenes de problemas de MATH-500 o AIME con la aceleracion medida (8,66x y 10,15x respectivamente) sin alterar las respuestas del objetivo.
- Generacion de codigo en pipelines: acelerar la produccion de soluciones para HumanEval+ y MBPP+ (8,98x y 10,98x), util en evaluacion automatizada o generacion masiva de parches.
- Evaluacion de modelos en benchmarks: reducir el tiempo de barrido de suites de evaluacion (GPQA-Diamond, OlympiadBench) manteniendo la fidelidad de las salidas greedy del objetivo.
- Investigacion en decodificacion especulativa: usar el repositorio 2DSD y este borrador como referencia para estudiar decodificacion especulativa bidimensional en modelos con bucles.
- Prototipado de asistentes de razonamiento de baja latencia: combinar el objetivo con el borrador para respuestas interactivas donde la latencia de decodificacion es critica, siempre que se disponga de GPU de datacenter.

## Benchmarks y rendimiento

Throughput de decodificacion en tok/s de salida (aceleracion frente a autorregresivo), respuestas repetitivas filtradas, concurrencia 1, decodificacion greedy, R = 4, H100 NVL. La media es la media geometrica sobre las siete tareas.

| Tarea | Autorregresivo | 2DSD |
|---|---:|---:|
| GSM8K | 64,3 | 441,2 (6,86x) |
| MATH-500 | 60,6 | 525,2 (8,66x) |
| HumanEval+ | 63,6 | 571,4 (8,98x) |
| MBPP+ | 62,7 | 689,0 (10,98x) |
| AIME24/25 | 49,7 | 504,5 (10,15x) |
| GPQA-Diamond | 52,6 | 431,0 (8,19x) |
| OlympiadBench | 53,5 | 513,8 (9,60x) |
| Media | 57,9 | 519,4 (8,97x) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K en precision) para el borrador en la informacion disponible; las cifras anteriores son exclusivamente de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,8 GB en safetensors; el borrador anade un consumo moderado sobre el modelo objetivo Ouro-2.6B-Thinking, pero no se documenta la VRAM total del sistema combinado (no disponible).
- GPU de referencia en las mediciones: H100 NVL.
- Cabe en GPU consumer: el borrador por si solo (0,8 GB) es pequeno, pero requiere ejecutarse junto al objetivo de 2,6B; no se documenta su funcionamiento en GPU consumer.
- Opciones de despliegue: repositorio SqueezeAILab/2DSD mediante `scripts/generate.py --model ouro-2.6b-thinking`; el objetivo autorregresivo de referencia se sirve con vLLM. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: media de 519,4 tok/s frente a 57,9 tok/s del autorregresivo en H100 NVL, concurrencia 1 y greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2DSD DFlash-2 drafter (este modelo) | 414,8 M | no disponible | Borrador de decodificacion especulativa para Ouro-2.6B-Thinking | Apache 2.0 | Hugging Face, 0 descargas |
| Ouro-2.6B-Thinking (objetivo) | 2,6 B (nominal) | no disponible | Modelo autorregresivo con bucles | Apache 2.0 | Hugging Face (ByteDance) |
| Borradores EAGLE/Medusa genericos | no disponible | no disponible | Decodificacion especulativa estandar | variable | variable |

No se dispone de datos publicados de otros borradores especificos para Ouro-2.6B-Thinking en la informacion proporcionada; la comparativa con alternativas de la misma categoria queda como no disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como borrador junto al objetivo Ouro-2.6B-Thinking con KV compartida (W = 64) y el repositorio 2DSD; no puede usarse con otros modelos.
- Las aceleraciones medidas son con concurrencia 1 y decodificacion greedy en H100 NVL; el rendimiento con alta concurrencia o en otras GPU no esta documentado.
- El modelo se entrena sobre salidas del objetivo, por lo que hereda sus sesgos y riesgos de alucinacion; la verificacion garantiza la fidelidad a la distribucion del objetivo, no la correccion factual.
- No se documentan idiomas soportados ni limitaciones de contexto.
- No hay informacion sobre cuantizaciones ni despliegue en GPU consumer; el uso en produccion requiere el stack 2DSD.
- Licencia Apache 2.0 permite uso comercial, pero incluye una copia de la LM head del objetivo (Ouro-2.6B-Thinking, tambien Apache 2.0); conviene revisar el texto de LICENSE del repositorio.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni soporte documentado mas alla de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/minseo25/2dsd-ouro-2.6b-thinking-shared-kv-dflash2-drafter
- Modelo objetivo (KV compartida): https://huggingface.co/minseo25/2dsd-ouro-2.6b-thinking-shared-kv
- Modelo original: https://huggingface.co/ByteDance/Ouro-2.6B-Thinking
- Paper 2DSD: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Codigo: https://github.com/SqueezeAILab/2DSD
