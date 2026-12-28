# aviancer/qwen2.5-coder-7b-llmlang-lora

## Resumen

`aviancer/qwen2.5-coder-7b-llmlang-lora` es un adaptador LoRA de bajo rango sobre el modelo Qwen2.5-Coder-7B-Instruct, creado por el usuario aviancer para ensenar a un modelo de codigo generalista un lenguaje concreto: llmlang, un lenguaje de programacion de tipado estatico, de aridad de prefijo y compilado con LLVM. El problema que aborda es claro: el modelo base no conoce la sintaxis ni la biblioteca estandar de este lenguaje y, sin la especificacion en el prompt, no resuelve ninguna tarea.

El adaptador se entrena sobre el dataset `aviancer/llmlang-instruct` (2.736 ejemplos, dos epocas, QLoRA en 4 bits) y se distribuye tanto como adaptador PEFT (rank 32) como en formato GGUF ya fusionado (`qwen7b-lora-v3.Q4_K_M.gguf`) listo para llama.cpp. El modelo se publica bajo licencia Apache 2.0, la misma que el modelo base. Tiene un alcance voluntariamente acotado: funciones sueltas y programas pequenos, con un porcentaje significativo de fallos en tareas selladas.

Su relevancia es de nicho pero concreta: demuestra un flujo de especializacion puncado de bajo coste (LoRA sobre un modelo de 7B) para un lenguaje poco representado en los corpus publicos, con evaluacion publicada por semilla y codigo de entrenamiento abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct) con adaptador LoRA de rank 32 |
| Parametros totales | No verificado en la informacion disponible (recuento sin verificar) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no se explicita en la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF incluido en el repositorio); el adaptador admite cargas en precision del modelo base |
| Idiomas soportados | No disponibles (no se declaran en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (modelo fusionado Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 sobre `Qwen/Qwen2.5-Coder-7B-Instruct`, un transformer decoder-only de 7B parametros orientado a generacion de codigo. El adaptador no modifica la arquitectura subyacente: la especializacion se aplica sobre los pesos del modelo base mediante PEFT, de modo que la atencion, la ventana de contexto y la tokenizacion son las del modelo original.

El entrenamiento se realizo con QLoRA en 4 bits, durante dos epocas, sobre 2.736 ejemplos del dataset `aviancer/llmlang-instruct`. La model card proporciona resultados de tres ejecuciones con la misma receta variando la semilla (3407, 1 y 2) para estimar la varianza del procedimiento, y ofrece los adaptadores de las dos semillas de repeticion en el repositorio (`seed-1/`, `seed-2/`). El prompt de sistema usado en entrenamiento es obligatorio en inferencia para recuperar el rendimiento; el autor lo reproduce literalmente en la model card.

## Capacidades

- Generacion de codigo en llmlang: funciones, programas pequeños y funciones de biblioteca, con la especificacion del lenguaje omitida del prompt.
- Tipado estatico y semantica de aridad de prefijo: el adaptador aprende la sintaxis propia del lenguaje y escribe archivos con extension `.llm`.
- Generacion de codigo en un lenguaje compilado a LLVM, sujeto a compilacion y pruebas ocultas.
- Text-to-code conversacional, heredado del modelo base instruct, con prompt de sistema fijado.
- Capacidad multilingue: no declarada; el entrenamiento se centra en llmlang y el modelo base aporta codigo generalista.
- No se declara soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- **Generacion de funciones llmlang en un asistente de IDE**: el adaptador permite al modelo escribir funciones que compilan sin incluir la especificacion del lenguaje en cada prompt, lo que reduce la longitud del contexto y acelera la iteracion.
- **Migracion de logica de negocio a llmlang**: para proyectos que adopten el lenguaje, el adaptador sirve para traducir pseudocodigo o funciones simples a sintaxis `prefix-arity` con tipado estatico, siempre con compilacion verificada posterior.
- **Prototipado de bibliotecas pequenas**: con un 40 % de acierto en programas de 30 casos, es util como generador de primer borrador que el desarrollador revisa, compila y corrige.
- **Evaluacion de tecnicas de especializacion**: el repositorio publica tres semillas y el codigo de entrenamiento, por lo que sirve como referencia reproducible para medir la varianza de LoRA en lenguajes raros.
- **Integracion en pipeline de CI con compilacion obligatoria**: dado el porcentaje de fallos, el uso realista es un paso previo que compila y ejecuta pruebas, descartando salidas que no pasen antes de que el desarrollador las revise.
- **Investigacion sobre transferencia a lenguajes de baja representacion**: el caso muestra como un modelo de codigo 7B pasa de resolver 0 tareas a resolver entre el 40 % y el 69 % sin la especificacion en el prompt.

## Benchmarks y rendimiento

Porcentaje de tareas en las que la primera respuesta compila y supera las pruebas ocultas, sin especificacion en el prompt y usando el GGUF Q4_K_M servido por llama.cpp:

| Modelo / semilla | 55 funciones | 30 programas | 36 funciones selladas |
|---|---|---|---|
| 7B sin entrenar | 0 | 0 | 0 |
| Este adaptador (semilla 3407) | 69 | 40 | 42 |
| Misma receta (semilla 1) | 56 | 40 | 42 |
| Misma receta (semilla 2) | 53 | 40 | 36 |
| Media de las tres semillas | 59 | 40 | 40 |

El autor advierte que la semilla 3407 tuvo el resultado mas favorable en el primer conjunto y que la media de las tres ejecuciones es la referencia adecuada. El adaptador sobre el modelo base sin cuantizar no ha sido evaluado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; las mediciones publicadas usan la version Q4_K_M en GGUF con llama.cpp.
- GPU recomendadas: no especificadas en la informacion disponible.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el repositorio ofrece una variante Q4_K_M, lo que apunta a despliegue en equipos de gama media, pero el autor no publica requisitos.
- Opciones de despliegue: llama.cpp (ruta validada por el autor con `qwen7b-lora-v3.Q4_K_M.gguf`), PEFT + Transformers con `PeftModel.from_pretrained` para el adaptador sobre el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en llmlang | Licencia |
|---|---|---|---|---|
| aviancer/qwen2.5-coder-7b-llmlang-lora | adaptador LoRA sobre 7B | no disponible | 59 / 40 / 40 (media de 3 semillas) | Apache 2.0 |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | no disponible en esta fuente | 0 / 0 / 0 | Apache 2.0 |
| Otros adaptadores de codigo para lenguajes raros | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada alternativas directamente comparables especializadas en llmlang.

## Limitaciones y advertencias

- Mas de la mitad de las tareas selladas fallan; todo el codigo generado debe compilarse y probarse antes de usarse.
- El entrenamiento y la evaluacion cubren solo funciones sueltas y programas pequenos.
- Puntos debiles conocidos: division de valores monetarios por un entero, manejo de CSV y funciones de biblioteca estandar inventadas.
- El adaptador apunta a llmlang en el commit `9710ed9`; cambios posteriores de sintaxis no se reflejaran.
- El prompt de sistema de entrenamiento debe reproducirse literalmente para obtener el rendimiento publicado.
- Las metricas publicadas corresponden al GGUF Q4_K_M; el adaptador sobre el modelo base sin cuantizar no ha sido evaluado.
- La licencia del adaptador es Apache 2.0, pero el dataset de entrenamiento incluye material bajo otras condiciones descritas en su model card, lo que puede afectar a su reutilizacion en produccion.
- No se declaran idiomas soportados ni resultados de sesgo o alucinacion.

## Enlaces

- Hugging Face: https://huggingface.co/aviancer/qwen2.5-coder-7b-llmlang-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/aviancer/llmlang-instruct
- Codigo, benchmark e historial: https://github.com/paulprogrammer/qwen-coder-llmlang-lora
- Lenguaje llmlang: https://github.com/paulprogrammer/llmlang
