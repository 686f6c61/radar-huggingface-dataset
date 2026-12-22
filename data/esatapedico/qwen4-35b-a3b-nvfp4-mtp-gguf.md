# esatapedico/Qwen4-35B-A3B-NVFP4-MTP-GGUF

## Resumen

Qwen4-35B-A3B-NVFP4-MTP-GGUF es una familia de cuantizaciones GGUF en formato NVFP4 del modelo Qwen4-35B-A3B, un mixture-of-experts de 35.000 millones de parametros con 40 capas, 256 expertos enrutados por capa mas un experto compartido, arquitectura hibrida Gated-DeltaNet + Qwen-Sparse-Attention y contexto nativo de 1 millon de tokens. La publica el usuario esatapedico en Hugging Face, con licencia Apache 2.0, y esta pensada para GPUs Blackwell (sm_120) mediante la ruta NVFP4 nativa de llama.cpp.

La familia se organiza en seis niveles de precision (LOW, MEDIUM, MID-HIGH, HIGH, VERY-HIGH y HIGHEST) que comparten un backbone de expertos enrutados NVFP4 byte-identico de 120 tensores (16,88 GiB), y difieren en la precision del tronco, embeddings, tabla PLE y cabeza MTP. Incluye una cabeza de decodificacion especulativa MTP integrada en cada fichero, una tabla PLE de n-gramas de 10 millones de entradas y un sidecar de vision (`mmproj-Qwen4-35B-A3B-NVFP4.gguf`) que habilita capacidades multimodales.

Su relevancia actual radica en que comprime un modelo de 35B MoE con contexto de 1M tokens en un rango de 19,9 a 23,4 GiB de VRAM, permitiendo su despliegue en configuraciones de dos GPUs consumer de 16 GB y manteniendo un rendimiento cercano al checkpoint original (MMLU 77,2-78,6; GSM8K 0,945-0,970).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts hibrida Gated-DeltaNet + Qwen-Sparse-Attention, 40 capas, 256 expertos enrutados por capa + experto compartido |
| Parametros totales | 35B (denominacion del modelo base Qwen4-35B-A3B) |
| Parametros activos | No disponible (denominacion A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | 1.000.000 tokens nativos |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), IQ4_XS, Q5_0, Q6_K, Q8_0, BF16 segun nivel |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, ruta NVFP4 nativa para Blackwell sm_120) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina capas Gated-DeltaNet (un mecanismo de espacio de estados lineal) con Qwen-Sparse-Attention, organizada en 40 capas con 256 expertos enrutados por capa mas un experto compartido por capa. Adicionalmente incorpora una tabla PLE (phrase-level embedding) de n-gramas con 10 millones de entradas, una cabeza MTP (multi-token prediction) de una capa para decodificacion especulativa y una torre de vision nativa.

La cuantizacion realizada por esatapedico auto-cuantiza el checkpoint original a NVFP4 y lo convierte mediante la ruta NVFP4 nativa de llama.cpp para GPUs Blackwell (sm_120). Los 120 tensores de expertos enrutados (down/gate/up por capa) se mantienen en NVFP4 con escalas por peso en todos los niveles, mientras que el resto de componentes (tronco, embeddings, tabla PLE, cabeza MTP y atencion) se cuantizan segun recetas especificas por nivel. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en contexto largo (hasta 1M tokens).
- Capacidades multimodales de vision mediante el sidecar `mmproj-Qwen4-35B-A3B-NVFP4.gguf` cargado con `--mmproj`.
- Decodificacion especulativa integrada mediante cabeza MTP embebida en cada fichero (no requiere drafter separado).
- Recuperacion y calidad en contexto largo potenciadas por la tabla PLE de 10M entradas.
- Soporte multilingue (etiqueta `multilingual`, sin listado completo de idiomas).
- Razonamiento multi-paso y capacidad para tareas de codigo y matematicas inferidas por los benchmarks reportados (GSM8K hasta 0,970).
- Compatibilidad con llama.cpp en GPUs Blackwell (sm_120).

## Casos de uso

- Despliegue en GPUs consumer de 16 GB: el nivel LOW ocupa 19,9 GiB de VRAM y 31,8 GB en disco, lo que permite ejecutar un MoE de 35B en configuraciones de dos tarjetas de 16 GB (por ejemplo, dos RTX 4080 o 4090) con llama.cpp y la ruta NVFP4 para Blackwell.
- Procesamiento de documentos extensos: el contexto nativo de 1M tokens, junto con la tabla PLE de 10M entradas, permite analizar libros completos, repositorios de codigo o historiales legales en una sola pasada sin chunking agresivo.
- Asistentes multimodales: combinando cualquier GGUF de la familia con el sidecar `mmproj-Qwen4-35B-A3B-NVFP4.gguf` se habilitan tareas de descripcion de imagenes, extraccion de informacion de capturas o analisis de diagramas en local.
- Generacion de codigo asistida con baja latencia: el nivel LOW alcanza 97,6 tok/s con decodificacion especulativa MTP integrada, adecuado para autocompletado interactivo en IDE o pipelines de revision de codigo.
- Investigacion sobre cuantizacion NVFP4: la familia ofrece seis recetas de precision sobre un backbone identico, lo que permite estudiar el impacto de la precision del tronco frente a los expertos en perplexidad y benchmarks (MMLU, GSM8K) de forma controlada.
- Servicio de inferencia local con calidad ajustable: los niveles MEDIUM a HIGH mantienen MMLU entre 77,2 y 78,6 y GSM8K entre 0,945 y 0,970 con 20,4-23,4 GiB de VRAM, permitiendo elegir el compromiso calidad/velocidad segun el presupuesto de memoria.
- Evaluacion de modelos MoE esparsos con atencion hibrida: util para investigadores que quieran medir el comportamiento de Gated-DeltaNet + Qwen-Sparse-Attention en tareas de razonamiento largo sin acceso a infraestructura de datacenter.

## Benchmarks y rendimiento

La model card reporta los siguientes rangos medidos a lo largo de la familia de niveles:

| Metrica | Rango reportado | Notas |
|---|---|---|
| Perplexidad | ~4,11 (ancla del checkpoint fuente) | Todos los niveles por encima de LOW caen dentro de la banda de ruido |
| MMLU | 77,2 - 78,6 | Variacion de 1,4 puntos entre niveles |
| GSM8K | 0,945 - 0,970 | Variacion de 2,5 puntos entre niveles |
| Throughput | 97,6 tok/s (LOW) a 61,4 tok/s (HIGHEST) | Con decodificacion especulativa MTP |
| VRAM | 19,9 GiB (LOW) a 23,4 GiB (HIGHEST) | Medido en el setup del autor |

No se han publicado resultados de benchmarks adicionales (HumanEval, MMLU-Pro, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 19,9 GiB (LOW) y 23,4 GiB (HIGHEST) segun nivel; el autor indica que cada nivel requiere dos tarjetas de 16 GB en su configuracion. No existe ningun nivel que quepa en una sola GPU de 16 GB, porque la tabla PLE es de carga obligatoria (38,15 GiB en BF16, ~10 GiB en Q2_K).
- GPUs recomendadas: Blackwell sm_120 (RTX 50xx, B100/B200) para la ruta NVFP4 nativa. El autor menciona GPUs consumer; no se especifican modelos concretos.
- Cabe en GPU consumer: si, en configuraciones de dos tarjetas de 16 GB (por ejemplo, dos RTX 4080/4090/5080), segun la nota del autor.
- Opciones de despliegue: llama.cpp con soporte NVFP4 para Blackwell; carga del sidecar de vision con `--mmproj`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 97,6 tok/s en LOW hasta 61,4 tok/s en HIGHEST, con decodificacion especulativa MTP integrada.
- Tamano en disco: de 31,80 GB (LOW) a 66,51 GB (HIGHEST); el repositorio completo ocupa 720,9 GB.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card no incluye comparativas con otras familias (por ejemplo, DeepSeek, Mixtral o Llama MoE). Se puede senalar como referencia interna que el propio modelo base Qwen4-35B-A3B actua como ancla de perplexidad (4,11), y que todos los niveles cuantizados se mantienen dentro de la banda de ruido respecto a ese ancla.

## Limitaciones y advertencias

- Dependencia de hardware Blackwell (sm_120): la ruta NVFP4 nativa de llama.cpp esta optimizada para estas GPUs; en arquitecturas anteriores el rendimiento y la compatibilidad pueden degradarse.
- Requisito de dos GPUs de 16 GB como minimo: no hay ningun nivel que quepa en una sola tarjeta de 16 GB debido a la tabla PLE de carga obligatoria.
- Repositorio muy grande (720,9 GB): descargar la familia completa es inviable en muchos entornos; conviene seleccionar un unico nivel.
- Orden de niveles no monotono en tamano: MID-HIGH es mayor que HIGH, y HIGHEST es mayor que VERY-HIGH, por lo que elegir por tamano de fichero puede llevar a errores; el autor recomienda elegir por receta de precision.
- Idiomas: la etiqueta es `multilingual` pero no se detalla la lista completa; el autor solo declara ingles explicitamente.
- Riesgo de alucinacion: no se reportan tasas de alucinacion ni evaluaciones de fidelidad; como todo LLM, requiere validacion en produccion.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado para confirmar que mantiene la misma licencia.
- Recuento de parametros sin verificar: la plataforma advierte que el conteo de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/esatapedico/Qwen4-35B-A3B-NVFP4-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor: https://www.esatapedico.com
