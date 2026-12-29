# MC7ever/Qwen3.5-9B-The-Defiant-Fable-DARK-ROAST-Uncensored-Heretic-MAX-Turbo-Brilliance-2.0-200x

## Resumen
Qwen3.5-9B-The-Defiant-Fable-DARK-ROAST-Uncensored-Heretic-MAX-Turbo-Brilliance-2.0-200x es un fine-tune derivado de Qwen/Qwen3.5-9B, publicado por MC7ever, que aplica sobre la cadena DavidAU/Qwen3.5-9B-The-Defiant-Fable-DARK-ROAST-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP el parcheo "Turbo-Brilliance V 2.0". Se presenta como un modelo "heretic"/"abliterated" sin censura, orientado a instrucciones, razonamiento, escritura creativa, agentes y herramientas, con soporte multimodal image-text-to-text y un bloque de razonamiento compactado.

El modelo usa la arquitectura qwen3_5 de la familia Qwen y se distribuye en bfloat16 (repo de 19,3 GB), con licencia Apache 2.0 y soporte para 16 idiomas (en, zh, ar, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi). Resulta relevante ahora porque propone, según su autor, un modelo de 9B que compite en varias pruebas estándar con variantes mayores de la misma familia (Qwen 3.5/3.6 de 27B y 35B-A3B), con modos de instrucción y razonamiento configurables y una variante de decodificación especulativa (MTP).

La información disponible proviene íntegramente del model card y de los metadatos de Hugging Face; no hay verificación independiente de los resultados ni del recuento de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformers, tipo qwen3_5); decodificacion especulativa MTP segun etiquetas y model card |
| Parametros totales | no disponible (el nombre comercial indica 9B; el recuento de parametros no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos publicados en bfloat16 (16 bit); el autor enlaza GGUF NEO IMATRIX regular y MTP en 4 y 8 bit y reporta pruebas en mxfp8 y mxfp4, pero no se detallan todos los formatos en este repositorio |
| Idiomas soportados | 16: en, zh, ar, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 19,3 GB |
| Modelo base | Qwen/Qwen3.5-9B y DavidAU/Qwen3.5-9B-The-Defiant-Fable-DARK-ROAST-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP |
| Fecha de creacion | 2026-12-29 |

## Arquitectura y entrenamiento
Arquitectura transformer de la familia Qwen3.5 (etiqueta qwen3_5 en transformers), con soporte multimodal de entrada imagen-texto y una variante de decodificacion especulativa MTP (multi-token prediction), segun las etiquetas del modelo. El autor declara que el bloque de razonamiento ("thinking", en lo sucesivo etiquetas think) se ha compactado, de modo que en muchos casos el razonamiento es mas corto y mas fuerte.

El entrenamiento procede de un proceso multi-etapa y multi-modelo: varios fine-tunes propios de Qwen 3.5 9B de DavidAU se combinaron mediante merges en varias fases, ejecutados en hardware local por el autor original y Nightmedia. Sobre esa cadena se entorno post "Heretic'ing" (eliminacion de rechazos, modelo "abliterated" y sin censura) y sobre el resultado de DavidAU se aplico el parcheo "Turbo-Brilliance V 2.0" procedente de DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x. Se etiqueta como ajuste fino con unsloth. No se indica numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO; la cifra "200x" del nombre comercial no se explica en la informacion disponible.

El model card menciona modos configurables por el usuario: 54 modos instruct, 54 de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento Xhigh, ademas de una coleccion de "constructs" (15 AI Constructs, 5 Super AI Constructs, 21 AGI Constructs, y constructs especificos de brainstorming, negocio, enseñanza universal, agentes y codigo).

## Capacidades
- Generacion de texto e instrucciones generales, con 54 modos de instruccion y varios niveles de razonamiento (bajo, alto y extra alto) seleccionables.
- Razonamiento con modo thinking y etiquetas think; el autor indica que los resultados en modo thinking suelen superar los del modo instruct, aunque las pruebas del card se hicieron en modo instruct.
- Generacion de codigo, segun la etiqueta "coder" y el "Coder AI Construct".
- Escritura creativa, ficcion, narracion y roleplay, orientados a cualquier genero.
- Soporte multimodal de entrada imagen-texto (pipeline image-text-to-text).
- Soporte de herramientas, agentes, interacciones de varios pasos y "harness" segun las etiquetas y el "Agent AI Construct".
- Capacidades multilingues en 16 idiomas.
- Modelo sin filtros de rechazo ("uncensored", "abliterated"), orientado a responder sin objeciones por defecto.
- "Constructs" de ayuda: brainstorm, brainstorm de negocio, profesor universal, agente y programador.
- Decodificacion especulativa MTP en las variantes preparadas para ello.

## Casos de uso
- Escritura creativa y ficcion generativa: el modelo esta ajustado para generacion literaria y roleplay sin rechazos, por lo que puede mantener historias largas con control de estilo y genero; las pruebas del card indican buen rendimiento en WinoGrande y HellaSwag en tareas de comprension de tipo narrativa.
- Personajes y simulacion conversacional: funciona como base para asistentes de personaje o simulaciones de dialogo en las que se necesita un comportamiento sin restricciones por defecto, usando los modos instruct y los "constructs".
- Asistencia de programacion en desarrollo local: con 9B y licencia Apache 2.0, se puede desplegar en una GPU de consumo cuantizado en 4 u 8 bit para autocompletar, explicar y generar codigo dentro de un IDE o un pipeline de revision.
- Agentica y uso de herramientas: las etiquetas de tools y agents y el "Agent AI Construct" permiten encadenar llamadas a funciones y tareas de varios pasos en automatizacion de procesos internos, siempre con validacion de seguridad externa.
- Generacion de textos de marketing o contenido de negocio: el "Brainstorm Business AI Construct" se dirige a ideacion y redaccion comercial en las 16 lenguas soportadas, util para equipos multilingues.
- Docencia y tutoria: el "Universal Teacher AI Construct" apunta a explicaciones adaptadas de conceptos en distintos idiomas; el desglose de modos de razonamiento permite escoger entre respuestas rapidas o explicaciones largas.
- Investigacion sobre seguridad de modelos y estudio de abliteracion: al ejecutarse unida a la misma familia Qwen 3.5, puede usarse como referencia para medir el efecto de la eliminacion de refusals sobre las tareas estandar (ARC, BoolQ, HellaSwag, etc.).
- Analisis imagenes-texto basicos: su pipeline image-text-to-text permite describir o responder preguntas sobre imagenes en entornos de pruebas, aunque no hay resultados de benchmarks multimodales disponibles.

## Benchmarks y rendimiento
Los datos siguientes son los publicados por el autor en el model card. Las filas con nombre "Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic" corresponden al modelo antecesor de la misma cadena, sin el parcheo Turbo-Brilliance V 2.0 aplicado; se incluyen como referencia porque el card no proporciona cifras propias del modelo de este repositorio.

| Modelo / precision | ARC-c | ARC-e | BoolQ | HellaSwag | OpenBookQA | PIQA | WinoGrande |
|---|---|---|---|---|---|---|---|
| Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic [instruct] bf16 | 0,649 | 0,832 | 0,895 | 0,713 | 0,482 | 0,783 | 0,699 |
| Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic [instruct] mxfp8 | 0,647 | 0,836 | 0,895 | 0,706 | 0,460 | 0,784 | 0,695 |
| Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic [instruct] mxfp4 | 0,640 | 0,824 | 0,886 | 0,703 | 0,468 | 0,780 | 0,691 |
| Qwen3.5-9B-Instruct [base, sin heretic] mxfp8 | 0,571 | 0,719 | 0,895 | 0,683 | 0,426 | 0,770 | 0,671 |
| Qwen3.6-27B-Instruct [base, sin heretic] mxfp8 | 0,647 | 0,803 | 0,910 | 0,773 | 0,450 | 0,806 | 0,742 |
| Qwen3.6-35B-A3B-Instruct [base, sin heretic] mxfp8 | 0,581 | 0,757 | 0,892 | 0,751 | 0,428 | 0,803 | 0,688 |
| Qwen3.5-27B-Instruct [base, sin heretic] mxfp8 | 0,557 | 0,711 | 0,868 | 0,533 | 0,452 | 0,706 | 0,695 |

Notas del autor: las pruebas se ejecutaron en modo instruct; el propio autor afirma que en modo thinking los resultados suelen superar los mostrados. No se aportan resultados del modelo de este repositorio, ni pruebas de MMLU, HumanEval, GSM8K ni benchmarks multimodales. El enlace al que apunta el card como referencia de resultados propios es DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x.

## Requisitos de hardware
- El repositorio ocupa 19,3 GB en bfloat16; con esa precision se necesitan aproximadamente 19 GB de memoria para los pesos mas el margen para activaciones y contexto. No se dispone de un tamanio de pesos ni de VRAM verificados oficialmente.
- Inferencia en bf16: requiere GPU con 24 GB o mas, como RTX 3090 o 4090, A10G, L4 de 24 GB, A100 40/80 GB o H100.
- Inferencia cuantizada en 4 u 8 bit: con GGUF o formatos de menor precision (el autor menciona mxfp8 y mxfp4 en sus pruebas) deberia caber en GPU de consumo de 12-16 GB, como RTX 4070 Ti, 4080 o incluso 3060 de 12 GB con cuantizacion 4 bit; el dato exacto no esta disponible en el repo.
- El autor enlaza GGUF NEO IMATRIX en version regular y MTP (rapida), aunque los enlaces no se detallan en la informacion disponible.
- Opciones de despliegue habituales para esta familia: vLLM y TGI para servidor con safetensors, llama.cpp u Ollama con GGUF para local. El repositorio esta marcado como endpoints_compatible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-The-Defiant-Fable-DARK-ROAST... (este modelo) | 9B nominales | no disponible | no publicado para este repo; el antecesor obtiene 0,649 ARC-c y 0,895 BoolQ en bf16 | Apache 2.0 | Hugging Face, transformers, bf16 |
| Qwen3.5-9B-Instruct (original) | 9B | no disponible | 0,571 ARC-c, 0,895 BoolQ (mxfp8) | Apache 2.0 (Qwen) | Hugging Face, amplio uso |
| Qwen3.5-27B-Instruct | 27B | no disponible | 0,557 ARC-c, 0,868 BoolQ (mxfp8) | Apache 2.0 (Qwen) | Hugging Face |
| Qwen3.6-27B-Instruct | 27B | no disponible | 0,647 ARC-c, 0,910 BoolQ (mxfp8) | Apache 2.0 (Qwen) | Hugging Face |
| Qwen3.6-35B-A3B-Instruct | 35B totales (MoE) | no disponible | 0,581 ARC-c, 0,892 BoolQ (mxfp8) | Apache 2.0 (Qwen) | Hugging Face |

Las cifras comparativas son las publicadas por el autor en su model card y no han sido verificadas de forma independiente. Destacar que el antecesor de este modelo supera a los tres modelos mayores en ARC-c y ARC-e dentro de esas pruebas, pero queda por debajo en HellaSwag y WinoGrande, lo que coincide con la advertencia del propio card de que no supera a los modelos de 27B en todas las tareas.

## Limitaciones y advertencias
- La eliminacion de refusals ("heretic"/"abliterated") puede generar contenido danino o inapropiado por defecto; en produccion es imprescindible colocar filtros y moderacion externa de entrada y salida.
- Riesgo de alucinacion no cuantificado; no hay pruebas de veVeracidad ni de tareas generativas como GSM8K o HumanEval.
- Los datos de rendimiento provienen del propio autor y corresponden al antecesor, no a este repositorio; no estan verificados de forma independiente ni existe evaluacion publica.
- Los parametros de arquitectura (contexto, numero exacto de parametros, uso de MoE, funcion de los "constructs") no estan documentados en la informacion disponible; el recuento de parametros no esta verificado.
- La licencia Apache 2.0 aplica al repositorio, pero el modelo base y el antecesor tienen condiciones propias; conviene revisar las licencias de Qwen3.5-9B y DavidAU antes de un uso comercial.
- La existencia de 54 modos de instruccion y multiples constructs requiere documentacion de como activarlos; el card remite al modelo de referencia para saber usarlos, sin incluirlos aqui.
- El nombre comercial incluye "200x" y "DARK ROAST" sin explicacion tecnica; no debe interpretarse como mejora cuantificada.
- El pipeline declarado (image-text-to-text) no tiene resultados de evaluacion multimodal; el soporte de imagen no esta cuantificado.
- 16 idiomas declarados, pero sin evaluacion por idioma; el rendimiento en idiomas no ingleses es desconocido.
- Dominio de contexto no disponible, lo que limita planificar casos de uso con documentos largos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MC7ever/Qwen3.5-9B-The-Defiant-Fable-DARK-ROAST-Uncensored-Heretic-MAX-Turbo-Brilliance-2.0-200x
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo antecesor: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-DARK-ROAST-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP
- Modelo de referencia del parcheo Turbo-Brilliance V 2.0: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x
- Variantes GGUF NEO IMATRIX del modelo antecesor: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-DARK-ROAST-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP (no se enlazan GGUF especificos en la informacion disponible)
- Perfil del autor original: https://huggingface.co/DavidAU
