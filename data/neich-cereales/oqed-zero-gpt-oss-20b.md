# neich-cereales/oqed-zero-gpt-oss-20b

## Resumen

oqed-zero-gpt-oss-20b es un ajuste fino (post-entrenamiento) de gpt-oss-20b, el modelo abierto de 20.914.757.184 parámetros de OpenAI, especializado en generar ensamblador x86-64 más rápido que `clang -O3 -march=x86-64-v3` para funciones C dadas. Lo desarrolla el usuario de Hugging Face neich-cereales dentro de la competición White Circle Halo (pista de post-entrenamiento `ft-gpt-oss`) y forma parte del proyecto oqed, cuyo verificador actúa como función de recompensa.

El entrenamiento se realizó con GRPO (Group Relative Policy Optimization) en el framework Halo, partiendo de `unsloth/gpt-oss-20b-BF16` y aplicando una LoRA de rango 64 durante 42 pasos, posteriormente fusionada en bf16. El modelo resuelve un problema muy concreto y verificable: optimización de código a nivel de ensamblador con corrección funcional garantizada por pruebas, lo que lo hace relevante como caso de estudio de RL con verificación programática aplicada a generación de código de bajo nivel.

En las 401 funciones retenidas del conjunto `neich-cereales/oqed-zero-asm`, el modelo es correcto el 55,8 % de las veces frente al 42,4 % del modelo base, y supera a `clang -O3` en un 5 % o más en el 11,1 % de los casos frente al 8,8 % del base (media de 3 semillas). El repositorio ocupa 41,9 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gpt_oss); ajuste fino LoRA rango 64 fusionado en bf16 sobre gpt-oss-20b |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gpt-oss-20b-BF16`, un transformer de 20.914.757.184 parámetros. Sobre esa base se aplicó una LoRA de rango 64 entrenada durante 42 pasos con GRPO en el framework Halo, y el resultado se fusionó en bf16 para publicar los pesos finales. El conjunto de datos de entrenamiento es `neich-cereales/oqed-zero-asm`.

La innovación principal es el esquema de recompensa: el verificador de oqed exige que la respuesta ensamble, respete la convención de llamada y coincida con la función C en todas las entradas de prueba; además, otorga más recompensa cuanto más rápido se ejecuta el código generado respecto a `clang -O3`. El entrenamiento se realizó con una herramienta `check`, 4 comprobaciones y 6 turnos, a esfuerzo de razonamiento medio. Las respuestas del modelo terminan con un bloque `<asm>`.

## Capacidades

- Generación de ensamblador x86-64 a partir de funciones C, con el objetivo de superar en velocidad a `clang -O3 -march=x86-64-v3`.
- Razonamiento multi-turno con uso de herramienta `check` (4 comprobaciones, 6 turnos) para verificar y refinar el código generado.
- Esfuerzo de razonamiento configurable (entrenado a esfuerzo medio).
- Cumplimiento de la convención de llamada y corrección funcional verificada contra pruebas.
- Capacidades generales heredadas de gpt-oss-20b: no detalladas en la información disponible.
- Soporte multilingüe: no disponible.

## Casos de uso

- Optimización de kernels críticos en C: dado un fragmento de C con pruebas unitarias, el modelo genera una versión en ensamblador x86-64 que el verificador de oqed valida y compara en velocidad contra `clang -O3`, útil para bucles internos de bibliotecas de cálculo.
- Integración en pipelines de compilación con verificación automática: las respuestas terminan en un bloque `<asm>` que puede ensamblarse y someterse a la batería de pruebas del proyecto antes de aceptarse, descartando automáticamente las propuestas incorrectas.
- Generación de candidatos para autotuning de compiladores: el modelo produce variantes de ensamblador que se evalúan empíricamente y se seleccionan por rendimiento, complementando a compiladores tradicionales.
- Investigación en RL con recompensa verificable: el modelo y su receta (GRPO con verificador) sirven como referencia reproducible para estudiar post-entrenamiento con señales programáticas.
- Educación y análisis de código máquina: el modelo puede explicar o proponer traducciones de C a ensamblador x86-64 con convención de llamada explícita, siempre que se validen con pruebas.
- Benchmarking de compiladores: los bloques `<asm>` generados permiten comparar el rendimiento de código generado por IA frente a `clang -O3` en un conjunto fijo de 401 funciones.

## Benchmarks y rendimiento

Resultados sobre las 401 funciones retenidas de `neich-cereales/oqed-zero-asm` (media de 3 semillas):

| Metrica | oqed-zero-gpt-oss-20b | gpt-oss-20b base |
|---|---|---|
| Correccion funcional | 55,8 % | 42,4 % |
| Supera a clang -O3 en >= 5 % | 11,1 % | 8,8 % |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 20.914.757.184 parámetros en bf16, los pesos ocupan aproximadamente 41,8 GB, por lo que la inferencia en bf16 requiere GPUs de 48 GB o más (A100 80GB, H100, L40S).
- GPU recomendadas: A100 80GB, H100, o GPUs consumer de 24 GB si se cuantiza a 8 bits o 4 bits (la cuantización no está documentada en la información disponible).
- Cabe en GPU consumer: no confirmado; los pesos bf16 publicados (41,9 GB de repositorio) no caben en una RTX 4090 de 24 GB sin cuantizar.
- Opciones de despliegue: no disponibles en la información proporcionada; el formato safetensors es compatible con frameworks estándar de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oqed-zero-gpt-oss-20b | 20.914.757.184 | no disponible | 55,8 % correcto; 11,1 % supera a clang -O3 | apache-2.0 | Hugging Face (53 descargas) |
| gpt-oss-20b (base) | 20.914.757.184 | no disponible | 42,4 % correcto; 8,8 % supera a clang -O3 | apache-2.0 | Hugging Face |
| Otros modelos de generación de ensamblador | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está especializado en una tarea muy concreta (ensamblador x86-64 para funciones C); su rendimiento fuera de ese dominio no está documentado.
- La corrección funcional es del 55,8 %, por lo que casi la mitad de las salidas son incorrectas: cualquier ensamblador generado debe tratarse como no fiable hasta que oqed o pruebas propias lo verifiquen.
- Solo supera a `clang -O3` en un 11,1 % de los casos, lo que limita su uso como sustituto general de un compilador.
- Funciona mejor con la herramienta `check`, 4 comprobaciones, 6 turnos y esfuerzo de razonamiento medio; otros ajustes pueden degradar el rendimiento.
- No hay información sobre sesgos, idiomas soportados ni longitud de contexto.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales del proyecto oqed o de la competición Halo.
- El tamaño del repositorio (41,9 GB) y la falta de cuantizaciones publicadas dificultan el despliegue en hardware consumer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neich-cereales/oqed-zero-gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/neich-cereales/oqed-zero-asm
- Writeup del proyecto: https://huggingface.co/spaces/neich-cereales/oqed-zero
- Framework Halo: https://github.com/whitecircle/halo
- Receta y entorno de entrenamiento: https://github.com/IgnacioSearles/halo/tree/work/oqed_zero
- Verificador oqed: https://github.com/IgnacioSearles/oqed
