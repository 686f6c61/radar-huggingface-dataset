# haiquanlu/Ouro-1.4B-LoopMax

## Resumen

Ouro-1.4B-LoopMax es un drafter de decodificación especulativa diseñado específicamente para el modelo Ouro-1.4B de ByteDance, un transformer con arquitectura de bucles (looped transformer). Lo desarrolla Haiquan Lu (junto con Zigeng Chen y Xinchao Wang) y se publica bajo licencia Apache-2.0. El modelo resuelve un problema concreto: acelerar la inferencia de transformers con bucles aprovechando que el propio modelo objetivo puede generar borradores de sí mismo, en lugar de recurrir a un modelo draft independiente.

La innovación clave es que LoopMax reutiliza los pesos congelados de Ouro-1.4B y su caché KV del bucle final, y solo entrena sus propias proyecciones de atención (402,7M de parámetros). El drafter propone bloques de 16 tokens en una sola pasada por la pila de capas, y una pasada superficial del objetivo (1 de 4 bucles) verifica cada bloque y permite al drafter extenderlo. Así, una pasada completa del objetivo verifica varios bloques a la vez. Bajo decodificación greedy, el objetivo de profundidad completa decide cada token, lo que garantiza que la salida sea idéntica a la del modelo original.

Es relevante ahora porque la decodificación especulativa se ha consolidado como técnica estándar para reducir latencia en producción, y este trabajo aborda el caso específico de los transformers con bucles, una arquitectura que gana tracción por su eficiencia en parámetros. El modelo se distribuye como adaptador sobre Ouro-1.4B y reporta una aceleración media de 8,86× sobre decodificación autorregresiva en una NVIDIA H200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (drafter de decodificación especulativa sobre Ouro-1.4B) |
| Parametros totales | 402,7M (solo el drafter; reutiliza pesos congelados de Ouro-1.4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repo de 0,8 GB) |

## Arquitectura y entrenamiento

LoopMax es un drafter construido sobre la arquitectura de transformer con bucles de Ouro-1.4B. En lugar de entrenar un modelo draft independiente, reutiliza los pesos congelados del modelo objetivo y su caché KV del bucle final, y solo entrena sus propias proyecciones de atención, que suman 402,7M de parámetros. El drafter propone un bloque de 16 tokens en una única pasada por la pila de capas. Una pasada superficial del objetivo (1 de sus 4 bucles) comprueba cada bloque y permite al drafter extenderlo, de modo que una pasada de profundidad completa del objetivo verifica varios bloques simultáneamente. Bajo decodificación greedy, el objetivo de profundidad completa decide cada token, lo que preserva la fidelidad de la salida.

El entrenamiento se realizó durante una época (21.961 actualizaciones con un batch global de 64) sobre conversaciones del dataset Open-PerfectBlend cuyas respuestas fueron regeneradas por Ouro-1.4B, siguiendo la receta configs/ouro-1.4b.yaml. El modelo objetivo permanece congelado durante todo el proceso. El repositorio contiene únicamente el drafter y se ejecuta junto con Ouro-1.4B en la revisión concreta contra la que fue entrenado (574fa66cb8bf5abdc979642d01cf2b79b16bfab1).

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa para Ouro-1.4B: propone bloques de 16 tokens en una pasada.
- Verificación con el modelo objetivo: una pasada superficial (1 de 4 bucles) comprueba y extiende bloques; la pasada completa decide cada token en modo greedy.
- Generación de texto (pipeline text-generation), heredada del modelo objetivo Ouro-1.4B.
- Integración con Transformers mediante la librería LoopMax y con SGLang 0.5.23 para servir el modelo.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Servicio de inferencia de baja latencia con Ouro-1.4B: desplegar el par drafter + objetivo en SGLang para reducir el tiempo por token en producción, aprovechando la aceleración media de 8,86× reportada.
- Razonamiento matemático interactivo: el modelo muestra aceleraciones de 9,69× en GSM8K, 8,30× en MATH-500 y 9,07× en AIME25, adecuado para asistentes que resuelven problemas paso a paso con respuestas largas.
- Generación de código en pipelines: con 13,33× en HumanEval y 6,17× en MBPP, encaja en herramientas de autocompletado o generación de funciones donde la latencia importa.
- Evaluación de modelos en lote: al mantener la fidelidad del objetivo bajo decodificación greedy, sirve para generar grandes volúmenes de respuestas de Ouro-1.4B más rápido en tareas de benchmarking o destilación de datos.
- Chat multi-turno de propósito general: la aceleración de 5,76× en MT-Bench lo hace viable para prototipos de asistentes conversacionales sobre Ouro-1.4B.
- Investigación en decodificación especulativa: como implementación de referencia de LoopMax para transformers con bucles, permite reproducir experimentos y comparar con drafters independientes.

## Benchmarks y rendimiento

Aceleración sobre decodificación autorregresiva y longitud media de aceptación τ, con decodificación greedy en Transformers sobre una NVIDIA H200:

| GSM8K | MATH-500 | AIME25 | HumanEval | MBPP | BBH | MT-Bench | Media | τ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 9,69× | 8,30× | 9,07× | 13,33× | 6,17× | 9,67× | 5,76× | **8,86×** | 13,04 |

## Requisitos de hardware

- El drafter ocupa 0,8 GB en el repositorio; requiere además cargar Ouro-1.4B completo (1,4B de parámetros) como modelo objetivo.
- VRAM estimada: no disponible de forma explícita; en FP16 el objetivo de 1,4B ronda los 3 GB, más el drafter de 402,7M y las cachés KV, por lo que debería caber en GPUs de consumo con 8-12 GB, aunque no se confirma en la documentación.
- GPU de referencia en los benchmarks: NVIDIA H200.
- Cabe en GPU de consumo: probable pero no confirmado en la información disponible.
- Opciones de despliegue: librería LoopMax con Transformers (`loopmax-generate`, API `LoopMax.from_pretrained`) y SGLang 0.5.23 (`scripts/serve_sglang.sh`).
- Latencia y throughput: se reporta la aceleración relativa (8,86× de media); no se publican valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouro-1.4B-LoopMax | 402,7M (drafter) + 1,4B (objetivo) | No disponible | Decodificación especulativa para transformers con bucles | Apache-2.0 | Hugging Face |
| Drafters EAGLE / Medusa | No disponible | No disponible | Decodificación especulativa genérica sobre transformers estándar | Varía | Hugging Face |
| Ouro-1.4B (objetivo) | 1,4B | No disponible | Transformer con bucles, decodificación autorregresiva | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos directos con drafters alternativos en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona emparejado con Ouro-1.4B en la revisión exacta contra la que fue entrenado (574fa66cb8bf5abdc979642d01cf2b79b16bfab1); no es un modelo autónomo.
- La aceleración reportada se midió con decodificación greedy en Transformers sobre una H200; el rendimiento puede variar con sampling, otros backends o hardware distinto.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas específicas; hereda los del modelo objetivo Ouro-1.4B.
- La longitud de contexto y los tipos de cuantización no están disponibles, lo que dificulta planificar despliegues con requisitos concretos.
- Requiere instalar la librería LoopMax desde su repositorio de GitHub; no es un checkpoint cargable directamente con `transformers` estándar sin esa dependencia.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Ouro-1.4B y del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/haiquanlu/Ouro-1.4B-LoopMax
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B
- Paper: https://arxiv.org/abs/2612.11533
- Código: https://github.com/haiquanlu/LoopMax
- Página del proyecto: https://haiquanlu.github.io/LoopMax/
- Colección de drafters: https://huggingface.co/collections/haiquanlu/loopmax
- Dataset de entrenamiento: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Receta de entrenamiento: https://github.com/haiquanlu/LoopMax/blob/main/configs/ouro-1.4b.yaml
