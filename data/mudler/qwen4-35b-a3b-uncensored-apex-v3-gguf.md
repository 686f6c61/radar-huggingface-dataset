# mudler/Qwen4-35B-A3B-Uncensored-APEX-v3-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-APEX-v3-GGUF es un conjunto de cuatro cuantizaciones GGUF (Mini, Compact, Balanced y Quality) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicado por mudler, autor vinculado al equipo de LocalAI y al proyecto APEX. El modelo base es un MoE (mixture-of-experts) de la familia Qwen4 con 35B de parametros totales y 3B activos, y esta version ha sido "ablacionada" (uncensored), es decir, se ha eliminado el filtrado de seguridad para permitir respuestas sin rechazos.

El aporte principal de esta ficha no es el modelo en si, sino la metodologia de cuantizacion APEX: en lugar de forzar un unico tipo de bloque para todos los pesos, se asigna un tipo de llama.cpp (stock) por tensor y por bloque, y despues se aplica un encoder estilo GPTQ con feedback de error de covarianza completa sobre los tensores de expertos enrutados. El resultado son ficheros que se cargan en llama.cpp sin modificaciones y que, segun el autor, quedan mas cerca del BF16 que alternativas de terceros de tamano similar.

El rango de tamanos va de 27,22 GB (Mini) a 36,03 GB (Quality), todos por debajo de un Q8_0 completo. El modelo esta pensado para despliegues locales con llama.cpp y llama-server, con soporte de plantillas Jinja y endpoints compatibles con la API de OpenAI. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), con bloque `nextn` de prediccion multi-token en la capa 40 |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub); nombre comercial: 35B |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF stock de llama.cpp, con receta APEX por tensor/bloque: IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, IQ4_NL, Q4_K, Q5_K, Q6_K, Q8_0 segun tier |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (912 tensores, incluye `per_layer_token_embd` a IQ4_NL y bloque 40) |

Tabla de ficheros disponibles:

| Tier | Fichero | Tamano (GB) | USO |
|---|---|---:|---|
| Mini | `Qwen4-35B-A3B-Uncensored-APEX-v3-Mini-MFD.gguf` | 27,22 | El mas pequeno; mayor perdida frente a BF16 |
| Compact | `Qwen4-35B-A3B-Uncensored-APEX-v3-Compact-KTD.gguf` | 29,51 | Intermedio entre Mini y Balanced |
| Balanced | `Qwen4-35B-A3B-Uncensored-APEX-v3-Balanced-BC.gguf` | 32,79 | Equiparable al mejor archivo de terceros de su tamano |
| Quality | `Qwen4-35B-A3B-Uncensored-APEX-v3-Quality-Q4f.gguf` | 36,03 | El mas cercano a BF16 de los cuatro |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen4, identificado en el nombre como Qwen4-35B-A3B: 35B de parametros nominales, de los que aproximadamente 3B se activan por token. La arquitectura incluye un bloque `nextn` de prediccion multi-token en la capa 40 (30 tensores), que el resto de GGUF publicados de terceros no incluye (suelen quedarse en 882 tensores frentes a los 912 de estos ficheros). El autor advierte de que no ha probado decodificacion especulativa con ese bloque. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

El proceso de cuantizacion es la parte tecnicamente distintiva: APEX asigna un tipo de bloque llama.cpp (por ejemplo IQ2_S, IQ3_XXS, IQ4_XS, Q4_K, Q5_K) por tensor y por bloque, eligiendo precision de forma heterogenea segun la sensibilidad de cada tensor. Despues, tras `llama-quantize`, un encoder estilo GPTQ con feedback de error de covarianza completa reajusta los enteros almacenados y las escalas de bloque dentro de esos mismos tipos stock para minimizar la desviacion de la salida de capa frente a BF16, no de los pesos en si. El fichero resultante sigue siendo GGUF estandar y llama.cpp no necesita cambios. Se uso una importance matrix (imatrix) publicada en el repositorio (`imatrix/Qwen4-35B-A3B-Uncensored-APEX-v2-imatrix.gguf`, 389.494.336 bytes), calculada sobre los pesos BF16 del modelo con 1.512 chunks de 512 tokens.

Todas las variantes comparten: `token_embd` a Q5_K; `output.weight` a Q6_K en Mini, Compact y Balanced, y Q8_0 en Quality; `per_layer_token_embd` a IQ4_NL (11,52 GB, una parte importante de cada fichero); y expertos enrutados de la capa 40 a Q4_K. Los tipos concretos de expertos enrutados varian por tier (Mini: IQ2_S/IQ3_XXS/IQ3_S; Compact: IQ3_S/IQ4_XS/Q4_K; Balanced: IQ4_XS/Q4_K/Q5_K; Quality: Q4_K/Q5_K).

## Capacidades

- Generacion de texto conversacional en formato chat, compatible con plantillas Jinja (`llama-server --jinja`) y endpoints compatibles con OpenAI.
- Modelo MoE de 35B con 3B activos: latencia de decodificacion propia de un modelo de 3B activos, con capacidad expresiva de 35B.
- Sin filtrado de seguridad (uncensored): responde a peticiones que modelos alineados rechazarian.
- No incluye proyector de vision en el repositorio; el autor no probo entrada de imagenes.
- Soporte de tool calling / function calling: no disponible explicitamente en la documentacion; depende de la plantilla del modelo base.
- Capacidades de agente y razonamiento multi-paso: no verificadas en la documentacion (el autor menciona "agentic text" solo como conjunto de evaluacion de cuantizacion).
- Capacidades multilingues: no disponibles.
- Etiquetas think / modo razonamiento: no documentadas en la informacion disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de 24 GB o 32 GB: las variantes Mini (27,22 GB) y Compact (29,51 GB) permiten ejecutar un modelo de 35B con 3B activos en tarjetas como RTX 3090/4090 con offload parcial o en GPUs de 32 GB con llama.cpp, manteniendo buena fidelidad frente a BF16.
- Servidor de chat con API compatible con OpenAI: `llama-server -m <fichero> --jinja` expone endpoints compatibles, util para integrar el modelo detras de aplicaciones existentes sin cambiar el cliente.
- Investigacion sobre cuantizacion de MoE: el repositorio incluye el imatrix publicado y la receta por tier, lo que permite reproducir y comparar el metodo APEX frente a cuantizaciones stock mediante `llama-quantize --imatrix`.
- Comparativa experimental de tecnicas de compresion: los cuatro tiers (27,22 a 36,03 GB) ofrecen puntos de Trade-off de tamano frente a divergencia KL respecto a BF16, utiles para estudios de cuantizacion.
- Generacion de texto sin censura para casos de investigacion en seguridad, red-teaming o analisis de contenido: el modelo base es una ablacion (uncensored) y puede usarse para evaluar como modelos sin filtros responden a peticiones sensibles en un entorno controlado.
- Pipeline de generacion de codigo o texto conversacional en entornos sin conectividad externa (air-gapped): al ser GGUF stock, se ejecuta en llama.cpp/llama-cli sobre CPU o GPU sin dependencias adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas en la informacion disponible. El autor indica explicitamente que no hay evaluaciones de tareas ni benchmarks de velocidad para estos ficheros.

Lo unico documentado son metricas de divergencia KL frente a una copia BF16 del modelo, medidas sobre texto publico (ocho conjuntos de scoring):

| Aspecto | Resultado declarado |
|---|---|
| Mini frente a terceros de su tamano | 33% menos divergencia KL que el mejor archivo de terceros evaluado |
| Compact frente a terceros de su tamano | 20% menos divergencia KL que el mejor archivo de terceros evaluado |
| Balanced frente a terceros de su tamano | Empata con el mejor archivo de terceros |
| Quality frente a terceros de su tamano | 3% menos divergencia KL; la mejora procede de texto en prosa, empata en texto agentico |
| Todos los tiers frente a Q8_0 | Cada tier esta mas lejos de BF16 que un Q8_0 simple del modelo (esperado en 3/4 bits) |

## Requisitos de hardware

- VRAM estimada: el tamano del fichero es el minimo; en ejecucion hay que sumar contexto y buffers. Rango de 27,22 GB (Mini) a 36,03 GB (Quality) en disco. El `per_layer_token_embd` ocupa 11,52 GB y el autor lo mantuvo en memoria del sistema con `-ot per_layer_token_embd=CPU`, lo que reduce la VRAM necesaria a costa de RAM.
- GPU recomendadas: no se han publicado pruebas de rendimiento por GPU. Por tamano, las variantes Mini/Compact encajan mejor en GPUs de 32 GB o con offload CPU-GPU; las variantes Balanced y Quality se acercan al limite de una GPU de 40 GB o 48 GB.
- Cabe en consumer GPU: Mini (27,22 GB) y Compact (29,51 GB) pueden caber en RTX 3090/4090 (24 GB) solo con offload parcial a CPU o cuantizacion adicional; en gamas de 32 GB (RTX 5090 o similar) la variante Compact seria la opcion mas realista.
- Opciones de despliegue: llama.cpp (compilacion con commit `cbe12fce` o posterior, que incluye la arquitectura Qwen4) y llama-server (`--jinja` para plantillas). El autor indica que no probo backends Metal, Vulkan, ROCm ni solo-CPU.
- Latencia y throughput: no disponibles; no se han publicado benchmarks de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-APEX-v3 (este) | 35B (3B activos), 56,38B en metadatos Hub | no disponible | Sin evals de tarea; KL frente a BF16 similar o mejor que terceros de su tamano | Apache 2.0 | GGUF 27,22-36,03 GB en llama.cpp |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | mismo modelo base | no disponible | Es la referencia BF16 de este repositorio | no disponible en el repo evaluado | Pesos base |
| GGUF oficiales de Qwen4 | mismo modelo base | no disponible | 882 tensores (sin bloque `nextn`); no incluyen block 40 | no disponible | GGUF oficiales |
| Archivos GGUF de terceros de tamano comparable | mismo modelo base | no disponible | Este autor los evaluo y queda por encima o empata en divergencia KL | no disponible | En el Hub |

## Limitaciones y advertencias

- Modelo uncensored (ablated): no aplica filtrado de seguridad, lo que puede producir respuestas a peticiones sensibles. El autor recomienda usarlo de forma responsable.
- Sin evaluaciones de tareas ni de velocidad: no hay datos objetivos de razonamiento, codigo, matematicas ni throughput.
- La imatrix fue calculada con un dataset no publicado (etiqueta `apex_v2`), lo que limita la reproducibilidad de la cuantizacion.
- No se ha probado decodificacion especulativa con el bloque `nextn` (capa 40, 30 tensores).
- No probados backends diferentes de llama.cpp (Metal, Vulkan, ROCm, CPU-only) ni configuraciones de velocidad/memoria distintas de la usada en el scoring.
- Sin proyector de vision: no hay capacidad multimodal de imagen.
- Idiomas no especificados; el soporte multilingue no esta documentado.
- Contexto maximo no documentado.
- Requisitos de RAM/VRAM dependen de si se mantiene el `per_layer_token_embd` (11,52 GB) en GPU o en CPU; el comportamiento esperado fuera de la configuracion documentada no se ha validado.
- Licencia Apache 2.0: permite uso comercial, pero el estado uncensored y la ausencia de evals de seguridad implican que el usuario asume la responsabilidad de filtrado aguas abajo.

## Enlaces

- Ficha del modelo en Hugging Face: https://huggingface.co/mudler/Qwen4-35B-A3B-Uncensored-APEX-v3-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Equipo LocalAI: https://github.com/mudler/LocalAI
- Proyecto APEX: https://github.com/localai-org/apex-quant
- Commit de llama.cpp usado para el scoring: https://github.com/ggml-org/llama.cpp/commit/cbe12fcefd4a7380bc3fafce8b91f6309e0f79f4
- Importance matrix incluida en el repositorio: `imatrix/Qwen4-35B-A3B-Uncensored-APEX-v2-imatrix.gguf` (389.494.336 bytes, sha256 `d9643fd9abbbfb1b433c6c600811be145a9d467b6d00f1186a12b045d9305366`)
