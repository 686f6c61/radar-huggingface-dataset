# hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit

## Resumen

Ling-3.0-tiny-Uncensored-MLX-6bit es una cuantizacion en 6 bits para el framework MLX de Apple del modelo hletrd/Ling-3.0-tiny-Uncensored, una variante "abliterated" (sin los mecanismos habituales de rechazo) de la familia Ling-3.0-tiny. El modelo emplea una arquitectura hibrida denominada `bailing_hybrid` con capas de mezcla de expertos (MoE), disenada para generacion de texto conversacional y ejecucion local en hardware Apple Silicon.

La ficha corresponde a una cuantizacion concreta, no al modelo original: los expertos enrutados, la atencion y los expertos compartidos se almacenan en 6 bits con cuantizacion afin por grupos de 64 (`group_size=64`), mientras que la capa 0, los embeddings y `lm_head` se mantienen en 8 bits. El repositorio ocupa 6,67 GB y se distribuye bajo licencia MIT, lo que facilita su uso comercial y su integracion en aplicaciones de escritorio.

Su relevancia actual radica en que permite ejecutar un MoE de la familia Ling-3.0 en equipos con memoria unificada limitada (Mac con 16-32 GB), manteniendo una fidelidad respecto al BF16 abliterated sustancialmente mejor que las cuantizaciones de 4 y 3 bits del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (`bailing_hybrid`), con expertos enrutados y expertos compartidos |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado y no debe inferirse del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (afin, `group_size=64`) en expertos enrutados, atencion y expertos compartidos; 8 bits (`group_size=64`) en capa 0, embeddings y `lm_head` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors para MLX (`mlx-lm`), 6,67 GB |

## Arquitectura y entrenamiento

El modelo base es una variante abliterated de Ling-3.0-tiny, es decir, se ha aplicado una intervencion de tipo abliteration sobre los pesos para eliminar la direccion de rechazo aprendida durante el ajuste. La arquitectura declarada en las etiquetas es `bailing_hybrid` con capas MoE, lo que implica una combinacion de bloques de atencion y bloques de mezcla de expertos con enrutamiento disperso mas expertos compartidos siempre activos. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, numero de expertos ni tokens de entrenamiento.

La cuantizacion aplicada por el autor es selectiva: los tensores de mayor impacto en la calidad (embeddings, `lm_head` y primera capa) se conservan en 8 bits, mientras que el resto se comprime a 6 bits con cuantizacion afin por grupos de 64 elementos. Segun la model card, la evaluacion se realizo en `mlx-lm 0.32.2` comparando frente al modelo abliterated en BF16 sobre WikiText-2, un conjunto de chat y un conjunto held-out, lo que permite medir la perdida de fidelidad en terminos de divergencia KL y precision top-1.

## Capacidades

- Generacion de texto conversacional multi-turno mediante `mlx-lm`.
- Razonamiento y generacion de codigo en la medida en que lo soporte el modelo base Ling-3.0-tiny (no se documentan capacidades especificas).
- Comportamiento "uncensored": el modelo no aplica los filtros de rechazo tipicos del modelo original, lo que permite respuestas sin negativas en dominios sensibles.
- Ejecucion local en Apple Silicon mediante MLX, sin dependencia de CUDA.
- Soporte de cuantizacion en varios niveles (3, 4, 6 y 8 bits) publicados por el mismo autor para ajustar memoria y calidad.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistentes conversacionales locales en macOS: el modelo se carga con `mlx-lm` y responde en tiempo real en un Mac con memoria unificada suficiente, sin enviar datos a la nube, lo que resulta adecuado para aplicaciones de privacidad.
- Investigacion sobre abliteration y seguridad de modelos: permite comparar el comportamiento del modelo con y sin mecanismos de rechazo, y evaluar el impacto de la cuantizacion en la fidelidad de las respuestas.
- Prototipado de aplicaciones de escritorio con IA generativa: al estar bajo licencia MIT y en formato MLX, se puede integrar en apps nativas de macOS sin restricciones comerciales.
- Evaluacion de cuantizacion y trade-offs de memoria: la model card publica metricas KL y top-1 frente a BF16, lo que permite usar este checkpoint como referencia en estudios de compresion de modelos MoE.
- Generacion de texto en entornos con memoria limitada: la variante de 6 bits (6,67 GB) es una opcion intermedia frente a las de 4 y 3 bits para equipos con 16-32 GB de memoria unificada.
- Redaccion y generacion creativa sin filtros: util en tareas editoriales o de ficcion donde los filtros de rechazo del modelo original interfieren con el contenido solicitado.
- Experimentacion con arquitecturas hibridas MoE: al ser un modelo `bailing_hybrid`, sirve como banco de pruebas para estudiar el comportamiento de expertos enrutados en MLX.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente al modelo abliterated en BF16, medidas en `mlx-lm 0.32.2` sobre WikiText-2 (80x512), Chat (37x512) y Held-out (40x512):

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | KL medio | Ans |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 8,40 GB | 0,011413 (95,60 %) | 0,005645 (96,87 %) | 0,008291 (95,41 %) | 0,008450 | 6/7 |
| **MLX 6-bit** | 6,67 GB | 0,016500 (94,57 %) | 0,008454 (96,27 %) | 0,011021 (94,92 %) | 0,011992 | 6/7 |
| MLX 4-bit | 4,93 GB | 0,072991 (88,75 %) | 0,032449 (92,34 %) | 0,047182 (89,97 %) | 0,050874 | 6/7 |
| MLX 3-bit | 4,06 GB | 0,199801 (81,86 %) | 0,097943 (87,61 %) | 0,137134 (83,28 %) | 0,144959 | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores miden unicamente la perdida de fidelidad de la cuantizacion respecto al BF16, no la calidad absoluta del modelo.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 6,7-8 GB para los pesos en 6 bits, mas overhead de activaciones y cache KV; se recomienda un minimo de 16 GB de memoria unificada en Apple Silicon para un contexto razonable.
- GPU recomendadas: Apple Silicon (series M1, M2, M3 y M4 con 16 GB o mas de memoria unificada). El formato MLX no es compatible con GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: si, en Mac con 16-32 GB de memoria unificada; no aplica a tarjetas graficas discretas por la limitacion del runtime MLX.
- Opciones de despliegue: `mlx-lm` (libreria oficial de Apple), con `mlx_lm.generate` para inferencia por linea de comandos y la API de Python para integracion. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Uncensored-MLX-6bit (este) | no disponible | no disponible | MLX safetensors | MIT | 6 bits, 6,67 GB, KL medio 0,011992 |
| Ling-3.0-tiny-Uncensored-MLX-8bit | no disponible | no disponible | MLX safetensors | MIT | 8 bits, 8,40 GB, KL medio 0,008450 |
| Ling-3.0-tiny-Uncensored-MLX-4bit | no disponible | no disponible | MLX safetensors | MIT | 4 bits, 4,93 GB, KL medio 0,050874 |
| Ling-3.0-tiny-Uncensored (BF16) | no disponible | no disponible | safetensors | MIT | Referencia de fidelidad |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una variante abliterated: no aplica filtros de rechazo, por lo que puede generar contenido sensible, ofensivo o inapropiado sin advertencias. No es apto para despliegues orientados al publico sin moderacion adicional.
- La cuantizacion a 6 bits introduce una perdida de fidelidad medible frente al BF16 (KL medio 0,011992 frente a 0,008450 en 8 bits), con una precision top-1 de entre el 94,57 % y el 96,27 % segun el conjunto.
- Riesgo de alucinacion: no se documenta, pero es inherente a los modelos de lenguaje de este tamano; el modelo no dispone de mecanismos de verificacion.
- Idiomas soportados: no disponible; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas distintos del ingles.
- Longitud de contexto: no disponible; no se debe asumir una ventana concreta sin verificacion empirica.
- Restricciones de licencia: MIT, sin restricciones para uso comercial, pero el modelo base y la intervencion abliteration pueden estar sujetos a las condiciones del modelo Ling-3.0 original, no detalladas en la informacion disponible.
- Compatibilidad limitada: el formato MLX solo funciona en Apple Silicon con `mlx-lm`; no es portable a CUDA ni a otros runtimes sin reconversion.
- El recuento de parametros del repositorio no esta verificado; no se debe inferir el tamano del modelo a partir del tamano de los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Variante MLX 8-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit
- Benchmarks detallados: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit/blob/main/BENCHMARKS.md
- Libreria MLX: https://github.com/ml-explore/mlx
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
