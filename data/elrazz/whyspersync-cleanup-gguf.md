# ELRazz/whyspersync-cleanup-GGUF

## Resumen

WhysperSync Cleanup es un modelo de limpieza de texto dictado, publicado por ELRazz como fine-tune de Spokenly Cleanup 1 (spokenly/cleanup-1). Su funcion es tomar transcripciones de voz y devolver el texto final sin muletillas ni repeticiones, aplicando ademas las autocorrecciones que el hablante pronuncia en voz alta ("perdon, mejor el martes"). Forma parte del motor de correccion de WhysperSync, una aplicacion Windows de dictado push-to-talk.

El modelo es un transformer decoder-only de 596 millones de parametros, derivado de Qwen3-0.6B-Base a traves de Spokenly Cleanup 1. Se distribuye exclusivamente en formato GGUF (cuantizacion Q8_0, 639 MB por fichero) para su uso con llama.cpp, con un prompt muy compacto (`text: {dictado}\nout:`) y decodificacion greedy. Existen dos variantes: una para ingles y otra especifica para espanol de Espana.

Su relevancia practica esta en el nicho: no compite como modelo generalista, sino como componente especializado de bajisima latencia (71-85 ms p50 en una GTX 1060) y huella minima (0,93 GB de VRAM). El autor reporta mejoras sustanciales frente al modelo base en correcciones exactas (59/60 frente a 50/60) y en Disfl-QA (16/40 frente a 8/40), con licencia Apache-2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-0.6B-Base via Spokenly Cleanup 1) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico publicado) |
| Idiomas soportados | Ingles (v1); espanol de Espana (variante ES v1) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp b13043) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-0.6B-Base y se especializa mediante un LoRA de rango 32 aplicado sobre todas las capas lineales de Spokenly Cleanup 1, entrenado en fp32 durante 2 pasadas con learning rate 2e-4; el adaptador de la primera pasada se fusiona antes de la segunda. La variante ES v1 se entrena del mismo modo sobre WhysperSync Cleanup v1.

El conjunto de entrenamiento de la v1 comprende 7.645 lineas: autocorrecciones generadas y etiquetadas por Qwen3-4B-Instruct-2507, correcciones por plantilla, 1.842 lineas del split `train.json` de Disfl-QA, lineas limpias que contienen palabras senal y las propias respuestas de Spokenly Cleanup 1 sobre lineas con muletillas y numeros para preservar esa capacidad. La variante ES v1 usa 7.946 lineas: 4.446 en espanol (plantillas y correcciones etiquetadas por Qwen3-4B, con un 27 % de lineas limpias con palabras senal) y 3.500 lineas de los datos de v1 para no perder el comportamiento en ingles ni la limpieza de muletillas. Las lineas de test y el split dev completo de Disfl-QA quedaron excluidos. El entrenamiento es de tipo supervisado (SFT) sobre pares dictado-salida; no se documenta RLHF ni DPO.

## Capacidades

- Limpieza de dictado: elimina muletillas, repeticiones y falsos comienzos del texto transcrito.
- Aplicacion de autocorrecciones habladas: sustituye el contenido previo cuando aparece una senal de correccion ("sorry", "I mean", "no wait", "actually", "perdon", "quiero decir", "digo", "mejor dicho").
- Preservacion de lineas limpias: no debe modificar frases sin necesidad de correccion (1-3 de 50 lineas alteradas en las pruebas del autor).
- Conservacion de cifras y palabras numericas en la mayoria de casos, con algunas perdidas documentadas.
- Generacion de texto condicionada a un formato de prompt estricto (`text: ...\nout:`), sin soporte documentado de tool calling ni function calling.
- Sin modo de razonamiento explicito ni etiquetas think; la salida es directa y se trunca con `<|endoftext|>`.
- Multilinguee limitado: ingles y espanol de Espana en ficheros separados; el resto de idiomas de Spokenly Cleanup 1 no se probo tras el fine-tune.

## Casos de uso

- Dictado push-to-talk en escritorio: integrado en WhysperSync, el modelo recibe la transcripcion ASR y devuelve el texto final limpio en menos de 100 ms p50, lo que permite que la sustitucion ocurra sin que el usuario perciba latencia.
- Correccion de notas de reunion: transcripciones donde el hablante se rectifica ("el presupuesto es de 50... no, de 60 mil") se resuelven en una sola frase coherente antes de guardar el acta.
- Entrada de texto en herramientas de accesibilidad: usuarios con movilidad reducida que dictan y se autocorrigen obtienen texto utilizable sin edicion manual posterior.
- Preprocesado de transcripciones ASR en pipelines: como etapa previa a resumen o extraccion de entidades, elimina ruido conversacional y reduce el numero de tokens enviados a modelos mayores.
- Limpieza de subtitulos y transcripciones de video: aplicacion por lotes con llama.cpp sobre CPU o GPU modesta para eliminar muletillas de entrevistas y podcasts.
- Asistentes de voz embebidos: al ocupar 0,93 GB de VRAM en Q8_0 y funcionar con decodificacion greedy, cabe junto a otros componentes en equipos con GPU de gama baja.
- Localizacion de flujos de dictado para espanol: la variante ES v1 cubre el mismo caso con senales de correccion propias del castellano ("perdon", "no, espera", "borra eso").

## Benchmarks y rendimiento

Resultados reportados por el autor, medidos a traves del codigo de correccion de la app (comprobacion de senales y de la respuesta) sobre una GTX 1060.

| Metrica | Spokenly Cleanup 1 | WhysperSync Cleanup v1 | Qwen3-4B-Instruct-2507 (prompted) |
|---|---|---|---|
| Correcciones exactas (de 60) | 50 | 59 | 58 |
| Lineas limpias alteradas (de 50) | 1 | 2 | 2 |
| Disfl-QA exactas (de 40) | 8 | 16 | 10 |
| Latencia p50 / p95 por llamada | 83 / 121 ms | 85 / 110 ms | 235 / 393 ms |
| Memoria grafica | 0,93 GB | 0,93 GB | 2,8 GB |

Variante ES v1, sobre 60 correcciones y 50 lineas limpias en espanol:

| Metrica | WhysperSync Cleanup v1 | WhysperSync Cleanup ES v1 | Qwen3-4B-Instruct-2507 (prompt en espanol) |
|---|---|---|---|
| Correcciones exactas (de 60) | 50 | 55 | 53 |
| Lineas limpias alteradas (de 50) | 3 | 1 | 1 |
| Latencia p50 por llamada | 78 ms | 71 ms | 244 ms |

En las pruebas en ingles, la variante ES v1 obtiene 56/60 exactas, 1/50 lineas limpias alteradas y 16/40 en Disfl-QA. Sobre 114 lineas reservadas de muletillas y numeros, no deja muletillas (igual que Spokenly Cleanup 1) y conserva palabras numericas en 17 lineas frente a 20 del base. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0,93 GB en Q8_0 segun las mediciones del autor.
- GPU probada: GTX 1060; cualquier GPU consumer con 2 GB o mas de VRAM es suficiente.
- Cabe en GPU consumer de gama baja y en iGPU con memoria compartida suficiente; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (version b13043 o posterior, usada para la conversion); el autor no documenta soporte verificado en vLLM, TGI u Ollama.
- Latencia medida: 85 ms p50 y 110 ms p95 por llamada en ingles; 71 ms p50 en la variante ES. Throughput agregado no disponible.
- El prompt debe enviarse con decodificacion greedy y el formato exacto `text: ...\nout:`; desviarse de el degrada la calidad de forma no cuantificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WhysperSync Cleanup v1 / ES v1 | 596 M | no disponible | Limpieza de dictado + autocorreccion | Apache-2.0 | GGUF en Hugging Face |
| Spokenly Cleanup 1 | 596 M (heredado) | no disponible | Limpieza de dictado sin autocorreccion | Apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (prompted) | 4 B | no disponible | Modelo generalista usado como referencia | no disponible en la informacion | Hugging Face |

Frente a Spokenly Cleanup 1, el fine-tune mejora correcciones exactas (59 frente a 50) y Disfl-QA (16 frente a 8) con latencia practicamente identica. Frente a Qwen3-4B-Instruct-2507 usado con prompt, obtiene precision similar o superior en correcciones (59 frente a 58) con un tercio de la memoria (0,93 GB frente a 2,8 GB) y menos de la mitad de latencia p50. No se dispone de comparacion con otros modelos especializados en limpieza de dictado.

## Limitaciones y advertencias

- Las autocorrecciones solo se entrenaron en ingles; los demas idiomas de Spokenly Cleanup 1 no se probaron tras el fine-tune.
- Puede eliminar palabras senal que no eran correcciones ("Actually, never mind, I'll handle it." pasa a "Actually, I'll handle it.").
- La variante ES v1 pierde "de la tarde" tras una nueva hora y el objeto cuando una frase reiniciada retoma con pronombre ("mandasela a Julia").
- En limpieza de muletillas en ingles, la variante ES puede eliminar nombres ("pay Elena back $1,200" pasa a "pay $1,200").
- Evaluado sobre lineas de test escritas, no sobre dictados reales; el rendimiento en produccion con audio real esta sin validar.
- El modelo esta disenado para recibir solo frases con senal de correccion; usarlo con texto sin senales puede alterar contenido correcto. El autor recomienda probarlo con texto propio antes de integrarlo sin las comprobaciones de la app.
- Riesgo de alucinacion no cuantificado: el modelo puede reescribir contenido al margen de la correccion indicada, por lo que conviene validar la salida (longitud, presencia de senales) en produccion.
- Sesgos no documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero el aviso del autor indica que Spokenly no respalda estos fine-tunes; Disfl-QA, usado en el entrenamiento, es de Google Research bajo CC BY 4.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ELRazz/whyspersync-cleanup-GGUF
- Modelo base Spokenly Cleanup 1: https://huggingface.co/spokenly/cleanup-1
- Dataset Disfl-QA (Google Research, CC BY 4.0): https://github.com/google-research-datasets/Disfl-QA
- llama.cpp (herramienta de conversion y despliegue): https://github.com/ggml-org/llama.cpp
