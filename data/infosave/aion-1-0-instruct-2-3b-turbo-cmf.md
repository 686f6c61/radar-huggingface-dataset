# infosave/Aion-1.0-Instruct-2.3B-Turbo-cmf

## Resumen

Aion-1.0-Instruct-2.3B-Turbo-cmf es una cuantizacion a 4 bits del modelo instructivo Aion-1.0-Instruct-2.3B de Microsoft, empaquetada en el formato CMF (Cortiq Model Format) para su uso en `cortiq`, un motor de inferencia escrito en Rust sin Python ni frameworks de aprendizaje automatico. El modelo base tiene 2.3B de parametros y esta orientado a generacion de texto en contexto largo, con soporte para ocho idiomas (ingles, aleman, espanol, portugues, italiano, frances, chino y japones).

La variante "Turbo" introduce una gestion de memoria de atencion de tamano fijo: a partir de 8.192 tokens de prompt, las capas que atienden sobre toda la secuencia pliegan el contexto lejano en 32 puntos de referencia (landmarks) por cabeza, manteniendo exactas las primeras 4 filas y las ultimas 1.800. Segun el autor, esto permite mantener un consumo de VRAM estable (unos 3,5 GB en una NVIDIA L4) y una velocidad de decodificacion sostenida (80-90 tok/s) aunque el prompt crezca hasta 30.000 tokens.

El modelo es relevante para despliegues de bajo consumo de VRAM y contextos largos en hardware modesto (L4, MacBook Air M4), y se distribuye bajo licencia MIT. La ficha se centra en la variante cuantizada; los datos de arquitectura y entrenamiento del modelo base no estan detallados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base: microsoft/Aion-1.0-Instruct-2.3B); 28 capas segun la model card |
| Parametros totales | 2.3B (modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Contexto largo; evaluado hasta 30.000 tokens. Ventana de atencion exacta de 2.048 tokens en 21 de las 28 capas; atencion completa en las otras 7, con modo de campo lejano fijo a partir de 8.192 tokens |
| Tipos de cuantizacion | Q4TP (4 bits) en formato CMF |
| Idiomas soportados | en, de, es, pt, it, fr, zh, ja |
| Licencia | MIT |
| Formato de pesos | CMF (Cortiq Model Format); modelo base en safetensors (no especificado en la informacion) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 2.3B de parametros con 28 capas. La model card de la variante cuantizada indica que 21 de las 28 capas atienden sobre una ventana de 2.048 tokens y retienen solo esas filas en la tarjeta grafica; las 7 restantes atienden sobre todo el prompt. En la variante Turbo, cuando el prompt alcanza 8.192 tokens, esas 7 capas conservan las primeras 4 filas y las ultimas 1.800 de forma exacta y pliegan el resto en 32 landmarks por cabeza, formando un campo lejano de tamano fijo. Adicionalmente, se puntuan las filas por su relevancia (distancia de la clave al span de los landmarks y norma del valor) y se mantienen exactas las 248 mejores. El autor cita la solicitud de patente No. 19/738,763.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La cuantizacion Q4TP y el formato CMF son aportaciones del autor de la ficha (infosave) y no del desarrollador original del modelo base.

## Capacidades

- Generacion de texto en ocho idiomas: ingles, aleman, espanol, portugues, italiano, frances, chino y japones.
- Procesamiento de contexto largo: manejo de prompts de hasta 30.000 tokens con memoria de atencion acotada en modo Turbo.
- Soporte de tool calling y function calling mediante la API compatible con OpenAI de `cortiq` (campo `tools` y respuesta en `message.tool_calls`).
- Modo instructivo: el modelo base es de tipo Instruct, orientado a seguir instrucciones.
- Recuperacion de hechos plantados en textos largos: la model card reporta 12/12 aciertos en prompts de unos 13.000 tokens y 12/12 a unos 27.000 tokens en CUDA (comparado con 12/12 y 11/12 en Transformers bf16).
- Inferencia en CUDA, Vulkan, DX12 y Metal segun el backend de `cortiq`.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Analisis de documentos extensos: resumen de informes o articulos de hasta 30.000 tokens manteniendo un consumo de VRAM de unos 3,5 GB en una L4, gracias al modo de campo lejano fijo de la variante Turbo.
- Recuperacion de informacion en textos largos: localizacion de datos concretos (por ejemplo, hechos plantados en articulos de Wikipedia) con 12/12 aciertos reportados en CUDA a longitudes de 13.000 y 27.000 tokens.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto amplio servidas a traves de la API HTTP compatible con OpenAI de `cortiq serve`, con soporte de streaming.
- Asistentes con uso de herramientas: integracion en flujos con function calling mediante el campo `tools` de la API, adecuado para agentes que consultan APIs externas.
- Despliegue en portatiles: ejecucion local en MacBook Air M4 con Metal (16.384 tokens en 0,83 GB de claves y valores, 44,7 tok/s de decodificacion segun la model card).
- Procesamiento por lotes en GPU de gama media: generacion de texto con `cortiq run` en NVIDIA L4 (24 GB) con velocidades de 89-90 tok/s en CUDA y 80-90 tok/s en Vulkan.
- Aplicaciones multilingues: generacion y traduccion de contenido en los ocho idiomas declarados, con licencia MIT que permite uso comercial.

## Benchmarks y rendimiento

Rendimiento medido por el autor con `cortiq bench --core` (cortiq 0.9.9, 64 tokens generados tras el prompt) en NVIDIA L4 (24 GB):

| Prompt (tokens) | Primer token, s (Turbo) | Decodificacion, tok/s (Turbo) | Memoria pico, GB (Turbo) | Decodificacion estandar, tok/s | Memoria pico estandar, GB |
|---:|---:|---:|---:|---:|---:|
| 2.048 | 0,39 | 117,3 | 2,2 | 116,9 | 2,2 |
| 4.096 | 0,80 | 112,6 | 2,3 | 112,4 | 2,3 |
| 8.192 | 2,80 | 90,7 | 2,6 | 106,3 | 2,5 |
| 12.288 | 4,44 | 90,0 | 2,8 | 100,1 | 2,7 |
| 16.384 | 6,30 | 89,9 | 3,0 | 95,7 | 2,9 |
| 24.576 | 10,2 | 89,7 | 3,4 | 86,3 | 3,3 |
| 30.000 | 13,2 | 89,0 | 3,6 | 79,7 | 3,5 |

Con `CMF_O1_WHOLE=0` en CUDA, un prompt de 30.000 tokens ocupa 2,8 GB y decodifica a 112,4 tok/s (primer token en 11,5 s). En Vulkan sobre la misma L4, la model card indica 3,5 GB a 30.000 tokens, 80,3-80,6 tok/s frente a 52,6 del archivo estandar, y primer token en 21,0 s frente a 27,3 s. En MacBook Air M4 con Metal, 16.384 tokens ocupan 0,83 GB de claves y valores frente a 1,62 GB, con 44,7 tok/s frente a 42,2.

Resultados de recuperacion de hechos en texto largo: CUDA 12/12 a unos 13.000 tokens y 12/12 a unos 27.000; Transformers bf16 12/12 y 11/12; lectura de memoria fija en Vulkan 9/12 y 7/12.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 2,2 GB con prompts de 2.048 tokens y 3,6 GB a 30.000 tokens en CUDA (NVIDIA L4); 3,5 GB a 30.000 tokens en Vulkan; 2,8 GB con `CMF_O1_WHOLE=0` en CUDA.
- GPU recomendadas: NVIDIA L4 (24 GB) es la plataforma de referencia; el modelo cabe con holgura en GPUs consumer con 4-8 GB de VRAM, aunque no se publican mediciones en esas tarjetas.
- Compatibilidad con GPU consumer: si, segun el consumo medido (2,2-3,6 GB) es compatible con tarjetas de 4 GB o mas; en MacBook Air M4 con Metal el uso de claves y valores es de 0,83 GB a 16.384 tokens.
- Opciones de despliegue: `cortiq-cli` (Rust), con `cortiq run` y `cortiq serve` (API HTTP compatible con OpenAI); backends CUDA, Vulkan, DX12 y Metal. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: primer token de 0,39 s (2.048 tokens) a 13,2 s (30.000 tokens) en CUDA; decodificacion de 89,0 a 117,3 tok/s en CUDA; 80,3-80,6 tok/s en Vulkan; 44,7 tok/s en MacBook Air M4.
- Tamano del repositorio: 1,4 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aion-1.0-Instruct-2.3B-Turbo-cmf | 2.3B | hasta 30.000 tokens evaluados | Q4TP (CMF) | MIT | Hugging Face (infosave) |
| Aion-1.0-Instruct-2.3B-q4tp.cmf (estandar) | 2.3B | hasta 30.000 tokens evaluados | Q4TP (CMF) | MIT | Hugging Face (infosave) |
| microsoft/Aion-1.0-Instruct-2.3B (base, bf16) | 2.3B | no disponible | bf16 | no disponible | Hugging Face (microsoft) |

La diferencia principal entre la variante Turbo y el archivo estandar es la memoria de atencion acotada a partir de 8.192 tokens: en CUDA la decodificacion se mantiene en 89-90 tok/s frente a la caida progresiva del estandar (106,3 a 79,7 tok/s), a costa de un primer token mas lento (13,2 s frente a 9,92 s a 30.000 tokens). No se dispone de datos comparativos con otros modelos de 2-3B de parametros en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion de recuperacion de hechos en modo de memoria fija sobre Vulkan muestra una caida de precision (9/12 a 13.000 tokens y 7/12 a 27.000), inferior a CUDA (12/12).
- El modo Turbo aproxima la atencion de contexto lejano mediante landmarks; aunque retiene 248 filas exactas, puede perder informacion en prompts muy largos, como reconoce el propio autor ("A far field alone loses a password").
- En CUDA, el modo por defecto lee el prompt completo y la memoria crece como en el archivo estandar; para obtener el ahorro de memoria es necesario activar `CMF_O1_WHOLE=0`.
- El servidor `cortiq serve` no verifica clave de API; debe restringirse a `--host 127.0.0.1` o protegerse externamente.
- No se documentan sesgos conocidos ni tasas de alucinacion del modelo base en la informacion disponible.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base de Microsoft.
- El modelo depende de `cortiq` 0.9.10 o posterior; no hay soporte documentado para motores de inferencia convencionales.
- El modelo base tiene 2.3B de parametros, por lo que su capacidad de razonamiento complejo y codigo es limitada en comparacion con modelos de mayor tamano.

## Enlaces

- Hugging Face (variante Turbo): https://huggingface.co/infosave/Aion-1.0-Instruct-2.3B-Turbo-cmf
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Archivo estandar: https://huggingface.co/infosave/Aion-1.0-Instruct-2.3B-cmf
- Repositorio CMF: https://github.com/infosave2007/cmf
- Releases de cortiq: https://github.com/infosave2007/cmf/releases
- Perfil del autor: https://huggingface.co/infosave
- Crate cortiq-core: https://crates.io/crates/cortiq-core
