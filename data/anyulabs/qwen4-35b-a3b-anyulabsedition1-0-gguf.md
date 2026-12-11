# AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF

## Resumen

Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF es la distribucion cuantizada en formato GGUF del modelo Qwen4-35B-A3B-AnyuLabsEdition1.0, un post-entrenamiento bilingue (ingles y chino) realizado por AnyuLabs sobre el modelo base Qwen/Qwen4-35B-A3B de Alibaba. Se trata de un transformer de tipo Mixture-of-Experts (MoE) con 35.896.231.808 parametros totales y aproximadamente 3.000 millones de parametros activos por token (denotado por el sufijo A3B), orientado a conversacion, generacion de codigo, uso de herramientas y entrada multimodal de imagen y texto.

La relevancia de esta publicacion reside en su metodologia de cuantizacion: AnyuLabs aplica una tecnica propia denominada KLC (Kullback-Leibler Calibration) que preserva a mayor precision las capas sensibles (control, atencion, router y frontera, en torno al 8% del total) mientras comprime los expertos enrutados del MoE. Segun la model card, esto evita el colapso de precision que sufren las cuantizaciones uniformes de 2 bits y permite desplegar el modelo en GPUs de consumo de 12 a 24 GB manteniendo una divergencia KL frente a BF16 entre 0,023 y 0,286 segun el nivel de compresion.

El repositorio incluye una matriz de ficheros GGUF (desde Q8_XL de 38,23 GB hasta IQ2_XXS de 12,84 GB), una tabla PLE (Per-Layer Embeddings) separada que se descarga a RAM de host para no consumir VRAM, y un proyector multimodal `mmproj` de 902,8 MB para entrada de vision. La licencia es Apache 2.0, heredada del modelo base, sin restricciones comerciales adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con PLE (Per-Layer Embeddings) separables |
| Parametros totales | 35.896.231.808 |
| Parametros activos | aproximadamente 3.000 millones (sufijo A3B; cifra no desglosada en la informacion disponible) |
| Longitud de contexto | 32.768 tokens en el ejemplo de despliegue; contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | KLC-Pro-Q8_XL, KLC-Pro-Q4_XL, KLC-Ultra-IQ3_S, KLC-Ultra-IQ2_XS, KLC-Ultra-IQ2_XXS; PLE en Q8_0 e IQ4_NL; mmproj en BF16 |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo maestro en BF16 y otras variantes NVFP4 y MLX estan en repos separados |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer con capas de mezcla de expertos (MoE), en la que solo una fraccion reducida de los parametros (los expertos enrutados) se activa por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. La variante Edition1.0 de AnyuLabs incorpora un post-entrenamiento bilingue (ingles y chino) orientado a conversacion, codigo y uso de herramientas, con supresion de repeticion entre turnos aprendida en los pesos, lo que permite prescindir del `presence_penalty=1.5` del modelo base en conversaciones multi-turno largas.

Una innovacion destacable es el uso de PLE (Per-Layer Embeddings): una tabla de embeddings de 11,52 a 21,76 GB que puede mantenerse en RAM de host mediante el flag `-ot per_layer_token_embd.weight=CPU`, liberando VRAM en GPUs de 12 a 24 GB. La cuantizacion KLC de AnyuLabs protege las capas de control, atencion, router y frontera a mayor precision y comprime los expertos enrutados, con calibracion basada en divergencia KL frente a BF16. El modelo soporta modo de razonamiento (thinking mode) activable mediante `--reasoning on`, con parametros de muestreo distintos al modo no-thinking. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento en cadena de pensamiento mediante modo thinking (`--reasoning on`), con etiquetas think.
- Generacion y comprension de codigo (la model card reporta 9/10 en la suite de codigo para varias cuantizaciones).
- Razonamiento matematico (8/8 en la suite de matematicas para IQ3_S).
- Entrada multimodal de imagen y texto mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` y el flag `--mmproj`.
- Uso de herramientas y function calling (tag `tool-use`).
- Capacidades de agente y razonamiento multi-paso.
- Soporte de contexto largo de hasta 32.768 tokens en el ejemplo de despliegue.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno largas en ingles y chino con contexto de 32.768 tokens, y la supresion de repeticion aprendida en pesos evita aplicar penalizaciones manuales que degradan respuestas largas.
- Generacion de codigo en produccion: con 9/10 en la suite de codigo de la model card y soporte de tool calling, puede integrarse en pipelines de CI/CD para autocompletado, revision de parches o generacion de tests.
- Asistente de razonamiento con modo thinking: activando `--reasoning on` con temperatura 1,0 y top_p 0,95, el modelo produce cadenas de razonamiento adecuadas para tareas de matematicas y logica complejas.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantizacion IQ3_S (18,45 GB de VRAM) con PLE en RAM de host permite servir el modelo en una GPU de 24 GB como la RTX 4090, con 27/30 en la suite de evaluacion.
- Procesamiento de documentos con imagenes: usando el proyector mmproj, el modelo puede extraer informacion de capturas, diagramas o formularios en flujos de image-text-to-text.
- Agentes autonomos con herramientas: el soporte de function calling y razonamiento multi-paso permite construir agentes que consultan APIs, ejecutan codigo y planifican tareas en entornos controlados.
- Servicio local con llama.cpp, Ollama o LM Studio: los ficheros GGUF y la tabla PLE separada facilitan el despliegue en entornos sin GPUs de datacenter, manteniendo la tabla PLE en RAM de host.

## Benchmarks y rendimiento

La model card reporta resultados de una "Hard Suite" de 30 tareas y divergencia KL frente a BF16. No se publican resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

| Cuantizacion | VRAM nucleo | PLE (RAM host) | KLD vs BF16 | Hard Suite (30) | Codigo | Matematicas | Contexto 18K |
|---|---:|---:|---:|---:|---:|---:|---:|
| KLC-Pro-Q8_XL | 38,23 GB | 21,76 GB | 0,023 | 26/30 (86,7%) | 9/10 | no disponible | 6/6 |
| KLC-Pro-Q4_XL | 25,14 GB | 11,52 GB | 0,047 | 25/30 (83,3%) | 9/10 | no disponible | 6/6 |
| KLC-Ultra-IQ3_S | 18,45 GB | 11,52 GB | 0,116 | 27/30 (90,0%) | no disponible | 8/8 | 6/6 |
| KLC-Ultra-IQ2_XS | 14,02 GB | 11,52 GB | 0,236 | 25/30 (83,3%) | 8/10 | no disponible | 6/6 |
| KLC-Ultra-IQ2_XXS | 12,84 GB | 11,52 GB | 0,286 | 24/30 (80,0%) | no disponible | 7/8 | 6/6 |
| Control uniforme IQ2_XS (no distribuido) | 11,6 GB | 11,52 GB | 0,571 | 9/30 (30,0%) | 1/10 | 1/8 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 12,84 GB (IQ2_XXS) y 38,23 GB (Q8_XL) para el nucleo del modelo, mas la tabla PLE en RAM de host (11,52 a 21,76 GB) y el proyector mmproj de 902,8 MB si se usa vision.
- GPU recomendadas: 48 GB o mas (A6000, A100 80 GB, H100) para Q8_XL; 32 GB o mas (A100 40 GB, RTX 5090) para Q4_XL; 24 GB (RTX 4090, A10G, L4 con 24 GB) para IQ3_S; 16 GB (RTX 4080, RTX 4060 Ti 16 GB) para IQ2_XS; 12-16 GB para IQ2_XXS.
- Cabe en GPU de consumo: si, desde IQ2_XXS en 12-16 GB hasta IQ3_S en 24 GB, siempre que la tabla PLE se mantenga en RAM de host.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama, LM Studio; requiere una build de llama.cpp con soporte de split-PLE de Qwen4.
- Flag obligatorio: `--ple <PLE_FILE> -ot per_layer_token_embd.weight=CPU`; sin el, llama.cpp intenta cargar la tabla PLE en VRAM y produce OOM en GPUs de 16-24 GB.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF | 35,9B totales, ~3B activos | 32.768 en ejemplo | Apache 2.0 | GGUF, NVFP4, MLX, BF16 | Cuantizacion KLC, PLE separables, vision opcional |
| Qwen/Qwen4-35B-A3B (base) | 35,9B totales, ~3B activos | no disponible | Apache 2.0 | pesos BF16 | Sin post-entrenamiento bilingue de AnyuLabs ni cuantizacion KLC |
| AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0 (BF16 maestro) | 35,9B totales, ~3B activos | no disponible | Apache 2.0 | BF16 | Misma edition, sin cuantizar; requiere mas VRAM |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo bilingue ingles-chino, el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos generativos; no se reportan evaluaciones especificas de factualidad.
- Limitaciones de contexto: el ejemplo de despliegue usa 32.768 tokens; el contexto maximo del modelo base no se especifica.
- Limitaciones de idioma: solo se declaran ingles y chino; el castellano no figura entre los idiomas soportados oficialmente.
- Restricciones de licencia: Apache 2.0 sin clausulas comerciales adicionales, atribucion ni limites de uso; se hereda del modelo base Qwen/Qwen4-35B-A3B.
- Caveat critico de despliegue: es obligatorio pasar `--ple` y `-ot per_layer_token_embd.weight=CPU`; sin ello se produce OOM en GPUs de 16-24 GB.
- No usar PLE-Q2_0: la model card reporta una degradacion de KLD de 7,5x.
- La cuantizacion IQ2_XXS presenta KLD de 0,286 frente a BF16, lo que puede degradar tareas sensibles a precision.
- Requiere una build de llama.cpp con soporte de split-PLE de Qwen4; versiones sin ese soporte no cargaran el modelo.
- El modelo tiene 0 likes y 4.561 descargas en el momento de la consulta, lo que sugiere adopcion limitada y poca validacion comunitaria independiente.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF
- Modelo maestro BF16: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Variante NVFP4: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-NVFP4
- Variante MLX-4bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit
- Variante MLX-2bit-24GB: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-2bit-24GB
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
