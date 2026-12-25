# micklee17/t5gemma-2-270m-hk-cantonese

## Resumen

t5gemma-2-270m-hk-cantonese es un modelo de traduccion y reescritura de texto, de arquitectura encoder-decoder T5Gemma-2, desarrollado por el usuario micklee17 a partir del checkpoint google/t5gemma-2-270m-270m. Su tarea concreta es convertir chino escrito estandar (simplificado o tradicional) en cantonés coloquial de Hong Kong en chino tradicional, un caso de uso muy especifico que no cubren bien los modelos multilingues generalistas.

El modelo parte de un T5Gemma-2 de 270M con torre de vision, a la que se ha eliminado el modulo visual para dejar un checkpoint solo de texto de 212,2 millones de parametros unicos. Ademas, aplica una poda de vocabulario BPE sin perdida, que reduce el vocabulario de 262.144 a 18.048 tokens manteniendo paridad BF16 en el conjunto eval_mini. Se distribuye en BF16 (safetensors) y en ONNX cuantizado a INT4 con operadores MatMulNBits y Gather QUInt8, pensado para inferencia en CPU.

Su relevancia practica es la eficiencia: con unos 153 MB en ONNX INT4 y latencias de decenas de milisegundos por frase en CPU, permite integrar reescritura a cantonés de Hong Kong en aplicaciones locales, moviles o de bajo coste, sin depender de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma2ForConditionalGeneration (encoder-decoder transformer), 18 capas de encoder y 18 de decoder, hidden_size 640, 4 cabezas de atencion, 1 cabeza KV, head_dim 256, sliding_window 512; torre de vision eliminada |
| Parametros totales | 212,2 M (parametros unicos solo de texto; 368,4 M antes de la poda de vocabulario) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; ventana deslizante de 512 tokens y max_src_tokens=64 recomendado para frases cortas |
| Tipos de cuantizacion | BF16 (safetensors) e INT4 MatMulNBits + QUInt8 Gather (ONNX) |
| Idiomas soportados | zh (chino estandar escrito) y yue (cantonés de Hong Kong, chino tradicional) |
| Licencia | Gemma Terms of Use (license: gemma) |
| Formato de pesos | safetensors (BF16) y ONNX (INT4/QUInt8) |

## Arquitectura y entrenamiento

El modelo es un T5Gemma-2 de 270M con arquitectura encoder-decoder de 18 capas en cada lado, dimension oculta de 640, 4 cabezas de atencion con atencion de valores compartida (num_key_value_heads=1), head_dim de 256 y ventana deslizante de 512. El checkpoint original incluia torre de vision y proyector multimodal; en esta version ambos submodulos se han eliminado, de modo que el modelo es exclusivamente de texto.

La innovacion principal es la poda de vocabulario BPE sin perdida: el vocabulario Gemma de 262.144 tokens se reduce a 18.048 tokens conservando 10.348 merges y el fallback de bytes UTF-8, con paridad BF16 de 65/65 en eval_mini. Esto reduce los parametros unicos de 368,4 M a 212,2 M y el peso en disco a 404,8 MB en BF16. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; el ajuste se orienta a reescritura de chino estandar a cantonés coloquial de Hong Kong.

## Capacidades

- Reescritura y traduccion de chino escrito estandar (simplificado o tradicional) a cantonés coloquial de Hong Kong en chino tradicional.
- Generacion seq2seq de texto corto, orientada a frases cotidianas (restauracion, transporte, compras, viajes).
- Preservacion de entidades y de negaciones en el texto de salida, segun las metricas de evaluacion del autor.
- Eliminacion de fuga de caracteres simplificados en la salida (metrica Simplified Leak = 0 en los conjuntos evaluados).
- Inferencia en CPU mediante ONNX Runtime con cuantizacion INT4 y soporte de WebGPU via onnxruntime-web.
- No dispone de soporte de vision (torre eliminada), ni de tool calling, ni de modo de razonamiento con etiquetas think; no se documentan capacidades de agentes.

## Casos de uso

- Localizacion de interfaces y avisos para usuarios de Hong Kong: el modelo reescribe microcopys en chino estandar a cantonés coloquial en formato tradicional, con latencias de 55,85 ms P50 en CPU con 4 hilos, adecuado para sustitucion en linea en aplicaciones moviles.
- Asistentes conversacionales de atencion al cliente en comercio local: permite adaptar respuestas generadas en chino estandar a un registro cantonés natural antes de mostrarlas, manteniendo entidades como nombres de producto o importes.
- Subtitulado y doblaje de contenido breve: reescritura de dialogos cortos de video o redes sociales a cantonés de Hong Kong, con max_src_tokens=64 y decodificacion greedy para resultados deterministas.
- Traduccion de menus, carteles y fichas de producto en comercio y restauracion: el modelo esta disenado para frases diarias de restauracion y compras, y su tamano de 153 MB en ONNX permite ejecutarlo en dispositivos de bajo coste.
- Integracion en pipelines de datos para normalizacion linguistica: conversion por lotes de corpus en chino estandar a variante cantonesa de Hong Kong, con la opcion de pipeline hibrido que eleva la tasa aceptable de 86,0% a 94,0% en eval_mini.
- Aplicaciones offline en kioscos o terminales de transporte: al ejecutarse en CPU con ONNX Runtime, funciona sin GPU y sin conexion, con P95 de 76,24 ms por frase en 4 hilos.
- Prototipado de sistemas de texto a voz en cantonés: la evaluacion incluye una metrica de fallos G2P (0-1 fallos), lo que indica que la salida es apta como entrada para sintesis de voz.

## Benchmarks y rendimiento

Evaluacion del autor sobre la version INT4 ONNX:

| Conjunto | Modo | Aceptable ↑ | Preservacion de negaciones ↑ | chrF++ ↑ | Fuga de simplificado ↓ | Fallos G2P ↓ |
|---|---|---|---|---|---|---|
| eval_mini (65) | Solo modelo | 86,0% | 100,0% | 70,90 | 0 | 0 |
| eval_mini (65) | Pipeline hibrido | 94,0% | 100,0% | 75,77 | 0 | 0 |
| test_1000 (1.000) | Solo modelo | 71,88% | 96,0% | 63,62 | 0 | 1 |
| test_1000 (1.000) | Pipeline hibrido | 72,38% | 99,0% | 63,57 | 0 | 0 |

Latencia en CPU con onnxruntime e INT4 sobre eval_mini: con 4 hilos, TTFT P50 de 15,27 ms, tiempo total P50 de 55,85 ms y P95 de 76,24 ms; con 1 hilo, tiempo total P50 de 71,89 ms.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU. En BF16 el checkpoint ocupa 404,8 MB; en ONNX INT4, el encoder ocupa 75,0 MB y el decoder 78,3 MB (unos 153 MB en total), mas el tokenizador de 0,48 MB.
- GPU recomendadas: no se especifican; el modelo esta optimizado para CPU con ONNX Runtime >= 1.18 (operador com.microsoft.MatMulNBits) o onnxruntime-web con WebGPU. En GPU convencional puede ejecutarse la variante Transformers en BF16 con attn_implementation="eager".
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU; el consumo de memoria es inferior a 1 GB en todas las configuraciones descritas.
- Opciones de despliegue: Transformers (BF16, safetensors) y ONNX Runtime (INT4/QUInt8). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: P50 de 55,85 ms y P95 de 76,24 ms por frase con 4 hilos en CPU (INT4); TTFT P50 de 15,27 ms; 71,89 ms P50 con 1 hilo. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| t5gemma-2-270m-hk-cantonese | 212,2 M (solo texto, vocabulario podado) | Ventana deslizante 512; max_src_tokens=64 recomendado | Reescritura zh -> cantonés de Hong Kong | Gemma Terms of Use | Hugging Face (safetensors + ONNX INT4) |
| google/t5gemma-2-270m-270m (modelo base) | 368,4 M (incluye vision) | No disponible | Modelo base multimodal T5Gemma-2 | Gemma Terms of Use | Hugging Face |
| jordimas/t5gemma-2-270m-270m | No disponible | No disponible | Variante del base citada por el autor | Gemma Terms of Use | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de calidad.

## Limitaciones y advertencias

- Disenado para frases cortas de la vida diaria (restauracion, transporte, compras, viajes) con max_src_tokens=64; no esta pensado para documentos largos ni textos tecnicos.
- Funciona mejor con entrada en chino tradicional; con chino simplificado conviene aplicar una normalizacion simplificado-a-tradicional segura para Hong Kong antes de la inferencia, para preservar entidades.
- Modos de fallo conocidos: omision ocasional de caracteres en nombres propios poco frecuentes y formulaciones poco naturales en clausulas anidadas.
- Tasa de aceptacion del 71,88% en test_1000 (solo modelo), lo que implica que cerca de una de cada cuatro salidas requiere revision o el pipeline hibrido.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser un modelo seq2seq pequeno, las reescrituras pueden alterar matices.
- La licencia Gemma Terms of Use impone condiciones de uso comercial y de redistribucion que deben revisarse antes de desplegar en produccion.
- El checkpoint no incluye torre de vision: hay que anular manualmente vision_tower y multi_modal_projector al cargarlo con Transformers, como indica el autor.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta; no cuenta con validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/micklee17/t5gemma-2-270m-hk-cantonese
- Modelo base: https://huggingface.co/google/t5gemma-2-270m-270m
- Variante citada por el autor: https://huggingface.co/jordimas/t5gemma-2-270m-270m
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
