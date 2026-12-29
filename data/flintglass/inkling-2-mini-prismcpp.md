# flintglass/Inkling-2-Mini-PrismCpp

## Resumen

`flintglass/Inkling-2-Mini-PrismCpp` es un adaptador LoRA PEFT, publicado en la ola 50 del proyecto Flintglass, que convierte al modelo base `thinkingmachines/Inkling-2-Mini` en un especialista en C++20 moderno orientado a programacion de sistemas. El adaptador se entrena sobre `flintglass/PrismCpp-Hard-Corpus` (3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test duro retenido), con verificacion automatica de cada solucion mediante `g++` con `-std=c++20 -O2 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all -D_GLIBCXX_DEBUG`.

Su relevancia radica en la mejora medida sobre el base identico en el conjunto `hard_test` (n=500): la tasa de compilacion sin avisos pasa del 0,6 % al 87,0 % y el Pass@1 con todas las comprobaciones activas (UBSan y `_GLIBCXX_DEBUG`) del 0,60 % al 69,00 %, con una reduccion del 37,7 % en tokens de salida medios (de 1799,9 a 1121,2). El repo pesa 1,5 GB y contiene el adaptador en safetensors, no los pesos completos; para inferencia autonoma el autor publica un GGUF `Q4_K_M` de 16,28 GB en un repositorio hermano. Todo el pipeline (corpus, docentes y adaptador) es 100 % Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA PEFT sobre el modelo base `thinkingmachines/Inkling-2-Mini` (arquitectura del base descrita como MoE en la model card; detalles internos no disponibles) |
| Parametros totales | No disponible para el adaptador; el repo ocupa 1,5 GB en safetensors |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` disponible en el repo hermano `flintglass/Inkling-2-Mini-PrismCpp-GGUF` (16,28 GB); otros tipos no disponibles |
| Idiomas soportados | No disponibles (la especializacion es en codigo C++20; el idioma del texto de la ficha no se declara) |
| Licencia | Apache-2.0 |
| Formato de pesos | `adapter_model.safetensors` (PEFT LoRA); GGUF `Q4_K_M` en el repo hermano |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango sobre `thinkingmachines/Inkling-2-Mini`, cuya model card describe como variante MoE. No se publican en la informacion disponible el rango del LoRA, los modulos objetivo, la tasa de aprendizaje, el numero de tokens de entrenamiento ni la composicion del dataset mas alla del tamano del corpus (`3,200` train / `300` val / `500` held-out `hard_test`). La seleccion de checkpoint se hizo estrictamente sobre validacion (`best_epoch=2`).

El rasgo distintivo del entrenamiento es la verificacion en bucle: cada solucion del corpus `PrismCpp-Hard-Corpus` se compila y ejecuta con GCC `g++` en modo C++20, con `-Werror`, UBSan y `_GLIBCXX_DEBUG`, ademas de unidades de test adversarias ocultas. El corpus se sintetizo con docentes Apache-2.0. La model card revela explicitamente que los benchmarks se limitan a cabeceras C++20 autocontenidas con STL pura: los proyectos CMake multi-unidad de traduccion y las bibliotecas de terceros quedan fuera de la distribucion evaluada.

## Capacidades

- Generacion de codigo C++20 de estilo moderno con compilacion limpia bajo `-Werror` y comportamiento sin violaciones de UBSan en el conjunto evaluado.
- Resolucion de problemas de programacion de sistemas en cabeceras autocontenidas con STL pura.
- Reduccion del verbosidad: 1121,2 tokens de salida medios frente a 1799,9 del base identico (-37,7 %).
- Capacidades heredadas del base `thinkingmachines/Inkling-2-Mini` (generacion de texto, razonamiento, tool calling, agentes, multilingue, vision o audio): no se detallan en la informacion disponible para este adaptador.
- Soporte de carga mediante PEFT (`PeftModel.from_pretrained`) para inferencia con `transformers`.

## Casos de uso

- Generacion de cabeceras C++20 en pipelines de validacion: el modelo se invoca para proponer una cabecera autocontenida que luego se compila con `g++ -std=c++20 -Werror -fsanitize=undefined`; el 69 % de Pass@1 en `hard_test` lo hace util como generador candidato dentro de un bucle de compilacion y filtrado.
- Reparacion de errores de compilacion y UBSan: dado un fragmento que falla con `-Werror` o con un informe UBSan, el adaptador reescribe la funcion con la sintaxis y las comprobaciones exigidas, ya que su entrenamiento se verifico con esas mismas banderas.
- Refactorizacion de codigo C a C++20 moderno: conversion de globales y punteros a `std::array`, `std::span`, `std::unique_ptr` y plantillas, con el objetivo de compilar sin avisos ni fallos de `_GLIBCXX_DEBUG`.
- Generacion de utilidades de STL pura para entornos sin dependencias: funciones de parseo, contenedores, algoritmos y utilidades de tiempo numerico que deben compilar en un solo archivo, escenario exacto del corpus.
- Aumento de datos de codigo con garantia de compilacion: produccion masiva de candidatos C++20 cuyo uso posterior solo requiere ejercutar el compilador como filtro barato.
- Despliegue local en maquina de desarrollo con Ollama o `llama.cpp`: via el GGUF `Q4_K_M` de 16,28 GB, para asistencia de C++20 sin salida a red.
- Evaluacion comparativa de modelos en tareas de sistemas: el adaptador sirve como referencia de un fine-tuning LoRA con verificacion por compilador frente a modelos generales en el mismo `hard_test`.

## Benchmarks y rendimiento

Resultados publicados por el autor en `hard_test` (n=500), identicos de base y modelo entrenado en la evaluacion:

| Modelo | All-Cpp20 Pass@1 | Compilacion sin avisos | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| `flintglass/Inkling-2-Mini-PrismCpp` | 69,00 % | 87,0 % | 84,4 % | 69,0 % | 1121,2 |
| `google/gemma-4-31b-it` | 61,40 % | 73,8 % | 73,6 % | 61,4 % | 1323,0 |
| `openai/gpt-oss-120b` | 57,60 % | 79,4 % | 76,8 % | 57,6 % | 2090,0 |
| `deepseek/deepseek-v3.2` | 45,80 % | 73,4 % | 66,2 % | 45,8 % | 1200,9 |
| `qwen/qwen3.5-27b` | 29,40 % | 50,6 % | 46,4 % | 29,4 % | 1621,9 |
| `qwen/qwen3.6-35b-a3b` | 25,20 % | 49,6 % | 42,8 % | 25,2 % | 1432,6 |
| `thinkingmachines/Inkling-2-Mini` (base identico) | 0,60 % | 0,6 % | 0,6 % | 0,6 % | 1799,9 |

No se han publicado resultados en esta informacion para benchmarks generales como MMLU, HumanEval o GSM8K. La evaluacion es propia del autor, sobre un conjunto y un arnes definidos por el.

## Requisitos de hardware

- El repositorio contiene solo el adaptador LoRA (1,5 GB en safetensors); hay que cargar el base `thinkingmachines/Inkling-2-Mini` en memoria para usar el adaptador, por lo que la VRAM dependera del tamano y la cuantizacion del base, no disponible en la informacion proporcionada.
- Inferencia autonoma via GGUF `Q4_K_M` de 16,28 GB: se necesita almacenamiento y memoria para al menos 16,28 GB de pesos mas la cache KV; cabe en una GPU consumer de 24 GB (RTX 3090, RTX 4090) con cuantizacion Q4 y contexto moderado, y en GPUs de datacenter (A100 40/80 GB, H100) con holgura.
- En CPU, el GGUF `Q4_K_M` es desplegable con `llama.cpp` y Ollama; el throughput y la latencia estimados no estan disponibles.
- Despliegue con `transformers` + `peft` para el adaptador, y `llama.cpp` u Ollama para el GGUF. Opciones como vLLM o TGI con soporte de adaptadores LoRA: no declaradas en la informacion disponible.
- No se han publicado datos de latencia ni de throughput para ninguno de los dos formatos.

## Comparativa con modelos similares

Comparativa en la tarea comun evaluada (C++20 con `-Werror`, UBSan y `_GLIBCXX_DEBUG`, `hard_test` n=500):

| Modelo | Parametros | Contexto | All-Cpp20 Pass@1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `flintglass/Inkling-2-Mini-PrismCpp` | No disponible (LoRA sobre Inkling-2-Mini) | No disponible | 69,00 % | Apache-2.0 | Hugging Face, adaptador PEFT y GGUF |
| `google/gemma-4-31b-it` | 31B (nombre) | No disponible | 61,40 % | No disponible en esta ficha | No disponible |
| `openai/gpt-oss-120b` | 120B (nombre) | No disponible | 57,60 % | No disponible en esta ficha | No disponible |
| `deepseek/deepseek-v3.2` | No disponible | No disponible | 45,80 % | No disponible en esta ficha | No disponible |
| `thinkingmachines/Inkling-2-Mini` (base) | No disponible | No disponible | 0,60 % | Apache-2.0 | Hugging Face |

Las cifras de los modelos comparados provienen de la model card del autor y no de evaluaciones independientes. La comparativa en el resto de dimensiones (contexto, licencia de los comparados, disponibilidad y parametros exactos) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio estrecho: el adaptador se especializa en C++20 y su corpus son cabeceras autocontenidas con STL pura. Proyectos CMake multi-unidad de traduccion, bibliotecas de terceros y build systems complejos quedan explicitamente fuera de la distribucion evaluada.
- Los datos del corpus son sinteticos, generados por docentes Apache-2.0; existe riesgo de sobreajuste al estilo y al arnes de compilacion del autor.
- Los benchmarks son autoinformados por el autor, con su propio `hard_test` y sus propias banderas de compilacion; el 69,00 % de Pass@1 corresponde a ese arnes concreto y no es directamente extrapolable a otros entornos de compilacion.
- El repositorio no es autonomo: cargar el adaptador exige descargar y ejecutar el modelo base `thinkingmachines/Inkling-2-Mini`. Usar `PeftModel` con el base correcto es obligatorio.
- Riesgo de alucinacion en APIs, cabeceras y semantica de la biblioteca estandar cuando se pide codigo fuera del arnes de pruebas (por ejemplo, con bibliotecas externas), ya que no hay verificacion implicita en inferencia.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Idiomas soportados: no declarados; el comportamiento en conversacion multilingue o en explicaciones fuera de codigo no esta evaluado.
- Licencia Apache-2.0 en el adaptador, el corpus y los docentes, sin restriccion declarada para uso comercial; aun asi, conviene verificar la licencia del modelo base antes de un despliegue en produccion.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha, y la publicacion es reciente (creado el 2026-12-28): la validacion independiente es practicamente inexistente.
- Si la model card menciona etiquetas think del modelo base, el comportamiento en modo razonamiento del adaptador no esta documentado.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/Inkling-2-Mini-PrismCpp
- GGUF `Q4_K_M` autonomo: https://huggingface.co/flintglass/Inkling-2-Mini-PrismCpp-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCpp-Hard-Corpus
