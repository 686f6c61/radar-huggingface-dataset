# LaertesAI/Telemach-7B

## Resumen

Telemach 7B es un modelo de generacion de codigo de pesos abiertos desarrollado por LaertesAI, construido como fine-tuning de Qwen/Qwen2.5-Coder-7B-Instruct. Pertenece al ecosistema Laertes, un conjunto de modelos disenados para funcionar dentro de Penelope, un harness de agentes de codigo escrito en Rust que combina generacion con verificacion determinista de tests.

El modelo se ha entrenado mediante aprendizaje por refuerzo con retroalimentacion ejecutable (GRPO y RLVR, es decir, recompensas verificables basadas en la ejecucion real de tests), lo que lo orienta a producir codigo que pasa tests y no solo codigo sintacticamente plausible. Con 7.615.616.512 parametros en bfloat16 y un repositorio de 15,2 GB en safetensors, esta pensado para ejecutarse en local en una unica GPU de consumo, incluso cuantizado a 4 bits NF4.

Su relevancia actual reside en que ofrece un especialista de codigo de 7B con licencia Apache 2.0, enfocado en workflows de agentes locales y en la generacion de codigo verificable, posicionandose como alternativa ligera frente a modelos considerablemente mayores en tareas de generacion de funciones cortas y medianas evaluadas con EvalPlus.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-7B-Instruct, familia Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Pesos publicados en bfloat16 sin cuantizar; evaluado por el autor en 4-bit NF4 con doble cuantizacion |
| Idiomas soportados | Ingles y aleman (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repositorio de 15,2 GB) |

## Arquitectura y entrenamiento

Telemach 7B parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only denso de la familia Qwen2, con 7.615.616.512 parametros en precision bfloat16. Sobre esa base se ha aplicado un fine-tuning con aprendizaje por refuerzo usando GRPO (Group Relative Policy Optimization) con recompensas verificables (RLVR), es decir, la senal de recompensa proviene de la ejecucion real del codigo generado contra tests, no de juicios humanos o de modelos recompensa. El autor indica que el objetivo es obtener codigo limpio que pase tests tanto dentro del harness Penelope como en flujos locales independientes.

El modelo se distribuye en safetensors como pesos fusionados completos (15,2 GB) sin cuantizar. La model card destaca que los resultados de EvalPlus publicados se obtuvieron en 4-bit NF4 con doble cuantizacion sobre una GPU de consumo, y que esta pendiente una ejecucion completa en BF16 con vLLM. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de SFT o DPO.

## Capacidades

- Generacion de codigo en lenguajes como Python (las evaluaciones publicadas son HumanEval y MBPP, en Python) y, segun el ejemplo de la model card, Rust.
- Razonamiento orientado a la resolucion de problemas de programacion con verificacion por ejecucion de tests.
- Generacion de texto conversacional con plantilla de chat (apply_chat_template), con mensajes de sistema, usuario y asistente.
- Integracion como especialista local de codigo dentro del harness Penelope, que anade verificacion determinista de tests y orquestacion de agentes.
- Soporte multilingue limitado: ingles y aleman segun los metadatos.
- Tool calling / function calling: no documentado en la informacion disponible.
- Modo de razonamiento extendido (thinking): no documentado en la informacion disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion de funciones y utilidades en Python con verificacion automatica: el modelo esta entrenado con recompensas basadas en tests, por lo que encaja en pipelines donde cada funcion generada se valida contra una suite de tests antes de aceptarse, por ejemplo en la resolucion de tareas tipo HumanEval o MBPP.
- Agente de codigo local integrado en Penelope: el modelo actua como especialista de generacion dentro del harness en Rust, que aporta verificacion determinista y orquestacion multi-paso para tareas de ingenieria sobre repositorios.
- Autocompletado y generacion asistida en el IDE sin conexion: al caber en una GPU de consumo cuantizado a 4 bits, puede desplegarse localmente para sugerencias de codigo en entornos con requisitos de privacidad o sin acceso a la nube.
- Generacion de tests unitarios y casos de prueba: el modelo puede producir tests para funciones existentes, que luego se ejecutan en CI para validar el comportamiento.
- Migracion y traduccion de codigo entre lenguajes: el ejemplo de la model card (una cache LRU en Rust) sugiere uso para reescribir fragmentos entre lenguajes manteniendo la semantica.
- Prototipado rapido de scripts y utilidades de linea de comandos: para tareas acotadas de un solo archivo, el modelo ofrece una alternativa ligera frente a modelos de mayor tamano con coste de inferencia menor.
- Formacion y evaluacion de pipelines de RLVR: como modelo de referencia con pesos abiertos y Apache 2.0, sirve para reproducir experimentos de GRPO con recompensas ejecutables en entornos academicos.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, medidos en 4-bit NF4 con doble cuantizacion y decodificacion greedy (pass@1) sobre las suites completas de EvalPlus:

| Benchmark | pass@1 (4-bit NF4) | Tareas resueltas | Notas |
|---|---:|---:|---|
| HumanEval (164) | 87,8% (84,1% raw) | 144 / 164 (138 / 164) | Preambulo oficial con `from typing` preservado; 6 soluciones exactas fallaron por imports eliminados en extraccion raw |
| HumanEval+ (164) | 83,5% (79,9% raw) | 137 / 164 (131 / 164) | Verificado contra las suites completas de EvalPlus+ |
| MBPP (378) | 81,0% | 306 / 378 | pass@1 greedy en 4-bit NF4 |
| MBPP+ (378) | 70,4% | 266 / 378 | pass@1 greedy en 4-bit NF4 |

Comparativa del propio autor frente a modelos de su clase (referencia del leaderboard de EvalPlus):

| Modelo | Parametros | Precision de evaluacion | HumanEval+ | MBPP+ |
|---|---:|---|---:|---:|
| Telemach 7B | 7B | 4-bit NF4 | 83,5% (79,9% raw) | 70,4% |
| Qwen2.5-Coder-7B-Instruct (base, informe de Qwen) | 7B | BF16 | 84,1% | 71,7% |
| DeepSeek-Coder-V2-Lite-Instruct | 16B MoE | BF16 | 64,6% | 67,3% |
| Codestral-22B-v0.1 | 22B | BF16 | 63,3% | 67,9% |
| Llama-3.1-8B-Instruct | 8B | BF16 | ~63,4% | ~56-58% |

Advertencia del autor: los numeros se midieron en 4-bit NF4, no en BF16 completo; la ejecucion en BF16 con vLLM esta pendiente. En HumanEval+ y MBPP+ el modelo queda ligeramente por debajo de su base Qwen2.5-Coder-7B-Instruct en BF16, aunque la comparacion no es directamente equivalente por la diferencia de precision.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere del orden de 16-20 GB, lo que encaja en una RTX 4090 (24 GB) o una A100/H100.
- VRAM estimada en 4-bit NF4: del orden de 4-5 GB para pesos, mas cache KV; el autor indica que evaluo el modelo en una unica GPU de consumo con cuantizacion NF4 de doble precision.
- GPU recomendadas: RTX 4090 o similar para BF16; GPUs de consumo de 8-12 GB para cuantizacion 4-bit; A100 40/80 GB o H100 para despliegues de mayor throughput.
- Opciones de despliegue: transformers (ejemplo oficial en la model card con `AutoModelForCausalLM` y `device_map="auto"`), vLLM (el autor menciona una ejecucion BF16 pendiente con vLLM), text-generation-inference (etiqueta `text-generation-inference` en los metadatos) y endpoints compatibles. No se documentan en la informacion disponible recetas para llama.cpp, Ollama o GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | MBPP+ | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Telemach 7B | 7B | No disponible | 83,5% (4-bit NF4) | 70,4% (4-bit NF4) | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7B | No disponible en la informacion | 84,1% (BF16) | 71,7% (BF16) | Apache 2.0 | Hugging Face |
| DeepSeek-Coder-V2-Lite-Instruct | 16B MoE | No disponible en la informacion | 64,6% (BF16) | 67,3% (BF16) | Licencia propia de DeepSeek | Hugging Face |
| Codestral-22B-v0.1 | 22B | No disponible en la informacion | 63,3% (BF16) | 67,9% (BF16) | Licencia no comercial de Mistral | Hugging Face |
| Llama-3.1-8B-Instruct | 8B | No disponible en la informacion | ~63,4% (BF16) | ~56-58% (BF16) | Licencia comunitaria de Llama | Hugging Face |

Telemach 7B se situa en el mismo rango que su modelo base y supera en EvalPlus a modelos considerablemente mayores como Codestral-22B o DeepSeek-Coder-V2-Lite, si bien la comparacion mezcla precisiones de evaluacion (4-bit NF4 frente a BF16) y debe tomarse con cautela.

## Limitaciones y advertencias

- Los benchmarks publicados se midieron en 4-bit NF4, no en BF16 completo; los resultados en precision completa estan pendientes de verificacion por el autor.
- En HumanEval+ y MBPP+ el modelo queda ligeramente por debajo de su base Qwen2.5-Coder-7B-Instruct en BF16, por lo que la mejora respecto al base no esta demostrada en todos los ejes.
- El autor recomienda usarlo como especialista local dentro del harness Penelope para ingenieria sobre repositorios multi-archivo; no esta disenado como sustituto autonomo para tareas complejas de repositorio.
- Soporte de idiomas limitado a ingles y aleman; no hay documentacion de rendimiento en castellano.
- Longitud de contexto no documentada en la informacion disponible, lo que impide evaluar su idoneidad para tareas que requieran ventanas muy largas.
- No se documentan capacidades de tool calling, function calling ni agentes multi-paso fuera del harness Penelope.
- Riesgo de alucinacion en APIs, librerias o firmas de funciones no cubiertas por los tests; la verificacion por ejecucion mitiga pero no elimina este riesgo.
- Modelo con pocas descargas (36) y sin likes en el momento de la consulta, lo que supone una validacion comunitaria muy limitada.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribucion y la licencia del modelo base Qwen2.5-Coder-7B-Instruct, tambien Apache 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LaertesAI/Telemach-7B
- Modelo hermano Telemach 1.5B: https://huggingface.co/LaertesAI/Telemach-1.5B
- Modelo hermano Nostos 0.6B: https://huggingface.co/LaertesAI/Nostos-0.6B
- Harness Penelope (Rust): https://github.com/LaertesAI/Penelope
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
