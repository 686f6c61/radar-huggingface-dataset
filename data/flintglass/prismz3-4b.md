# flintglass/PrismZ3-4B

## Resumen
`flintglass/PrismZ3-4B` (Wave 70) es un adaptador LoRA de PEFT publicado por el usuario flintglass, ajustado sobre el modelo base `Qwen/Qwen3.5-4B`. Su especialidad es la resolucion de problemas SMT con el solver Z3 y la verificacion formal: genera modulos Python que importan `z3` y que deben superar comprobaciones estaticas (AST) y ejecucion real en subprocesos aislados contra aserciones de verificacion visibles y adversarias ocultas.

El adaptador se entrena exclusivamente con el corpus sintetico `flintglass/PrismZ3-Hard-Corpus`, verificado en vivo con Z3, y se distribuye con licencia Apache-2.0. Su relevancia radica en que, siendo un modelo denso de 4B parametros, mejora la tasa de exito Pass@1 en tareas de verificacion formal del 7,60% del base al 40,20% en la evaluacion `hard_test` (n=500), aproximandose a modelos de decenas de veces mas parametros como Qwen3.6-35B-A3B (41,80%) o Qwen3.8-27B (49,00%).

El repositorio ocupa 0,2 GB, lo que corresponde al peso del adaptador y no al del modelo completo. No se dispone de datos de descargas ni de valoraciones (0 descargas, 0 likes) en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen/Qwen3.5-4B) con adaptador LoRA de PEFT |
| Parametros totales | ~4B en el modelo base (adaptador: tamano de repo 0,2 GB; recuento exacto de parametros del adaptador no disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors del adaptador; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles (la model card no los declara) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT LoRA); libreria `peft` |

## Arquitectura y entrenamiento
El modelo es un fine-tuning mediante LoRA (PEFT) sobre el transformer denso `Qwen/Qwen3.5-4B`. El adaptador se entrena sobre `flintglass/PrismZ3-Hard-Corpus`, un corpus sintetico generado con profesores Apache-2.0 y verificado en vivo con el solver Z3. Cada modulo candidato pasa una comprobacion AST (imports reales de `z3`, prohibicion de llamadas de red o restringidas) y se ejecuta en subprocesos Python aislados contra aserciones de verificacion formal visibles y ocultas.

Las tareas cubiertas incluyen demostraciones de equivalencia y desbordamiento con `BitVec`, MaxSMT con `z3.Optimize`, planificacion y makespan, teoria de arrays, `assert_and_track` con `unsat_core`, BMC de triples de Hoare, aritmetica mixta Int/Real, cardinalidad SAT/PB, teoria de strings y regex, tipos de datos algebraicos, sintesis con cuantificadores y verificacion de politicas de seguridad. La seleccion de checkpoint se hizo estrictamente sobre `validation` (`best_epoch=2`). No se documenta el uso de RLHF, DPO u otras tecnicas de alineacion.

## Capacidades
- Generacion de codigo Python especializado en el solver Z3 (`>>> from z3 import ...`).
- Construccion de formulas y aserciones SMT: `BitVec`, `Int`, `Real`, arrays, strings/regex, datatypes algebraicos, cuantificadores.
- Optimizacion MaxSMT con `z3.Optimize`, planificacion y calculo de makespan.
- Extraccion de nucleos insatisfacibles mediante `assert_and_track` y `unsat_core`.
- Verificacion acotada de modelos (BMC) de triples de Hoare.
- Codificacion de problemas SAT y pseudo-booleanos con restricciones de cardinalidad.
- Sintesis de formulas con cuantificadores y verificacion de politicas de seguridad.
- Cumplimiento de higiene de codigo: solo imports permitidos y ausencia de llamadas de red (tasa de higiene del 78,8%).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso
- Generacion de aserciones Z3 para pruebas de equivalencia de funciones: el modelo produce modulos Python con importaciones de `z3` que demuestran que dos implementaciones son equivalentes bajo un dominio de entrada, util para refactorizaciones seguras.
- Verificacion de ausencia de desbordamiento en aritmetica de enteros: se puede pedir al modelo que emita demostraciones con `BitVec` sobre limites de 8, 16, 32 o 64 bits para funciones criticas.
- Planificacion y scheduling con MaxSMT: para asignacion de tareas, turnos o recursos con restricciones duras y blandas usando `z3.Optimize` y obtencion de makespan minimo.
- Extraccion de conjuntos minimos de restricciones inconsistentes: con `assert_and_track` y `unsat_core`, el modelo puede construir scripts que aislen las clausulas causantes de una insatisfacibilidad en una especificacion.
- Verificacion de politicas de seguridad y control de acceso: el modelo redacta aserciones que comprueban propiedades de una politica (por ejemplo, ausencia de escalada de privilegios) sobre un modelo formal.
- Pruebas de propiedades sobre estructuras de datos con teoria de arrays y datatypes algebraicos: util para validar invariantes de arboles, listas o tablas en pipelines de pruebas formales.
- Generacion de pruebas SAT/PB con cardinalidad en entornos de validacion de configuraciones o asignacion de recursos.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la evaluacion `hard_test` (n=500) con aserciones visibles y ocultas; todas las tareas son sinteticas y verificadas en vivo en Z3.

| Modelo | All-Z3 Pass@1 | Higiene | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 73,20% | 98,0% | 81,4% | 73,2% | 864,3 |
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 71,20% | 96,6% | 78,2% | 71,2% | 855,1 |
| DeepSeek-V3.2 (`deepseek/deepseek-v3.2`) | 61,20% | 99,0% | 68,8% | 61,2% | 642,2 |
| Qwen3.8-27B (`qwen/qwen3.8-27b`) | 49,00% | 87,0% | 52,6% | 49,0% | 948,1 |
| Qwen3.6-35B-A3B (`qwen/qwen3.6-35b-a3b`) | 41,80% | 91,2% | 44,4% | 41,8% | 1114,4 |
| **`flintglass/PrismZ3-4B` (4B denso)** | **40,20%** | 78,8% | 52,0% | 44,6% | 799,4 |
| Base identico (`Qwen/Qwen3.5-4B`) | 7,60% | 43,4% | 8,4% | 7,6% | 664,6 |

Mejora frente al base: +32,60 puntos en All-Z3 Pass@1, con una reduccion del 20,3% en tokens de salida medios. No se publican resultados en benchmarks externos como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada para inferencia: el adaptador LoRA se carga sobre el modelo base `Qwen/Qwen3.5-4B`. En BF16/FP16 el base requiere aproximadamente 8-9 GB de VRAM; en cuantizacion de 8 bits, unos 4-5 GB; en 4 bits, unos 2,5-3 GB (estimaciones segun el tamano de 4B, no publicadas por el autor).
- GPU recomendadas: para BF16, A100 40 GB, H100 80 GB o RTX 4090 24 GB; con cuantizacion 4 u 8 bits, tambien GPUs de 8-12 GB como RTX 3060 Ti/4070.
- Cabe en GPU de consumo: si, en RTX 4090 con holgura; en 4 bits, en tarjetas de 8 GB y potencialmente en Apple Silicon con suficiente memoria unificada.
- Opciones de despliegue: la carga del adaptador requiere soporte PEFT (Hugging Face `transformers` con `peft`). Para inferencia de alto rendimiento se puede fusionar el adaptador en el modelo base y servir con vLLM o TGI; para entornos locales, convertir a GGUF y usar llama.cpp u Ollama, siempre que se realice primero la fusion del LoRA. No se documenta cuantizacion publicada.
- Latencia y throughput: no disponibles. Como referencia cualitativa, el modelo genera unos 799 tokens de salida medios por tarea en la evaluacion, frente a 664,6 del base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 Z3 | Higiene | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `flintglass/PrismZ3-4B` | ~4B denso + LoRA | No disponible | 40,20% | 78,8% | Apache-2.0 | Hugging Face (flintglass) |
| `Qwen/Qwen3.5-4B` (base) | ~4B denso | No disponible | 7,60% | 43,4% | No disponible | Hugging Face |
| `qwen/qwen3.6-35b-a3b` | ~35B MoE (no disponible el desglose activo) | No disponible | 41,80% | 91,2% | No disponible | Hugging Face |
| `qwen/qwen3.8-27b` | ~27B | No disponible | 49,00% | 87,0% | No disponible | Hugging Face |
| `deepseek/deepseek-v3.2` | No disponible | No disponible | 61,20% | 99,0% | No disponible | Hugging Face |

El modelo se posiciona por encima de variantes de 27B a 35B en modelos comparables de Qwen en este benchmark sintetico, y por debajo de modelos de 100B o mas (GPT-OSS-120B) y de Gemma-4-31B-IT. La comparativa se limita al benchmark publicado por el autor; no hay datos de MMLU, HumanEval, GSM8K u otros.

## Limitaciones y advertencias
- Evaluacion sintetica y auto-contenida: las cifras provienen de tareas generadas por el propio autor y verificadas en Z3, sin validacion en benchmarks externos de verificacion formal; deben interpretarse con cautela.
- Sesgo de tarea: el adaptador esta entrenado exclusivamente para el solver Z3 y Python; fuera de ese dominio puede degradar el comportamiento del base.
- Tasa de higiene del 78,8%: aproximadamente una quinta parte de las salidas incumple las reglas de higiene (imports permitidos, sin llamadas de red), por lo que es necesario aplicar filtros AST y sandbox en produccion.
- Riesgo de alucinacion: el modelo puede generar aserciones formalmente plausibles pero matematicamente erroneas o scripts que "demuestren" propiedades triviales; la ejecucion real en Z3 es imprescindible.
- Idioma: los idiomas soportados no se declaran; la model card no documenta capacidades multilingues del adaptador.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base `Qwen/Qwen3.5-4B` tiene su propia licencia, no documentada en esta ficha, que debe verificarse antes del uso comercial.
- Contexto y cuantizaciones: no se documentan; la longitud maxima de entrada, el soporte de cuantizacion y la compatibilidad con el chat template del base no estan verificados.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion independiente por parte de terceros.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismZ3-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/flintglass/PrismZ3-Hard-Corpus
- Modelos de referencia citados: https://huggingface.co/qwen/qwen3.8-27b , https://huggingface.co/qwen/qwen3.6-35b-a3b , https://huggingface.co/deepseek/deepseek-v3.2 , https://huggingface.co/openai/gpt-oss-120b , https://huggingface.co/google/gemma-4-31b-it
- Paper, blog, repositorio o demo adicionales: no disponible
