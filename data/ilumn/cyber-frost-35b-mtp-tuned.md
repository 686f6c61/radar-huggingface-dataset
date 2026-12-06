# ilumn/Cyber-Frost-35B-MTP-Tuned

## Resumen

Cyber-Frost-35B-MTP-Tuned es un modulo draft (MTP, multi-token prediction) reentrenado para el modelo Blackfrost-AI/Cyber-Frost-35B, un fine-tune del Qwen4-35B-A3B. No es un modelo independiente: son 31 tensores (1,6 GiB) que sustituyen los tensores `mtp.*` de una descarga de Cyber-Frost-35B y aceleran la generacion bajo decodificacion especulativa nativa de vLLM sin alterar la distribucion de salida del modelo principal. Lo desarrolla el usuario ilumn y se publica bajo licencia Apache 2.0.

El problema que resuelve es concreto: Cyber-Frost modifico el modelo principal pero conservo el modulo draft original de Qwen4-35B-A3B, por lo que sus propuestas se aceptaban con menos frecuencia que en el modelo stock. Este modulo se reentrena por autodestilacion contra la propia salida de Cyber-Frost, elevando los drafts aceptados por paso de 1,45 a 1,94 en turnos de agente de codigo y de 1,08 a 1,38 en respuestas largas de chat.

La relevancia es practica para despliegues de inferencia: con el mismo hardware y la misma configuracion de servidor, el throughput medido pasa de 279 a 306 tok/s en prompts de 1.200 tokens y de 288 a 367 tok/s sobre un contexto de 24k tokens. El modelo base es un MoE de 35B parametros totales con 3B activos (segun la nomenclatura A3B), aunque la model card no detalla la arquitectura completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modulo draft MTP (multi-token prediction) de una capa sobre el modelo base Qwen4-35B-A3B (MoE) |
| Parametros totales | 31 tensores, 1,6 GiB (modulo draft); modelo base 35B |
| Parametros activos | 3B en el modelo base (nomenclatura A3B); no disponible para el modulo |
| Longitud de contexto | no disponible (el modelo base soporta al menos 24k tokens segun las pruebas) |
| Tipos de cuantizacion | BF16, FP8 y NVFP4 en las builds del modelo base; el modulo se distribuye en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (31 tensores BF16 que reemplazan los `mtp.*`) |

## Arquitectura y entrenamiento

El modulo es una capa adicional de prediccion multi-token (MTP) que propone los siguientes tokens candidatos, los cuales el modelo principal verifica antes de aceptarlos. En la decodificacion especulativa de vLLM cada token propuesto se valida contra la distribucion de muestreo del modelo principal, de modo que un mejor draft solo incrementa la tasa de aceptacion por paso, no modifica la salida final. El modulo se entreno como una cadena de tres pasos de draft, que es como lo ejecuta el servidor; uno o dos tokens de draft tambien funcionan y mas de tres no se ha probado.

El entrenamiento fue por autodestilacion: el modulo aprende a predecir lo que el propio modelo principal generaria a continuacion. El corpus consta de unos 2,6 millones de tokens escritos por Cyber-Frost-35B-FP8 con su muestreo por defecto: aproximadamente 830 sesiones multi-turno de agente de codigo con tool calls sobre 61 arboles de codigo fuente pequenos (mayoritariamente paquetes Python de codigo abierto), unas 760 respuestas largas de chat y un conjunto piloto de 170 secuencias. Las tool calls se respondieron con sustitutos de solo lectura y no se ejecuto nada de lo que escribio el modelo. Las secuencias se reprodujeron a traves del servidor para obtener las etiquetas de destino.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa MTP en vLLM; no genera contenido por si mismo.
- Incremento de la tasa de aceptacion de drafts: de 1,45 a 1,94 drafts aceptados por paso (de 3) en turnos de agente de codigo.
- Mejora de throughput en respuestas largas de chat: de 1,08 a 1,38 drafts aceptados por paso.
- Mayor aceptacion en la segunda y tercera posicion de draft (0,47 y 0,18 pasan a 0,64 y 0,51 en turnos de codigo).
- Compatibilidad con las builds BF16, FP8 y NVFP4 del modelo base (solo FP8 medida).
- No altera las respuestas del modelo: la distribucion de salida se mantiene la del modelo principal.
- No soporta tool calling, agentes ni capacidades multilingues por si mismo; hereda las del modelo base Cyber-Frost-35B.

## Casos de uso

- Servicio de agente de codigo en produccion: al desplegar Cyber-Frost-35B con vLLM y `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`, el modulo eleva los drafts aceptados de 1,45 a 1,94 por paso, lo que se traduce en unos 400 tok/s frente a 333 tok/s en turnos de agente de codigo sobre dos RTX 5090.
- Chat de contexto largo: en respuestas sobre un contexto de 24k tokens el throughput sube de 288 a 367 tok/s, adecuado para asistentes que mantienen conversaciones extensas con historial.
- Generacion de codigo por lotes: con temperatura 0 el rendimiento pasa de 296 a 326 tok/s, util en pipelines de generacion masiva donde prima el throughput.
- Despliegue en infraestructura existente: el modulo se instala sobre una copia del modelo base sin tocar los pesos principales, por lo que se puede revertir sirviendo el directorio original.
- Reduccion de coste por token: al aumentar la aceptacion de drafts sin cambiar el hardware ni la configuracion del servidor, se reduce el tiempo de decodificacion por token generado.
- Evaluacion comparativa de decodificacion especulativa: los contadores `vllm:spec_decode_*` en `/metrics` permiten medir la tasa de aceptacion en produccion y comparar modulos draft.

## Benchmarks y rendimiento

Medido el 2026-12-05 con `vllm/vllm-openai:qwen4`, Cyber-Frost-35B-FP8 en dos RTX 5090 (tensor parallel 2), tres tokens de draft, una peticion a la vez y muestreo por defecto (temperatura 1,0, top-p 0,95, top-k 20) salvo donde se indica.

| Metrica | Modulo publicado | Este modulo |
|---|---|---|
| Turnos de agente de codigo: drafts aceptados por paso (de 3) | 1,45 | 1,94 |
| Respuestas largas de chat: drafts aceptados por paso (de 3) | 1,08 | 1,38 |
| Prompts de relato, codigo y razonamiento, 1.200 tokens | 279 tok/s | 306 tok/s |
| Igual a temperatura 0 | 296 tok/s | 326 tok/s |
| Respuestas sobre contexto de 24k tokens | 288 tok/s | 367 tok/s |

Aceptacion por posicion de draft en turnos de agente de codigo: de 0,80 / 0,47 / 0,18 a 0,79 / 0,64 / 0,51. Un paso de decodificacion tardo 7,35 ms con cualquiera de los dos modulos, por lo que los tokens por segundo son (1 + drafts aceptados por paso) / tiempo de paso, aproximadamente 333 a 400 tok/s en turnos de agente de codigo. Los tokens por segundo dependen del hardware; las cifras de aceptacion deberian mantenerse.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma desglosada; el modelo base de 35B en FP8 se sirvio en dos RTX 5090 con `--gpu-memory-utilization 0.85`.
- GPU recomendadas: dos RTX 5090 para la configuracion medida (tensor parallel 2); no se han publicado mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, en la configuracion medida de dos RTX 5090 para la build FP8.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` y `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`; requiere `--trust-remote-code`, `--tokenizer-mode qwen4`, `--enable-prefix-caching`, `--enable-auto-tool-choice`, `--tool-call-parser qwen4` y `--reasoning-parser qwen4`.
- Latencia y throughput: paso de decodificacion de 7,35 ms; entre 279 y 367 tok/s segun el escenario con este modulo, frente a 279-296 tok/s con el modulo publicado.
- Espacio en disco: unos 9 GB adicionales para la copia con el modulo instalado (el script usa hard links para el resto de ficheros).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Cyber-Frost-35B-MTP-Tuned | Modulo draft MTP | 31 tensores (1,6 GiB) | no disponible | 1,94 drafts aceptados/paso en codigo; 306-367 tok/s | Apache 2.0 | Hugging Face |
| Modulo MTP publicado de Cyber-Frost-35B | Modulo draft MTP | 31 tensores | no disponible | 1,45 drafts aceptados/paso en codigo; 279-288 tok/s | Apache 2.0 | Hugging Face |
| Modulo MTP stock de Qwen4-35B-A3B | Modulo draft MTP | no disponible | no disponible | no disponible (peor aceptacion sobre Cyber-Frost) | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo independiente: sin el modelo base Cyber-Frost-35B no sirve para nada.
- Solo esta medido sobre la build FP8; la instalacion en BF16 y NVFP4 es compatible segun el autor pero no esta probada ni medida.
- No es compatible con Qwen4-35B-A3B stock ni con otros fine-tunes: el modulo esta ajustado al modelo principal de Cyber-Frost.
- Entrenado como cadena de tres pasos de draft; mas de tres tokens de draft no se ha probado.
- El corpus de entrenamiento es limitado (unos 2,6 millones de tokens, 61 arboles de codigo y 760 respuestas de chat), lo que puede sesgar la aceptacion hacia esos dominios.
- No se han publicado datos de sesgos, alucinacion ni cobertura idiomatica del modulo; estas propiedades dependen del modelo base.
- La licencia Apache 2.0 cubre el modulo, pero el uso comercial del modelo base debe verificarse en su propia ficha.
- Las cifras de throughput dependen del hardware; solo las tasas de aceptacion deberian transferirse entre maquinas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilumn/Cyber-Frost-35B-MTP-Tuned
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Build FP8 del modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-FP8
- Build NVFP4 del modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-NVFP4
- Imagen de vLLM utilizada: `vllm/vllm-openai:qwen4`
