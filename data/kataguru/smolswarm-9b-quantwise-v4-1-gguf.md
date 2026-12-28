# kataguru/SmolSwarm-9B-QuantWise-v4.1-GGUF

## Resumen

SmolSwarm-9B-QuantWise-v4.1-GGUF es una coleccion de cuantizaciones GGUF del modelo HuggingFaceSwarms/SmolSwarm-9B, publicada por el desarrollador kataguru bajo licencia Apache-2.0. El modelo base es un Qwen3.5-9B afinado como companero de enjambre multi-agente, con una arquitectura hibrida que combina capas recurrentes GatedDeltaNet con capas de atencion completa, y capacidad multimodal de vision mediante un proyector mmproj independiente. Los pesos completos declarados en el Hub suman 8.953.803.264 parametros.

La contribucion principal de esta release es el metodo de cuantizacion QuantWise v4.1, descrito por el autor en un preprint con DOI de Zenodo. La tecnica aplica GPTQ con descomposicion de Cholesky y una regularizacion unificada de tipo SwiGLU Ridge exclusivamente sobre las 96 proyecciones MLP (ffn_gate/up/down), mientras mantiene las proyecciones recurrentes GatedDeltaNet en RTN cuantizado con llama-imatrix de 100 chunks, con el objetivo de no perturbar la recurrencia de la regla delta. Ademas, incorpora una etapa posterior de proyeccion ortogonal Gram-Schmidt denominada SOMA-LAST entre las capas L08 y L28 para eliminar mecanismos de rechazo en el modelo base.

La relevancia practica reside en que ofrece tres niveles de cuantizacion (Good 6,99 GiB, Medium 5,88 GiB y Small 4,50 GiB) con vision completa incluida y sin poda de capas ni neuronas (0 % de recorte), compatibles con llama.cpp, LM Studio y Ollama sin modificaciones. Segun las mediciones del autor, la velocidad de generacion va de 216,4 a 295,1 tok/s en una RTX 5090, lo que permite ejecutar hasta cuatro agentes concurrentes en una sola GPU de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido GatedDeltaNet + atencion completa (familia Qwen3.5), con proyector de vision mmproj |
| Parametros totales | 8.953.803.264 (pesos completos del modelo base) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens en el ejemplo de lanzamiento del autor; no se declara un maximo oficial distinto |
| Tipos de cuantizacion | GGUF QuantWise v4.1 en tres niveles: Good (6,99 GiB), Medium (5,88 GiB) y Small (4,50 GiB); mmproj en BF16 y Q8_0 |
| Idiomas soportados | Ingles (en), fines (fi) y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp >= b13709, LM Studio, Ollama) |

## Arquitectura y entrenamiento

El modelo base SmolSwarm-9B deriva de la arquitectura Qwen3.5 de 9B, que alterna capas recurrentes GatedDeltaNet con capas de atencion completa. Segun la model card, fue afinado especificamente como companero de enjambre multi-agente. Kataguru no detalla el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset ni si hubo RLHF o DPO): esa informacion corresponde a la model card de HuggingFaceSwarms/SmolSwarm-9B y no la proporciona esta release.

La innovacion tecnica de esta release es el pipeline de cuantizacion QuantWise v4.1. El autor realizo pruebas de ablacion que mostraron que un GPTQ independiente por capa sobre las proyecciones recurrentes GatedDeltaNet (attn_qkv_gate y ssm_out) perturba la recurrencia de la regla delta. Por ello, esas proyecciones se mantienen en RTN con llama-imatrix de 100 chunks, mientras que las 96 proyecciones MLP reciben GPTQ con Cholesky y regularizacion SwiGLU Ridge con ponderacion DOWN > UP. Los resultados reportados son reducciones de MSE en la validacion de entre -9,8 % y -14,1 % segun el nivel de cuantizacion. Sobre el modelo ya cuantizado se aplica SOMA-LAST, una proyeccion ortogonal de Gram-Schmidt sobre las capas L08 a L28 (con L31 congelada) para retirar los disparadores de rechazo politico y sobreechazo del modelo base.

## Capacidades

- Generacion conversacional de texto en ingles, fines y otros idiomas multilingues.
- Razonamiento multi-paso y comportamiento como companero de agente dentro de un enjambre multi-agente.
- Comprension de imagenes mediante el proyector de vision mmproj (BF16 o Q8_0); el autor verifica lectura exacta de texto en imagenes (OCR) en 110 ms.
- Generacion y asistencia de codigo, con evaluacion de perplejidad sobre corpora de codigo incluida en la documentacion.
- Multilingue, con evaluacion cuantitativa en fines e ingles sobre texto no visto.
- Comportamiento menos restrictivo en contenido politico debido a la eliminacion del subespacio de rechazo (etiqueta uncensored).
- Capacidad de ejecutarse en paralelo: multiples instancias del modelo dentro de una misma GPU.
- No se documenta soporte de tool calling, function calling ni audio en la informacion disponible.

## Casos de uso

- Enjambres multi-agente en una sola GPU: con el nivel Small (4,50 GiB) cabe una instancia por cada 6 GB de VRAM, de modo que cuatro agentes concurrentes conviven en una GPU de 24 GB; el modelo esta afinado para actuar como companero de enjambre.
- Asistencia de escritorio con vision en portatiles de 6-8 GB de VRAM: la combinacion Medium + mmproj Q8_0 ocupa alrededor de 6,5 GiB y permite describir capturas, leer texto en imagenes y mantener conversaciones por encima de 240 tok/s en una RTX 5090.
- Atencion al cliente automatizada multilingue: gestiona conversaciones multi-turno con contextos de hasta 32.768 tokens en el ejemplo de lanzamiento, con soporte de fines e ingles.
- Procesamiento de documentos escaneados: el proyector Q8_0 de 596 MiB realiza OCR verificado por el autor; se puede encadenar la lectura de texto de la imagen con resumen o extraccion de campos estructurados.
- Desarrollo de codigo con modelos locales: el autor mide perplejidad sobre corpora de codigo (2,37-2,73 segun nivel), lo que lo hace adecuado para autocompletado y asistencia de codigo en entornos sin conexion a internet.
- Investigacion sobre cuantizacion: la release incluye metricas replicables (MSE, PPL en fines, ingles y codigo, con y sin SOMA-LAST) y referencia al preprint, por lo que sirve de caso de estudio para comparar GPTQ selectivo frente a RTN en arquitecturas recurrentes.
- Despliegue local sin censura para analisis politico: la proyeccion SOMA-LAST elimina los mecanismos de rechazo sobre contenido politico, util en analisis de documentos historicos o periodisticos que el modelo base rechazaria.

## Benchmarks y rendimiento

El autor publica perplejidad sobre texto no visto (FI, EN y codigo) comparando el RTN estandar de 100 chunks con llama-imatrix frente al resultado tras QuantWise v4.1 + SOMA-LAST, medido con llama-perplexity b13709 en una RTX 5090 (`-ngl 99 -c 512 -b 512 --chunks 4 -fa on`). No se incluyen resultados de benchmarks academicos como MMLU, HumanEval o GSM8K.

| Nivel | Tamano | Proyecciones MLP aceptadas | Δ MSE en validacion | Perplejidad FI (RTN → QW4.1+SOMA) | Perplejidad EN (RTN → QW4.1+SOMA) | Perplejidad codigo (RTN → QW4.1+SOMA) | Velocidad (1x RTX 5090) |
|---|---|---|---|---|---|---|---|
| Good | 6,99 GiB | 79 / 96 | -9,8 % | 3,1911 → 3,2020 | 2,2907 → 2,3143 | 2,5827 → 2,6173 | 216,4 tok/s |
| Medium | 5,88 GiB | 86 / 96 | -10,8 % | 3,2194 → 3,2624 | 2,3179 → 2,3220 | 2,6192 → 2,6439 | 247,9 tok/s |
| Small | 4,50 GiB | 90 / 96 | -14,1 % | 3,3826 → 3,3354 (-1,4 %) | 2,3857 → 2,3737 | 2,6951 → 2,7329 | 295,1 tok/s |

Segun estas cifras, solo el nivel Small mejora la perplejidad de RTN en FI y EN tras aplicar SOMA-LAST; en Good y Medium la perplejidad sube ligeramente respecto al RTN censurado. El autor cita como verificacion de vision una lectura exacta de un titulo mediante llama-mtmd-cli b13709 en 110 ms.

## Requisitos de hardware

- Nivel Good (6,99 GiB): 8 GB de VRAM para ejecucion 100 % en GPU; modo hibrido con 4-6 GB de VRAM y 16 GB de RAM del sistema; Mac de 16 GB de memoria unificada.
- Nivel Medium (5,88 GiB): 8 GB de VRAM para 100 % en GPU con contexto amplio; modo hibrido con 4 GB de VRAM y 16 GB de RAM; Mac de 16 GB.
- Nivel Small (4,50 GiB): 6 GB de VRAM para 100 % en GPU; modo hibrido con 4 GB de VRAM y 8-16 GB de RAM; Mac de 8-16 GB.
- Proyector de vision: mmproj BF16 de 880 MiB o Q8_0 de 596 MiB, adicional a las cifras de VRAM anteriores.
- GPUs verificadas por el autor: RTX 5090 (216,4-295,1 tok/s segun nivel con `-ngl 99`). No se publican mediciones en A100, H100 ni RTX 4090.
- Los tres niveles caben en GPUs de consumo con 6-8 GB de VRAM, incluidos portatiles.
- Opciones de despliegue: llama.cpp >= b13709 (llama-server y llama-mtmd-cli con `--mmproj`), LM Studio y Ollama. La model card no menciona vLLM ni TGI, cuya compatibilidad con este formato GGUF no esta verificada.
- Latencia y throughput: solo se reporta velocidad de generacion en RTX 5090; no se publican cifras de latencia de primera ficha ni de throughput agregado en configuracion multi-agente.

## Comparativa con modelos similares

La informacion disponible no aporta datos comparativos con otros modelos cuantizados de tamano o categoria equivalentes. La model card solo compara esta release con su propia baseline RTN de llama-imatrix, sin presentar cifras de terceros como Qwen3.5-9B sin cuantizar, Gemma o Llama en variantes GGUF, ni modelos multimodales de 9B. La unica referencia de comparacion es la tabla de perplejidad frente a RTN ya mostrada en la seccion de benchmarks.

## Limitaciones y advertencias

- Solo se han publicado resultados de perplejidad (Fines, ingles y codigo) y una prueba de OCR; no hay benchmarks estandar de razonamiento, matemticas o codigo, por lo que el rendimiento en tareas concretas no esta validado.
- En los niveles Good y Medium, la perplejidad tras SOMA-LAST empeora ligeramente frente al RTN censurado en los tres corpora evaluados; solo Small mejora en FI y EN.
- La eliminacion quirurgica del subespacio de rechazo (SOMA-LAST) modifica el comportamiento del modelo base; el autor afirma que preserva fidelidad multilingue y de codigo, pero no cuantifica el posible oleaje en otros dominios.
- No se declara soporte de tool calling ni function calling, lo que limita su uso en pipelines de agentes que dependan de llamadas estructuradas a herramientas.
- La longitud de contexto de 32.768 tokens aparece solo como opcion en el ejemplo de lanzamiento; no se declara la ventana entrenada del modelo base ni se publican pruebas de recuperacion en contexto largo.
- El modelo arrastra los sesgos del base Qwen3.5-9B; la documentacion no analiza sesgos especificos.
- La licencia Apache-2.0 es permisiva para uso comercial, pero la cuantizacion y el metodo QuantWise se documentan en un preprint personal del autor; conviene verificar las condiciones del modelo base antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion de la comunidad practicamente nula.
- La arquitectura hibrida GatedDeltaNet puede no estar soportada por versiones antiguas de llama.cpp; el autor exige al menos b13709.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/kataguru/SmolSwarm-9B-QuantWise-v4.1-GGUF
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Preprint QuantWise v4.1 (DOI): https://doi.org/10.5281/zenodo.25700661
- Registro en Zenodo: https://zenodo.org/record/25700661
