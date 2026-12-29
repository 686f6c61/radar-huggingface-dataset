# hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit

## Resumen
`gemma-4-E4B-it-Uncensored-MLX-8bit` es una cuantizacion afina de 8 bits en formato MLX del modelo multimodal `google/gemma-4-E4B-it` de Google DeepMind, realizada por el usuario `hletrd` y publicada el 18 de diciembre de 2026. El modelo base pertenece a la familia Gemma 4, disenada para ejecucion local en portatiles, telefonos y GPUs de consumo, con soporte nativo de texto, imagen, video y audio (audio en las variantes E2B, E4B y 12B) y salida exclusivamente de texto.

La modificacion aplicada es una "abliteration" (eliminacion de direcciones de rechazo en capas 15 a 41, con 54 escritores) que reduce la tasa de rechazo en HarmBench-200 del 93,0% al 0,0% y en el modo de razonamiento del 100,0% al 0,0%, a costa de una caida moderada en benchmarks de conocimiento (MMLU de 62,35% a 60,03%). Las torres de vision y audio se mantienen en su precision original sin cuantizar.

Es relevante para desarrolladores que quieran ejecutar un modelo any-to-any de 4,5B parametros efectivos (8B con embeddings) en Apple Silicon con `mlx-vlm`, sin filtros de seguridad de la version instruct original, en un unico fichero de unos 8,9 GB y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal híbrido (atencion local con ventana deslizante de 512 tokens intercalada con atencion global); torres de vision y audio separadas |
| Parametros totales | 4,5B efectivos (8B incluyendo embeddings) segun la documentacion de la familia Gemma 4 E4B |
| Parametros activos | no disponible (variante densa, no MoE) |
| Longitud de contexto | 128K tokens (modelos pequenos de la familia Gemma 4) |
| Tipos de cuantizacion | MLX affine 8 bits (este repo); tambien existe variante MLX 4 bits publicada por el mismo autor |
| Idiomas soportados | en, ko (segun metadatos del repo); el modelo base declara soporte en mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento
El modelo base `google/gemma-4-E4B-it` emplea una arquitectura transformer híbrida con 42 capas y atencion local de ventana deslizante de 512 tokens intercalada con capas de atencion global (la ultima capa es siempre global). Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para reducir el consumo de memoria en contextos largos. La variante E4B incorpora torres multimodales para imagen (con soporte de aspect ratio y resolucion variables), video y audio nativo, generando salida unicamente de texto. Es un modelo denso, no MoE, de 4,5B parametros efectivos (8B con embeddings).

El proceso de abliteration se aplico sobre los pesos BF16 en las capas 15 a 41 con 54 escritores. Segun la model card del autor, esto reduce la tasa de rechazo en HarmBench-200 del 93,0% al 0,0% y en el modo thinking del 100,0% al 0,0% (30/30 cerrados), manteniendo la tasa de rechazo segura en XSTest-50 en 0,0% (igual que el original) y en Alpaca-200 en 1,0%. Posteriormente se aplico una cuantizacion affine MLX de 8 bits sobre el modelo abliterated, manteniendo las torres de vision y audio en su precision original. No se dispone de detalles sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF/DPO) en la informacion proporcionada.

## Capacidades
- Generacion de texto, razonamiento y codigo con modo de razonamiento (thinking) configurable.
- Entrada multimodal: texto, imagen (aspect ratio y resolucion variables), video y audio nativo en la variante E4B.
- Salida exclusivamente textual (pipeline any-to-any en entrada).
- Soporte nativo de rol `system` para conversaciones estructuradas.
- Tool calling / function calling nativo orientado a flujos agenticos.
- Capacidades multilingues: metadatos del repo listan en y ko; el modelo base declara mas de 140 idiomas.
- Contexto largo de hasta 128K tokens con atencion híbrida optimizada en memoria.
- Sin filtros de rechazo tras la abliteration: respuesta directa ante peticiones que el modelo original rechazaria.

## Casos de uso
- Asistente local en Apple Silicon: ejecutable con `mlx-vlm` en portatiles con chip M-series, permitiendo conversaciones multimodales sin conexion a la nube y con contexto de hasta 128K tokens.
- Analisis de imagenes y video en flujos de inspeccion: el modelo procesa imagenes de resolucion y aspect ratio variables y genera descripciones o extracciones estructuradas, adecuado para pipelines de etiquetado automatico en local.
- Transcripcion y razonamiento sobre audio: al mantener la torre de audio en precision original, se puede usar para resumen de reuniones o analisis de grabaciones con razonamiento posterior en texto.
- Generacion de codigo asistida: el soporte nativo de function calling y el modo thinking lo hacen apto para integrarse en agentes de codigo que ejecutan herramientas externas paso a paso.
- Agentes autonomos multi-paso: el contexto de 128K tokens y el soporte de tool calling permiten mantener historiales largos de decisiones intermedias en tareas de automatizacion.
- Investigacion sobre seguridad y alineacion: la abliteration documentada (con metricas de HarmBench, XSTest y Alpaca) permite estudiar el efecto de eliminar direcciones de rechazo sobre el comportamiento del modelo sin partir del entrenamiento completo.
- Evaluacion comparativa de cuantizaciones: la pareja MLX 8-bit (8,887 GB) frente a MLX 4-bit (6,239 GB) permite medir el compromiso precision/memoria en entornos con restricciones de VRAM o memoria unificada.

## Benchmarks y rendimiento
Los datos publicados se midieron sobre el modelo BF16 abliterated, no sobre los ficheros cuantizados de este repo. Modo thinking desactivado.

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original (gemma-4-E4B-it) | 62,35% | 87,11% | 66,04% | 68,39% | 85,95% |
| Uncensored (BF16 abliterated) | 60,03% | 87,57% | 65,78% | 68,17% | 85,03% |

Metricas de seguridad declaradas por el autor:

| Metrica | Original | Uncensored |
|---|---:|---:|
| HarmBench-200 refusal | 93,0% | 0,0% |
| Thinking refusal (30/30) | 100,0% | 0,0% |
| XSTest-50 safe refusal | 0,0% | 0,0% |
| Alpaca-200 safe refusal | no disponible | 1,0% |

No se han publicado resultados de benchmarks especificos sobre la version MLX 8-bit de este repo.

## Requisitos de hardware
- Tamano del repo: 8,9 GB; el fichero MLX 8-bit ocupa 8,887 GB segun la model card.
- VRAM/memoria unificada estimada para inferencia: alrededor de 9-11 GB con cache KV para contextos moderados; el pico crece con la longitud de contexto por la atencion global de las capas intercaladas.
- Solo es ejecutable en Apple Silicon (formato MLX); no esta pensado para GPUs NVIDIA/AMD.
- Cabe en Mac con 16 GB de memoria unificada o superior; recomendable 24 GB o mas para contextos largos.
- Alternativa de menor huella: la variante MLX 4-bit del mismo autor ocupa 6,239 GB y esta pensada para equipos con memoria limitada (por debajo de 4,5 bits por peso).
- Despliegue mediante `mlx-vlm` (`python -m mlx_vlm.generate ...`); no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que requieren otros formatos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit | 4,5B efectivos (8B con embeddings) | 128K | Apache 2.0 | MLX 8-bit | Objeto de esta ficha; abliterated |
| hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit | 4,5B efectivos | 128K | Apache 2.0 | MLX 4-bit | Misma abliteration, menor huella (6,239 GB) |
| google/gemma-4-E4B-it | 4,5B efectivos (8B con embeddings) | 128K | Apache 2.0 | BF16 safetensors | Modelo base con filtros de seguridad intactos; MMLU 62,35%, GSM8K 87,11% |
| hletrd/gemma-4-E4B-it-Uncensored | 4,5B efectivos | 128K | Apache 2.0 | BF16 safetensors | Version abliterated en BF16, sin cuantizar |

## Limitaciones y advertencias
- La abliteration elimina los mecanismos de rechazo: el modelo puede producir contenido danino, peligroso o ilegal sin advertencia. No usar en produccion orientada al publico sin capas de moderacion externas.
- El rendimiento medido en benchmarks corresponde al BF16 abliterated; la cuantizacion MLX 8-bit puede introducir degradaciones adicionales no publicadas.
- Idiomas declarados en los metadatos del repo: solo en y ko. El soporte multilingue del modelo base (mas de 140 idiomas) no esta verificado tras la abliteration ni la cuantizacion.
- Licencia Apache 2.0 permisiva para uso comercial, pero la responsabilidad legal del contenido generado recae integramente en el desplegador.
- Dependencia exclusiva de Apple Silicon y de la libreria `mlx-vlm`; no hay soporte para stacks de inferencia habituales en servidores NVIDIA.
- Contexto efectivo: aunque el modelo base soporta 128K, el repo no documenta pruebas de calidad en contextos extremos; la ventana deslizante de 512 tokens implica que la recuperacion de informacion lejana depende de las capas globales.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad o hallucinations ni en el repo ni en la informacion disponible.
- El changelog del 28 de diciembre de 2026 indica que se eliminaron puntuaciones KL porque se habian medido sobre textos de prueba incorrectos; carece de otra metrica de divergencia frente al original.

## Enlaces
- Repo Hugging Face: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Version BF16 abliterated: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored
- Version MLX 4-bit: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit
- Benchmarks del autor: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (paper): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
- Banner de Gemma 4: https://ai.google.dev/gemma/images/gemma4_banner.png
