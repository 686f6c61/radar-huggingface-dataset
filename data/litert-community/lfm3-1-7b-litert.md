# litert-community/LFM3-1.7B-LiteRT

## Resumen

LFM3-1.7B-LiteRT es la conversion al formato LiteRT-LM (`.litertlm`) del modelo de lenguaje LiquidAI/LFM3-1.7B, realizada por la comunidad litert-community mediante las herramientas litert-torch y litert-lm-builder 0.18.1. El objetivo es permitir la inferencia en dispositivo (on-device) sobre GPU y CPU de telefonos y equipos de gama alta, sin depender de la nube, manteniendo un tamano de archivo de entre 1,44 GB y 1,80 GB segun la cuantizacion.

El modelo base es un transformer de 1,73 mil millones de parametros y 24 capas que combina 13 convoluciones cortas con compuerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global. Dispone de un vocabulario de 128.000 tokens y cubre 16 idiomas, entre ellos el castellano. Por defecto razona en un bloque think antes de responder y escribe las llamadas a herramientas en formato XML.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo conversacional de 1,7B en hardware movil con velocidades medidas de 32,42 tokens/s en una Galaxy S26 (GPU, archivo int4 mixto, prefill de 1.024 tokens). Es una conversion cuantizada, no un modelo nuevo, y su licencia LFM1.0 condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 13 convoluciones cortas con compuerta, 5 atenciones de ventana deslizante y 6 atenciones globales (24 capas) |
| Parametros totales | 1,73 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens de vocabulario; cache KV configurable en 2.048 o 4.096 tokens segun archivo |
| Tipos de cuantizacion | int4 mixto (proyecciones gate y up del MLP en int4 por bloques de 32 pesos, resto en int8 por canal) e int8 por canal |
| Idiomas soportados | 16: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | LFM1.0 (other) |
| Formato de pesos | `.litertlm` (LiteRT-LM), con tokenizer.json integrado y plantilla de chat |
| Tamano de archivo | 1,44 GB (int4 mixto) / 1,80 GB (int8) |
| Activaciones | fp16 en GPU (ningun archivo declara tipo de activacion) |
| Muestreo por defecto | top-k 50, temperatura 0,1 (sin penalizacion de repeticion) |
| Prefill | Firmas de 1.024, 256, 64, 16, 4 y 1 tokens |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B emplea una arquitectura hibrida que sustituye la mayoria de las capas de atencion por convoluciones cortas con compuerta: de las 24 capas, 13 son convoluciones, 5 usan atencion de ventana deslizante y 6 mantienen atencion global. Esta mezcla reduce el coste computacional y de memoria frente a un transformer denso equivalente, lo que facilita su despliegue en dispositivos con recursos limitados. El vocabulario de 128.000 tokens y la cobertura de 16 idiomas amplian su aplicabilidad multilingue.

Esta publicacion concreta no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card del modelo original y no se detallan aqui. La innovacion tecnica de esta version es la conversion a LiteRT-LM con cuantizacion mixta: las proyecciones gate y up del MLP se almacenan en int4 con bloques de 32 pesos, mientras que atencion, convoluciones, proyeccion down y la tabla de embedding/salida compartida se mantienen en int8 por canal. El modelo incorpora un canal de pensamiento delimitado por etiquetas think y un formato XML para llamadas a herramientas.

## Capacidades

- Generacion de texto conversacional multi-turno en 16 idiomas, incluido el castellano.
- Modo de razonamiento previo a la respuesta mediante etiquetas think, desactivable con `--thinking false` o `ThinkingConfig(enable_thinking=False)`.
- Llamadas a herramientas (tool calling) en formato XML: el modelo escribe la llamada como texto y la aplicacion la interpreta y devuelve el resultado como mensaje de tipo `tool`.
- Uso como agente local para aplicaciones especializadas, segun la descripcion de Liquid AI.
- Soporte de contexto largo mediante cache KV de 2.048 o 4.096 tokens, recomendandose la variante de 4.096 para razonamientos largos.
- Inferencia en GPU y CPU de dispositivos moviles a traves del runtime LiteRT-LM.
- No se documentan capacidades de vision, audio ni codificacion agentica compleja; la model card original no lo recomienda para programacion agentica ni razonamiento multi-paso complejo.

## Casos de uso

- Asistente conversacional sin conexion en aplicaciones moviles: el modelo cabe en 1,44 GB y decodifica a mas de 30 tokens/s en GPU de gama alta, lo que permite respuestas fluidas sin enviar datos a la nube.
- Agente local con herramientas: integrado en una app Android o iOS, puede invocar funciones como consultar el clima o el calendario escribiendo la llamada en XML y procesando el resultado devuelto por la aplicacion.
- Traduccion y atencion multilingue: con 16 idiomas y vocabulario de 128.000 tokens, sirve para interfaces de asistencia en castellano, frances, aleman, arabe o hindi en el propio dispositivo.
- Procesamiento de documentos con contexto medio: la cache KV de 4.096 tokens permite resumir correos, notas o articulos cortos localmente, con privacidad total.
- Razonamiento ligero con modo think: tareas de clasificacion, extraccion de datos o respuesta a preguntas que se benefician de un paso de razonamiento previo, activable o desactivable segun la latencia requerida.
- Prototipado y evaluacion de modelos en edge: investigadores pueden comparar el comportamiento cuantizado (int4 mixto frente a int8) con el modelo original en float32 usando la metrica de coincidencia del token superior.
- Funciones de accesibilidad y asistencia por voz en dispositivos: al ejecutarse en CPU a mas de 30 tokens/s en una Galaxy S26, es viable en escenarios sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card proporciona mediciones de velocidad y fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Decodificacion GPU Galaxy S26, int4 mixto, cache 2.048 (prefill 1.024 tokens) | 32,42 tokens/s (media de dos ejecuciones) |
| Decodificacion GPU Galaxy S26, int8, cache 2.048 | 28,86 tokens/s |
| Decodificacion GPU Pixel 8a, int4 mixto, cache 4.096 | 15,13 tokens/s |
| Decodificacion GPU Pixel 8a, int4 mixto, cache 2.048 | 12,77 tokens/s |
| Decodificacion CPU Galaxy S26, int4 mixto, cache 2.048 | 35,53 tokens/s |
| Decodificacion CPU Galaxy S26, int8, cache 2.048 | 31,06 tokens/s |
| Coincidencia del token superior con el modelo float32 (GPU Mac, int8) | 95,7 % de 2.682 posiciones |
| Coincidencia del token superior con el modelo float32 (GPU Mac, int4 mixto) | 79,9 % |
| Coincidencia del token superior con el modelo float32 (CPU Mac, int8) | 88,7 % |
| Coincidencia del token superior con el modelo float32 (CPU Mac, int4 mixto) | 77,9 % |

## Requisitos de hardware

- VRAM/RAM estimada: 1,44 GB para los archivos int4 mixtos y 1,80 GB para los int8, mas el espacio de la cache KV y las activaciones en fp16.
- GPU recomendadas: GPU integradas de moviles de gama alta (Galaxy S26, Pixel 8a) mediante el backend GPU de LiteRT-LM; en escritorio, la ruta Metal del runtime en Mac.
- Cabe en GPU de consumo: si, en telefonos de gama alta y en equipos con GPU compatible con LiteRT; no se documentan requisitos para tarjetas de escritorio dedicadas como RTX 4090 o A100.
- Opciones de despliegue: LiteRT-LM 0.18.1 mediante la CLI (`litert-lm run`) o la API de Python (`litert_lm.Engine`), con backend GPU o CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato; Liquid AI publica checkpoints GGUF, MLX, ONNX, FP8 y NVFP4 del modelo base para otros runtimes.
- Latencia y throughput: 32,42 tokens/s en GPU Galaxy S26 y 35,53 tokens/s en su CPU con int4 mixto; 15,13 tokens/s en GPU Pixel 8a con cache de 4.096. La eleccion de cache de 2.048 o 4.096 altera el rendimiento segun el dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-LiteRT (esta ficha) | 1,73B | Cache KV 2.048/4.096; vocab. 128k | `.litertlm` | LFM1.0 | Conversion comunitaria para on-device; int4 mixto e int8 |
| LiquidAI/LFM3-1.7B (original) | 1,73B | No disponible en la informacion | Safetensors (float32/otros) | LFM1.0 | Modelo fuente; referencia de fidelidad en float32 |
| LiquidAI/LFM3-1.7B-GGUF | 1,73B | No disponible en la informacion | GGUF | LFM1.0 | Publicado por Liquid AI para runtimes tipo llama.cpp |
| LiquidAI/LFM3-1.7B-MLX-4bit | 1,73B | No disponible en la informacion | MLX | LFM1.0 | Variante de 4 bits para Apple Silicon |

No se dispone de datos de benchmarks comparativos con otras familias de modelos del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion cuantizada: la fidelidad respecto al modelo original es parcial (coincidencia del token superior del 79,9 % en int4 mixto frente al 95,7 % en int8 sobre GPU Mac), por lo que puede degradar tareas sensibles a la precision.
- La model card original no recomienda el modelo para programacion agentica ni razonamiento multi-paso complejo.
- Riesgo de alucinacion inherente a un modelo de 1,7B; no se documentan mitigaciones especificas en esta conversion.
- Los sesgos conocidos del modelo base no se detallan en la informacion disponible.
- La licencia LFM1.0 es de tipo "other" y condiciona el uso comercial; debe revisarse el archivo LICENSE antes de desplegar en produccion.
- La ventana efectiva de contexto esta limitada por la cache KV elegida (2.048 o 4.096 tokens), muy inferior al vocabulario de 128.000 tokens; para conversaciones largas debe usarse la variante de 4.096.
- En CPU, los archivos int8 mostraron menor fidelidad y fallaron una prueba de rima en las comprobaciones realizadas; se recomienda int4 mixto para CPU.
- El rendimiento depende del dispositivo: la cache de 4.096 es mas rapida en Pixel 8a pero mas lenta en Galaxy S26.
- No se declara tipo de activacion en los archivos; en GPU se ejecutan con activaciones fp16.
- El muestreo por defecto (top-k 50, temperatura 0,1) no incluye penalizacion de repeticion, lo que puede producir repeticiones en generaciones largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM3-1.7B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Checkpoint GGUF: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Checkpoint MLX 4-bit: https://huggingface.co/LiquidAI/LFM3-1.7B-MLX-4bit
- Checkpoint ONNX: https://huggingface.co/LiquidAI/LFM3-1.7B-ONNX
- Checkpoint FP8: https://huggingface.co/LiquidAI/LFM3-1.7B-FP8
- Checkpoint NVFP4: https://huggingface.co/LiquidAI/LFM3-1.7B-NVFP4
- Licencia: https://huggingface.co/litert-community/LFM3-1.7B-LiteRT/blob/main/LICENSE
