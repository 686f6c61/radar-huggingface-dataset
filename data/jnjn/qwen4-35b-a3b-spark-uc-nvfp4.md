# jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4

## Resumen

Qwen4-35B-A3B-Spark-UC-NVFP4 es una derivacion cuantizada en NVFP4 del modelo MoE multimodal Qwen/Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos por token), publicada por el usuario jnjn el 8 de diciembre de 2026 y actualizada el 24 de diciembre de 2026. Parte del trabajo de desalineacion de dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4, por lo que hereda un comportamiento sin rechazos ("uncensored") y vuelve a aplicar un esquema de cuantizacion mixta optimizado para el DGX Spark (GB10) de NVIDIA, con soporte nativo de KV-cache NVFP4 y una ventana de contexto de 1 millon de tokens.

El objetivo declarado es servido paralelo rapido con vLLM/sglang sobre memoria unificada (UMA), reduciendo la huella de memoria sin renunciar a capacidades de razonamiento, tool calling, vision y video. Incluye soporte de decodificacion especulativa DFlash2 y MTP (Multi-Token Prediction) y un plugin de vLLM para inyectar overrides de configuracion segun la version. El autor reporta unos 100 tok/s en decodificacion de un solo flujo y un 86,36 % en GPQA Diamond bajo protocolo oficial con penalizacion de frecuencia calibrada, a 0,54 puntos porcentuales de la tarjeta BF16 oficial.

Su relevancia actual radica en que es una de las pocas variantes publicadas especificamente para Blackwell (SM121a/GB10) con cuantizacion NVFP4 de pesos y KV-cache, lo que permite desplegar un MoE multimodal de 35B en hardware de escritorio con 128 GB de memoria unificada. La licencia es por capas y requiere revision antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text), con MTP y soporte DFlash2 |
| Parametros totales | 35B (etiqueta del nombre; el recuento no esta verificado segun Hugging Face) |
| Parametros activos | 3B (etiqueta del nombre) |
| Longitud de contexto | 1M tokens (segun tags y model card) |
| Tipos de cuantizacion | NVFP4 (W4A4) para expertos enrutados y MTP; FP8-E4M3 para escalas de bloque; BF16 en tensores no expertos de MTP; etiqueta general "8-bit" |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | layered-dealignai-v0.3-apache-2.0-jnjn-additions (licencia por capas, tipo "other") |
| Formato de pesos | safetensors (indice `model.safetensors.index.json`); tamano del repo: 62,4 GB |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer MoE disperso con 35B de parametros totales y 3B activos por token, con capacidades multimodales (imagen y video). Esta derivacion no reentrena el modelo: parte de dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4 (que a su vez desalinea el oficial) y reaplica una cuantizacion NVFP4 mixta. En la version v0.5 se refrescaron los pesos del modulo MTP a la nueva publicacion oficial (commit `e45bb95`, 7 de diciembre de 2026), reexporter los 3072 tensores de expertos enrutados con la receta canonica de ModelOpt NVFP4 (gate/up fusionados con `weight_scale_2 = amax/2688`, escalas de bloque FP8-E4M3 de grupo 16, redondeo FP4 E2M1 por tabla de umbrales y empaquetado de nibbles lo-first) y se sustituyeron los 29 tensores no expertos de MTP en BF16. El error medio de de-cuantizacion frente al origen reportado es 0,0023, en el suelo de ruido de NVFP4.

La version v0.6 no modifica pesos: actualiza la receta de servido DFlash2 para las builds recientes de vLLM (`0.36.0rc1.dev617`), que exigen `aux_hidden_state` en la configuracion del draft (`--hf-overrides '{"aux_hidden_state": "hc_mix"}'`), y hace adaptativo el plugin `qwen4-sm75-dflashvocatrimj-plugin`, que sondea el contenido de vLLM en tiempo de instalacion en lugar de fijar anclas de codigo fuente. Se reporta aceptacion del draft MTP del 65,1 % acumulada (en torno al 86 % en salidas cortas o regulares y 56-60 % en generaciones largas libres), con longitud media de aceptacion de 2,1 a 2,7 tokens por paso. No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO) en el material consultado.

## Capacidades

- Generacion de texto, razonamiento de varios pasos y resolucion de problemas de nivel cientifico (GPQA Diamond).
- Comprension de imagen y video (pipeline `image-text-to-text`).
- Generacion de codigo y tool calling / function calling.
- Modo de razonamiento extendido con etiquetas think (heredado del modelo base Qwen4).
- Multilingue en ingles, chino, japones, coreano, aleman, frances y castellano.
- Decodificacion especulativa nativa mediante MTP y DFlash2 (draft companion `jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim`).
- Comportamiento "uncensored": sin rechazos y con persona/estilo sin restricciones por seguridad.
- Contexto de hasta 1M tokens con KV-cache en NVFP4.

## Casos de uso

- Servido de agentes en DGX Spark: el modelo cabe en 128 GB de memoria unificada del GB10 y se sirve con vLLM nativo usando `--kv-cache-dtype nvfp4` y `--gpu-memory-utilization 0.35`; es adecuado para ejecutar agentes locales con tool calling y contexto de hasta 1M tokens.
- Analisis de video e imagenes de larga duracion: la ventana de 1M tokens permite ingestas de multiples fotogramas y transcripciones sin truncar, y el pipeline multimodal cubre entrada video-texto.
- Asistente de programacion con contexto de repositorio completo: los 1M tokens de contexto y el tool calling permiten cargar varios ficheros y usar herramientas de edicion; el autor recomienda evitar greedy durante razonamiento largo y usar `temperature=1.0` con `frequency_penalty=0.011`.
- Razonamiento cientifico y tecnico offline: el 86,36 % en GPQA Diamond bajo protocolo oficial lo hace apto para asistencia de investigacion en entornos aislados sin red.
- Generacion de contenido creativo o con persona fija: la desalineacion elimina rechazos y el control de estilo se refuerza con los parametros de penalizacion de frecuencia calibrados por el autor.
- Despliegue de bajo coste con cuantizacion W4A4/KV NVFP4 en Blackwell: para entornos con VRAM/memoria unificada amplia pero presupuesto de red limitado, la cuantizacion reduce el peso del repo a 62,4 GB y habilita el KV-cache NVFP4 nativo.
- Evaluacion offline de politicas de seguridad o de jailbreak: la variante "uncensored" es una referencia util para estudiar comportamiento sin filtros rechazos, siempre que se respeten las restricciones de licencia para uso comercial.

## Benchmarks y rendimiento

Los datos siguientes provienen del autor del modelo en la model card (GPQA Diamond bajo protocolo oficial de Qwen4, con y sin penalizacion):

| Evaluacion | Resultado | Condicion |
|---|---|---|
| GPQA Diamond | 86,36 % | `frequency_penalty=0.02` @ temp=0, o `repetition_penalty=1.17` |
| GPQA Diamond | 82,8 % | `repetition_penalty=1.1` (ronda anterior) |
| GPQA Diamond | 74,75 % | sin penalizacion (nopen) |
| GPQA Diamond (BF16 oficial) | 86,9 % | tarjeta oficial de referencia |
| Decodificacion single-stream | 102,4 tok/s | con DFlash2, medicion del 2026-12-13 |
| Aceptacion MTP | 65,1 % acumulada | `num_speculative_tokens=2`, `index_share_for_mtp_iteration=true`; 86 % en salidas cortas, 56-60 % en largas; 2,1-2,7 tokens/paso |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU objetivo declarada: NVIDIA DGX Spark con GB10 (arquitectura Blackwell, memoria unificada de 128 GB). El modelo esta cuantizado para SM121a/GB10 y exige soporte NVFP4.
- Tamano del repositorio: 62,4 GB en safetensors; no se infiere la VRAM exacta de inferencia a partir de la etiqueta de parametros (Hugging Face advierte de que el recuento no esta verificado), pero con 62,4 GB de pesos y KV-cache NVFP4 de 1M tokens el despliegue esta pensado para memoria unificada de 128 GB en GB10 con `--gpu-memory-utilization 0.35`.
- No hay datos publicados de ejecucion en其他地方 como RTX 4090, A100 o H100; la dependencia de NVFP4 limita a arquitecturas Blackwell (GB10/SM121a) y a builds recientes de vLLM.
- Opciones de despliegue: vLLM nightly (receta recomendada: `--kv-cache-dtype nvfp4`, DFlash2 spec=3, `--max-num-batched-tokens 8192`, `--gpu-memory-utilization 0.35`, `--hf-overrides '{"aux_hidden_state": "hc_mix"}'`), y se indica compatibilidad con sglang en los tags de libreria. No hay referencia a llama.cpp, Ollama ni TGI.
- Rendimiento medido: 102,4 tok/s en decodificacion de un solo flujo con DFlash2; no se reportan throughput agregado en batching ni latencia de prefill.
- Compatibilidad con plugins: el plugin `qwen4-sm75-dflashvocatrimj-plugin` requiere instalacion desde el repositorio del autor y, en versiones antiguas de vLLM, inyeccion de anclas de codigo; la version v0.6 lo hace adaptativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4 | 35B totales / 3B activos (etiqueta) | 1M | layered-dealignai-v0.3-apache-2.0-jnjn-additions | Hugging Face (833 descargas, 2 likes) | Cuantizacion NVFP4 para Blackwell/DGX Spark |
| Qwen/Qwen4-35B-A3B (oficial) | 35B totales / 3B activos | 1M (segun model card) | No disponible (modelo base oficial) | Hugging Face | Referencia BF16; GPQA Diamond 86,9 % |
| dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4 | 35B totales / 3B activos (heredados) | 1M (heredado) | Licencia propia del autor (ver repositorio) | Hugging Face | Modelo base no desalineado sobre el que se construye esta derivacion |
| jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim | Draft de decodificacion especulativa | No aplica como modelo independiente | No disponible | Hugging Face | Companion opcional para DFlash2 |

Los datos comparativos de rendimiento con otros MoE de tamanos similares no estan disponibles en la informacion consultada.

## Limitaciones y advertencias

- La licencia es por capas (`layered-dealignai-v0.3-apache-2.0-jnjn-additions`), con terminos adicionales y un fichero `LICENSE.derivative.md`; es obligatorio revisar las condiciones antes de cualquier uso comercial.
- Es un modelo "uncensored" derivado de dealignai: no aplica rechazos ni filtros de seguridad y puede generar contenido inapropiado, sesgado o ilegal; no es apto para entornos orientados al usuario sin capas de moderacion.
- Riesgo de alucinacion comun en modelos MoE cuantizados: la cuantizacion W4A4 introduce un error de de-cuantizacion reportado de 0,0023, en el suelo de ruido NVFP4, pero las evaluaciones con penalizacion muestran sensibilidad alta del rendimiento a los parametros de muestreo (74,75 % -> 86,36 % en GPQA Diamond).
- Requiere hardware Blackwell (GB10/SM121a) y builds muy recientes de vLLM (`0.36.0rc1.dev617` verificada); en versiones antiguas, el plugin de DFlash2 inyectaba anclas de codigo y llego a provocar bucles de reinicio.
- La configuracion `--hf-overrides '{"aux_hidden_state": "hc_mix"}'` es obligatoria para DFlash2 en vLLM reciente; sin ella el arranque falla con `ValueError`.
- El recuento de parametros no esta verificado segun Hugging Face; no se deben derivar estimaciones de VRAM directamente de la etiqueta de 35B/3B.
- El benchmark publicado es unicamente GPQA Diamond y procede del autor; no hay evaluaciones independientes de MMLU, HumanEval o GSM8K.
- El modelo base oficial y esta derivacion comparten dependencias de la version de vLLM; la receta recomendada es "vLLM nightly", lo que introduce volatilidad en despliegues de produccion.
- El comportamiento de contexto de 1M tokens con KV-cache NVFP4 no presenta metricas publicadas de degradacion por longitud; conviene validar la calidad en contextos muy largos.

## Enlaces

- Hugging Face: https://huggingface.co/jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base desalineado: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Licencia de la derivacion: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4/blob/main/LICENSE
- Modelo draft DFlash2: https://huggingface.co/jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim
- Repositorio de scripts y recetas: https://github.com/sunshinejnjn/qwen4-sm75-sm121a-native
