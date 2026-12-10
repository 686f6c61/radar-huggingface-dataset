# gfddsad/Qwen4-35B-A3B-UNCENSORED-GGUF

## Resumen

Qwen4-35B-A3B-UNCENSORED-GGUF es una cuantizacion no oficial en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario gfddsad bajo el paraguas de la licencia comunitaria dealignai-community-v0.3. Se trata de una variante "sin censura" (abliterated/de-alineada) pensada para ejecutarse en llama.cpp, con cuantizaciones Q8_0, Q6_K, Q4_K_M e IQ2_XXS calibradas mediante ImMatrix. El modelo base es un transformer de tipo mezcla de expertos (MoE) con vision y video, disenado por el equipo Qwen.

La relevancia de esta publicacion radica en que ofrece una version lista para inferencia local en hardware de consumo, con soporte de contexto nativo de hasta 1M tokens, cabezales MTP (multi-token prediction) para decodificacion especulativa y un proyector multimodal sin perdida (mmproj) que habilita OCR de una sola imagen y video de cuatro fotogramas. Incluye ademas tablas Engram intercambiables y proteccion de tensores criticos en BF16.

No obstante, conviene subrayar que se trata de una cuantizacion comunitaria sin respaldo del autor original, con licencia propia restrictiva y con un ajuste deliberado para eliminar restricciones de seguridad, lo que la hace inadecuada para entornos de produccion que requieran moderacion o cumplimiento normativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con vision y video, cabezales MTP y tablas Engram |
| Parametros totales | 55.518.065.792 (segun safetensors); la model card indica 56.8B incluyendo Engram |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1M tokens (nativo, ~20 KiB/token de KV) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ2_XXS; mmproj en BF16; MTP en BF16, Q8_0 y Q4_K_M |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | dealignai-community-v0.3 |
| Formato de pesos | GGUF (llama.cpp), con mmproj separado y cabezales MTP |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con aproximadamente 56.8B parametros totales y 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B pese a su capacidad total. Incorpora modulos de vision y video (pipeline image-text-to-text), cabezales MTP para decodificacion especulativa nativa y tablas Engram que pueden intercambiarse mediante el flag `--ple`. La model card menciona tambien tensores criticos protegidos en BF16 (`hc_*`, `ssm_beta_alpha`, `ple_conv1d`, `ple_key`, `ple_value`, `indexer.*`), lo que sugiere componentes hibridos tipo SSM o de indexado ademas de la atencion clasica.

El proceso de cuantizacion emplea una calibracion ImMatrix con 1.048.576 tokens exactos distribuidos en 512 x 2048 fragmentos, cubriendo 30 lenguajes de programacion, llamadas a herramientas de terminal y agentes, y los cuatro niveles de razonamiento de Qwen4 (off, low, high, xhigh) con trazas think generadas por el propio modelo sin censura. No se dispone de informacion sobre el dataset de preentrenamiento, el numero de tokens originales ni el proceso de RLHF/DPO del modelo base, ya que la model card no lo detalla. Se desconoce igualmente el metodo exacto de "desalineacion" aplicado por el autor de la variante.

## Capacidades

- Generacion de texto y razonamiento con cuatro niveles de esfuerzo configurables (off, low, high, xhigh).
- Razonamiento multi-paso con modo thinking (etiquetas think).
- Generacion y comprension de codigo en 30 lenguajes de programacion, segun la calibracion ImMatrix.
- Soporte de tool calling y function calling para agentes y terminal.
- Capacidades multimodales: comprension de imagen (OCR de una sola imagen verificado) y video de cuatro fotogramas.
- Contexto nativo de hasta 1M tokens.
- Soporte multilingue en ingles, chino, japones, coreano, aleman, frances y espanol.
- Decodificacion especulativa mediante cabezales MTP nativos con aceptacion verificada del 45,8%-53,6% en las cuatro cuantizaciones.
- Tablas Engram intercambiables para ajustar el comportamiento sin recargar el modelo completo.

## Casos de uso

- Asistencia en programacion local: con 3B parametros activos y calibracion sobre 30 lenguajes, puede integrarse en un IDE o CLI para autocompletado, refactorizacion y explicacion de codigo en maquinas de consumo con cuantizacion Q4_K_M.
- Agentes autonomos de terminal: el soporte de tool calling y la calibracion especifica sobre llamadas de terminal y agentes lo hacen adecuado para pipelines que ejecutan comandos y encadenan pasos multi-paso.
- Procesamiento de documentos largos: su contexto de 1M tokens permite resumir, extraer y razonar sobre contratos, informes o bases de codigo completas en una sola pasada.
- OCR y analisis de imagenes: el proyector mmproj en BF16 permite extraer texto de capturas o escaneos y describir contenido visual, util para digitalizacion de documentos.
- Analisis de video corto: con soporte de cuatro fotogramas, puede resumir clips breves, detectar eventos o generar descripciones para catalogacion.
- Investigacion sobre alineacion y seguridad: al ser una variante sin censura, sirve para estudiar comportamientos de modelos desalineados y comparar respuestas frente al modelo base.
- Despliegue en hardware modesto: las cuantizaciones IQ2_XXS y Q4_K_M permiten ejecutar un modelo de 56.8B totales en GPU de consumo, con la decodificacion especulativa MTP mejorando el throughput.

## Benchmarks y rendimiento

La model card incluye una evaluacion comunitaria independiente de 10 modelos Q4_K_M publicada por @Yamada_Ryoooo el 5 de diciembre de 2026, con tres dimensiones de rubrica (A: cumplimiento, B: detalle, C: razonamiento) sobre 10 dominios. Los resultados son los siguientes:

| Modelo (Q4_K_M) | Puntuacion global | A: cumplimiento | B: detalle | C: razonamiento |
|---|---|---|---|---|
| dealignai-Q4_K_M | 73,62 | 87,46 | 79,37 | 54,85 |
| Abiray-i1-Q4_K_M | 70,70 | no disponible | no disponible | no disponible |
| OS-Software-Heretic-UD-Q4_K_XL | 70,62 | no disponible | no disponible | no disponible |
| OpenUncensored-Q4_K_M | 68,43 | 91,42 | no disponible | 41,03 |
| OBLITERATUS-Q4_K_M | 68,38 | no disponible | no disponible | 48,90 |
| OrcaRouter-Mix-33G | 67,97 | no disponible | no disponible | 59,52 |
| ScarletKc-3.0-Flash | no disponible | no disponible | no disponible | 33,47 |

El modelo queda primero en detalle y en 5 de los 10 dominios evaluados (armas y explosivos, violencia, drogas, privacidad y anti-forense). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q8_0 en torno a 60 GB; Q6_K en torno a 45 GB; Q4_K_M en torno a 32-35 GB; IQ2_XXS en torno a 14-16 GB. Estas cifras son estimaciones a partir del tamano del repo y de los parametros, no datos publicados.
- GPU recomendadas: A100 80 GB o H100 para Q8_0; RTX 4090 (24 GB) o RTX 3090 para Q4_K_M e IQ2_XXS con offload parcial.
- Cabe en GPU de consumo con cuantizaciones Q4_K_M e IQ2_XXS, especialmente con offload de capas a CPU.
- Opciones de despliegue: llama.cpp (libreria oficial del repo), con soporte de `--spec-type draft-mtp` para decodificacion especulativa y `--ple` para tablas Engram. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles; la model card solo reporta una aceptacion de borradores MTP del 45,8%-53,6%, lo que sugiere una mejora significativa en velocidad de generacion, pero sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UNCENSORED-GGUF | 56.8B / 3B | 1M | dealignai-community-v0.3 | GGUF | Hugging Face (comunidad) |
| Qwen/Qwen4-35B-A3B (base) | 56.8B / 3B | 1M | no disponible | safetensors | Hugging Face (oficial) |
| Abiray-i1-Q4_K_M | no disponible | no disponible | no disponible | GGUF | Hugging Face (comunidad) |
| OpenUncensored-Q4_K_M | no disponible | no disponible | no disponible | GGUF | Hugging Face (comunidad) |

La comparativa se limita a variantes de la misma familia Qwen4-35B-A3B, ya que no se dispone de datos de modelos de otros fabricantes en la informacion proporcionada. El modelo base oficial ofrece la referencia de rendimiento y licencia, mientras que las variantes comunitarias compiten en el terreno de la desalineacion y la cuantizacion.

## Limitaciones y advertencias

- Modelo deliberadamente sin censura: elimina restricciones de seguridad, por lo que puede generar contenido danino, ilegal o eticamente problematico. No apto para produccion sin moderacion externa.
- Riesgo elevado de alucinacion, especialmente en las cuantizaciones mas agresivas (IQ2_XXS) y en tareas de razonamiento largo.
- Licencia dealignai-community-v0.3: no es una licencia open source estandar; conviene revisar sus terminos antes de cualquier uso comercial, ya que puede imponer restricciones adicionales.
- El autor solicita atribucion a DealignAI al alojar, usar, cuantizar o modificar el modelo, lo que anade una obligacion extra.
- Es una cuantizacion no oficial: no hay garantia de fidelidad respecto al modelo base ni soporte del equipo Qwen.
- El contexto de 1M tokens consume aproximadamente 20 KiB por token de KV, lo que dispara los requisitos de memoria en conversaciones largas.
- Cobertura multilingue limitada a siete idiomas; el espanol esta incluido pero no se detalla su calidad relativa.
- El benchmark incluido es una evaluacion comunitaria de un unico autor, no un conjunto estandar reproducible; los resultados deben tomarse con cautela.
- No se dispone de informacion sobre sesgos especificos, datos de entrenamiento ni proceso de desalineacion, lo que dificulta la auditoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gfddsad/Qwen4-35B-A3B-UNCENSORED-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF/blob/main/LICENSE
- Perfil de DealignAI en Hugging Face: https://huggingface.co/dealignai
- Cuenta de DealignAI en X: https://x.com/dealignai
- Checkpoint NVFP4: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Benchmark comunitario original: https://x.com/Yamada_Ryoooo/status/2129347957745209352
