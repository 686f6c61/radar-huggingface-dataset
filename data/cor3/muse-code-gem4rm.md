# CoR3/Muse-Code-Gem4RM

## Resumen

Muse Code Gem4RM es un ajuste fino de tipo QLoRA, desarrollado por CoR3 Studio, sobre el modelo Google Gemma 4 E4B (`unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`) orientado a generacion de codigo en entornos locales. El objetivo declarado es ofrecer respuestas directas y codigo limpio con el minimo de explicaciones superfluas, pensado para flujos de trabajo locales y aplicaciones de programacion convencionales, no para uso agentico.

El modelo parte de la arquitectura y el conocimiento del Gemma 4 E4B base (8,01 mil millones de parametros segun la model card) y se entrena con un adaptador LoRA de rango 32 sobre una mezcla de 6.946 filas procedentes de datasets publicos de codigo (KodCode, OpenCoder, OpenCodeInstruct, NextCoderDataset, CodeFeedback) mas un conjunto semilla privado de CoR3. Es relevante porque demuestra que un ajuste fino ligero ejecutado en una unica GPU Tesla T4 de 15 GB de Colab incrementa la tasa de exito en HumanEval de forma sustancial (de 42,07 % a 65,85 % en el presupuesto de 280 tokens).

Se distribuye en safetensors en precision de 16 bits y en GGUF cuantizado Q4_K_M, con soporte declarado para Ollama y transformers, e incluye acceso por pipeline de tipo `image-text-to-text` heredado del modelo base. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Gemma 4 E4B (ajuste fino LoRA) |
| Parametros totales | 8,01 mil millones (base Gemma 4 E4B); 69.763.072 parametros entrenables en el adaptador (0,87 %) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` (generada con `llama.cpp`); pesos en 16 bits en safetensors |
| Idiomas soportados | ingles (en); no se declaran otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Gemma 4 E4B (`unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`), una arquitectura transformer de la familia Gemma 4 obtenida en cuantizacion 4 bits via Unsloth. Sobre esa base se aplica QLoRA con adaptador `r=32`, `lora_alpha=64` y 69.763.072 parametros entrenables, lo que supone el 0,87 % de los 8,01 mil millones de parametros del modelo base. El entrenamiento se realizo en una unica GPU Tesla T4 de 15 GB (Google Colab) con cache FP32 forzada, y posteriormente el adaptador se fusiono a precision de 16 bits. La cuantizacion GGUF `Q4_K_M` se genero con `llama-quantize` de `llama.cpp`.

El proceso de entrenamiento consta de 300 pasos (49 minutos y 42 segundos), con batch efectivo de 8 (`batch_size=2`, `grad_accum=4`). La perdida evoluciono de 1,1124 en el paso 10 a 0,3499 en el paso 300, con una media de 0,4456. El conjunto de datos comprimido suma 6.946 filas: 1.040 procedentes del conjunto semilla privado de CoR3 (104 x 10), 1.800 de `KodCode/KodCode-V1-SFT-4o`, 1.500 de `OpenCoder-LLM/opc-sft-stage2`, 1.500 de `nvidia/OpenCodeInstruct`, 600 de `m-a-p/CodeFeedback-Filtered-Instruction` y 506 de `microsoft/NextCoderDataset`. No se indica uso de RLHF ni DPO, ni se detalla la composicion por lenguajes de programacion, aunque la model card senala un predominio claro de Python.

## Capacidades

- Generacion de codigo en Python de forma prioritaria, con respuestas concisas y sin comentarios extensos ni explicaciones superfluas.
- Generacion de texto general y conversacion de un solo turno o multiturno simple en ingles.
- Resolucion de problemas de programacion tipo HumanEval (funciones a partir de descripciones), depuracion y explicacion breve de fragmentos de codigo.
- Capacidad de razonamiento y sintaxis de codigo; no se declaran mejoras especificas en matematicas, vision o audio pese a que la libreria es de tipo `image-text-to-text`.
- No dispone de soporte declarado de tool calling, function calling ni uso agentico.
- No soporta de forma declarada razonamiento multi-paso autonomo ni edicion de repositorios.
- Capacidades multilingues limitadas al ingles segun los metadatos de idioma (`en`).

## Casos de uso

- Asistente local de programacion en el editor: el modelo puede responder a peticiones tipo "escribe una funcion Python que..." con codigo directo y poco texto, ideal para autocompletados y snippets en entornos de desarrollo sin conexion a la nube.
- Generacion de funciones Python en pipelines de CI local: por su caracter no agentico y su baja tasa de comentarios, se puede invocar como generador de utilidades y tests rapidos en scripts internos revisados por humanos.
- Explicacion y depuracion rapida de fragmentos: en un chat de soporte o Q&A local, el modelo puede analizar un fragmento y proponer correcciones sin contexto extenso, aprovechando su sesgo a respuestas breves.
- Prototipado en entornos con pocos recursos: al empaquetarse en GGUF `Q4_K_M` y funcionar en Ollama, permite trabajar en portatiles sin GPU dedicada para tareas de codigo sencillas.
- Generacion de codigo en notebooks y formacion: su sesgo a codigo limpio y sin comentarios lo hace util para produccion de ejemplos en materiales didacticos de programacion.
- Automatizacion de tareas de refactorizacion acotadas: para transformaciones sobre funciones concretas dentro de scripts y herramientas de linea de comandos, siempre con revision humana y tests.

## Benchmarks y rendimiento

Evaluacion sobre HumanEval completo (164 problemas) en una Google Colab T4 con la base en 4 bits, `batch_size=1`, `max_new_tokens=280` y tokens de parada `[1, 106]`:

| Metrica | Muse Code Gem4RM | Stock Gemma 4 E4B | Delta |
|---|---|---|---|
| HumanEval completo (0-163) | 108 / 164 (65,85 %) | 69 / 164 (42,07 %) | +39 (+23,78 pp) |
| Subtrozo no visto (20-163) | 90 / 144 (62,50 %) | 52 / 144 (36,11 %) | +38 (+26,39 pp) |
| SyntaxError (corte por longitud) | 21 (+1 error tipografico en HumanEval/93) | 93 (todos por corte) | -72 cortes |
| AssertionError | 26 | 2 | +24 |
| Otros errores en ejecucion | 8 | 0 | +8 |

La model card matiza estas cifras: la base Gemma 4 E4B produce comentarios y explicaciones extensas que provocan 93/164 cortes por el limite de 280 tokens, mientras que Gem4RM termina 143/164 problemas en el mismo presupuesto. A 512 tokens se espera que ambos modelos recuperen parte de los cortes. El subtrozo `20-163` se presenta como la senal mas fiable, ya que el subtrozo inicial solapa parcialmente con el conjunto semilla privado de CoR3. No se han publicado resultados de MMLU, GSM8K u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- En 16 bits (safetensors) el modelo requiere del orden de 16 GB de VRAM para residir en una unica GPU sin optimizaciones; con `device_map="auto"` puede repartirse en varias GPUs.
- En cuantizacion GGUF `Q4_K_M` el consumo se reduce aproximadamente a la mitad, lo que permite inferencia local en GPU con 8-12 GB de VRAM.
- GPU recomendadas: Tesla T4 (16 GB), A100, H100 o L4 para produccion; RTX 4090 (24 GB) para uso en escritorio. En 16 bits la RTX 4090 es suficiente; en GGUF Q4_K_M cabe en tarjetas de gama media como RTX 3060 (12 GB).
- Opciones de despliegue: `llama.cpp`, Ollama (`ollama run hf.co/CoR3/Muse-Code-Gem4RM:Q4_K_M`), transformers con `AutoModelForImageTextToText`, y vLLM/TGI no se mencionan de forma explicita en la model card.
- El propio autor reporta latencia y throughput indirectos: 300 pasos de entrenamiento en T4 en 49m 42s, y evaluacion de 164 problemas con `max_new_tokens=280` en la misma GPU. No se publican metricas de throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Code Gem4RM | 8,01 B (base) + adaptador LoRA 69,8 M | no disponible | 65,85 % (280 tokens) | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Gemma 4 E4B stock | 8,01 B | no disponible | 42,07 % (280 tokens) | Apache 2.0 | Hugging Face |
| No disponibles otros comparables en la informacion proporcionada | - | - | - | - | - |

## Limitaciones y advertencias

- No es agentico: no se ha disenado para edicion autonoma de repositorios ni razonamiento multi-paso prolongado.
- Predominio de Python en los datos de entrenamiento; el rendimiento en otros lenguajes (C++, JavaScript, Rust, etc.) es incierto y no se ha evaluado en la model card.
- Solo declarado en ingles; no se garantiza calidad en castellano u otros idiomas.
- Riesgo de alucinacion de APIs y funciones inexistentes, como en cualquier generador de codigo; se recomienda revision y ejecucion de tests antes de usar el codigo en produccion.
- La comparativa de HumanEval esta medida con `max_new_tokens=280` y sin tests previos de correctitud de entornos; el propio autor reconoce que a 512 tokens la brecha con el modelo base se reduce.
- La licencia Apache 2.0 hereda de Gemma 4 E4B; debe revisarse la procedencia y licencias de cada subconjunto de datos usado (por ejemplo, CC BY 4.0 en `nvidia/OpenCodeInstruct`).
- El repositorio tiene 0 descargas y 0 likes en el momento del muestreo, y su actualizacion es del mismo dia de creacion; el modelo es muy reciente y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/CoR3/Muse-Code-Gem4RM
- Organizacion CoR3 Studio: https://huggingface.co/CoR3
- Unsloth: https://github.com/unslothai/unsloth
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/KodCode/KodCode-V1-SFT-4o
  - https://huggingface.co/datasets/OpenCoder-LLM/opc-sft-stage2
  - https://huggingface.co/datasets/nvidia/OpenCodeInstruct
  - https://huggingface.co/datasets/microsoft/NextCoderDataset
  - https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
