# asoba/nehanda-v4-GGUF

## Resumen

Nehanda v4 27B GGUF es la distribucion cuantizada en formato GGUF de Nehanda v4, un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.6-27B. El autor, asoba, publica este repositorio como paso final de una cadena de trabajo que parte de los pesos BF16 de Nehanda v3, fusiona el adaptador LoRA de Nehanda v4 (entrenado con Unsloth y TRL sobre datos de SFT y DPO orientados a "epistemic alignment" y RAG) y exporta el resultado a GGUF usando el llama.cpp incluido en Unsloth.

El modelo conserva la torre de vision del base (se distribuye un proyector `mmproj` de arquitectura CLIP con 27 bloques de vision), por lo que admite entradas de imagen ademas de texto. El checkpoint fusionado en BF16 ocupa 54,7 GB en 12 shards y mantiene exactamente el mismo conjunto de 1.184 claves que la base v3. La metadata GGUF declara arquitectura `qwen35` con 64 bloques y etiqueta de tamano "27B".

Su relevancia practica radica en que ofrece dos niveles de cuantizacion (Q4_K_M y Q3_K_L) que permiten ejecutar un modelo de 27B en GPU de consumo con unos 12 GB de VRAM o en portatiles con 16 GiB de memoria unificada, manteniendo el comportamiento conversacional, el modo de razonamiento y la capacidad multimodal del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (metadata GGUF: `qwen35`, 64 bloques) con torre de vision CLIP y proyector `qwen3vl_merger` |
| Parametros totales | 27B (etiqueta de tamano del GGUF; recuento exacto no disponible) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de uso emplea `-c 4096` |
| Tipos de cuantizacion | Q4_K_M (16,74 GB), Q3_K_L (14,73 GB) y proyector mmproj (0,93 GB); BF16 completo disponible en el repo fuente (54,71 GB) |
| Idiomas soportados | Ingles (`en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors (adaptador LoRA y checkpoint fusionado BF16 en el repo fuente) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3.6-27B: un transformer denso de 64 bloques con torre de vision CLIP integrada y un proyector multimodal `qwen3vl_merger` de 27 bloques de vision. El pipeline de ajuste parte de los pesos BF16 de Nehanda v3, sobre los que se fusiona un adaptador LoRA entrenado con Unsloth 2026.8.18, transformers 5.5.0 y torch 2.10.0+cu128. Los tags del repositorio indican que el entrenamiento combino SFT y DPO, con enfasis en "epistemic alignment" (manejo de premisas falsas y calibracion epistemica) y casos de uso de RAG e investigacion.

La validacion publicada por el autor en el host de compilacion con llama.cpp b13171 (CPU) confirma tres extremos: respuestas correctas ante prompts con fundamento en ambos niveles de cuantizacion, manejo verificado de premisas falsas en la traza de razonamiento muestreada, y diferenciacion de la salida de v4 respecto al GGUF genuino de v3 (es decir, la fusion del adaptador se aplico efectivamente). El checkpoint fusionado conserva el conjunto exacto de 1.184 claves de la base v3 y la torre de vision. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni hiperparametros del ajuste.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat embebida en el GGUF.
- Modo de razonamiento con etiquetas think, verificado en la traza de pensamiento muestreada durante la validacion.
- Manejo de premisas falsas y calibracion epistemica, objetivo declarado del ajuste ("epistemic alignment").
- Capacidad multimodal de entrada: acepta imagenes si se carga el proyector `nehanda-v4-27B.mmproj.gguf` junto con el modelo principal.
- Orientado a flujos de RAG e investigacion, segun los tags del repositorio.
- Compatible con endpoints de inferencia estandar (tag `endpoints_compatible`).
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- Soporte multilingue limitado al ingles segun la model card.

## Casos de uso

- Asistente de investigacion con RAG: el modelo fue ajustado con tags de `rag` y `research`, y su manejo de premisas falsas permite construir asistentes que citan fuentes y rechazan afirmaciones no respaldadas por el contexto recuperado.
- Analisis de documentos con imagenes: cargando el proyector `mmproj`, el modelo puede procesar capturas, diagramas o paginas escaneadas junto con texto, util para extraccion de informacion en pipelines documentales.
- Despliegue en portatiles de 16 GiB: la cuantizacion Q3_K_L (14,73 GB) esta pensada para hosts con memoria unificada limitada, lo que permite ejecutar un 27B localmente con contexto moderado.
- Servicio de chat en GPU de consumo: Q4_K_M (16,74 GB) esta orientado a hosts con offload a GPU de unos 12 GB de VRAM, adecuado para prototipos y demos de un modelo de 27B sin infraestructura de datacenter.
- Evaluacion de robustez epistemica: investigadores pueden usar el modelo para estudiar como un LLM ajustado con DPO responde a preguntas con premisas falsas, comparando trazas de razonamiento frente al base sin ajustar.
- Generacion de texto en ingles con trazabilidad de razonamiento: el modo think embebido permite auditar el proceso de respuesta en aplicaciones donde se requiere justificacion intermedia, aunque el idioma queda restringido al ingles.
- Inferencia en CPU: el autor valido el modelo con llama.cpp en CPU, por lo que es viable para entornos sin GPU en tareas de baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 12 GB de VRAM con offload para Q4_K_M (16,74 GB de pesos); Q3_K_L (14,73 GB) para hosts con 16 GiB de memoria unificada; el BF16 completo (54,71 GB) requiere mas de 48 GB de memoria.
- Proyector de vision: 0,93 GB adicionales solo si se envian imagenes; no es necesario mantenerlo residente en inferencia solo texto.
- GPU recomendadas: no se especifican modelos concretos; por tamano de pesos, Q4_K_M encaja en GPUs de consumo de gama alta con offload y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: si, con Q4_K_M y offload parcial en GPUs de ~12 GB, y con Q3_K_L en equipos de memoria unificada de 16 GiB.
- Opciones de despliegue: llama.cpp (validado con b13171, incluye `llama-cli` con `-st`, `-c` y `--temp`), y por formato GGUF es compatible con el ecosistema llama.cpp (Ollama, servidores GGUF); el repo fuente en safetensors permite vLLM o TGI sobre el BF16.
- Latencia y throughput: no disponibles; la validacion se realizo en CPU sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nehanda v4 27B GGUF (este) | 27B | No disponible | Apache 2.0 | GGUF, safetensors | Ajuste LoRA (SFT+DPO) sobre Qwen3.6-27B, multimodal, solo ingles |
| Qwen/Qwen3.6-27B (base) | 27B | No disponible | No disponible | safetensors | Modelo base sin ajuste; referencia directa de comparacion |
| asoba/nehanda-v3-27b | 27B | No disponible | No disponible | safetensors | Version anterior sin el adaptador v4; el autor confirma salidas distintas |
| asoba/nehanda-v4-27B | 27B | No disponible | No disponible | safetensors (LoRA) | Repo fuente del adaptador antes de fusionar y cuantizar |

No se dispone de datos de rendimiento comparado con alternativas de otros autores; la comparativa se limita a los modelos de la misma familia publicados por el autor.

## Limitaciones y advertencias

- Idioma: la model card declara unicamente ingles; el rendimiento en castellano no esta verificado.
- Longitud de contexto: no documentada en el repositorio; el ejemplo de uso fija 4096 tokens, por lo que contextos mayores deben validarse empiricamente.
- Riesgo de alucinacion: aunque el ajuste persigue "epistemic alignment" y el autor verifico manejo de premisas falsas en una muestra, no hay benchmarks publicados que cuantifiquen la tasa de alucinacion.
- Recuento de parametros: la plataforma advierte que el recuento no esta verificado; el tamano "27B" procede de la etiqueta del GGUF, no de un conteo confirmado.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.6-27B y de los datos de entrenamiento del adaptador, no detalladas en la informacion disponible.
- Madurez: repositorio con 187 descargas y 0 likes, creado y actualizado en diciembre de 2026; validacion limitada a pruebas en CPU con llama.cpp, sin evaluacion en produccion ni en GPU.
- Capacidades no confirmadas: no hay evidencia de soporte de tool calling, function calling ni flujos de agentes; no asumirlos sin pruebas propias.
- Vision: requiere cargar el `mmproj`; el comportamiento multimodal no esta cuantificado en la documentacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/asoba/nehanda-v4-GGUF
- Repo fuente del adaptador LoRA: https://huggingface.co/asoba/nehanda-v4-27B
- Pesos base v3: https://huggingface.co/asoba/nehanda-v3-27b
- Modelo base original: https://huggingface.co/Qwen/Qwen3.6-27B
