# aofusa/jp-tiny-chat-poc-lfm25-350m-jp-lora

## Resumen
`aofusa/jp-tiny-chat-poc-lfm25-350m-jp-lora` es una adaptacion LoRA de la model card del autor (Stage 1 PoC) sobre el modelo base `LiquidAI/LFM2.5-350M`, desarrollada por el usuario aofusa. Su objetivo es muy concreto: generar conversacion cotidiana en japones limitada a caracteres CP932 y kanji de primer nivel JIS (JIS第一水準) y con respuestas de 140 caracteres o menos. Es, por tanto, una prueba de concepto orientada a validar restricciones de formato y velocidad de inferencia en un modelo diminuto, no un asistente generalista.

El modelo parte de una arquitectura LFM2 de 354,48 millones de parametros con un vocabulario de 65.536 tokens, afinada sobre datos sinteticos de chat japones generados con `google/gemma-4-31B-it`. Su relevancia reside en el despliegue en el extremo: con pesos GGUF de 218,7 MB (Q4_K_M) y 389,9 tok/s medidos segun la model card, permite ejecutar chat japones restringido a un codigo de caracteres heredado en entornos sin GPU o con memoria muy limitada.

La model card advierte explicitamente de que no cubre programacion, conocimiento especializado, generacion de textos largos ni idiomas extranjeros. Los resultados publicados son coherentes con esa advertencia: cumplimiento del 100 % de formato JIS1/CP932 y 140 caracteres, pero apenas 36,0 % en JCommonsenseQA, 54,0 % en JGLUE JNLI, 33,0 % en JMMLU y 2,3/10 en Japanese MT-Bench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (modelo base `LiquidAI/LFM2.5-350M`), ajuste mediante LoRA |
| Parametros totales | 354.483.968 |
| Parametros activos | No disponible (no se declara como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0; safetensors en punto flotante |
| Idiomas soportados | Japones (ja) |
| Licencia | LFM Open License v1.0 (`license: other`) |
| Formato de pesos | Safetensors (676,1 MB) y GGUF (Q4_K_M 218,7 MB; Q8_0 361,7 MB) |
| Vocabulario | 65.536 tokens |
| Tamano del repositorio | 1,3 GB |
| Pipeline | No disponible |

## Arquitectura y entrenamiento
El modelo se construye sobre `LiquidAI/LFM2.5-350M`, del que hereda la arquitectura LFM2 y el vocabulario de 65.536 tokens; el autor aplica un ajuste de tipo LoRA (la etiqueta y el nombre del repositorio lo indican, aunque la model card no detalla rango, alpha ni hiperparametros). Los datos de entrenamiento son chat japones sintetico generado por `google/gemma-4-31B-it` (Apache 2.0), segun la card. No se publican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica declarada no esta en el propio entrenamiento, sino en las restricciones de salida que se verifican de forma empirica: cumplimiento total del repertorio JIS nivel 1 dentro de CP932 y limite de 140 caracteres por respuesta. La card reporta mediciones bajo un mismo arnes tanto en safetensors como en GGUF Q4_K_M, donde se mantiene el 100 % de cumplimiento de ambas restricciones con 389,9 tok/s.

## Capacidades
- Generacion de texto conversacional en japones cotidiano, con respuestas de hasta 140 caracteres.
- Restriccion verificada al repertorio de caracteres CP932 / JIS nivel 1 (100 % de cumplimiento segun la card).
- Razonamiento conversacional de corto alcance y multi-turno: los ejemplos publicados muestran pares usuario-asistente naturales.
- Comprension de preguntas sencillas en japones, con resultados bajos en tareas de sentido comun, inferencia natural y conocimiento general.
- No soporta tool calling / function calling (no se declara).
- No se declara soporte de agentes ni de razonamiento multi-paso.
- No tiene capacidades de vision ni audio (no se declaran).
- No hay modo de razonamiento extendido ni etiquetas think.

## Casos de uso
- Validacion de conformidad de codificacion CP932 en pipelines japoneses: el modelo demuestra que se puede preparar y servir un chat que nunca emite caracteres fuera de JIS nivel 1, util para sistemas que consumen CP932 sin poder migrar a UTF-8.
- Pruebas de integracion de un backend de inferencia con formato GGUF: con 218,7 MB en Q4_K_M sirve como modelo de humo para verificar carga, plantillas y latencia antes de desplegar modelos mayores del mismo linaje LFM.
- Despliegue en dispositivos sin GPU o con memoria compartida: al ser un PoC de 354 M con cuantizacion a 4 bits, cabe en RAM de telefonos, Raspberry Pi o contenedores muy limitados para chatbots de saludo y respuesta breve.
- Prototipado de interfaz conversacional con limite estricto de ancho: el limite de 140 caracteres encaja en lineas de un solo mensaje en interfaz SMS o en pantallas pequenas.
- Investigacion comparativa sobre modelos tiny: el Implementar un modelo de chat japones restringido a un repertorio de caracteres heredado es un ejercicio valido de distilacion/formato para estudiar como penaliza el rendimiento generalista.
- Verificacion de la licencia heredada: permite estudiar como se propaga la LFM Open License v1.0 desde el base a un ajuste derivado antes de comprometerse con un modelo de LiquidAI.
- Test de velocidad en CPU/endpoint: los 389,9 tok/s reportados en Q4_K_M permiten usar el modelo como referencia de throughput cuando se comprueban servicios de inferencia locales.

## Benchmarks y rendimiento

| Modelo | JIS1/CP932 | <= 140 caracteres | JCommonsenseQA | JGLUE JNLI | JMMLU (extracto) | Japanese MT-Bench |
|---|---|---|---|---|---|---|
| `aofusa/jp-tiny-chat-poc-lfm25-350m-jp-lora` | 100,0 % | 100,0 % | 36,0 % | 54,0 % | 33,0 % | 2,3 / 10 |
| `ref_lfm25_12b_jp` (referencia del autor) | No disponible | No disponible | 77,0 % | 28,0 % | 50,0 % | 4,3 / 10 |
| `ref_gemma4_31b_it` (referencia del autor) | No disponible | No disponible | 97,0 % | 81,0 % | 83,0 % | 8,8 / 10 |

Notas de medicion publicadas por el autor: GGUF Q4_K_M mantiene 100,0 % en JIS1 y en limite de 140 caracteres con 389,9 tok/s; el juez de Japanese MT-Bench es `Gemma4-31B`. El autor describe las mediciones como realizadas con el mismo arnes para los tres modelos.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; por el tamano de los artefactos, el safetensors ocupa 676,1 MB y los GGUF 218,7 MB (Q4_K_M) y 361,7 MB (Q8_0), cantidades que suelen requerir entre 1 y 2 GB de RAM/VRAM en tiempo de ejecucion, pero el autor no lo especifica.
- GPU recomendadas: no disponibles; el modelo es lo bastante pequeno para ejecutarse sin GPU. Encaja en ANY consumer GPU con al menos 1-2 GB libres (RTX 3060, RTX 4090, etc.) y tambien en GPU de datacenter (A100, H100) sobredimensionadas para su tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier tarjeta de consumo actual, y tambien en CPU.
- Opciones de despliegue: llama.cpp/Ollama con los GGUF publicados (Q4_K_M, Q8_0); transformers/safetensors para el formato original; endpoints compatible segun el tag `endpoints_compatible`. No se publican guias para vLLM ni TGI, aunque podrian ser tecnicamente posibles.
- Latencia y throughput: 389,9 tok/s en Q4_K_M segun medicion del autor; no se especifica el hardware usado. Para el formato safetensors no se reporta throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento japones reportado |
|---|---|---|---|---|---|
| `aofusa/jp-tiny-chat-poc-lfm25-350m-jp-lora` | 354,48 M | No disponible | ja | LFM Open License v1.0 | MT-Bench 2,3 / 10; JComQA 36,0 % |
| `LiquidAI/LFM2.5-350M` (base) | ~350 M | No disponible | No disponible | LFM Open License v1.0 | No disponible (es el punto de partida) |
| `ref_lfm25_12b_jp` (referencia del autor) | No disponible (el nombre sugiere ~12B) | No disponible | ja | No disponible | MT-Bench 4,3 / 10; JComQA 77,0 % |
| `google/gemma-4-31B-it` (referencia del autor) | No disponible (el nombre sugiere ~31B) | No disponible | Varios (no detallado) | Apache 2.0 | MT-Bench 8,8 / 10; JComQA 97,0 % |

## Limitaciones y advertencias
- Es un PoC explicito: la propia card declara que no cubre programacion, conocimiento especializado, generacion de textos largos ni idiomas extranjeros.
- Rendimiento general muy bajo: 36,0 % en JCommonsenseQA, 54,0 % en JGLUE JNLI, 33,0 % en JMMLU y 2,3/10 en Japanese MT-Bench.
- Restriccion de repertorio de caracteres impuesta por diseno: no puede emitir kanji fuera de JIS nivel 1 ni caracteres fuera de CP932; nombres propios, terminos tecnicos y prestamos recientes quedaran fuera.
- Limite duro de 140 caracteres por respuesta: cualquier tarea que exija explicaciones largas o listas queda fuera de alcance.
- Sesgo y alucinacion: al entrenar sobre datos sinteticos de un modelo docente, puede arrastrar sesgos del generador; no se analizan en la card. La baja puntuacion en tareas de sentido comun sugiere riesgo alto de alucinacion fuera del dominio de conversacion trivial.
- Longitud de contexto no documentada, por lo que no se puede garantizar el comportamiento en conversaciones con historia larga.
- Licencia LFM Open License v1.0: no es Apache ni MIT; es necesario revisar sus condiciones antes de cualquier uso comercial o redistribucion, especialmente al tratarse de un derivado.
- El tamano del repositorio (1,3 GB) supera la suma de los artefactos documentados, lo que puede deberse a duplicados o artefactos auxiliares no explicados en la card.
- No se declara plantilla de chat ni formato exacto de prompts; la integracion conversacional dependera de replicar la que use el modelo base.
- 0 descargas y 0 likes en el momento de redactar la ficha: no hay evidencia comunitaria de uso en produccion.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/aofusa/jp-tiny-chat-poc-lfm25-350m-jp-lora
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Modelo docente citado (datos sinteticos): https://huggingface.co/google/gemma-4-31B-it
