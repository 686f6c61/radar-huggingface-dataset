# Jlfn/Qwen4-35B-A3B-Astra-Max-GGUF

## Resumen

Qwen4-35B-A3B-Astra-Max-GGUF es una cuantizacion GGUF en formato IQ3_S de un modelo MoE de 35.896.231.808 parametros totales, publicada por el usuario Jlfn sobre el checkpoint base ukisai/Swift-Qwen4-35B-A3B. El modelo combina una arquitectura Qwen4 MoE (arquitectura interna `qwen4exp`) con adaptadores LoRA fusionados directamente en los pesos: Fable-5 Coding Distill (escala 1.0), Pi-Agent v4 (0.5), MemoryCitation M6 (0.45) y un adaptador de ajuste de comportamiento (1.0), aplicados sobre 250 tensores objetivo mediante fusion ortogonal TSV-M.

La relevancia practica del paquete es que permite ejecutar un modelo MoE de ~36.000 millones de parametros en una GPU de consumo de 12 GB (RTX 4070 SUPER) con contexto de hasta 128K tokens, gracias a la combinacion de cuantizacion IQ3_S del backbone (15,5 GiB), tabla PLE separada en Q8_0, proyector de vision BF16 y un drafter DFlash2 en Q8 para decodificacion especulativa. Se distribuye como repositorio de 39,7 GB con licencia Apache 2.0 y soporte para ingles y chino.

El modelo esta orientado a generacion de texto con capacidades de codigo, uso de agentes y citacion de memoria, e incluye artefactos de evaluacion (HumanEval y HumanEval+) y barridos de contexto publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura GGUF `qwen4exp`, familia Qwen4 MoE) |
| Parametros totales | 35.896.231.808 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 128K tokens (perfil medido a 128K; tambien perfil de 32K) |
| Tipos de cuantizacion | IQ3_S (backbone, `general.file_type` 26), Q8_0 (tabla PLE/engram y drafter DFlash2), BF16 (proyector de vision), NVFP4 para K/V en la configuracion medida |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El backbone es un modelo MoE de la familia Qwen4 con arquitectura interna identificada como `qwen4exp`, cuantizado a IQ3_S desde `Swift-Qwen4-35B-A3B-GSQ-RCO-IQ3_S` (shard 1). El archivo principal `Qwen4-35B-A3B-Astra-Max-IQ3_S.gguf` ocupa 16.613.949.664 bytes y contiene 911 tensores. El paquete se completa con una tabla PLE (engram) Q8_0 de 21.760.487.616 bytes, un proyector de vision BF16 de 902.822.048 bytes y un drafter DFlash2 en Q8 de 431.124.544 bytes.

La innovacion principal es la fusion de LoRA mediante TSV-M (orthogonal merging) con amortiguacion que preserva la arquitectura: salida de expertos compartidos a 0.20, QSA a 0.65 y compuerta GDN a 0.25. Se parchearon 250 tensores objetivo y se recuantizaron 74 tensores K/IQ con DAQ-Q8_0, dejando intactos los tensores de expertos enrutados en IQ3_S. La actualizacion relativa media es del 2,4045 por ciento (`mean ||dW||/||W||` = 0.024045) con coseno medio de delta de 0.8651. No se necesita adaptador `--lora` en tiempo de ejecucion porque los deltas ya estan integrados en el archivo. El paquete incorpora decodificacion especulativa mediante DFlash2 (drafter Q8, `n_max` 7, `p_min` 0.5, corte acumulado 0.30). No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Generacion y ejecucion de codigo: el autor reporta HumanEval de 88,41 por ciento y HumanEval+ de 84,76 por ciento, con pruebas de ejecucion de codigo superadas.
- Razonamiento agente y multi-paso: incluye adaptador Pi-Agent v4 fusionado.
- Citacion de memoria: adaptador MemoryCitation M6 fusionado; el autor indica que pasa ambas comprobaciones de honestidad de citacion.
- Salida estructurada JSON: el autor reporta que pasa la comprobacion de estructura JSON.
- Capacidad multimodal de vision mediante proyector BF16 (`mmproj-Qwen4-35B-A3B-BF16.gguf`).
- Chino tradicional: comprobacion superada con cero caracteres exclusivos de chino simplificado.
- Decodificacion especulativa con DFlash2 para acelerar la generacion.
- Modo de razonamiento desactivable (`thinking off` en las mediciones del autor).
- Compatibilidad con endpoints (`endpoints_compatible`) y pipeline de text-generation.

## Casos de uso

- Asistente de codigo en local: el modelo puede generar y completar funciones en un portatil o sobremesa con RTX 4070 SUPER de 12 GB, con 211 tok/s en decodificacion de codigo corto y 77,9 por ciento de aceptacion del drafter, lo que lo hace viable para autocompletado interactivo en el editor.
- Agentes autonomos con contexto largo: con ventana de 128K tokens y el adaptador Pi-Agent fusionado, puede mantener el estado de tareas multi-paso y documentos de referencia extensos sin perder el hilo, con prefill de 2.768 tok/s en caliente a 12K tokens.
- Revision de codigo sobre repositorios: el barrido de contexto con un archivo fuente real de llama.cpp repetido hasta 112.108 tokens mantiene 193 tok/s de generacion y 86,55 por ciento de aceptacion, adecuado para tareas de merge de intervalos y analisis de ficheros completos.
- Generacion de documentacion con citas verificables: el adaptador MemoryCitation M6 y las comprobaciones de honestidad de citacion permiten producir respuestas que referencian fuentes concretas, util en entornos donde la trazabilidad es requisito.
- Procesamiento de documentos en chino: el modelo mantiene chino tradicional correcto (96,69 tok/s en la sonda del autor) y soporta entrada de imagenes via el proyector BF16, lo que sirve para extraccion de texto de capturas o escaneos en flujos bilingues.
- Servidor de inferencia en hardware de consumo: con llama.cpp, MoE cache de 6000 MiB y `GGML_CUDA_REGISTER_HOST=1`, se puede desplegar un endpoint local de 128K de contexto en una unica GPU de 12 GB, util para prototipos y entornos sin acceso a A100/H100.
- Continuacion de texto creativo: el barrido con Promessi Sposi muestra 75-87 tok/s en generacion de prosa, suficiente para tareas de redaccion asistida en tiempo real.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| HumanEval | 88,41 por ciento |
| HumanEval+ | 84,76 por ciento |

Rendimiento medido en RTX 4070 SUPER 12 GB (target IQ3_S, PLE Q8_0, mmproj BF16, drafter DFlash2 Q8, NVFP4 K/V, MoE cache 6000 MiB, flash-attn, greedy, 128 tokens, thinking off):

| Perfil | Prefill 12K frio / caliente | Decode codigo corto | Aceptacion codigo | Decode prosa corta | Aceptacion prosa |
| --- | ---: | ---: | ---: | ---: | ---: |
| 128K contexto, ubatch 2048, batch 4096 | 2.671,88 / 2.768,11 tok/s | 211,22 tok/s | 77,86 % | 107,17 tok/s | 64,71 % |
| 32K contexto, ubatch 4096, batch 4096 | 2.354,88 / 2.978,52 tok/s | 209,01 tok/s | 77,86 % | 108,82 tok/s | 64,71 % |

Barrido de contexto con codigo (archivo fuente de llama.cpp):

| Contexto (tokens) | Prefill | Generacion | Aceptacion |
| ---: | ---: | ---: | ---: |
| 1.875 | 2.150,76 tok/s | 205,24 tok/s | 79,07 % |
| 7.121 | 2.286,98 tok/s | 174,41 tok/s | 82,26 % |
| 27.841 | 2.323,70 tok/s | 163,87 tok/s | 78,63 % |
| 112.108 | 2.224,48 tok/s | 193,18 tok/s | 86,55 % |

Barrido de contexto con prosa (Promessi Sposi):

| Contexto (tokens) | Prefill | Generacion | Aceptacion |
| ---: | ---: | ---: | ---: |
| 2.073 | 2.251,39 tok/s | 75,95 tok/s | 41,82 % |
| 8.449 | 2.644,11 tok/s | 80,59 tok/s | 49,25 % |
| 34.834 | 2.714,32 tok/s | 86,75 tok/s | 76,00 % |

En la sonda de calidad y velocidad a 128K sobre el mismo archivo fusionado se midieron 2.300,60 tok/s de prefill a 4K en caliente (1.634,03 en frio), 208,47 tok/s en codigo corto con 77,86 por ciento de aceptacion, 106,62 tok/s en prosa corta con 64,71 por ciento de aceptacion y 96,69 tok/s en chino tradicional con 38,06 por ciento de aceptacion. No se han publicado resultados de benchmarks comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el backbone IQ3_S ocupa 15,5 GiB; el autor lo ejecuta en una RTX 4070 SUPER de 12 GB con MoE cache de 6000 MiB, `--lazy-mode on -ot per_layer_token_embd=CPU`, `GGML_CUDA_REGISTER_HOST=1` y `LLAMA_KV_ROWS_DISABLE=1`, lo que implica descarga parcial de expertos a host y registro de aproximadamente 11,9 GiB de los 12,2 GiB mapeados.
- GPU recomendadas: RTX 4070 SUPER 12 GB es la plataforma de referencia medida; con 24 GB (RTX 4090, RTX 3090) o 48-80 GB (A6000, A100, H100) se puede mantener mas del modelo en VRAM y evitar el trafico de expertos por PCIe.
- Cabe en GPU de consumo: si, en RTX 4070 SUPER 12 GB con los ajustes indicados; en 128K es obligatorio mantener ubatch en 2048 porque ubatch 4096 exige un buffer de computo de prompt de 2.347 MiB y supera la VRAM libre.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, con soporte de DFlash2 y mmproj), y por extension los servidores compatibles con llama.cpp; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: ver tablas de la seccion de benchmarks; en codigo corto se aceptan 5,43 tokens por paso y en prosa 2,38 tokens por paso en ambos perfiles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Astra-Max-GGUF (este) | 35.896.231.808 totales | hasta 128K | HumanEval 88,41 %; HumanEval+ 84,76 %; 211 tok/s en codigo corto en RTX 4070 SUPER | apache-2.0 | GGUF en Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | checkpoint base en Hugging Face |
| Swift-Qwen4-35B-A3B-GSQ-RCO-IQ3_S | no disponible | no disponible | no disponible | no disponible | shard 1 referenciado como origen de la cuantizacion |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos base en la informacion proporcionada, por lo que la comparativa se limita a la relacion de derivacion.

## Limitaciones y advertencias

- Solo se declaran ingles y chino como idiomas soportados; el rendimiento en castellano no esta medido ni garantizado.
- La cuantizacion IQ3_S introduce perdida de precision frente al modelo base; los benchmarks de HumanEval y HumanEval+ corresponden al archivo fusionado y cuantizado, no al modelo original.
- El rendimiento medido depende de ajustes muy especificos (NVFP4 K/V, MoE cache de 6000 MiB, drafter DFlash2, `GGML_CUDA_REGISTER_HOST=1`); sin ellos las cifras de throughput pueden caer de forma significativa.
- A 128K de contexto en 12 GB de VRAM el margen es minimo: ubatch 4096 excede la VRAM libre, lo que obliga a ubatch 2048 y limita el tamano de lote.
- La fusion de cuatro adaptadores LoRA con escalas distintas puede alterar comportamientos del modelo base; el autor reporta una actualizacion relativa media del 2,4045 por ciento, pero no se documentan evaluaciones de regresion exhaustivas.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de fidelidad fuera de las comprobaciones de citacion del autor.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los adaptadores fusionados pueden tener condiciones adicionales no detalladas en la informacion disponible; conviene revisar `LICENSE` y `NOTICE` del repositorio.
- El repositorio tiene 0 likes y 1.642 descargas en el momento de la consulta, por lo que la validacion por parte de la comunidad es limitada.
- No hay informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Jlfn/Qwen4-35B-A3B-Astra-Max-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Imagen del barrido de contexto: https://huggingface.co/Jlfn/Qwen4-35B-A3B-Astra-Max-GGUF/resolve/main/speed-bench/astra_ctx.png
- Imagen del barrido de prosa: https://huggingface.co/Jlfn/Qwen4-35B-A3B-Astra-Max-GGUF/resolve/main/speed-bench/astra_promessi.png
