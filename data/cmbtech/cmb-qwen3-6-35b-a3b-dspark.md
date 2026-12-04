# CMBTech/CMB-Qwen3.6-35B-A3B-DSpark

## Resumen

CMB-Qwen3.6-35B-A3B-DSpark es un modelo borrador (draft model) para decodificacion especulativa, no un modelo generativo autonomo. Lo desarrolla el equipo de gestion de arquitectura del departamento de tecnologia de China Merchants Bank (CMB) y esta disenado para acelerar la inferencia del modelo objetivo Qwen3.6-35B-A3B mediante el algoritmo de decodificacion especulativa DSpark.

El modelo se entrena con el framework verl-SpeCo y contiene 1.002.730.241 parametros (aproximadamente 1.000 millones), con pesos en formato safetensors y un repositorio de 4,0 GB. Su funcion es proponer tokens candidatos que el modelo objetivo verifica en paralelo, reduciendo el numero de pasos de decodificacion autoregresiva necesarios y, por tanto, mejorando el throughput de inferencia sin alterar la distribucion de salida del modelo grande.

Es relevante porque la decodificacion especulativa se ha consolidado como una de las tecnicas mas eficaces para reducir la latencia en produccion de modelos grandes, y este borrador esta especificamente entrenado para un objetivo MoE de 35B con 3B activos, con datos derivados de corpus publicos de codigo, matematicas y conversacion en ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo borrador para decodificacion especulativa DSpark sobre Qwen3.6-35B-A3B) |
| Parametros totales | 1.002.730.241 |
| Parametros activos | no aplica (el modelo borrador no es MoE; el objetivo Qwen3.6-35B-A3B si lo es, con 3B activos) |
| Longitud de contexto | no disponible (la configuracion de despliegue del ejemplo usa max-model-len 8192) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los datos de entrenamiento incluyen corpus en ingles y chino) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa entrenado con el framework verl-SpeCo para el objetivo Qwen3.6-35B-A3B. La arquitectura interna del borrador no se detalla en la model card; por la naturaleza de la tarea, se trata de un modelo pequeno (aproximadamente 1.000 millones de parametros) que predice multiples tokens futuros de forma secuencial, que el modelo objetivo verifica despues en una sola pasada. El algoritmo DSpark determina el mecanismo de propuesta y verificacion, con 8 tokens especulativos por paso en la configuracion de referencia.

El entrenamiento parte de los datasets publicos open-perfectblend y Chinese-Qwen3-235B-Thinking-2507-Distill-data-110k-SFT. Mediante regeneracion de respuestas y filtrado de calidad, el corpus se amplio hasta aproximadamente 815.000 muestras de alta calidad. No se especifican en la informacion disponible el numero total de tokens, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Qwen3.6-35B-A3B.
- Aceleracion de inferencia autoregresiva mediante verificacion paralela de propuestas.
- Cobertura de dominios de matematicas (GSM8K, AIME2025), codigo (HumanEval), conversacion multi-turno (MT-Bench) y chino (Magpie-Qwen2-Pro-200K-Chinese), segun los benchmarks de aceptacion publicados.
- Soporte de modo thinking del modelo objetivo (la evaluacion usa enable_thinking a traves del chat template del objetivo).
- No es un modelo autonomo: no realiza tool calling, agentes ni razonamiento por si mismo; hereda esas capacidades del modelo objetivo durante la generacion verificada.
- Tokenizer y chat template deben tomarse del modelo objetivo, no del borrador.

## Casos de uso

- Servicio de inferencia de Qwen3.6-35B-A3B con latencia reducida: desplegar el borrador junto al objetivo en vLLM con speculative-config para disminuir el tiempo por token en cargas interactivas, gracias a longitudes de aceptacion medias de hasta 6,36 tokens en GSM8K.
- Razonamiento matematico en produccion: en tareas tipo GSM8K y AIME2025 el borrador mantiene tasas de aceptacion altas en las primeras posiciones (92,11 % y 89,93 % respectivamente), lo que reduce el coste por respuesta en pipelines de resolucion de problemas.
- Generacion de codigo asistida: con HumanEval mostrando una longitud de aceptacion media de 5,41, es adecuado para autocompletado y generacion de funciones en entornos de desarrollo donde la latencia importa.
- Chatbot conversacional multi-turno: MT-Bench con longitud de aceptacion 4,15 indica que el borrador acelera conversaciones generales, util para atencion al cliente o asistentes internos sobre el modelo objetivo.
- Procesamiento de texto en chino: el benchmark Magpie-Qwen2-Pro-200K-Chinese (longitud de aceptacion 3,64) respalda su uso en aplicaciones en chino servidas con el objetivo.
- Despliegue en infraestructura con tensor parallelism: la configuracion de referencia usa tensor-parallel-size 2 y gpu-memory-utilization 0,85, adecuada para servir el objetivo en dos GPUs con el borrador como acelerador.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: util como referencia para medir el impacto de DSpark frente a otros metodos en el mismo objetivo.

## Benchmarks y rendimiento

Los datos publicados miden la longitud media de aceptacion (AL) y la tasa de aceptacion por posicion del borrador, no la calidad del modelo objetivo.

| Benchmark | AL media | Pos. 1 | Pos. 2 | Pos. 3 | Pos. 4 | Pos. 5 | Pos. 6 | Pos. 7 | Pos. 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| GSM8K | 6,36 | 92,11 % | 83,96 % | 76,21 % | 69,17 % | 62,31 % | 56,27 % | 50,64 % | 45,07 % |
| AIME2025 | 5,58 | 89,93 % | 78,63 % | 68,41 % | 59,14 % | 50,92 % | 43,46 % | 36,76 % | 30,40 % |
| HumanEval | 5,41 | 88,36 % | 76,07 % | 65,25 % | 55,01 % | 48,04 % | 41,25 % | 35,52 % | 30,07 % |
| MT-Bench | 4,15 | 78,56 % | 60,36 % | 47,30 % | 37,58 % | 30,33 % | 24,69 % | 20,00 % | 16,06 % |
| Magpie-Qwen2-Pro-200K-Chinese | 3,64 | 73,65 % | 53,53 % | 39,80 % | 30,40 % | 23,63 % | 18,25 % | 14,06 % | 10,69 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval del objetivo, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 2 GB en precision de 16 bits (1.000 millones de parametros) y cerca de 4 GB en el repositorio completo; en cuantizaciones de 8 o 4 bits no se especifican formatos soportados.
- El borrador debe convivir con el modelo objetivo Qwen3.6-35B-A3B, que domina el consumo de memoria; la configuracion de referencia usa tensor-parallel-size 2 y gpu-memory-utilization 0,85.
- GPU recomendadas: el ejemplo de despliegue asume dos GPUs para el objetivo; el borrador en si cabe en cualquier GPU consumer moderna, pero el conjunto requiere VRAM de clase A100/H100 o similar para el objetivo.
- Cabe en GPU consumer solo como componente del borrador; el objetivo de 35B con 3B activos puede caber en GPUs de 24 GB con cuantizacion, aunque no se detalla en la informacion disponible.
- Opciones de despliegue: vLLM con soporte del metodo dspark en speculative-config (num_speculative_tokens 8). No se confirma soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma absoluta; la mejora depende del AL medio, que oscila entre 3,64 y 6,36 tokens aceptados por paso segun el dominio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia |
|---|---|---|---|---|
| CMB-Qwen3.6-35B-A3B-DSpark | 1,0 B | no disponible | Borrador especulativo DSpark para Qwen3.6-35B-A3B | apache-2.0 |
| Borradores EAGLE para Qwen | no disponible | no disponible | Decodificacion especulativa EAGLE | no disponible |
| Borradores Medusa | no disponible | no disponible | Decodificacion especulativa Medusa | no disponible |

No se dispone de datos comparativos de rendimiento frente a otros borradores en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autonomo: solo tiene sentido junto a Qwen3.6-35B-A3B y un servidor que implemente DSpark.
- La calidad de la salida depende enteramente del modelo objetivo; el borrador solo afecta a la velocidad.
- La tasa de aceptacion cae con la posicion (por ejemplo, del 92,11 % al 45,07 % entre la posicion 1 y la 8 en GSM8K), por lo que el beneficio varia segun la tarea y el prompt.
- El rendimiento en chino es notablemente inferior al de matematicas o codigo (AL 3,64 frente a 6,36 en GSM8K).
- No se detallan sesgos conocidos, riesgos de alucinacion propios ni limitaciones de contexto o idioma mas alla de lo indicado.
- Licencia apache-2.0 permite uso comercial, pero el modelo objetivo Qwen3.6-35B-A3B tiene su propia licencia que debe verificarse por separado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- La fecha de creacion indicada (2026-12-03) debe tratarse con cautela por posible inconsistencia en los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/CMBTech/CMB-Qwen3.6-35B-A3B-DSpark
- Framework de entrenamiento verl-SpeCo: https://github.com/verl-project/verl-SpeCo
- Dataset open-perfectblend: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset Chinese-Qwen3-235B-Thinking-2507-Distill-data-110k-SFT: https://huggingface.co/datasets/Jackrong/Chinese-Qwen3-235B-Thinking-2507-Distill-100k
