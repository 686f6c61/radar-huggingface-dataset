# mutuol/Qwen4-35B-A3B-EXL3

## Resumen

Qwen4-35B-A3B-EXL3 es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, desarrollado originalmente por el equipo Qwen y cuantizado por el usuario `mutuol`. El modelo base es multimodal: acepta texto e imagen de entrada y genera texto, con soporte adicional de MTP (multi-token prediction) para decodificacion especulativa.

La relevancia de esta ficha radica en que ofrece una via para ejecutar un MoE de 35B en GPUs de consumo de 24 GB de VRAM, algo inviable con pesos en precision completa. El autor publica dos revisiones: `main` (expertos enrutados en 5 bits, 61,7 GiB de descarga, ~23,5 GiB de VRAM pico a 16k de contexto) y `6bit` (expertos en 6 bits, 65,4 GiB, ~27,3 GiB de VRAM pico). La evaluacion de texto frente al modelo sin cuantizar reporta -1,0 puntos porcentuales para `main` y +0,2 pp para `6bit`.

La libreria de inferencia es ExLlamaV3, por lo que no es un checkpoint generico de `transformers`: requiere el runtime especifico de ExLlamaV3 y su formato de prompt `qwen4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), multimodal (texto + imagen), con MTP |
| Parametros totales | 35B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo base; recuento no verificado) |
| Longitud de contexto | No disponible en la model card; los ejemplos usan `-cs 16384` y el autor reporta VRAM pico a 16k y 32k |
| Tipos de cuantizacion | EXL3 mixed-precision: expertos enrutados en 5 bits (`main`) o 6 bits (`6bit`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3 de ExLlamaV3) |
| Tamano del repositorio | 108,9 GB |
| Descarga por revision | 61,7 GiB (`main`) / 65,4 GiB (`6bit`) |
| Libreria | exllamav3 |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con 35B de parametros totales y 3B activos, segun la nomenclatura del checkpoint. Esta ficha cubre la version cuantizada, no el entrenamiento original: no se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La cuantizacion aplica precision mixta con el formato EXL3 de ExLlamaV3: los expertos enrutados se almacenan en 5 o 6 bits, mientras que el resto de componentes mantiene mayor precision. La model card menciona explicitamente soporte de texto, vision y MTP (multi-token prediction), que se activa con el flag `-mtp` para decodificacion especulativa y puede producir salidas distintas a las de la decodificacion estandar. Tambien incluye una tabla de n-gramas (`ngram_embedding.safetensors`, 38,1 GiB) que puede mantenerse en SSD o cargarse en RAM del sistema con `-ngr`.

## Capacidades

- Generacion de texto conversacional con formato de prompt `qwen4` (etiquetas `im_start`/`im_end`).
- Razonamiento opcional mediante modo thinking, activable con `-think`; el prompt de ejemplo desactiva el razonamiento con "Reasoning effort is set to off" y etiquetas think vacias.
- Comprension de imagenes: el componente `vision` genera embeddings de imagen que se insertan en el prompt como alias de texto.
- Decodificacion especulativa mediante MTP (`-mtp`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponibles en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en GPU de 24 GB: con la revision `main` el modelo cabe en tarjetas como la RTX 4090 a 16k de contexto (~23,5 GiB de VRAM pico), lo que permite desplegar un asistente multimodal sin depender de la nube.
- Analisis de imagenes con descripcion y preguntas: el componente `vision` permite extraer embeddings de una imagen y responder preguntas sobre ella en el mismo flujo de chat, util para catalogacion o accesibilidad.
- Razonamiento con modo thinking en tareas de analisis: activando `-think` el modelo genera cadenas de razonamiento antes de la respuesta, adecuado para problemas que requieren pasos intermedios.
- Inferencia de alto rendimiento con decodificacion especulativa: el flag `-mtp` acelera la generacion en escenarios de produccion donde la latencia importa, asumiendo que las salidas pueden diferir de la decodificacion estandar.
- Evaluacion comparativa de cuantizaciones: las dos revisiones (`main` 5-bit y `6bit` 6-bit) permiten medir el impacto de la precision en calidad (-1,0 pp vs +0,2 pp) y en VRAM (23,5 vs 27,3 GiB) antes de fijar una configuracion de produccion.
- Despliegue en entornos con RAM de sistema abundante: cargando la tabla de n-gramas con `-ngr` se reduce la presion sobre el almacenamiento SSD y se acelera la carga del modelo.

## Benchmarks y rendimiento

La model card solo reporta una metrica agregada de evaluacion de texto frente al modelo sin cuantizar:

| Revision | Evaluacion de texto vs. sin cuantizar | VRAM pico 16k | VRAM pico 32k | Descarga |
|---|---|---|---|---|
| `main` (5-bit) | -1,0 pp | 23,5 GiB | 23,9 GiB | 61,7 GiB |
| `6bit` (6-bit) | +0,2 pp | 27,3 GiB | 27,7 GiB | 65,4 GiB |

No se han publicado resultados de benchmarks individuales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~23,5 GiB a 16k de contexto y ~23,9 GiB a 32k para `main`; ~27,3 GiB y ~27,7 GiB respectivamente para `6bit`, segun la model card.
- GPU recomendadas: el autor indica que `main` esta pensado para tarjetas de 24 GB (por ejemplo RTX 4090); `6bit` requiere mas de 24 GB. No se especifican recomendaciones para A100, H100 u otras GPUs de datacenter.
- Cabe en GPU de consumo: si, la revision `main` en tarjetas de 24 GB.
- Almacenamiento: la descarga es de 61,7 GiB (`main`) o 65,4 GiB (`6bit`); la tabla de n-gramas `ngram_embedding.safetensors` ocupa 38,1 GiB y debe residir en SSD o cargarse en RAM con `-ngr`.
- Opciones de despliegue: ExLlamaV3 (libreria nativa del checkpoint), con los ejemplos `examples/chat.py` y la API Python `Model`/`Cache`/`Generator`/`Tokenizer`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. Se menciona que `-mtp` activa decodificacion especulativa, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3 `main` | 35B totales / 3B activos | No disponible (ejemplos a 16k) | EXL3 5-bit | Apache 2.0 | Hugging Face, runtime ExLlamaV3 |
| Qwen4-35B-A3B-EXL3 `6bit` | 35B totales / 3B activos | No disponible (ejemplos a 16k) | EXL3 6-bit | Apache 2.0 | Hugging Face, runtime ExLlamaV3 |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Sin cuantizar | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad: -1,0 pp en evaluacion de texto para `main` y +0,2 pp para `6bit` frente al modelo sin cuantizar. La metrica es agregada y no detalla por tarea.
- El recuento de parametros no esta verificado; no deben inferirse tamanos de pesos ni VRAM a partir del nombre del checkpoint.
- La decodificacion con MTP (`-mtp`) puede producir salidas distintas a las de la decodificacion estandar, segun advierte la model card.
- Dependencia fuerte de ExLlamaV3: el checkpoint no es directamente consumible por `transformers`, vLLM, llama.cpp ni Ollama.
- Requiere almacenamiento considerable (61,7-65,4 GiB de descarga mas 38,1 GiB de tabla de n-gramas) y, si no se usa `-ngr`, un SSD para la tabla.
- Idiomas soportados, sesgos conocidos y riesgo de alucinacion no estan documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- El modo thinking y el razonamiento estan controlados por el prompt y el flag `-think`; el ejemplo desactiva el razonamiento explicitamente.

## Enlaces

- Hugging Face: https://huggingface.co/mutuol/Qwen4-35B-A3B-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
