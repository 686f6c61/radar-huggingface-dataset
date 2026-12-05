# eac123/olmicro-2.7b-aoc

## Resumen

Olmicro 2.7B AoC solver es un adaptador LoRA sobre el modelo base allenai/olmicro-2.7b-base, desarrollado por el usuario eac123. Su objetivo es resolver problemas de programacion competitiva, en concreto los puzles del Advent of Code (AoC), mediante un modelo de solo 2.700 millones de parametros. Se trata del contrapunto de tamano reducido a un modelo anterior del mismo autor, eac123/olmo-hybrid-7b-aoc-v3, y demuestra que el ajuste fino con aprendizaje por refuerzo puede dotar a modelos pequenos de capacidades de resolucion de problemas de codigo verificables.

El adaptador se entrena en tres etapas de RL sin destilacion ni soluciones escritas por humanos: primero RL-Zero sobre problemas matematicos, despues RL sobre problemas de programacion de concurso y finalmente RL sobre puzles estilo Advent of Code. La etapa final se ejecuto en una unica GPU RTX 4080 de 16 GB durante 78 actualizaciones, lo que lo convierte en un ejemplo de ajuste fino asequible en hardware de consumo.

Es relevante ahora porque muestra una via practica para mejorar el razonamiento y la generacion de codigo en modelos pequenos usando recompensas verificables (ejecucion en sandbox), un paradigma cada vez mas extendido. El adaptador mejora el pass@1 en el conjunto reservado de AoC del 8,5% al 21,6%, frente al 4,6% del modelo base sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r = 16, alpha = 32) sobre transformer allenai/olmicro-2.7b-base; modulos q/k/v/o/gate/up/down |
| Parametros totales | no disponible (adaptador LoRA sobre base de 2.700 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango 16 y alpha 32 sobre los modulos de atencion (q, k, v, o) y de la MLP (gate, up, down) del modelo base allenai/olmicro-2.7b-base, en la revision `1de10b378c168962b4370c8bb4f80abc2795d965`. El modelo base debe cargarse con `trust_remote_code=True`. El repositorio ocupa 0,1 GB, coherente con un adaptador y no con pesos completos.

El entrenamiento se realizo en tres etapas secuenciales de aprendizaje por refuerzo, sin destilacion ni soluciones humanas: RL-Zero sobre problemas matematicos, RL sobre problemas de programacion de concurso y RL sobre puzles estilo Advent of Code. La etapa 3 uso 1.107 tareas (450 puzles de AoC de 2015-2024 excluyendo los reservados, 17 puzles i18n y 640 puzles generados y verificados) y se ejecuto durante 78 actualizaciones en una RTX 4080 de 16 GB. La recompensa proviene de ejecutar los programas generados en un sandbox; los intentos fallidos reciben un turno de reintento con retroalimentacion. Se emplea el mismo prompt orientado a traza (trace-first) que el modelo de 7B del mismo autor.

## Capacidades

- Generacion de codigo en lenguajes de programacion de concurso, orientada a resolver puzles con entrada y salida verificables.
- Razonamiento multi-paso con reintento: el modelo puede recibir retroalimentacion de un intento fallido y corregir en un turno posterior.
- Resolucion de problemas de Advent of Code de ediciones 2015-2024.
- Capacidades matematicas adquiridas en la primera etapa de RL-Zero.
- Generacion de texto segun el pipeline text-generation.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible de forma explicita; el bucle de reintento con feedback sugiere un uso tipo agente pero no se documenta.
- Capacidades multilingues: no disponible.
- Capacidades especiales: no se documenta modo thinking, vision ni audio.

## Casos de uso

- Resolucion automatica de puzles de Advent of Code: el adaptador esta entrenado especificamente sobre este formato y alcanza un 21,6% de pass@1 en el conjunto reservado, por lo que es adecuado para generar soluciones candidatas que luego se validan con los ejemplos del puzle.
- Generacion de codigo con verificacion por ejecucion: dado que las recompensas se basan en ejecutar el programa en un sandbox, el modelo encaja en pipelines donde cada solucion se prueba contra casos de prueba antes de aceptarse.
- Asistencia a programadores en problemas de concurso: puede proponer soluciones iniciales para problemas de estilo competitivo que el desarrollador revisa y refina.
- Filtrado y votacion de multiples muestras: en el caso de AoC 2026 Day 1, 36 de 64 muestras pasaron los ejemplos, lo que permite usar muestreo multiple con filtro y voto para aumentar la fiabilidad.
- Entrenamiento e investigacion en RL con recompensas verificables: sirve como referencia de bajo coste (una sola RTX 4080) para estudiar tecnicas GRPO aplicadas a codigo.
- Educacion y practica de programacion: puede generar soluciones comentadas o alternativas para que estudiantes comparen enfoques, siempre con validacion posterior.
- Prototipado rapido en entornos con recursos limitados: al ser un adaptador pequeno sobre un modelo de 2.700 millones, se puede desplegar en hardware modesto para tareas de generacion de codigo acotadas.

## Benchmarks y rendimiento

| Metrica | Antes de la etapa 3 | Este adaptador |
|---|---|---|
| AoC reservado (41 puzles, 8 muestras), pass@1 | 8,5% | 21,6% |
| AoC reservado, resueltos en 8 muestras | 8/41 | 16/41 |
| AoC 2026 Day 1 (64 muestras, filtro y voto) | correcto | correcto (36/64 pasan los ejemplos) |
| AoC 2026 Day 2 | no resuelto | no resuelto |
| Modelo base sin ajustar, pass@1 en reservado | 4,6% | no aplica |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 0,1 GB; los requisitos reales vienen del modelo base de 2.700 millones de parametros.
- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 2.700 millones, en fp16 se situaria en torno a 5-6 GB y en cuantizacion de 4 bits en torno a 2-3 GB, aunque estos valores no los confirma la model card.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una RTX 4080 de 16 GB.
- Cabe en GPU de consumo: si, segun el entrenamiento documentado en una RTX 4080 de 16 GB; el modelo base de 2.700 millones es compatible con GPUs de consumo de gama media-alta.
- Opciones de despliegue: la libreria indicada es PEFT; el adaptador se carga sobre el modelo base con `trust_remote_code=True`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 AoC reservado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eac123/olmicro-2.7b-aoc (este) | adaptador sobre base de 2.700 M | no disponible | 21,6% | apache-2.0 | Hugging Face |
| eac123/olmo-hybrid-7b-aoc-v3 | 7.000 M (aproximado) | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| allenai/olmicro-2.7b-base (sin ajustar) | 2.700 M | no disponible | 4,6% | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento es bajo en terminos absolutos: 21,6% de pass@1 en el conjunto reservado implica que la mayoria de los intentos fallan; no es apto para uso autonomo sin verificacion.
- El modelo no resuelve todos los puzles: AoC 2026 Day 2 queda sin resolver incluso con 64 muestras.
- Esta especializado en puzles estilo Advent of Code y programacion de concurso; su rendimiento en otras tareas de codigo no esta documentado.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no documentado, pero inherente a los modelos de generacion de codigo; las soluciones deben validarse ejecutandolas.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: el adaptador es apache-2.0, pero el modelo base tiene su propia licencia que debe revisarse; ademas, el repositorio no contiene texto ni entradas de Advent of Code, que es (c) Eric Wastl.
- Es un adaptador LoRA, no un modelo completo: requiere cargar el modelo base en la revision indicada con `trust_remote_code=True`, lo que anade complejidad de despliegue.
- El entrenamiento se realizo con 78 actualizaciones en una sola GPU, lo que sugiere un ajuste limitado en escala; la generalizacion fuera del dominio AoC es incierta.
- El repositorio no tiene descargas ni likes, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/eac123/olmicro-2.7b-aoc
- Modelo base: https://huggingface.co/allenai/olmicro-2.7b-base
- Modelo de 7B del mismo autor: https://huggingface.co/eac123/olmo-hybrid-7b-aoc-v3
- Advent of Code: https://adventofcode.com
