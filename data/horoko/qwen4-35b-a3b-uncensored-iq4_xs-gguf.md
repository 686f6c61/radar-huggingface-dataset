# Horoko/Qwen4-35B-A3B-Uncensored-IQ4_XS-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-IQ4_XS-GGUF es una cuantización en formato GGUF del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario Horoko. Se trata de una variante "uncensored" (sin los filtros de alineamiento habituales) del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.896.231.808 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, según indica el sufijo A3B del nombre. El repositorio ocupa 21,4 GB y emplea la cuantización IQ4_XS de llama.cpp con una matriz de importancia (imatrix) de Unsloth.

El interés de esta ficha reside en que documenta un artefacto de cuantización de bajo nivel de bits pensado para ejecución local con llama.cpp, no un modelo original. La receta de cuantización es explícita: conversión desde BF16 con `convert_hf_to_gguf.py --outtype bf16 --no-ple`, cuantización con `llama-quantize --imatrix imatrix_unsloth.gguf --tensor-type-file tensor-types.txt --token-embedding-type q5_K --output-tensor-type q6_K`, y tipos de tensor por capa que elevan a Q5_K las proyecciones `ffn_down_exps` de las capas 8 a 33 y a Q8_0 las proyecciones de atención y las `shexp`.

La relevancia es doble: por un lado, permite ejecutar un MoE de 35B con activación de 3B en hardware de consumo razonablemente equipado gracias a la cuantización de 4 bits; por otro, el modelo incluye componentes adicionales (tabla n-gram de 20B, bloque MTP y proyector multimodal) que se distribuyen por separado y que hay que orquestar manualmente en llama.cpp o en el motor Strata. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), con bloque MTP y componentes auxiliares (tabla n-gram PLE, proyector multimodal) |
| Parametros totales | 35.896.231.808 |
| Parametros activos | Aproximadamente 3.000 millones (sufijo A3B) |
| Longitud de contexto | 131.072 tokens en la invocación de ejemplo con llama.cpp; 1.048.576 tokens según el motor Strata (no verificado de forma independiente) |
| Tipos de cuantizacion | IQ4_XS (principal), con mezcla de Q5_K, Q6_K, Q8_0 y BF16 por tipo de tensor; token embedding en q5_K; output tensor en q6_K |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (21,4 GB); el modelo base está en BF16 |
| Modelo base | OpenUncensored/Qwen4-35B-A3B-Uncensored (revisión 0ad3fb676e2fc7427bb7ef6e6e18051b5ac8ee58) |
| Herramienta de cuantizacion | llama.cpp b12973 |
| Matriz de importancia | imatrix_unsloth.gguf (Unsloth, para Qwen4-35B-A3B) |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de 35.896 millones de parámetros totales con unos 3.000 millones activos por token, lo que sitúa su coste de cómputo por token en el orden de un modelo denso de 3B pese a almacenar 35B de pesos. La model card del repositorio de cuantización no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo etapas de RLHF o DPO; esa información correspondería al modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored y no está incluida en la información proporcionada.

La receta de cuantización sí es explícita y constituye el principal valor técnico del artefacto. Se convierte el checkpoint BF16 con `convert_hf_to_gguf.py` en modo `--outtype bf16 --no-ple` (excluyendo la tabla PLE del fichero principal), y se cuantiza con `llama-quantize` aplicando una matriz de importancia de Unsloth y un fichero de tipos de tensor por capa. Los tipos aplicados son: `ffn_gate_exps` y `ffn_up_exps` en IQ4_XS; `ffn_down_exps` en Q4_K por defecto pero elevado a Q5_K en las capas 8 a 33; `attn_q`, `attn_k`, `attn_v`, `attn_output`, `ffn_*_shexp` y `ssm_*` en Q8_0; `attn_qkv_gate`, `hc_*_up` y el bloque `blk.40` en Q5_K o Q6_K; y `indexer.(q|k)_proj` y `ple_(key|value)` en BF16. La presencia de tensores `ssm_*` e `indexer_*` sugiere componentes de estado recurrente o de indexación de contexto largo en la arquitectura del modelo base, aunque la información disponible no permite confirmar su función exacta.

El fichero GGUF contiene el tronco del modelo y el bloque MTP en línea (`blk.40`), pero no la tabla n-gram PLE de 20B. Esa tabla, el proyector multimodal (`mmproj-F16.gguf`) y el sidecar MTP (`MTP/mtp-Qwen4-35B-A3B-Q8_0.gguf`) se toman del repositorio `unsloth/Qwen4-35B-A3B-GGUF` en la revisión 85a51187d937d87d799be9a10fa30732ee31432c, junto con `engram/Qwen4-35B-A3B-engram-Q8_0.gguf_file`.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del repositorio.
- Razonamiento de múltiples pasos y modo de pensamiento: el bloque MTP en línea (`blk.40`) y el sidecar MTP apuntan a decodificación especulativa o a un cabezal de predicción multi-token, aunque la model card no describe su comportamiento en detalle.
- Procesamiento multimodal: el repositorio incluye referencia a `mmproj-F16.gguf`, lo que indica soporte de entrada de imágenes a través del proyector del modelo base.
- Contexto largo: la invocación de ejemplo configura 131.072 tokens, y el motor Strata anuncia hasta 1.048.576 tokens.
- Ejecución local en llama.cpp con `llama-server`, con soporte de flash attention (`-fa on`) y caché KV cuantizada (`-ctk q8_0 -ctv q8_0`).
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas), lo que facilita su integración tras una API compatible con OpenAI.
- Variante sin censura: el modelo base está etiquetado como "Uncensored", por lo que se espera menor rechazo de peticiones, aunque no se documentan los detalles del proceso de desalineamiento.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local de un MoE de 35B en una estación de trabajo con GPU de consumo: la cuantización IQ4_XS reduce el peso a 21,4 GB, de modo que un equipo con 24 GB de VRAM puede cargar el tronco y delegar la tabla PLE a CPU con `-ot per_layer_token_embd=CPU`, tal como muestra la invocación de ejemplo.
- Servidor de conversación multi-turno con contexto largo: con `-c 131072` y caché KV en q8_0, el modelo puede mantener sesiones de chat extensas o procesar documentos largos sin truncar, siempre que la memoria lo permita.
- Investigación sobre alineamiento y censura: al ser una variante "uncensored", sirve para estudiar diferencias de comportamiento frente al Qwen4-35B-A3B original en tareas de rechazo, sesgo y cumplimiento de instrucciones.
- Evaluación de recetas de cuantización: el repositorio documenta tipos de tensor por capa y el uso de imatrix de Unsloth, lo que lo convierte en un caso de estudio reproducible para comparar IQ4_XS con otras mezclas (Q4_K_M, Q5_K_M) sobre el mismo modelo base.
- Procesamiento de documentos con componente visual: gracias al proyector `mmproj-F16.gguf`, puede emplearse en tareas de descripción de imágenes o extracción de información de capturas y figuras, aunque la calidad multimodal no está documentada.
- Integración en pipelines con API compatible: la etiqueta `endpoints_compatible` permite exponer el modelo tras `llama-server` y consumirlo desde aplicaciones que esperan una interfaz tipo OpenAI, útil para prototipos internos.
- Experimentación con decodificación especulativa: el sidecar MTP y el drafter `RadixArk/Qwen4-35B-A3B-Dflash2` mencionado para Strata permiten probar aceleración de inferencia en el motor Strata.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF pesa 21,4 GB; con caché KV en q8_0 a 131.072 tokens el consumo adicional es considerable y depende del número de capas y cabezas KV, dato no disponible. Para contexto corto, 24 GB de VRAM son el mínimo práctico si se mantiene el tronco en GPU.
- La tabla PLE de 20B no está incluida en el GGUF y se carga por separado; la invocación de ejemplo la fija en CPU con `-ot per_layer_token_embd=CPU`, lo que reduce la presión sobre la VRAM a costa de latencia.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para el tronco con contexto moderado; A100 40/80 GB o H100 para contexto completo de 131K o 1M y para evitar offload a CPU.
- Cabe en GPU de consumo: sí, en modelos de 24 GB con contexto recortado y offload parcial; en GPUs de 16 GB requeriría offload sustancial a RAM del sistema.
- Opciones de despliegue: llama.cpp b12973 (probado por el autor, con CUDA), `llama-server` con `--ple`, `--mmproj`, `-fa on`, `-ctk q8_0`, `-ctv q8_0`, `--load-mode mmap`, `--lazy-mode on`; motor Strata con `tools/qwen4_split_gguf.py` y `tools/iq_pack.py --compat-bf16`. No se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. La activación de solo ~3.000 millones de parámetros por token debería dar un throughput alto en relación con el tamaño total, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| Horoko/Qwen4-35B-A3B-Uncensored-IQ4_XS-GGUF | 35,9B | ~3B | 131K (1M en Strata) | GGUF IQ4_XS (21,4 GB) | Apache 2.0 | Cuantización de terceros, sin descargas ni benchmarks |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35,9B | ~3B | No disponible | BF16 (safetensors) | Apache 2.0 | Modelo base sin cuantizar; requiere ~72 GB en BF16 |
| unsloth/Qwen4-35B-A3B-GGUF | 35,9B | ~3B | No disponible | GGUF (varias cuantizaciones) | Apache 2.0 | Origen de la imatrix, del mmproj, del sidecar MTP y de la tabla PLE usados aquí |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible | No disponible | No disponible | No disponible | No disponible | Drafter para decodificación especulativa en Strata |

## Limitaciones y advertencias

- El repositorio no registra descargas ni likes y fue creado y actualizado el mismo día (2026-12-04), por lo que no hay evidencia de uso ni validación por parte de la comunidad.
- No se han publicado benchmarks ni evaluaciones de calidad de la cuantización IQ4_XS frente al BF16 original; la degradación por cuantización es esperable, especialmente en tareas de razonamiento y código.
- La variante "uncensored" implica menor rechazo de contenido sensible; en producción debe acompañarse de filtros propios si el caso de uso lo requiere.
- La licencia Apache 2.0 se hereda del modelo base, pero el proceso de desalineamiento puede afectar a las garantías habituales de uso responsable; conviene revisar los términos del modelo base.
- La tabla PLE de 20B, el proyector multimodal y el sidecar MTP no están incluidos en el GGUF y deben descargarse por separado desde `unsloth/Qwen4-35B-A3B-GGUF`; una configuración incorrecta de rutas impide el arranque.
- El contexto de 1M tokens solo está documentado para el motor Strata, no para llama.cpp; en llama.cpp el ejemplo usa 131.072 tokens.
- Los idiomas soportados no están declarados en el repositorio.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse empíricamente antes de un despliegue en producción.
- La inferencia requiere una versión concreta de llama.cpp (b12973) y flags específicos (`--ple`, `--no-mmproj-offload`, `-ot per_layer_token_embd=CPU`); versiones distintas pueden no reproducir el comportamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Horoko/Qwen4-35B-A3B-Uncensored-IQ4_XS-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Repositorio de cuantizaciones de referencia (imatrix, mmproj, MTP, PLE): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Drafter para decodificación especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Strata: https://github.com/Niko1221/Strata
- llama.cpp (versión b12973 citada por el autor): no disponible enlace directo en la información proporcionada
