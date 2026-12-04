# midorin-Linux/Warabe-Yomi-4B-LoRA

## Resumen

Warabe-Yomi-4B-LoRA es un adaptador LoRA publicado por el usuario midorin-Linux que convierte texto japones con mezcla de kanji y kana (kanji-kana majiribun) en texto exclusivamente en hiragana, incluyendo la lectura de palabras en ingles, numeros y simbolos. El modelo parte de Qwen/Qwen3-4B-Base y se ha afinado mediante SFT con LoRA sobre 1.000.000 de ejemplos del dataset zenz-v2.5-dataset, empleando Unsloth y el SFTTrainer de TRL.

El modelo resuelve una tarea concreta de procesamiento del japones: la asignacion de lectura (yomi) a nivel de caracter, util para pipelines de sintesis de voz, furigana automatico, normalizacion de texto para TTS o preprocesado linguistico. No es un modelo conversacional ni un asistente general: es un transformador causal de 4B parametros especializado en una unica transformacion de texto, con un formato de prompt fijo y una salida terminada en el token de fin de texto.

Su relevancia actual radica en que demuestra que un adaptador LoRA pequeno (0,1 GB de repositorio) sobre un modelo base abierto puede alcanzar un CER del 3,04% en una tarea linguistica estrecha, entrenando en una sola GPU de consumo (RTX 5060 Ti de 16 GB) en aproximadamente 8,6 horas. La licencia Apache-2.0 del adaptador facilita su reutilizacion comercial, con la salvedad de la licencia CC BY-SA 4.0 del dataset de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Base) con adaptador LoRA (PEFT) |
| Parametros totales | 4B en el modelo base; el adaptador LoRA ocupa 0,1 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso longitud maxima de 256 tokens |
| Tipos de cuantizacion | no disponible (el autor publica pesos en bfloat16; el adaptador es compatible con cuantizacion del base via PEFT) |
| Idiomas soportados | japones (ja); lee tambien palabras en ingles dentro del texto japones |
| Licencia | Apache-2.0 (adaptador); dataset de entrenamiento CC BY-SA 4.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); existe version fusionada en midorin-Linux/Warabe-Yomi-4B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Base, un transformer decoder-only de 4.000 millones de parametros en precision bfloat16. La configuracion LoRA emplea r=16, alpha=16 y dropout 0, con modulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, es decir, atencion completa y capas MLP. El entrenamiento consistio en un epoch (6.168 pasos) con learning rate 2e-4, scheduler cosine con warmup del 3%, batch efectivo de 32, packing activado y longitud maxima de 256 tokens.

Los datos provienen de 1.000.000 de ejemplos de zenz-v2.5-dataset. El autor normalizo las lecturas de palabras inglesas con CMUdict y la herramienta e2k, y sustituyo simbolos mediante una tabla de correspondencia; los ejemplos que aun contenian digitos o simbolos sin lectura fueron descartados del entrenamiento y de la evaluacion. El formato de prompt es fijo: "漢字かな交じり文: {entrada}\nひらがな:\n", con salida terminada en el token de fin de texto. El entrenamiento se ejecuto en una NVIDIA GeForce RTX 5060 Ti de 16 GB durante aproximadamente 8,6 horas usando Unsloth, TRL SFTTrainer y PEFT.

## Capacidades

- Conversion de kanji-kana majiribun a hiragana puro, incluyendo lectura de palabras en ingles, numeros y simbolos (por ejemplo, "身長177cm。" pasa a "しんちょうひゃくななじゅうななせんちめーとる。").
- Lectura de anglicismos y siglas segun las convenciones del dataset de entrenamiento (por ejemplo, "M&A" se lee como "えむあんどえー").
- Conservacion de signos de puntuacion, parentesis, signos de exclamacion e interrogacion, puntos medios, puntos suspensivos y espacios sin leerlos.
- Generacion determinista recomendada (greedy decoding) para tareas de transcripcion de lectura.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No tiene capacidades de vision ni audio.
- No es un modelo conversacional: no mantiene dialogos multi-turno.
- Capacidad multilingue limitada al japones con prestamos del ingles.

## Casos de uso

- Sintesis de voz (TTS) en japones: el modelo convierte texto con kanji en la lectura en hiragana que necesitan los motores TTS basados en fonemas o kana, reduciendo errores de pronunciacion en nombres y compuestos.
- Generacion automatica de furigana: util para anotar textos educativos o materiales para estudiantes de japones, produciendo la lectura en hiragana linea a linea.
- Preprocesado para busqueda y recuperacion: normalizar variantes de lectura de un mismo termino antes de indexar, mejorando la coincidencia en buscadores internos sobre corpus japoneses.
- Accesibilidad: conversion de textos japoneses a hiragana para lectores con dificultades con los kanji o para sistemas de lectura asistida.
- Normalizacion de texto para pipelines de NLP: estandarizar la representacion fonetica antes de tareas de alineamiento fonetico o de evaluacion de pronunciacion.
- Procesamiento de documentos con cifras y unidades: el modelo lee numeros y unidades dentro del texto ("70%溶液" pasa a "ななじゅうぱーせんとようえき"), lo que resulta util en la conversion de informes tecnicos o financieros a formato hablado.
- Investigacion linguistica: generar corpus de pares texto-lectura para estudiar la ambiguedad del yomi en kanji compuestos y en prestamos del ingles.

## Benchmarks y rendimiento

Evaluacion del autor sobre 2.000 ejemplos no solapados con el entrenamiento, con decodificacion greedy y limite de generacion de 256 tokens:

| Metrica | Valor |
|---|---|
| CER (tasa de error de caracteres) | 3,04% |
| Tasa de coincidencia exacta | 75,4% |
| Salidas con caracteres no hiragana | 0,05% |
| Ratio de longitud (salida / referencia) | 1,004 |

El autor senala que 0,5 puntos del CER corresponden a un unico caso de generacion descontrolada ("え!30倍???????????"). No se han publicado comparaciones con otros modelos de yomi en la informacion disponible.

## Requisitos de hardware

- Inferencia del adaptador LoRA: requiere cargar Qwen3-4B-Base en bfloat16, aproximadamente 8 GB de VRAM, mas el pequeno adaptador (0,1 GB).
- GPU recomendadas: A100, H100 o L40S para despliegues de alta concurrencia; RTX 4090 o RTX 3090 para uso individual en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090). Con cuantizacion del base a 8 bits o 4 bits podria reducirse el requisito, aunque el autor no publica pesos cuantizados.
- El propio entrenamiento se realizo en una RTX 5060 Ti de 16 GB, lo que confirma que el ajuste es viable en hardware de consumo.
- Opciones de despliegue: transformers con PEFT (AutoPeftModelForCausalLM), vLLM o TGI tras fusionar el adaptador con el base; llama.cpp u Ollama requeririan convertir la version fusionada a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Warabe-Yomi-4B-LoRA | 4B (base) + LoRA | no disponible | Conversion a hiragana / yomi | Apache-2.0 (adaptador) | Hugging Face (adaptador y version fusionada) |
| zenz-v2.5 (familia zenz de Miwa-Keita) | no disponible | no disponible | Yomi y normalizacion de japones | no disponible en la informacion | Hugging Face (dataset y modelos de referencia) |
| Qwen3-4B-Base | 4B | no disponible | Modelo base generalista | Apache-2.0 | Hugging Face |
| Modelos TTS con front-end de lectura | variable | variable | Conversion texto-voz | variable | variable |

No se dispone de resultados de benchmarks comparativos entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Generacion descontrolada: con entradas de caracteres repetidos, la salida puede no terminar en EOS; es obligatorio fijar un limite de tokens generados (el autor sugiere 3 veces los tokens de entrada mas 16).
- Lecturas que requieren conocimiento del mundo: nombres de lugares, personas, siglas y kanji de lectura dificil presentan tasas de error elevadas (ejemplos citados: 歩行町, 上総町, TSMC).
- Lectura de palabras inglesas: las lecturas del dataset se generaron automaticamente y contienen errores (por ejemplo, Before pasa a びふぉーる); el modelo reproduce esos errores.
- Los ejemplos con digitos o simbolos sin lectura fueron excluidos del entrenamiento, por lo que la cobertura de numeros depende solo de los casos en que el dataset original ya aportaba lectura.
- La ventana de contexto no esta documentada y el entrenamiento se limito a 256 tokens; entradas largas pueden degradar la calidad.
- El modelo no es conversacional ni sigue instrucciones generales; usarlo fuera de su formato de prompt produce resultados no validados.
- Licencia: el adaptador es Apache-2.0, pero el dataset de entrenamiento es CC BY-SA 4.0 (con subconjuntos ODC-BY) y el archivo eval.jsonl del repositorio hereda CC BY-SA 4.0; conviene revisar las obligaciones de atribucion y comparticion en uso comercial.
- Riesgo de alucinacion en la lectura de terminos poco frecuentes: el modelo puede producir una lectura plausible pero incorrecta sin indicar incertidumbre.

## Enlaces

- Modelo LoRA en Hugging Face: https://huggingface.co/midorin-Linux/Warabe-Yomi-4B-LoRA
- Version fusionada: https://huggingface.co/midorin-Linux/Warabe-Yomi-4B
- Codigo fuente (entrenamiento y evaluacion): https://github.com/midorin-Linux/Warabe-Yomi
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/Miwa-Keita/zenz-v2.5-dataset
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- Herramienta e2k: https://github.com/Patchethium/e2k
