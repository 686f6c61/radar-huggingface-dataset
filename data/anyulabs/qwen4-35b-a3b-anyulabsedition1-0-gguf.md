# AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF

## Resumen

Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B-AnyuLabsEdition1.0, un post-entrenamiento bilingue (ingles y chino) realizado por AnyuLabs sobre el modelo base Qwen/Qwen4-35B-A3B. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, disenado para generacion de texto, razonamiento, codigo y matematicas, con capacidad multimodal de entrada imagen-texto.

La relevancia de esta publicacion reside en su tecnica de cuantizacion KLC (Kullback-Leibler Calibration), que preserva a mayor precision las capas criticas de control, atencion, router y frontera (aproximadamente el 8% del modelo) mientras comprime los expertos enrutados del MoE. Segun la model card, esto evita el colapso de precision que sufren las cuantizaciones uniformes de 2 bits, y se valida sobre arquitectura NVIDIA Blackwell.

El modelo se distribuye en varios niveles de cuantizacion (desde Q8_XL de 38,23 GB hasta IQ2_XXS de 12,84 GB), con una tabla PLE (Per-Layer Embedding) separada que se mantiene en RAM del host para no consumir VRAM. La licencia es Apache 2.0, heredada del modelo base, sin restricciones comerciales adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones, A3B) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de llama.cpp con `-c 32768`); soporta pruebas de 18K segun la model card |
| Tipos de cuantizacion | KLC-Pro-Q8_XL, KLC-Pro-Q4_XL, KLC-Ultra-IQ3_S, KLC-Ultra-IQ2_XS, KLC-Ultra-IQ2_XXS; PLE en Q8_0 e IQ4_NL |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj BF16 para vision |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura MoE de 35B parametros totales y 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B pese a la capacidad total. El post-entrenamiento fue realizado por AnyuLabs con enfoque bilingue ingles-chino. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable es la cuantizacion KLC (Kullback-Leibler Calibration), que mantiene a mayor precision las capas sensibles (control, atencion, router y frontera, en torno al 8% del modelo) y comprime los expertos enrutados. Ademas, el modelo emplea una tabla PLE (Per-Layer Embedding) separada que debe residir en RAM del host mediante el flag `-ot per_layer_token_embd.weight=CPU`, evitando que ocupe VRAM. La model card advierte explicitamente de no usar PLE-Q2_0 por una degradacion de KLD de 7,5x. El modelo soporta modo de razonamiento (thinking mode) activable con `--reasoning on`, con parametros de muestreo diferenciados.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (chain-of-thought) activable.
- Generacion de codigo (la model card reporta 9/10 en la suite de codigo para Q8_XL y Q4_XL).
- Razonamiento matematico (8/8 en la suite de matematicas para IQ3_S).
- Entrada multimodal imagen-texto mediante el fichero `mmproj-Qwen4-35B-A3B-BF16.gguf` y el flag `--mmproj`.
- Capacidades bilingues: ingles y chino.
- Soporte de contexto largo (pruebas de 18K tokens con 6/6 en la model card).
- Modo no-thinking con parametros de muestreo especificos para conversaciones multi-turno largas.

## Casos de uso

- Generacion de codigo en produccion: con 9/10 en la suite de codigo y soporte de llama.cpp, puede integrarse en pipelines de revision o autocompletado donde se requiera un modelo de 3B activos con capacidad de 35B.
- Razonamiento matematico asistido: el modo thinking y los resultados de 8/8 en matematicas lo hacen adecuado para resolucion de problemas paso a paso en entornos educativos o de analisis.
- Atencion al cliente bilingue: soporta conversaciones multi-turno en ingles y chino con contexto de hasta 32K tokens y parametros de muestreo ajustados para evitar repeticion entre turnos.
- Analisis de imagenes y documentos: la entrada imagen-texto via mmproj permite describir imagenes, extraer texto o responder preguntas sobre capturas y diagramas.
- Despliegue en hardware de consumo: las cuantizaciones IQ2_XXS (12,84 GB) e IQ3_S (18,45 GB) permiten ejecutar el modelo en GPUs de 12-24 GB manteniendo la tabla PLE en RAM del host.
- Procesamiento de documentos largos: la ventana de 32K tokens y las pruebas de 18K lo habilitan para resumir o extraer informacion de contratos, informes o articulos extensos.
- Asistente de desarrollo local: con llama-server y `--reasoning off`, puede servir como asistente de codigo en local sin dependencia de la nube, con latencia adecuada gracias a los 3B parametros activos.

## Benchmarks y rendimiento

Los datos disponibles en la model card son mediciones internas de KLD frente a BF16 y una "Hard Suite" de 30 pruebas, no benchmarks estandar como MMLU o HumanEval.

| Cuantizacion | VRAM nucleo | PLE (RAM host) | KLD vs BF16 | Hard Suite (30) | Codigo | Matematicas | 18K |
|---|---:|---:|---:|---:|---:|---:|---:|
| KLC-Pro-Q8_XL | 38,23 GB | 21,76 GB | 0,023 | 26/30 (86,7%) | 9/10 | no disponible | 6/6 |
| KLC-Pro-Q4_XL | 25,14 GB | 11,52 GB | 0,047 | 25/30 (83,3%) | 9/10 | no disponible | 6/6 |
| KLC-Ultra-IQ3_S | 18,45 GB | 11,52 GB | 0,116 | 27/30 (90,0%) | no disponible | 8/8 | 6/6 |
| KLC-Ultra-IQ2_XS | 14,02 GB | 11,52 GB | 0,236 | 25/30 (83,3%) | 8/10 | no disponible | 6/6 |
| KLC-Ultra-IQ2_XXS | 12,84 GB | 11,52 GB | 0,286 | 24/30 (80,0%) | no disponible | 7/8 | 6/6 |
| Control uniforme IQ2_XS (no distribuido) | 11,6 GB | 11,52 GB | 0,571 | 9/30 | 1/10 | 1/8 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (nucleo del modelo): desde 12,84 GB (IQ2_XXS) hasta 38,23 GB (Q8_XL).
- La tabla PLE debe residir en RAM del host (11,52 GB con IQ4_NL, 21,76 GB con Q8_0) y no consume VRAM si se aplica el flag `-ot per_layer_token_embd.weight=CPU`.
- GPU objetivo segun la model card: 12-16 GB (IQ2_XXS), 16 GB (IQ2_XS), 24 GB (IQ3_S), 32 GB+ (Q4_XL), 48 GB+ (Q8_XL).
- Cabe en GPU de consumo como RTX 4090 (24 GB) con IQ3_S o inferiores; la advertencia de OOM aplica a GPUs de 16-24 GB si no se usa el flag de offload de PLE.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli) con soporte de split-PLE para Qwen4; se requiere una build con dicha funcionalidad.
- Vision opcional: anadir `--mmproj mmproj-Qwen4-35B-A3B-BF16.gguf` (902,8 MB).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---:|---:|---|---|---|
| Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF | 35B | 3B | 32K | Apache 2.0 | GGUF | Cuantizacion KLC, bilingue en/zh, vision opcional |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 | safetensors | Modelo base sin post-entrenamiento de AnyuLabs |
| AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0 (BF16) | 35B | 3B | no disponible | Apache 2.0 | safetensors | Version maestra BF16 del mismo modelo |
| AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-NVFP4 | 35B | 3B | no disponible | Apache 2.0 | NVFP4 | Cuantizacion NVFP4 del mismo modelo |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no se declara soporte de castellano ni de otros idiomas.
- El modo thinking puede aumentar la latencia y el consumo de tokens; requiere parametros de muestreo distintos (temperature 1.0, top_p 0.95).
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan tasas especificas.
- La cuantizacion IQ2_XXS presenta un KLD de 0,286 frente a BF16 y un 80% en la Hard Suite, con degradacion notable respecto a Q8_XL.
- Es obligatorio usar el flag `-ot per_layer_token_embd.weight=CPU`; sin el, llama.cpp intenta cargar la tabla PLE en VRAM y provoca OOM en GPUs de 16-24 GB.
- No usar PLE-Q2_0 (degradacion de KLD de 7,5x medida).
- Requiere una build de llama.cpp con soporte de Qwen4 split-PLE.
- La licencia Apache 2.0 no impone restricciones comerciales adicionales, pero el uso en produccion debe validar el comportamiento del modelo en el dominio concreto.
- No se documentan sesgos conocidos en la model card.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF
- Modelo base BF16: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Version NVFP4: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-NVFP4
- Version MLX-4bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-4bit
- Version MLX-3bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit
- Version MLX-2bit-24GB: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-2bit-24GB
- Modelo base original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
