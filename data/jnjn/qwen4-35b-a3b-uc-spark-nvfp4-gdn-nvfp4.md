# jnjn/Qwen4-35B-A3B-UC-Spark-NVFP4-GDN-NVFP4

## Resumen

Qwen4-35B-A3B-UC-Spark-NVFP4-GDN-NVFP4 es una cuantizacion derivada del modelo MoE Qwen4-35B-A3B de Qwen, publicada por el usuario jnjn sobre el checkpoint ya desalineado (uncensored) de DealignAI. El objetivo declarado es servir el modelo en una DGX Spark (GB10) con vLLM paralelo nativo, minimizando el consumo de memoria UMA y manteniendo la ventana completa de 1M de tokens. La cuantizacion combina NVFP4 para pesos y KV-cache con modulos MTP y soporte de decodificacion especulativa DFlash2.

El modelo conserva las capacidades del Qwen4 base: vision-lenguaje, video, razonamiento, tool calling y contexto de 1M de tokens, con soporte declarado para ingles, chino, japones, coreano, aleman, frances y espanol. La relevancia practica de esta ficha es que demuestra un esquema de cuantizacion mixta (NVFP4 + FP8 + GPTQ/ModelOpt) orientado a hardware Blackwell, con un rendimiento medido de ~100 tok/s en decodificacion single-stream y un GPQA Diamond de 86,36 % (frente al 86,9 % del BF16 oficial).

El repositorio ocupa 62,4 GB y se publica bajo una licencia por capas (layered-dealignai-v0.3-apache-2.0-jnjn-additions), con la libreria sglang como referencia de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), vision-lenguaje; tag `qwen4_moe` |
| Parametros totales | 35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun nombre del modelo; recuento sin verificar) |
| Longitud de contexto | 1M tokens (tag `1m-context`) |
| Tipos de cuantizacion | NVFP4 (W4A4), FP8, GPTQ, ModelOpt; KV-cache NVFP4 |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | layered-dealignai-v0.3-apache-2.0-jnjn-additions (licencia por capas) |
| Formato de pesos | safetensors (libreria de referencia: sglang; recetas para vLLM) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de Qwen4-35B-A3B, un transformer MoE con 35B parametros totales y 3B activos segun la nomenclatura del checkpoint. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO; estos datos no aparecen en la informacion proporcionada.

La innovacion tecnica de esta derivada reside en el esquema de cuantizacion: pesos en NVFP4 (W4A4) con escalas de bloque FP8-E4M3 de grupo 16 y redondeo FP4 E2M1, exportados con la receta canonica de ModelOpt (gate/up fusionados comparten `weight_scale_2 = amax/2688`, empaquetado de nibbles lo-first). El modulo MTP (multi-token prediction) se re-cuantizo a NVFP4 con un error medio de dequantizacion de 0,0023, en el suelo de ruido de NVFP4. Se soporta decodificacion especulativa DFlash2 (draft companion en un repositorio separado) y MTP con aceptacion acumulada medida del 65,1 %. La version v0.6 anade `aux_hidden_state` (`hc_mix`) en los overrides de configuracion para compatibilidad con vLLM reciente.

## Capacidades

- Generacion de texto, razonamiento, codigo y matematicas (tags `reasoning`).
- Capacidades vision-lenguaje (pipeline `image-text-to-text`) y procesamiento de video.
- Soporte de tool calling / function calling.
- Razonamiento multi-paso y agentes.
- Capacidades multilingues en ingles, chino, japones, coreano, aleman, frances y espanol.
- Contexto largo de hasta 1M de tokens.
- Modo de razonamiento extendido (etiquetas think, segun tags y guia de muestreo).
- Decodificacion especulativa mediante MTP y DFlash2.
- Comportamiento "uncensored" (sin rechazos, persona/estilo sin restricciones) heredado de DealignAI.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 1M de tokens, manteniendo el historial completo del cliente sin truncar.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o correccion de errores con razonamiento multi-paso.
- Analisis de documentos extensos: con 1M de tokens de contexto, permite resumir, extraer entidades y responder preguntas sobre contratos, informes tecnicos o bases de codigo completas.
- Procesamiento de imagen y video: al ser un modelo image-text-to-text con soporte de video, es adecuado para descripcion de contenido visual, moderacion de medios o extraccion de informacion de capturas y grabaciones.
- Agentes autonomos en local: desplegado en DGX Spark con vLLM paralelo, sirve como cerebro de agentes que ejecutan herramientas (tool calling) en entornos con requisitos de privacidad y sin salida a la nube.
- Asistentes multilingues: cubre siete idiomas (en, zh, ja, ko, de, fr, es) para traduccion, atencion al cliente o generacion de contenido en mercados internacionales.
- Prototipado de investigacion en cuantizacion: sirve como referencia reproducible de un esquema NVFP4 + KV-cache NVFP4 + MTP sobre hardware Blackwell, con recetas y scripts publicados en GitHub.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones / comparacion |
|---|---|---|
| GPQA Diamond | 86,36 % | `repetition_penalty=1.17` o `frequency_penalty=0.02` (pico del scan de protocolo oficial); BF16 oficial: 86,9 % (diferencia de 0,54 pp) |
| GPQA Diamond | 82,8 % | `repetition_penalty=1.1` (ronda anterior) |
| GPQA Diamond | 74,75 % | sin penalizacion (nopen) |
| Aceptacion MTP | 65,1 % acumulada | ~86 % en salidas cortas/regulares, 56-60 % en generaciones largas; longitud media de aceptacion 2,1-2,7 tokens/paso |
| Decodificacion single-stream | ~100 tok/s | 102,4 tok/s medido con DFlash2 (2026-12-13) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 62,4 GB en disco; no se proporciona una cifra de VRAM en inferencia. El objetivo declarado es minimizar el consumo de memoria UMA en DGX Spark (GB10).
- GPU recomendadas: DGX Spark (GB10, arquitectura Blackwell) es el objetivo principal; los tags `blackwell` y `nvfp4` implican soporte nativo de NVFP4.
- Cabe en consumer GPU: no disponible (no se especifica).
- Opciones de despliegue: vLLM nightly con `--kv-cache-dtype nvfp4`, DFlash2 spec=3, `--max-num-batched-tokens 8192`, `--gpu-memory-utilization 0.35`; libreria de referencia sglang; MTP con `--speculative-config '{"method":"mtp","num_speculative_tokens":2,"index_share_for_mtp_iteration":true}'`.
- Latencia y throughput: ~100 tok/s en decodificacion single-stream (102,4 tok/s con DFlash2).
- Parametros de muestreo recomendados: `temperature=1.0`, `frequency_penalty=0.011` (evitar greedy en razonamiento largo); para maxima precision GPQA en greedy, `frequency_penalty=0.02` con temperature 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jnjn/Qwen4-35B-A3B-UC-Spark-NVFP4-GDN-NVFP4 | 35B totales / 3B activos (sin verificar) | 1M tokens | GPQA Diamond 86,36 %; ~100 tok/s | layered-dealignai-v0.3-apache-2.0-jnjn-additions | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16 oficial) | 35B totales / 3B activos (sin verificar) | 1M tokens | GPQA Diamond 86,9 % | no disponible en la informacion | Hugging Face |
| dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4 | 35B totales / 3B activos (sin verificar) | 1M tokens | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos de la misma categoria fuera de la familia Qwen4 en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se documenta una evaluacion especifica; el modelo conserva el comportamiento del Qwen4 base.
- Comportamiento uncensored: el modelo no rechaza peticiones y permite persona/estilo sin restricciones; esto implica riesgo de contenido inapropiado o no alineado en produccion y requiere filtros externos.
- Licencia por capas: la licencia `layered-dealignai-v0.3-apache-2.0-jnjn-additions` combina terminos de DealignAI, Apache 2.0 y anadidos de jnjn; es necesario revisar `LICENSE.derivative.md` y la licencia de DealignAI antes de uso comercial.
- Recuento de parametros sin verificar: el tamano de pesos y la VRAM no deben inferirse del recuento de parametros del checkpoint.
- Compatibilidad de runtime: la receta DFlash2 requiere vLLM reciente con `aux_hidden_state` (`hc_mix`); en versiones antiguas puede fallar al arrancar.
- Parametros de muestreo sensibles: el rendimiento en GPQA varia entre 74,75 % (sin penalizacion) y 86,36 % (con penalizacion), por lo que la configuracion de decodificacion afecta materialmente a la calidad.
- Contexto de 1M tokens: no se documenta el rendimiento ni la degradacion en contextos muy largos.
- Idioma: aunque se declaran siete idiomas, no se aportan evaluaciones por idioma.

## Enlaces

- Hugging Face: https://huggingface.co/jnjn/Qwen4-35B-A3B-UC-Spark-NVFP4-GDN-NVFP4
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base uncensored: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Licencia de DealignAI: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4/blob/main/LICENSE
- GitHub (scripts, docs, recetas): https://github.com/sunshinejnjn/qwen4-sm121a-native
- Modelo draft DFlash2: https://huggingface.co/jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim
