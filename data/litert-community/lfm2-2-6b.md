# litert-community/LFM2-2.6B

## Resumen

LFM2-2.6B es un modelo de lenguaje de 2.569.272.320 parametros desarrollado por Liquid AI, disenado para ejecucion en dispositivo (on-device) y entornos edge. Esta ficha concreta corresponde a la conversion realizada por la comunidad litert-community al formato LiteRT-LM (`.litertlm`) de Google, pensada para el runtime LiteRT-LM, lo que permite desplegarlo en GPU de telefonos Android, Mac y CPU sin depender de infraestructura en la nube.

El modelo emplea una arquitectura hibrida con 30 capas: 22 de convolucion y 8 de atencion, lo que reduce el coste computacional frente a un transformer puramente atencional. Liquid AI lo orienta a tareas agenticas, extraccion de datos, RAG, escritura creativa y conversaciones multi-turno, y desaconseja explicitamente su uso en tareas intensivas en conocimiento o programacion.

Su relevancia actual radica en que es el unico modelo de la familia LFM2 que incorpora razonamiento hibrido dinamico (etiquetas think) para prompts complejos o multilingues, y en que la version int4 ocupa solo 1,53 GB, lo que lo hace viable en hardware de consumo y movil. El contexto declarado es de 32.768 tokens, aunque los ficheros de este repositorio estan limitados a 4096.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 22 capas de convolucion y 8 de atencion (30 capas) |
| Parametros totales | 2.569.272.320 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens segun Liquid AI; 4096 tokens en estos ficheros |
| Tipos de cuantizacion | int4 (blockwise-32 + OCTAV en linears, int8 en lm_head y embedding) e int8 (dynamic en linears y embedding, convs en float) |
| Idiomas soportados | Ingles, arabe, chino, frances, aleman, japones, coreano y espanol (segun Liquid AI) |
| Licencia | lfm1.0 (etiquetada como "other") |
| Formato de pesos | litertlm (LiteRT-LM) |

Ficheros disponibles:

| Fichero | Receta | Tamano | sha256 |
|---|---|---|---|
| `LFM2-2.6B_int4_v0200.litertlm` (recomendado para LiteRT-LM 0.20.0 en GPU) | int4 con export y composites de GPU, ShortConv state channels-last | 1.53 GB | `7fe785dbbac4ac33d4af225b0de7eee179d21094467d62618d083e2bac17bbe8` |
| `LFM2-2.6B_int8_v0200.litertlm` | int8 en linears y embedding, filtros ShortConv en float | 2.73 GB | `1a90bcdd9e61ef0145e908f90cf7830293e209d17bde64260d05430a5867e90f` |
| `LFM2-2.6B_int8.litertlm` | int8 dynamic en linears y embedding, convs en float | 2.72 GB | `a3dadf41fdb0165149ec2e226125ff65b37e605b09c4763267b652ff64802220` |
| `LFM2-2.6B_int4.litertlm` | int4 blockwise-32 + OCTAV en linears, int8 en lm_head y embedding | 1.53 GB | `7fd5dc3f31f6dcddf9ceaad02c0dee90195e65c431b45668e7d238fe10428879` |

## Arquitectura y entrenamiento

La arquitectura es una hibrida lineal-atencional: de las 30 capas, 22 son convolucionales ShortConv y 8 son de atencion, lo que reduce el coste frente a una atencion completa en todos los niveles y favorece la inferencia con memoria acotada en dispositivos limitados. El modelo incluye razonamiento hibrido dinamico, es decir, un rastro de razonamiento entre etiquetas think que se activa para prompts complejos o multilingues; segun Liquid AI, es el unico LFM2 que incorpora esta capacidad.

La conversion a LiteRT-LM se realizo con litert-torch. Las recetas de cuantizacion combinan int4 o int8 en proyecciones lineales y embedding, manteniendo en float los filtros ShortConv y optimizando el estado de la convolucion en formato channels-last en las variantes `_v0200`. Sobre los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO) no hay informacion disponible en la documentacion proporcionada.

## Capacidades

- Generacion de texto y conversaciones multi-turno con contexto de hasta 4096 tokens en estos ficheros (32.768 en el modelo original).
- Razonamiento dinamico: traza entre etiquetas think activada para prompts complejos o multilingues.
- Tareas agenticas y flujos de varios pasos.
- Extraccion de datos estructurados (por ejemplo, fechas, entidades) y soporte de pipelines RAG.
- Escritura creativa.
- Multilingue: ocho idiomas declarados (ingles, arabe, chino, frances, aleman, japones, coreano y espanol).
- Ejecucion on-device en GPU de telefonos Android y Mac, y en CPU.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de datos en movil: el modelo responde a tareas del tipo "extrae las fechas de este texto" con un fichero int4 de 1,53 GB; en una prueba en Galaxy S26 con GPU respondio 7 de 8 preguntas de control con una build de LiteRT-LM main.
- Asistente conversacional offline en Android: el fichero `LFM2-2.6B_int4_v0200.litertlm` esta pensado para la GPU del telefono, lo que permite conversaciones multi-turno sin conexion a red.
- RAG en dispositivos: con contexto de 4096 tokens se pueden incorporar fragmentos documentales reducidos para responder preguntas locales sin mover datos a la nube.
- Escritura creativa en Mac: la decodificacion de 219,9 tok/s en M4 Max con LiteRT-LM 0.20.0 permite tareas interactivas de generacion de texto.
- Agente de pasos multiples en aplicaciones edge: Liquid AI lo orienta a tareas agenticas; su tamano permite incrustarlo en aplicaciones de escritorio o moviles.
- Procesamiento en CPU en entornos sin GPU: la variante int8 en CPU sirve para servidores ligeros o portatiles; en M4 Max procesa prefill de 1024 tokens mas 256 decodificados en 9,10 s.
- Fine-tuning para casos de uso concretos: Liquid AI recomienda ajustarlo en dominios acotados en lugar de usarlo como modelo de proposito general.

## Benchmarks y rendimiento

| Prueba | int4 | int8 | bf16 | Nota |
|---|---|---|---|---|
| GSM8K (n=100) | A menos de 2 items del bf16 | A menos de 2 items del bf16 | Referencia | Segun la model card |
| IFEval-lite (n=120) | A menos de 2 items del bf16 | A menos de 2 items del bf16 | Referencia | Segun la model card |

Tiempos para 1024 tokens de prefill mas 256 decodificados (contexto 2048):

| Segundos | Mac M4 Max | Galaxy S26 |
|---|---|---|
| int4 GPU | 1.98 | 10.70 |
| int8 GPU | 2.45 | 13.47 |
| int8 CPU | 9.10 | 18.17 |
| int4 CPU | 10.75 | 23.54 |

Throughput en Mac M4 Max GPU con LiteRT-LM 0.20.0 (2026-11-25): `LFM2-2.6B_int4_v0200.litertlm` decodifica a 219,9 tok/s frente a 174,0 tok/s de una version anterior de `LFM2-2.6B_int4.litertlm`.

No se han publicado resultados de MMLU, HumanEval u otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: int4 requiere aproximadamente 1,53 GB de peso y int8 aproximadamente 2,72 a 2,73 GB.
- GPU recomendadas: GPU de Mac (medido en M4 Max) y GPU de telefono Android con Snapdragon (medido en Galaxy S26). No hay datos para GPU de escritorio tipo A100, H100 o RTX 4090, ya que el formato litertlm esta orientado a dispositivo y no a servidor.
- Cabe en GPU de consumo y movil: si, en las variantes int4 e int8, al menos en el hardware probado (Mac M4 Max y Galaxy S26).
- Despliegue: runtime LiteRT-LM. Se recomienda `LiteRT-LM 0.20.0` con GPU para `_v0200`; en CPU se usa `LFM2-2.6B_int4.litertlm`; en LiteRT-LM 0.19.0 a 0.19.2 en CPU, `LFM2-2.6B_int8.litertlm` o `LFM2-2.6B_int4.litertlm`. litert-lm 0.20.0 desde PyPI lee Python 3.10 o superior. Ejemplo: `uvx --from litert-lm==0.20.0 litert-lm run --from-huggingface-repo=litert-community/LFM2-2.6B LFM2-2.6B_int4_v0200.litertlm --backend gpu --cache no --prompt "..."`.
- Latencia y throughput: 219,9 tok/s en M4 Max GPU (int4, v0200); 1,98 s para 1024 prefill mas 256 decode en M4 Max GPU (int4) y 10,70 s en Galaxy S26 GPU (int4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2-2.6B (LiteRT-LM, este repo) | 2.569.272.320 | 4096 en estos ficheros; 32.768 en LiquidAI/LFM2-2.6B | 219,9 tok/s en M4 Max GPU con int4 v0200 | lfm1.0 | Hugging Face, litert-community |
| LiquidAI/LFM2-2.6B | 2.569.272.320 | 32.768 | No disponible | lfm1.0 | Hugging Face, LiquidAI |
| LFM2.5-2.6B (litert-community) | No disponible | No disponible | No disponible | No disponible | Hugging Face, litert-community |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Liquid AI desaconseja su uso en tareas intensivas en conocimiento y en programacion.
- El contexto real en estos ficheros es de 4096 tokens, frente a los 32.768 declarados para el modelo original.
- Riesgo de alucinacion: no se documenta; el modelo esta orientado a extraccion y RAG, tareas sensibles a este problema.
- Problemas de runtime conocidos: con LiteRT-LM 0.19.2 en GPU (Mac M4 Max), `_v0200` imprimio texto corrupto sin error y con codigo de salida 0; para GPU en 0.19.0 a 0.19.2 debe usarse `LFM2-2.6B_int4_gpu_composite_v0190.litertlm`; en 0.20.0 se recomienda `_v0200` en GPU.
- `LFM2-2.6B_int4_v0200.litertlm` no se ha probado en iOS ni en telefonos con LiteRT-LM 0.20.0.
- En litert-lm 0.17.1, versiones antiguas de `LFM2-2.6B_int8.litertlm` respondieron de forma incorrecta a preguntas simples.
- `LFM2-2.6B_int8.litertlm` (2,72 GB) no se ha medido en iOS.
- Licencia lfm1.0: revisar las condiciones comerciales en el enlace de licencia antes de usarlo en produccion; la etiqueta del repositorio es "other".
- El modelo requiere ajuste fino para dominios concretos segun las recomendaciones del autor.
- No se han determinado sesgos conocidos en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/LFM2-2.6B
- Modelo base: https://huggingface.co/LiquidAI/LFM2-2.6B
- Licencia: https://huggingface.co/LiquidAI/LFM2-2.6B/blob/main/LICENSE
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- PR de LiteRT: https://github.com/google-ai-edge/LiteRT/pull/11565
- Modelo relacionado: https://huggingface.co/litert-community/LFM2.5-2.6B
- Fichero recomendado para GPU: https://huggingface.co/litert-community/LFM2-2.6B/blob/main/LFM2-2.6B_int4_v0200.litertlm
- Fichero para CPU: https://huggingface.co/litert-community/LFM2-2.6B/blob/main/LFM2-2.6B_int4.litertlm
