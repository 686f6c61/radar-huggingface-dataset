# minseo25/2dsd-dory1.0-4b-dflash-drafter

## Resumen

`minseo25/2dsd-dory1.0-4b-dflash-drafter` es un modelo borrador (drafter) para decodificacion especulativa bidimensional, desarrollado por Minseo Kim y colaboradores (SqueezeAILab, UC Berkeley y otras instituciones) como parte del proyecto 2DSD. No es un modelo generativo autonomo: su funcion es acelerar la inferencia del modelo objetivo `nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16`, un modelo de lenguaje con arquitectura de bucle (looped language model) que ejecuta hasta R = 4 iteraciones de sus capas por token generado.

El drafter emplea una arquitectura DFlash de 5 capas Transformer con anchura oculta de 2560 (la misma que el objetivo) y un tamano de bloque k = 16, lo que permite proponer hasta 16 tokens candidatos por paso de verificacion. Incorpora contexto de bucle procedente de cinco subcapas del modelo objetivo (indices 3, 19, 35, 51 y 67 de 72) y reutiliza los embeddings congelados y la cabeza LM del objetivo, incluida su escala de logits por entrada de vocabulario.

Su relevancia practica es directa: segun los datos publicados por el autor, 2DSD con este drafter alcanza una aceleracion media de 4,49x en throughput de decodificacion (389,7 tok/s frente a 86,8 tok/s en autoregresivo) sobre H100 NVL, manteniendo la distribucion de muestreo y las salidas greedy del modelo objetivo. El repositorio ocupa 1,5 GB y los pesos suman 774.668.800 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash drafter: 5 capas Transformer con anchura oculta 2560, tamano de bloque k = 16 |
| Parametros totales | 774.668.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | OpenMDW License 1.1 |
| Formato de pesos | safetensors (mas `target_head_scale.pt` con la escala de logits) |

## Arquitectura y entrenamiento

El drafter es un modelo DFlash de 5 capas Transformer con anchura oculta de 2560, igual que el modelo objetivo Dory1.0-4B, y un tamano de bloque k = 16. Un unico drafter sirve para todas las profundidades de bucle r = 1, ..., R (con R = 4). Las entradas de contexto de bucle se extraen de cinco subcapas del objetivo (indices fisicos 0-based 3, 19, 35, 51 y 67 de 72, correspondientes a atencion o MLP): al redactar en el bucle r, el contexto combina caracteristicas del bucle R de los tokens ya confirmados con caracteristicas del bucle r de los tokens en curso. El modelo reutiliza los embeddings congelados y la cabeza LM del objetivo junto con su escala de logits por entrada de vocabulario; el embedding de mascara si es aprendido.

El entrenamiento se realizo sobre rollouts de 13.000 prompts durante seis epocas con tamano de bloque 16. Las profundidades de entrenamiento r en {1, 2, 3, 4} se muestrearon con probabilidades (0,5; 0,125; 0,125; 0,25). El drafter esta disenado para funcionar con el objetivo Dory1.0-4B tanto con last-loop KV sharing (W = 64, aplicado sin adaptacion) como con KV por bucle; un mismo drafter sirve para ambos modos.

## Capacidades

- Generacion especulativa de tokens candidatos para el modelo objetivo Dory1.0-4B (hasta 16 tokens por bloque).
- Redaccion multi-bucle: un unico drafter cubre las profundidades r = 1, 2, 3 y 4 del modelo objetivo.
- Compatibilidad con dos configuraciones del objetivo: last-loop KV sharing y KV por bucle.
- Verificacion por el ultimo bucle del objetivo, lo que preserva las salidas greedy y la distribucion de muestreo del modelo base.
- Decodificacion greedy por defecto y muestreo con temperatura/top-p configurables (`--temperature 0.6 --top-p 0.95`).
- No es un modelo de proposito general: no genera texto de forma autonoma ni dispone de tool calling, agentes o capacidades multilingues documentadas.

## Casos de uso

- Aceleracion de inferencia de Dory1.0-4B en produccion: integrar el drafter mediante el repositorio 2DSD para reducir la latencia de decodificacion hasta 4,49x de media en tareas de razonamiento y codigo, manteniendo la calidad del modelo objetivo.
- Servicio de generacion de codigo de baja latencia: con 505,4 tok/s en HumanEval+ (5,72x), es adecuado para autocompletado o generacion de funciones en entornos interactivos donde el tiempo de respuesta es critico.
- Razonamiento matematico en tiempo real: 439,8 tok/s en GSM8K y 431,2 tok/s en MATH-500 permiten servir cadenas de razonamiento largas con menor coste por token.
- Evaluacion de modelos con bucle: investigar y comparar configuraciones de profundidad de bucle (R = 4) con y sin last-loop KV sharing sin penalizar el throughput.
- Despliegue en entornos con GPU H100 NVL: el par objetivo + drafter alcanza 389,7 tok/s de media con concurrencia 1, lo que reduce el coste por token en cargas de evaluacion y benchmark.
- Investigacion en decodificacion especulativa: el modelo sirve como referencia reproducible del metodo 2DSD para experimentos sobre borradores DFlash y verificacion por ultimo bucle.

## Benchmarks y rendimiento

Throughput de decodificacion en tokens de salida por segundo (y speedup frente a autoregresivo), con respuestas repetitivas filtradas, concurrencia 1, decodificacion greedy, R = 4 y GPU H100 NVL:

| Tarea | Autoregresivo (tok/s) | 2DSD (tok/s) | Speedup |
|---|---:|---:|---:|
| GSM8K | 87,4 | 439,8 | 5,03x |
| MATH-500 | 87,1 | 431,2 | 4,95x |
| HumanEval+ | 88,4 | 505,4 | 5,72x |
| MBPP+ | 88,6 | 393,2 | 4,44x |
| AIME24/25 | 85,2 | 345,1 | 4,05x |
| GPQA-Diamond | 85,5 | 314,6 | 3,68x |
| OlympiadBench | 85,5 | 333,6 | 3,90x |
| Media (geometrica) | 86,8 | 389,7 | 4,49x |

El autoregresivo corresponde al modelo base con KV por bucle en vLLM. 2DSD se ejecuta con last-loop KV sharing, r1 = 1 y r2 = 2. Con KV por bucle (`--target original`), la media es de 366,2 tok/s (4,22x). No se han publicado resultados de benchmarks de calidad del drafter por separado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 1,5 GB en safetensors y los pesos suman 774,7 millones de parametros, por lo que el drafter es ligero en comparacion con el objetivo Dory1.0-4B.
- GPU recomendadas: el autor reporta mediciones en H100 NVL. No se documentan pruebas en otras GPU.
- Cabe en GPU consumer: no disponible (no se especifican requisitos minimos).
- Opciones de despliegue: repositorio 2DSD (`python scripts/generate.py --model dory1.0-4b --drafter-type dflash`); el autoregresivo de referencia se ejecuta en vLLM. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 389,7 tok/s de media con concurrencia 1 en H100 NVL (hasta 505,4 tok/s en HumanEval+).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---:|---|---|---|
| 2dsd-dory1.0-4b-dflash-drafter | Drafter DFlash para objetivo con bucle | 774,7 M | no disponible | 4,49x de speedup medio en H100 NVL | OpenMDW 1.1 |
| 2dsd-dory1.0-4b-dflash2-drafter | Drafter DFlash-2 del mismo objetivo | no disponible | no disponible | no disponible | no disponible |
| Dory1.0-4B (objetivo) | Modelo con bucle (looped LM) | no disponible | no disponible | 86,8 tok/s autoregresivo en H100 NVL | OpenMDW 1.1 |

No se dispone de datos de otros drafters comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona acoplado al objetivo `nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16` mediante el repositorio 2DSD.
- Los datos de rendimiento se limitan a H100 NVL con concurrencia 1 y decodificacion greedy; el comportamiento con batching, otras GPU o decodificacion muestreada no esta documentado.
- No se documentan idiomas soportados ni longitud de contexto del drafter.
- El modelo incluye copias sin modificar de `lm_head.weight` y `logit_scale` de Dory1.0-4B (NVIDIA), por lo que hereda las obligaciones de la licencia OpenMDW 1.1 del modelo base; conviene revisar el acuerdo antes de uso comercial.
- Al ser un drafter, la calidad final depende del modelo objetivo; la verificacion por el ultimo bucle preserva las salidas greedy y la distribucion de muestreo, pero no corrige posibles sesgos o alucinaciones del objetivo.
- No hay informacion sobre cuantizaciones, por lo que el despliegue en GPU de baja memoria no esta validado.

## Enlaces

- Hugging Face: https://huggingface.co/minseo25/2dsd-dory1.0-4b-dflash-drafter
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Repositorio 2DSD: https://github.com/SqueezeAILab/2DSD
- Paper 2DSD: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Drafter DFlash-2: https://huggingface.co/minseo25/2dsd-dory1.0-4b-dflash2-drafter
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
