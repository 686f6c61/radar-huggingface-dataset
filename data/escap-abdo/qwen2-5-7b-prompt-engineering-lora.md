# escap-abdo/qwen2.5-7b-prompt-engineering-lora

## Resumen

`escap-abdo/qwen2.5-7b-prompt-engineering-lora` es un adaptador LoRA (y un GGUF Q4_K_M ya fusionado) sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`, publicado por el usuario escap-abdo. Su objetivo es convertir al modelo en un tutor y asistente especializado en ingenieria de prompts: framing de rol y tarea, descomposicion, diseno de few-shot, contratos de salida y esquemas, chain-of-thought y cuando perjudica, restricciones y negativos, evaluacion e iteracion, modos de fallo y prompting en arabe y bilingue.

El adaptador se entreno con QLoRA 4-bit (r=16, alpha=32) sobre un curriculum escrito a mano de 437 ejemplos (403 de entrenamiento, 34 en held-out), en ingles y arabe (MSA y egipcio). La version vigente, v2, es la que supera al modelo base en la evaluacion fija del autor: cobertura de conceptos de 0,324 a 0,722 y presencia de bloque de codigo cercado de 0,00 a 1,00 sobre 20 prompts held-out.

Es relevante porque demuestra un caso poco frecuente: un adaptador pequeno, entrenado en una T4 gratuita y con 153 pasos de optimizador, que mejora de forma medible el cumplimiento de formato y la cobertura de conceptos en una tarea concreta, y que ademas publica su evaluacion, su conjunto de datos y sus propios fallos. El repo incluye tambien un tercer adaptador (v3) sobre `ibm-granite/granite-4.2-8b`, con su propio informe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | Heredados del base Qwen2.5-7B-Instruct (no disponibles en la informacion proporcionada para el adaptador; el autor advierte que el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso secuencia 2048) |
| Tipos de cuantizacion | GGUF Q4_K_M (fichero `pe-v2-Q4_K_M.gguf`); carga del adaptador con base en 4-bit |
| Idiomas soportados | Ingles (en) y arabe (ar), incluyendo MSA y egipcio, con items cross-linguales |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) y GGUF |

Otros datos del repositorio: tamano del repo 18,0 GB; libreria `peft`; descargas 1933; likes 13; creado 2026-12-29; actualizado 2027-01-01.

## Arquitectura y entrenamiento

El artefacto principal es un adaptador LoRA de rango 16 y alpha 32 sobre `Qwen/Qwen2.5-7B-Instruct`, mas un GGUF Q4_K_M resultante de fusionar el adaptador con el base y cuantizar. El entrenamiento se hizo con QLoRA en 4 bits, learning rate 2e-4, 3 epocas, longitud de secuencia 2048 y una unica GPU T4 gratuita, con 153 pasos de optimizador y una perdida de entrenamiento que baja de 3,3349 a 1,0122. La perdida en el conjunto held-out de 34 ejemplos nunca vistos es de 2,1625.

Los datos son 437 ejemplos redactados a mano: 403 de entrenamiento y 34 held-out, en ingles y arabe (MSA y egipcio), con items cross-linguales. El curriculum cubre framing de rol y tarea, descomposicion, diseno de few-shot, contratos de salida y esquemas, chain-of-thought y cuando perjudica, restricciones y negativos, evaluacion e iteracion, modos de fallo, peculiaridades por modelo y prompting en arabe o bilingue. No se documenta RLHF ni DPO. En el repo convive tambien un adaptador v3 sobre `ibm-granite/granite-4.2-8b`, con el mismo conjunto de datos y la misma evaluacion, entrenado durante 279 de 279 pasos en una T4 (LoRA r=16, alpha=32, lr 2e-4) y con todos los checkpoints intermedios guardados.

## Capacidades

- Generacion de texto conversacional orientada a explicar y disenar prompts.
- Razonamiento estructurado sobre una tarea de prompting: descomposicion en subtareas, encadenado de instrucciones y revision iterativa.
- Diseno de ejemplos few-shot y de contratos de salida (esquemas, formatos fijos).
- Explicacion de cuando usar chain-of-thought y cuando es contraproducente.
- Analisis de modos de fallo y propuestas de evaluacion y mejora de prompts.
- Generacion de bloques de codigo cercados cuando la peticion los pide (el modelo ajustado pasa de 0,00 a 1,00 en este check en v2).
- Prompting en arabe, incluyendo MSA y variante egipcia, y tareas bilingues ingles-arabe.
- Capacidad conversacional multi-turno heredada del base Qwen2.5-7B-Instruct.
- No se documenta tool calling, function calling, uso de agentes, vision, audio ni modo de razonamiento explicito (el informe menciona "etiquetas think" solo como referencia de la documentacion del base, sin confirmar su uso).

## Casos de uso

- Tutor de ingenieria de prompts para desarrolladores: el adaptador explica tecnicas de descomposicion, few-shot y contratos de salida con vocabulario consistente y respuestas acotadas en longitud, gracias al ajuste sobre el curriculum.
- Revision critica de un prompt existente: se puede usar para identificar ambiguedades, restricciones ausentes y modos de fallo, porque el dataset cubre explicitamente la categoria de evaluacion e iteracion.
- Generacion de plantillas de few-shot y esquemas de salida en produccion: el modelo respeta mejor los limites de longitud y produce bloques de codigo cercados, lo que facilita copiar plantillas a pipelines.
- Soporte bilingue ingles-arabe: equipos que redactan instrucciones para usuarios arabofonos pueden apoyarse en un modelo que mantiene el alfabeto arabe y responde en MSA o egipcio segun la peticion.
- Formacion interna: el GGUF Q4_K_M permite ejecutar el modelo en local con llama.cpp, LM Studio u Ollama, de modo que un equipo puede practicar con un tutor privado sin enviar prompts a servicios externos.
- Prototipado de evaluaciones de prompts: el modelo puede proponer rubricas y criterios de verificacion (longitud minima y maxima, cobertura de conceptos, formato exigido), alineados con el metodo de evaluacion que usa el propio autor.
- Integracion en herramientas de desarrollo: al cargar el adaptador PEFT sobre el base en 4 bits, se puede servir en un notebook o en un endpoint propio para documentacion tecnica y asistentes de redaccion de instrucciones.

## Benchmarks y rendimiento

Evaluacion v2 sobre el base Qwen2.5-7B-Instruct y el modelo ajustado, con la misma rubrica determinista, decodificacion greedy y el mismo sampler para ambos, sobre 20 prompts fijos held-out:

| Check | Base Qwen2.5-7B-Instruct | Ajustado v2 |
|---|---|---|
| Longitud minima cumplida | 0,65 | 0,85 |
| Longitud maxima respetada | 1,00 | 1,00 |
| Cobertura de conceptos | 0,324 | 0,722 |
| Bloque de codigo cercado | 0,00 | 1,00 |
| Escritura arabe | 1,00 | 1,00 |
| Items que pasan todos los checks | 2/20 | 8/20 |
| Media de palabras | 124,0 | 117,8 |

Perdida held-out v2: 2,1625.

Evaluacion v3 sobre `ibm-granite/granite-4.2-8b`, con 60 prompts held-out:

| Metrica | Base | Ajustado |
|---|---|---|
| Perdida held-out | 2,5226 | 1,3906 |
| Items que pasan todos los checks | 10/60 | 31/60 |
| Bloques de codigo cercados | 0,067 | 0,967 |
| Minimo de palabras | 0,983 | 1,000 |
| Maximo de palabras | 0,917 | 1,000 |
| Escritura arabe | 0,975 | 1,000 |
| Cobertura de conceptos | 0,494 | 0,448 |
| Media de palabras | 115,1 | 79,4 |

Desglose por idioma (items que pasan todos los checks y cobertura de conceptos, formato base frente a ajustado): ingles (20 items) 1/20 y 0,577 frente a 2/20 y 0,500; arabe MSA (20) 4/20 y 0,000 frente a 15/20 y 0,000; arabe egipcio (20) 5/20 y 0,250 frente a 14/20 y 0,312.

No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los informes comparan solo base frente a ajustado con rubricas propias.

## Requisitos de hardware

- Inferencia con el GGUF Q4_K_M: pensado para llama.cpp, LM Studio y Ollama; al ser una cuantizacion de 4 bits de un modelo de 7B, encaja en GPUs de consumo con 8 GB o mas de VRAM, y puede ejecutarse en CPU con penalizacion de latencia.
- Carga del adaptador PEFT: el ejemplo del autor usa `load_in_4bit=True` y `device_map="auto"`, es decir, cuantizacion de 4 bits del base mas el adaptador, lo que requiere del orden de 5-6 GB de VRAM para el modelo, mas overhead de activaciones; no se publican medidas exactas.
- GPU de referencia del autor: una T4 gratuita para el entrenamiento QLoRA, lo que indica que el ajuste cabe en 16 GB de VRAM.
- Opciones de despliegue documentadas: llama.cpp (`llama-cli`), LM Studio, Ollama (creando un Modelfile con `FROM ./pe-v2-Q4_K_M.gguf`) y PEFT con Transformers.
- No se documentan despliegue con vLLM ni TGI, ni cifras de latencia o throughput.
- El adaptador v3 sobre Granite 4.2 8B no tiene GGUF fusionado: se carga con PEFT en 4 bits sobre `ibm-granite/granite-4.2-8b`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (v2 sobre Qwen2.5-7B-Instruct) | Base 7B, LoRA r=16 | No disponible | 8/20 items perfectos frente a 2/20 del base; cobertura 0,722 frente a 0,324 | Apache 2.0 | Hugging Face, adaptador y GGUF |
| Qwen2.5-7B-Instruct (base sin ajustar) | 7B | No disponible | 2/20 items perfectos; cobertura 0,324 | Apache 2.0 | Hugging Face |
| Adaptador v3 sobre granite-4.2-8b | Base 8B, LoRA r=16 | No disponible | 31/60 items perfectos frente a 10/60 del base; cobertura 0,448 frente a 0,494 | Apache 2.0 | Hugging Face (subcarpeta `adapter_granite`) |
| granite-4.2-8b (base sin ajustar) | 8B | No disponible | 10/60 items perfectos; cobertura 0,494 | Apache 2.0 | Hugging Face (IBM) |

No se dispone de comparativas con otros adaptadores de ingenieria de prompts en la informacion proporcionada.

## Limitaciones y advertencias

- Mejora parcial: 12 de 20 items de la evaluacion v2 siguen fallando al menos un check.
- La cobertura de conceptos es la dimension mas debil: 0,722 en global y 0,667 en la categoria de evaluacion e iteracion, frente a 0,85 y 0,65 en los otros dos checks de conceptos.
- El minimo de longitud se cumple en el 85 % de los items, no en todos: el modelo a veces responde mas corto de lo que pide el prompt.
- En la v3 sobre Granite la cobertura de conceptos empeora ligeramente (0,494 a 0,448), sobre todo en ingles, y la cobertura de conceptos en arabe MSA es 0,000 para base y ajustado, por lo que ese check no mide nada en ese subconjunto.
- El informe de la v1 del repositorio esta roto (base y ajustado puntuan igual y la perdida held-out es NaN); no debe usarse ninguna afirmacion basada en el.
- Los datos de entrenamiento son solo 437 ejemplos escritos a mano y el adaptador esta ajustado a una tarea concreta; puede degradar el rendimiento del base en tareas generales fuera de la ingenieria de prompts.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el autor no publica evaluaciones de fidelidad factual.
- El soporte linguistico se limita a ingles y arabe; no se documenta comportamiento en castellano ni en otros idiomas.
- Licencia Apache 2.0 tanto en el adaptador como en el base y en el modelo Granite usado en v3: permite uso comercial, pero conviene verificar los terminos del base Qwen2.5-7B-Instruct y del dataset de entrenamiento, cuyos detalles de licencia no se explicitan en la informacion proporcionada.
- El recuento de parametros del repo no esta verificado, segun el propio aviso de Hugging Face; no conviene inferir de el el tamano de los pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/escap-abdo/qwen2.5-7b-prompt-engineering-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo base de la v3: https://huggingface.co/ibm-granite/granite-4.2-8b
