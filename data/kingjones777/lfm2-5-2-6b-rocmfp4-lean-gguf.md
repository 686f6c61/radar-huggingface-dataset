# kingjones777/LFM2.5-2.6B-ROCmFP4-LEAN-GGUF

## Resumen

LFM2.5-2.6B-ROCmFP4-LEAN-GGUF es una cuantizacion en formato ROCmFP4 del modelo base LiquidAI/LFM2.5-2.6B, publicada por el usuario kingjones777. Se trata de un checkpoint de 2.697.198.592 parametros (aproximadamente 2,7 mil millones) orientado a generacion de texto y empaquetado en GGUF, con el objetivo de ejecutarse en hardware AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, arquitectura gfx1151) mediante el fork ROCmFPX de llama.cpp.

El modelo destaca por ser la primera compilacion ROCmFP4 publicada de un checkpoint LFM2.5, un formato de tensor en tiempo de ejecucion que solo existe en el fork ROCmFPX. El archivo ocupa 1.559.078.944 bytes (1,45 GiB) y declara una longitud de contexto de 131.072 tokens. La relevancia actual radica en que permite ejecutar un modelo de 2,7B en GPUs integradas de AMD con un rendimiento medido de en torno a 105 tokens por segundo en generacion, algo poco habitual en este tipo de hardware.

La ficha describe tanto el modelo base como la cuantizacion concreta, incluyendo las mediciones de rendimiento publicadas por el autor y las advertencias sobre el uso de decodificacion especulativa DSpark, que en este hardware resulta contraproducente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm2 (familia LFM2 de LiquidAI) |
| Parametros totales | 2.697.198.592 (~2,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | ROCmFP4 (166 tensores), Q5_K (1 tensor, token embedding), F32 (99 tensores) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (licencia "other") |
| Formato de pesos | GGUF (ftype 101, Q4_0_ROCMFP4_LEAN) |
| Tamano del archivo | 1.559.078.944 bytes (1,45 GiB) |
| Numero de tensores | 266 |
| Modelo base | LiquidAI/LFM2.5-2.6B |
| Repositorio | 1,6 GB |

## Arquitectura y entrenamiento

La arquitectura declarada en el archivo GGUF es `lfm2`, correspondiente a la familia LFM2 de LiquidAI. El autor no detalla en la model card el tipo exacto de bloque (transformer, hibrido o SSM), aunque si menciona que el modelo gestiona un estado recurrente, ya que advierte de que la decodificacion especulativa DSpark requiere soporte de rollback del estado recurrente para ser util. El modelo base LFM2.5-2.6B tiene 2,7 mil millones de parametros y un contexto declarado de 131.072 tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, porque la model card de esta cuantizacion no los incluye y no se ha proporcionado la ficha del modelo base. La innovacion tecnica principal de esta publicacion es el formato ROCmFP4, un formato de tensor en tiempo de ejecucion que solo existe en el fork ROCmFPX de llama.cpp y que no puede cargarse con llama.cpp estandar. El autor indica que todos los GGUF publicos previos de este modelo (incluidos los de LiquidAI y unsloth) usan k-quants estandar, y que esta es la primera compilacion ROCmFP4 de un checkpoint LFM2.5.

## Capacidades

- Generacion de texto conversacional en formato chat, con soporte de plantilla de chat.
- Modo de razonamiento ("thinking") activable por peticion mediante `chat_template_kwargs.enable_thinking`, y desactivable por defecto en el comando de ejemplo.
- Soporte de tool calling: el autor reporta 7/8 en llamadas requeridas y 7/8 en llamadas automaticas.
- Contexto largo de hasta 131.072 tokens, con cache de prompt (4815 de 4854 tokens en el segundo turno medido).
- Generacion de codigo, con una medicion especifica de 108,2 tokens por segundo (media de dos prompts de codigo).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente local en portatiles y mini-PC con Ryzen AI Max+ 395: el modelo cabe en 1,45 GiB y se ejecuta con ROCmFPX y Super Roc, lo que permite tener un asistente conversacional sin conexion con contexto de 131.072 tokens y unos 105 tokens por segundo de generacion.
- Generacion de codigo en el editor: con 108,2 tokens por segundo en prompts de codigo y soporte de tool calling, puede integrarse en flujos de autocompletado o refactorizacion local sin depender de la nube.
- Automatizacion de agentes con llamadas a herramientas: el 7/8 de acierto en tool calling (requerido y automatico) lo hace adecuado para agentes que encadenan busquedas, ejecucion de comandos o consultas a APIs en un entorno local.
- Procesamiento de documentos largos: el contexto de 131.072 tokens permite resumir o extraer informacion de contratos, informes o expedientes completos en una sola pasada, con cache de prompt para conversaciones multi-turno sobre el mismo documento.
- Razonamiento con modo thinking bajo demanda: activando `enable_thinking` por peticion, el modelo puede usarse para tareas de analisis o resolucion de problemas donde se requiera una cadena de razonamiento explicita, manteniendolo desactivado en el resto de peticiones para ahorrar latencia.
- Despliegue en entornos con memoria unificada: al usar ROCmFP4 sobre memoria unificada de 125 GB, el modelo puede convivir con otros servicios en la misma maquina, lo que facilita prototipos de investigacion y pruebas de pipelines de IA sin GPU dedicada.
- Evaluacion de cuantizaciones en hardware AMD: el archivo sirve como referencia para comparar el rendimiento de ROCmFP4 frente a k-quants estandar en gfx1151, con mediciones reproducibles de prompt processing (3082,1 tok/s a p1k) y generacion.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), ROCm 7.13.0, 125 GB de memoria unificada, con Super Roc 0.20.1 y una peticion a la vez:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 1 s |
| Prompt processing (p1k) | 3082,1 tok/s |
| Prompt processing (p8k) | 2169,4 tok/s |
| Generacion (p1k) | 105,1 tok/s |
| Generacion (p8k) | 90,1 tok/s |
| Generacion de codigo | 108,2 tok/s (media de 2 prompts) |
| Tool calls (requerido / auto) | 7/8 / 7/8 |
| Cache de prompt, turno 2 | 4815 / 4854 tokens |
| Contexto cargado | 131.072 tokens |
| Drafter | off |

Mediciones adicionales con `llama-cli -ngl 999 -fa on -c 512 -n 64 --temp 0 --seed 1234`: 104,9 tok/s en generacion. Otra prueba de 3 repeticiones a `-c 2048 -n 512` midio 103,1 tok/s sin drafter.

Respecto a la decodificacion especulativa DSpark, el autor reporta que es una perdida neta en este hardware:

| Configuracion | Generacion | Efecto |
|---|---:|---:|
| Sin drafter | 103,1 tok/s | — |
| `--spec-type draft-dspark --spec-draft-n-max 8` | 83,4 tok/s | -19,1% |

La longitud media aceptada fue de 2,58 (bloque de 9). En los tres tamanos de LFM2.5 el resultado fue negativo: -28,4% (1,2B), -19,1% (2,6B) y -38,0% (8B-A1B).

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1,45 GiB para los pesos en ROCmFP4, mas el estado de contexto. En hardware con memoria unificada (Ryzen AI Max+ 395 con 125 GB), el modelo se carga en la memoria compartida.
- GPU objetivo: AMD Radeon 8060S (gfx1151) integrada en Ryzen AI Max+ 395. El autor indica que el formato ROCmFP4 solo existe en el fork ROCmFPX de llama.cpp; llama.cpp estandar no puede cargarlo.
- Cabe en GPU de consumo: si, en GPUs integradas AMD Strix Halo; no se proporcionan datos para GPUs NVIDIA o AMD discretas.
- Opciones de despliegue: Super Roc (motor de inferencia local para Strix Halo), ROCmFPX (fork de llama.cpp), Lemonade (con configuracion de binario ROCm y lista de modelos de Super Roc). No se menciona compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput: generacion de 105,1 tok/s a p1k y 90,1 tok/s a p8k; prompt processing de 3082,1 tok/s a p1k y 2169,4 tok/s a p8k; carga en 1 s.
- Decodificacion especulativa: no usar DSpark en este hardware, con perdidas de entre el 19,1% y el 38,0% segun el tamano del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-2.6B-ROCmFP4-LEAN (esta ficha) | ~2,7B | 131.072 | GGUF ROCmFP4 (solo ROCmFPX) | lfm1.0 | Hugging Face, 80 descargas |
| LiquidAI/LFM2.5-2.6B (original) | ~2,7B | no disponible en esta ficha | safetensors / GGUF k-quant | lfm1.0 | Hugging Face |
| LFM2.5-1.2B | ~1,2B | no disponible | GGUF | lfm1.0 | Hugging Face (mencionado en la comparativa de DSpark) |
| LFM2.5-8B-A1B | ~8B | no disponible | GGUF | lfm1.0 | Hugging Face (mencionado en la comparativa de DSpark) |

No se dispone de datos de rendimiento de calidad para comparar con alternativas de otros fabricantes en la misma categoria de 2-3B.

## Limitaciones y advertencias

- El archivo solo se carga con el fork ROCmFPX de llama.cpp; llama.cpp estandar falla al cargarlo por el formato ROCmFP4.
- La decodificacion especulativa DSpark empeora el rendimiento en este hardware (-19,1% en 2,6B) y ademas presenta divergencia de salida respecto a la generacion greedy del modelo objetivo, por lo que no debe usarse en produccion.
- El autor senala que el soporte de rollback del estado recurrente en llama.cpp no es bit-exacto para LFM2, lo que afecta a cualquier esquema de decodificacion especulativa.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad ni tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; la model card no detalla cobertura linguistica.
- Restricciones de licencia: licencia lfm1.0 (marcada como "other"); deben revisarse los terminos en el enlace de licencia antes de uso comercial.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.
- El modelo base es de 2,7B parametros, por lo que su capacidad de razonamiento complejo es limitada en comparacion con modelos de mayor tamano.
- Las mediciones de rendimiento son de una unica maquina (Ryzen AI Max+ 395, 128 GB) y una peticion a la vez; no hay datos de concurrencia ni de cargas sostenidas.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/LFM2.5-2.6B-ROCmFP4-LEAN-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Licencia: https://huggingface.co/LiquidAI/LFM2.5-2.6B/blob/main/LICENSE
- ROCmFPX (fork de llama.cpp): https://github.com/charlie12345/ROCmFPX
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
