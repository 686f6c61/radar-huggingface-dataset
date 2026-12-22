# chronic-frolic/Qwen4-35B-A3B-OpenUncensored-UD-Q4_K_M-GGUF

## Resumen

Qwen4-35B-A3B-OpenUncensored-UD-Q4_K_M-GGUF es una cuantización GGUF de tipo UD-Q4_K_M del modelo Qwen4-35B-A3B en su variante sin censura publicada por OpenUncensored. Lo distribuye el usuario chronic-frolic como build independiente: parte del fichero UD-Q4_K_M de unsloth (commit `3260a77`) y sustituye únicamente los 78 tensores que modifica la edición de OpenUncensored (capas 8-33: 20 `ssm_out`, 6 `attn_output`, 26 `ffn_down_shexp` y 26 `ffn_down_exps`), cuantizados desde los pesos BF16 de OpenUncensored con la matriz de importancia publicada por unsloth.

La arquitectura es un transformer híbrido con mezcla de expertos (MoE) y capas SSM, con aproximadamente 56.376 millones de parámetros totales en los metadatos del Hub y una activación nominal de 3B según el nombre del modelo. El repositorio ocupa 36,1 GB repartido en dos shards GGUF y un proyector de visión BF16 (`mmproj-BF16.gguf`), lo que habilita el pipeline `image-text-to-text`.

Su relevancia es práctica: el autor reporta una divergencia media (KLD) de 0,0334 frente al modelo sin cuantizar de referencia, un 45 % menor que el Q4_K_M propio de OpenUncensored (0,0610) y menor que el UD-Q4_K_M sin parchear de unsloth (0,0709), en un fichero ligeramente más pequeño (35,2 GB frente a 36,0 GB). Incluye además la capa borrador MTP actualizada de Qwen (commit de 2026-12-07), que mejora la aceptación de borradores en decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE y capas SSM (según etiquetas y nombres de tensores: `ssm_out`, `attn_output`, `ffn_down_exps`, `ffn_down_shexp`) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B nominales y 3B activos según el nombre del modelo |
| Parametros activos | 3B (según el identificador A3B; no se detalla en la model card) |
| Longitud de contexto | 384k tokens en las pruebas del autor; 131.072 configurados en el ejemplo de llama.cpp |
| Tipos de cuantizacion | UD-Q4_K_M (mezcla de Q8_0, Q5_K y Q6_K según el slot elegido por unsloth); proyector de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards) más `mmproj-BF16.gguf` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atención, capas SSM y bloques MoE con expertos compartidos (`ffn_down_shexp`) y enrutados (`ffn_down_exps`). El build conserva íntegro el fichero de unsloth salvo los 78 tensores afectados por la edición de OpenUncensored: cabecera y metadatos, tokenizador, plantilla de chat, el resto de tensores, la capa borrador MTP y la tabla de tokens por capa del shard 2 son idénticos byte a byte al original. Los tensores del tower de visión son también idénticos a los de Qwen (333 tensores comparados por SHA-256), por lo que el proyector `mmproj-BF16.gguf` de unsloth es válido sin cambios.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si hubo RLHF o DPO. La innovación técnica destacable de este build es doble: la cuantización selectiva con matriz de importancia (imatrix) de unsloth aplicada a los pesos ya editados, y la conservación de la capa borrador MTP actualizada de Qwen para decodificación especulativa (`--spec-type draft-mtp`). El autor midió una tasa de aceptación de borradores del 58,8 % en prompts neutros y del 43,4 % en prompts borderline, frente al 49,5 % y 35,8 % del borrador original que conserva el repositorio de OpenUncensored.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat incluida.
- Razonamiento y matemáticas: el nombre del modelo indica una variante Qwen4, familia orientada a razonamiento, aunque la model card no detalla resultados.
- Capacidades de visión: pipeline `image-text-to-text` con proyector `mmproj-BF16.gguf`.
- Modo de pensamiento: la model card no menciona etiquetas think; no disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Multilingüismo: no disponible (el campo de idiomas del Hub está vacío).
- Decodificación especulativa con capa borrador MTP integrada.
- Contexto largo: probado con 384k tokens en llama.cpp y Strata.

## Casos de uso

- Asistencia conversacional sin filtros editoriales: el modelo está pensado para entornos donde se requiere respuesta sin rechazos temáticos (investigación de seguridad, red teaming, análisis de contenido sensible), gracias a la edición de OpenUncensored sobre los pesos.
- Procesamiento de documentos largos: con 384k tokens de contexto probados, permite resumir o analizar manuales técnicos, expedientes o repositorios completos en una sola pasada.
- Análisis de imágenes con texto: el proyector BF16 permite describir capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Despliegue en hardware de consumo: con cuantización Q4_K_M de 35,2 GB y offload de expertos a RAM (`--n-cpu-moe`), es viable en una GPU de 16 GB como la RTX 5060 Ti, con unas 30 tok/s en llama.cpp.
- Servidor de inferencia de alto rendimiento: con Strata 0.2.37 y caché elástica de expertos en VRAM, el autor reporta 65-84 tok/s en prompts cortos y unos 71 tok/s a 300k tokens de profundidad, con lectura de prompts a unos 2.850 tok/s.
- Evaluación de cuantizaciones: el build sirve como referencia para medir fidelidad de cuantización (KLD) frente a modelos sin cuantizar en pipelines de investigación.
- Generación de código y tareas técnicas generales: el modelo base Qwen4-35B-A3B está orientado a tareas de texto y código, aunque no hay benchmarks publicados en esta ficha que lo confirmen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de cuantización y velocidad:

| Metrica | OpenUncensored Q4_K_M | Este build (UD-Q4_K_M) | Unsloth UD-Q4_K_M sin parchear |
|---|---|---|---|
| Tamano | 36,0 GB | 35,2 GB | 35,2 GB |
| KLD media | 0,0610 ± 0,0017 | 0,0334 ± 0,0012 | 0,0709 ± 0,0021 |
| Mismo token top | 92,06 % | 93,95 % | 91,35 % |
| KLD percentil 99 | 0,569 | 0,378 | 0,833 |
| KLD mediana | 0,0155 | 0,0072 | 0,0146 |

Referencia: Q8_0 de OpenUncensored, `llama-perplexity --kl-divergence` (llama.cpp v1.2.0), 32 fragmentos de 512 tokens de documentación técnica pública.

| Motor | Configuracion | Velocidad de escritura |
|---|---|---|
| llama.cpp v1.2.0 | 384k contexto, expertos de 32 de 40 capas en RAM, `-ot per_layer_token_embd=CPU` | ~30 tok/s |
| Strata 0.2.37 | 384k contexto, `vram_elastic: true`, ~9,6 GiB de expertos en GPU | 65-84 tok/s en prompts cortos; ~71 tok/s a 300k tokens; lectura de prompts ~2.850 tok/s |

Equipo de prueba: RTX 5060 Ti 16 GB, 32 GB de RAM, PCIe 4.0 x8.

| Borrador MTP | Borradores aceptados (neutros) | Borradores aceptados (borderline) |
|---|---|---|
| Borrador actualizado de Qwen (este build) | 58,8 % | 43,4 % |
| Borrador original (repo de OpenUncensored) | 49,5 % | 35,8 % |

## Requisitos de hardware

- VRAM estimada: el fichero pesa 35,2 GB; con offload parcial de expertos a RAM, cabe en GPU de 16 GB (probado en RTX 5060 Ti con 32 GB de RAM del sistema).
- GPU recomendadas: RTX 5060 Ti 16 GB (configuración mínima probada); para residencia completa en GPU se requiere aproximadamente 40-48 GB de VRAM (A100 40/80 GB, H100, o dos RTX 4090 de 24 GB).
- En consumer GPU: sí, con cuantización Q4_K_M y `--n-cpu-moe` ajustado; el shard 2 con la tabla de tokens por capa (11,5 GB) debe mantenerse en RAM mediante `-ot per_layer_token_embd=CPU`.
- Opciones de despliegue: llama.cpp (llama-server) y Strata 0.2.37. En Strata es necesario enlazar los shards con los nombres de fichero exactos de unsloth, ya que Strata reconoce los conjuntos Qwen4 GGUF solo por nombre y tamaño.
- Latencia y throughput: ~30 tok/s en llama.cpp con 32 de 40 capas de expertos en RAM; 65-84 tok/s en Strata con caché elástica de expertos; ~2.850 tok/s de lectura de prompts en Strata.
- La decodificación especulativa con `--spec-type draft-mtp` no aportó ganancia de velocidad en la prueba del autor sobre 16 GB de VRAM con la mayoría de expertos en RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KLD vs Q8_0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (chronic-frolic UD-Q4_K_M) | 56,4B totales / 3B activos | 384k probado | 0,0334 | Apache-2.0 | Hugging Face (GGUF, 35,2 GB) |
| OpenUncensored Q4_K_M | 56,4B totales / 3B activos | no disponible | 0,0610 | Apache-2.0 (base) | Hugging Face (GGUF, 36,0 GB) |
| Unsloth UD-Q4_K_M sin parchear | 56,4B totales / 3B activos | no disponible | 0,0709 | Apache-2.0 (base) | Hugging Face (GGUF, 35,2 GB) |
| OpenUncensored Q8_0 (referencia) | 56,4B totales / 3B activos | no disponible | 0 (referencia) | Apache-2.0 (base) | Hugging Face |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de benchmarks frente a modelos de otras familias.

## Limitaciones y advertencias

- La edición sin censura de OpenUncensored elimina o reduce los rechazos del modelo original; esto implica riesgo de generar contenido sensible o inapropiado y requiere controles propios en producción.
- El autor advierte de que el KLD mide fidelidad respecto al modelo de referencia, no el comportamiento de rechazo; no hay evaluación publicada de seguridad ni de sesgos.
- Riesgo de alucinación: no evaluado en la información disponible; como en todo modelo de lenguaje, debe validarse en dominios críticos.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe más allá del inglés y el chino habituales en la familia Qwen.
- Es un build independiente: ni unsloth ni OpenUncensored lo han creado ni lo respaldan.
- Strata 0.2.37 rechaza estos nombres de fichero; es necesario enlazarlos con los nombres exactos de unsloth.
- La licencia Apache-2.0 se hereda del modelo base; conviene verificar las condiciones del modelo Qwen4 original y de la edición de OpenUncensored antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validación comunitaria.
- El contexto máximo real más allá de los 384k probados no está documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chronic-frolic/Qwen4-35B-A3B-OpenUncensored-UD-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Cuantizaciones de referencia de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
