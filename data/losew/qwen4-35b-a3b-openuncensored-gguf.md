# Losew/Qwen4-35B-A3B-OpenUncensored-GGUF

## Resumen

Qwen4-35B-A3B-OpenUncensored-GGUF es una coleccion de conversiones y cuantizaciones en formato GGUF del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva de Qwen/Qwen4-35B-A3B. El trabajo de ablacion direccional (eliminacion de direcciones de rechazo en el espacio de activaciones) lo realizo OpenUncensored; Losew se encargo de las conversiones a GGUF y de las recetas de cuantizacion publicadas en este repositorio. El modelo base es un transformer con arquitectura MoE (mixture of experts) que combina atencion con proyecciones SSM y embeddings PLE (per-layer embeddings) de gran tamano.

El repositorio incluye 13 variantes cuantizadas (desde IQ1_S hasta Q8_0), una conversion BF16 sin cuantizar y un proyector visual BF16 independiente para entrada de imagenes en runtimes multimodales compatibles. Los pesos reales en safetensors suman 55.518.065.792 parametros totales, aunque el nombre comercial "35B-A3B" sugiere aproximadamente 35.000 millones de parametros con unos 3.000 millones activos por token, en linea con la nomenclatura MoE habitual de la familia Qwen. La licencia es Apache 2.0.

La relevancia actual del modelo reside en dos factores: por un lado, ofrece una variante sin censura (abliterated) de un modelo MoE de gran contexto pensada para investigacion sobre alineamiento y comportamiento; por otro, la publicacion de recetas GGUF con calibracion especifica para tareas de programacion (matriz de importancia sobre CodeAlpaca_20K) facilita su despliegue en llama.cpp sobre hardware de consumo. El repositorio ocupa 604,2 GB en total y acumula 9846 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion, proyecciones SSM y embeddings PLE (per-layer embeddings) |
| Parametros totales | 55.518.065.792 (safetensors); nombre comercial 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmacion en la model card) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 2048`) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K, IQ4_XS, IQ3_XXS, IQ2_XXS, IQ1_M, IQ1_S, MXFP4 (MXFP4_MOE), FP4 (NVFP4 mixto) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo y proyector visual `mmproj` en BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE que combina capas de atencion con proyecciones de tipo SSM y una tabla de embeddings PLE (`per_layer_token_embd.weight`) de gran tamano, cuyo tratamiento condiciona fuertemente las recetas de cuantizacion. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. La variante OpenUncensored aplica una ablacion direccional sobre los pesos BF16 originales para eliminar direcciones de rechazo; se trata de una modificacion post-entrenamiento, no de un fine-tuning supervisado documentado.

Las conversiones GGUF presentan particularidades tecnicas relevantes. Las variantes IQ retienen en Q8_0 los tensores `per_layer_token_embd.weight`, `token_embd.weight`, `output_hc_down.weight` y `output_hc_up.weight` por falta de datos de importancia compatibles, y `blk.1.ple_conv1d.weight` permanece en BF16 por incompatibilidad dimensional. En Q2_K la tabla PLE cae a Q4_0 por incompatibilidad con la cuantizacion por bloques K. La matriz de importancia de las variantes IQ se calibro sobre 512 ejemplos prompt-completion de HuggingFaceH4/CodeAlpaca_20K (revision `798c567f69c8f4b12fc191015e59ee34e9afe00d`, semilla 42), usando un modelo Q8_0 derivado de los mismos pesos BF16 como referencia. La variante FP4 se cuantizo con el cuantizador legacy b12622 y posteriormente se le anadieron 220 escalas de tensor explicitas de valor 1.0 para el loader nuevo, verificadas por SHA-256. La conversion omite la cabeza MTP (multi-token prediction).

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de plantilla de chat (`-cnv` en llama.cpp).
- Razonamiento y generacion de codigo, reforzado en las variantes IQ por la calibracion sobre ejemplos de programacion (CodeAlpaca_20K), aunque la model card aclara que esto es calibracion de cuantizacion y no evidencia de mejora en capacidad de codigo.
- Entrada multimodal de imagenes mediante el proyector `mmproj-Qwen4-35B-A3B-OpenUncensored-BF16.gguf`, en runtimes multimodales compatibles.
- Comportamiento sin censura (abliterated): menor tendencia al rechazo de peticiones, orientado a investigacion sobre alineamiento.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada (la conversion omite la cabeza MTP).

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la ablacion direccional altera las respuestas de rechazo en un MoE de gran tamano, comparando con el modelo Qwen4 original en el mismo hardware.
- Despliegue local en estaciones de trabajo con GPU de consumo: la variante Q4_K_M (35,52 GB) o Q3_K_M (28,52 GB) puede ejecutarse en llama.cpp con `-ngl auto --fit on`, permitiendo repartir pesos entre VRAM y RAM del sistema.
- Generacion de codigo asistida en entornos de desarrollo: las variantes IQ, calibradas sobre CodeAlpaca_20K, estan pensadas para cargas de trabajo de programacion y pueden integrarse en plugins de editor o pipelines locales sin dependencia de la nube.
- Procesamiento de documentos con imagenes: combinando un GGUF de texto con el proyector `mmproj` BF16 en un runtime multimodal compatible, se pueden describir diagramas, capturas o tablas escaneadas.
- Experimentacion con cuantizaciones extremas: las variantes IQ1_S (29,78 GB) e IQ1_M (30,54 GB) permiten evaluar la degradacion de calidad en regimenes de muy baja precision, aunque la model card advierte que no son uniformemente de 1 bit.
- Prototipado de asistentes conversacionales sin filtros: para entornos de investigacion donde se necesita estudiar respuestas sin rechazo, con la advertencia de que el contenido generado puede ser inapropiado.
- Evaluacion comparativa de recetas de cuantizacion: el repositorio publica 13 recetas distintas (K-quants, I-quants, MXFP4, NVFP4) sobre los mismos pesos, lo que permite medir el impacto de cada esquema en perplejidad y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que "no comparative quality ranking between these recipes has been measured" (no se ha medido una clasificacion comparativa de calidad entre estas recetas). Solo se documentan dos comprobaciones cortas de generacion de texto con el build b12994 de llama.cpp para la variante FP4 corregida, sin metricas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la variante. BF16 requiere unos 111 GB en disco; Q8_0 unos 59 GB; Q4_K_M unos 35,5 GB; Q2_K unos 24,7 GB. La VRAM necesaria es igual o superior al tamano del archivo mas el KV cache y el overhead del runtime.
- GPU recomendadas: H100 o A100 80 GB para BF16 y Q8_0; RTX 4090 (24 GB) o A6000 (48 GB) para Q4_K_M o Q3_K_M con reparto parcial; configuraciones multi-GPU para las variantes de mayor precision.
- Cabe en GPU de consumo: parcialmente. Q2_K (24,68 GB) y Q3_K_M (28,52 GB) pueden caber en una RTX 4090 o 3090 (24 GB) solo con offload parcial a RAM del sistema; Q4_K_M (35,52 GB) requiere reparto entre VRAM y RAM o GPUs con 48 GB.
- Opciones de despliegue: llama.cpp con soporte de arquitectura Qwen4 MoE y embeddings PLE (probado con build b12994 en Windows CUDA). La model card advierte que no se ha establecido compatibilidad con todas las aplicaciones que aceptan GGUF; vLLM, Ollama o TGI no estan confirmados.
- Latencia y throughput: no disponibles. La model card solo menciona que `--fit on` puede colocar pesos en RAM del sistema cuando la VRAM es insuficiente, lo que degrada el rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Losew/Qwen4-35B-A3B-OpenUncensored-GGUF | 55,5B totales (nombre 35B-A3B) | no disponible | Apache 2.0 | GGUF (13 variantes) | Variante abliterated con calibracion en codigo |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | mismo modelo base | no disponible | Apache 2.0 (segun base) | safetensors | Modelo fuente de la ablacion direccional |
| Qwen/Qwen4-35B-A3B | mismo modelo base | no disponible | Apache 2.0 | safetensors | Modelo original con alineamiento estandar |
| Otros MoE abliterated de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de otros autores.

## Limitaciones y advertencias

- Modelo abliterated: la ablacion direccional elimina direcciones de rechazo, lo que puede producir contenido inapropiado, ofensivo o peligroso. No es adecuado para produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; el modelo base es un LLM y conserva el riesgo habitual de inventar datos.
- Sesgos conocidos: no documentados en la model card; hereda los sesgos del corpus de entrenamiento de Qwen4.
- Idiomas soportados: no especificados. No hay garantia de calidad en castellano ni en otros idiomas distintos del ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card no aclara si los terminos del modelo Qwen original imponen condiciones adicionales sobre pesos derivados.
- Compatibilidad de runtime: solo se ha probado con llama.cpp build b12994 (Windows CUDA). Otras aplicaciones GGUF pueden fallar por la arquitectura Qwen4 MoE y los embeddings PLE.
- Inconsistencia entre nombre y parametros: el nombre comercial "35B-A3B" no coincide con los 55,5B parametros reales en safetensors; conviene verificar el conteo antes de dimensionar hardware.
- Variantes IQ no uniformes: IQ1_S e IQ1_M no son modelos de 1 bit uniformes y son mas grandes que Q2_K por la retencion de tensores en Q8_0. No asumir que menor numero de bits implica menor tamano.
- Variante FP4: requiere un loader que acepte las 220 escalas de tensor anadidas; loaders antiguos pueden no cargarla correctamente.
- Cabeza MTP omitida: la conversion no incluye la cabeza de multi-token prediction, por lo que no se puede usar decodificacion especulativa basada en MTP.
- Calibracion de cuantizacion: la matriz de importancia se genero con un modelo Q8_0, no con BF16 completo, por lo que es una aproximacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Losew/Qwen4-35B-A3B-OpenUncensored-GGUF
- Modelo fuente (abliterated): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/CodeAlpaca_20K
- llama.cpp: https://github.com/ggml-org/llama.cpp
