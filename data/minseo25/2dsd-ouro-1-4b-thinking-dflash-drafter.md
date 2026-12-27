# minseo25/2dsd-ouro-1.4b-thinking-dflash-drafter

## Resumen

2DSD DFlash drafter para Ouro-1.4B-Thinking es un modelo borrador (drafter) de decodificacion especulativa desarrollado por Minseo Kim y colaboradores en el marco del proyecto SqueezeAILab/2DSD. No es un modelo generativo autonomo, sino un componente auxiliar de 378.561.792 parametros que acelera la inferencia del modelo objetivo ByteDance/Ouro-1.4B-Thinking, un transformer con inferencia iterativa (looped language model) de 1.400 millones de parametros.

El problema que resuelve es el coste computacional de los modelos con bucles de inferencia: Ouro ejecuta R = 4 pasadas sobre el mismo bloque antes de emitir tokens, lo que multiplica la latencia. 2DSD aplica decodificacion especulativa en dos dimensiones (profundidad de bucle y longitud de secuencia) para verificar propuestas de varios pasos a la vez, manteniendo exactamente la distribucion de salida del modelo objetivo. El resultado declarado es un promedio de 662,0 tokens por segundo frente a 115,5 del modelo autorregresivo sobre vLLM, es decir, una aceleracion de 5,73x en H100 NVL.

Su relevancia actual es practica: demuestra que la decodificacion especulativa puede adaptarse a arquitecturas no autorregresivas convencionales (modelos con bucle), un patron que esta ganando traccion para razonamiento iterativo eficiente en parametros. El repositorio ocupa 0,8 GB y se distribuye bajo Apache 2.0, con 94 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter DFlash de 5 capas Transformer con ancho oculto 2048; consume caracteristicas de 5 capas del modelo objetivo (indices 1, 6, 11, 16 y 21 de 24) por cada bucle |
| Parametros totales | 378.561.792 (pesos completos en metadatos del Hub); el modelo objetivo Ouro-1.4B-Thinking tiene aproximadamente 1,4 mil millones |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible; el drafter opera con block size k = 16 y hasta R = 4 profundidades de bucle |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter es un Transformer de 5 capas con la misma anchura oculta que el objetivo (2048) y tamaño de bloque k = 16. Un unico drafter sirve para todas las profundidades de bucle r = 1, ..., R, con R = 4. En cada paso de borradorado combina caracteristicas del bucle R de los tokens ya confirmados con caracteristicas del bucle r de los tokens en vuelo, extraidas de las capas 1, 6, 11, 16 y 21 (indexacion base 0 sobre 24 capas) del modelo objetivo. Reutiliza los embeddings congelados y la cabeza LM del objetivo, mientras que el mask embedding es aprendido. El modelo base es ByteDance/Ouro-1.4B-Thinking con KV por bucle.

El entrenamiento se realizo sobre rollouts de 13.000 prompts durante seis epocas con block size 16. Las profundidades de entrenamiento r en {1, 2, 3, 4} se muestrearon con probabilidades (0,5; 0,125; 0,125; 0,25). La verificacion de 2DSD se hace con el ultimo bucle, de modo que se preservan las salidas greedy y la distribucion de muestreo del objetivo. La decodificacion es greedy por defecto y permite muestreo con temperatura 0,6 y top-p 0,95.

## Capacidades

- Decodificacion especulativa para el modelo objetivo Ouro-1.4B-Thinking, con preservacion exacta de salidas greedy y de la distribucion de muestreo.
- Aceleracion de inferencia en tareas de razonamiento matematico (GSM8K, MATH-500, AIME24/25, OlympiadBench) y generacion de codigo (HumanEval+, MBPP+), segun las cifras reportadas por el autor.
- Soporte de multiples profundidades de bucle (r = 1 a 4) con un unico juego de pesos.
- Reutilizacion de embeddings y cabeza LM del modelo objetivo, lo que reduce el coste de almacenamiento adicional.
- Compatibilidad con sampling configurable (temperatura y top-p).
- No es un modelo autonomo: no genera texto por si solo ni ofrece tool calling, agentes o capacidades multilingues propias. Cualquier capacidad de ese tipo quede heredada del modelo objetivo, no del drafter.

## Casos de uso

- Servir Ouro-1.4B-Thinking en produccion con baja latencia: el drafter reduce la latencia de decodificacion de aproximadamente 115,5 tok/s a 662,0 tok/s (promedio geometrico sobre siete tareas) sin modificar las salidas del modelo objetivo, lo que lo hace adecuado para APIs de inferencia con SLA estrictos.
- Baterias de evaluacion de matematicas a gran escala: sobre GSM8K, MATH-500, AIME24/25 y OlympiadBench se reportan aceleraciones entre 4,46x y 5,97x, por lo que reduce el tiempo total de ejecucion de suites de evaluacion repetitivas.
- Generacion de codigo en pipelines de CI: HumanEval+ (5,29x) y MBPP+ (9,72x) hacen viable ejecutar comprobaciones generativas dentro de un flujo de integracion continua donde el coste por peticion es critico.
- Investigacion en decodificacion especulativa: sirve como referencia reproducible para estudiar speculation en modelos con bucle, con codigo disponible en SqueezeAILab/2DSD y un paper asociado (arXiv:2612.35772).
- Despliegue en una sola GPU de gran memoria: el drafter anade solo 378,6 millones de pesos (0,8 GB de repositorio) sobre el objetivo de 1,4B, de modo que el stack completo cabe junto al modelo base en una H100 NVL en el escenario medido.
- Decodificacion greedy determinista en tareas de razonamiento: con concurrency 1, greedy decoding y R = 4, el drafter mantiene la salida exacta del objetivo, lo que permite acelerar pipelines deterministas sin cambiar resultados.
- Ajuste de coste energetico en inferencia: al reducir el numero de pasos efectivos por token emitido, disminuye el tiempo de GPU por peticion en despliegues de alto volumen con respuestas repetitivas (las cifras reportadas excluyen respuestas repetitivas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) del drafter en la informacion disponible: el autor solo reporta throughput de decodificacion, dado que el drafter preserva la salida del modelo objetivo y por tanto no altera la calidad.

Throughput de decodificacion en tokens de salida por segundo (aceleracion frente a autorregresivo), filtrado de respuestas repetitivas; promedio geometrico de las siete tareas, concurrencia 1, greedy, R = 4, H100 NVL. El autoregresivo es el modelo base sobre vLLM; 2DSD usa r1 = 1 y r2 = 2.

| Tarea | Autoregresivo (tok/s) | 2DSD (tok/s) | Aceleracion |
|---|---:|---:|---:|
| GSM8K | 127,0 | 566,3 | 4,46x |
| MATH-500 | 120,0 | 612,8 | 5,11x |
| HumanEval+ | 125,1 | 661,9 | 5,29x |
| MBPP+ | 121,7 | 1182,9 | 9,72x |
| AIME24/25 | 99,2 | 591,8 | 5,97x |
| GPQA-Diamond | 110,3 | 554,5 | 5,03x |
| OlympiadBench | 108,0 | 625,2 | 5,79x |
| Promedio | 115,5 | 662,0 | 5,73x |

## Requisitos de hardware

- El drafter pesa aproximadamente 378,6 millones de parametros (repositorio de 0,8 GB) y se anade al modelo objetivo Ouro-1.4B-Thinking; el peso conjunto en BF16 ronda los 3,5 GB, aunque el autor no publica requisitos de VRAM.
- GPU medidas: H100 NVL, con concurrencia 1 y greedy decoding, segun los datos de throughput reportados.
- No cabe en GPUs de consumo si se cuantiza: el dato de cuantizacion no esta disponible; el escenario medido en el paper se limita a H100 NVL.
- Opciones de despliegue: el drafter requiere el repositorio SqueezeAILab/2DSD (`python scripts/generate.py --model ouro-1.4b-thinking --target original --drafter-type dflash`). Los datos de rendimiento comparados usan vLLM para el autoregresivo; no se documenta soporte en llama.cpp, Ollama, TGI ni similar.
- Latencia y throughput: 662,0 tok/s de promedio geometrico con 2DSD frente a 115,5 tok/s autorregresivos en H100 NVL, con picos de 1182,9 tok/s en MBPP+; no se publica latencia p50/p99 ni rendimiento con concurrencia superior a 1.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros drafters ni de un segundo conjunto de mediciones en la informacion proporcionada. La unica alternativa referenciada en la model card es el drafter DFlash-2 del mismo objetivo (`minseo25/2dsd-ouro-1.4b-thinking-dflash2-drafter`), del que no se incluyen datos numericos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minseo25/2dsd-ouro-1.4b-thinking-dflash-drafter | 378.561.792 | no disponible | 662,0 tok/s promedio (5,73x) en H100 NVL | Apache 2.0 | Hugging Face, 94 descargas |
| minseo25/2dsd-ouro-1.4b-thinking-dflash2-drafter | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| ByteDance/Ouro-1.4B-Thinking (objetivo) | ~1,4B | no disponible | 115,5 tok/s en vLLM | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona acoplado a ByteDance/Ouro-1.4B-Thinking y a la libreria SqueezeAILab/2DSD; no puede cargarse como modelo generativo independiente.
- Riesgo de alucinacion: no aplica de forma directa, ya que las verificaciones preservan la distribucion del objetivo; el riesgo heredado es el del modelo base.
- Idiomas: no disponibles. No hay informacion sobre el soporte multilingue del drafter ni del objetivo en la model card.
- Licencia Apache 2.0: permite uso comercial, pero el drafter deriva de Ouro-1.4B-Thinking y distribuye una copia de su cabeza LM, por lo que deben respetarse tambien las condiciones del modelo base.
- Las cifras de throughput se han medido con concurrencia 1, greedy decoding y H100 NVL; no hay datos para lotes concurrentes, GPUs de consumo ni para otras cuantizaciones.
- El autor indica que las respuestas repetitivas se filtraron en las mediciones, de modo que la aceleracion real puede reducirse en entradas degeneradas o altamente repetitivas.
- No se han publicado datos de calidad (benchmarks estandar) ni de estabilidad en produccion; el estado del sistema se limita a un test de throughput en siete tareas.
- La ficha se basa en metadatos del Hub y en la model card; el pipeline declarado no esta disponible, por lo que no se garantiza la compatibilidad con infraestructuras de inferencia estandar.

## Enlaces

- Hugging Face: https://huggingface.co/minseo25/2dsd-ouro-1.4b-thinking-dflash-drafter
- Drafter DFlash-2 alternativo: https://huggingface.co/minseo25/2dsd-ouro-1.4b-thinking-dflash2-drafter
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B-Thinking
- Repositorio de codigo: https://github.com/SqueezeAILab/2DSD
- Paper: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- arXiv: 2612.35772 (https://arxiv.org/abs/2612.35772)
