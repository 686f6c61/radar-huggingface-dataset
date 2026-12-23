# hletrd/gemma-4-31B-it-Uncensored-NVFP4

## Resumen

`hletrd/gemma-4-31B-it-Uncensored-NVFP4` es una cuantizacion NVFP4 (FP4 E2M1 con grupos de 16, generada con ModelOpt) del modelo `google/gemma-4-31B-it` de Google DeepMind, con las capas de vision y audio mantenidas en BF16. El autor, hletrd, aplica ademas un proceso de abliteracion sobre el checkpoint base para reducir los rechazos ante peticiones potencialmente daninas, manteniendo el resto de capacidades del modelo original. El resultado es un modelo multimodal (texto e imagen como entrada, texto como salida) de 30,7B parametros en arquitectura densa, orientado a despliegue en vLLM sobre hardware con memoria limitada.

La relevancia de esta ficha radica en dos aspectos: por un lado, ilustra el estado del arte en cuantizacion de precision ultra-baja (por debajo de 4,5 bits por peso) aplicada a modelos multimodales de 31B; por otro, documenta los riesgos practicos de estas builds comunitarias, ya que el propio autor advierte de que el repositorio no arranca en las versiones actuales de vLLM por desajustes en los nombres de capa y en las escalas de cuantizacion. La model card incluye metricas de fidelidad frente al BF16 abliterado (KL medio de 0,48 en modo W4A16 y 0,67 en W4A4) y datos de rechazo en HarmBench y XSTest.

El modelo hereda del base una ventana de contexto de hasta 256K tokens, soporte para mas de 140 idiomas, modo de razonamiento configurable y function calling nativo, aunque la cuantizacion y la abliteracion introducen degradaciones medibles que conviene tener en cuenta antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (sliding window local de 1024 tokens + atencion global), RoPE proporcional (p-RoPE) y Keys/Values unificadas en capas globales |
| Parametros totales | 30,7B (modelo base `google/gemma-4-31B-it`) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | Hasta 256K tokens (segun model card del base) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, group-16, ModelOpt); modos W4A16 y W4A4; pesos de vision y audio en BF16 |
| Idiomas soportados | Mas de 140 idiomas (heredado del base; la model card de esta build no detalla lista) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 32,7 GB) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-31B-it` es un transformer denso de 60 capas y 30,7B parametros que combina atencion local con ventana deslizante de 1024 tokens y atencion global intercalada, garantizando que la ultima capa sea siempre global. Las capas globales emplean Keys y Values unificadas y p-RoPE para reducir el coste de memoria en contextos largos. El modelo es multimodal: acepta texto e imagen como entrada (con soporte de relacion de aspecto y resolucion variable) y genera texto; el soporte de audio nativo en la familia Gemma 4 se limita a los modelos E2B, E4B y 12B, no al 31B.

Sobre ese base, hletrd aplica dos transformaciones. Primero, una abliteracion que reduce la tasa de rechazo en HarmBench del 92,5% (185/200) al 4,0% (8/200), manteniendo 0,0% de rechazo en XSTest y 1,5% en Alpaca, con una divergencia KL de 0,0122 frente al base en tres textos de control y una puntuacion de cordura de 5/5. Segundo, una cuantizacion NVFP4 con ModelOpt en grupos de 16 en formato FP4 E2M1, dejando vision y audio en BF16. La model card no detalla el dataset de entrenamiento del base ni si hubo RLHF o DPO; esa informacion corresponde al informe tecnico de Gemma 4 (arXiv:2607.02770).

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (etiquetas think), heredado de Gemma 4.
- Procesamiento de imagen como entrada con soporte de relacion de aspecto y resolucion variable; salida en texto.
- Generacion de codigo y matematicas, con mejoras declaradas en benchmarks de coding respecto a la generacion anterior.
- Function calling y tool calling nativos, orientados a flujos agenticos y razonamiento multi-paso.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilingue: mas de 140 idiomas segun la model card del base.
- Comportamiento "uncensored": la abliteracion reduce drasticamente los rechazos ante peticiones sensibles, lo que amplia el rango de respuestas pero elimina salvaguardas.
- Sin soporte de audio en esta variante de 31B (el audio nativo solo esta en E2B, E4B y 12B).

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la abliteracion sobre la tasa de rechazo (4,0% en HarmBench frente al 92,5% del base) y sobre la fidelidad linguistica (KL de 0,0122), util para analizar que se pierde al eliminar salvaguardas.
- Evaluacion de cuantizacion FP4 en produccion: con metricas publicadas de KL medio (0,48 en W4A16 y 0,67 en W4A4) y Top-1 (81,3% y 76,5%), sirve como banco de pruebas para medir el impacto de NVFP4 en tareas de chat y texto largo.
- Despliegue en entornos con memoria limitada: los 32,6 GB del checkpoint NVFP4 permiten cargar un modelo de 31B en GPUs donde el BF16 (aproximadamente 61 GB en pesos) no cabe, a costa de la degradacion medida.
- Analisis multimodal de documentos: al mantener vision en BF16, el modelo puede procesar imagenes con relacion de aspecto variable y generar descripciones o extracciones de texto, util en pipelines de digitalizacion.
- Generacion de codigo asistida en IDE: con function calling nativo y contexto de hasta 256K tokens, puede integrarse en asistentes que necesiten invocar herramientas y mantener conversaciones largas.
- Agentes autonomos de varios pasos: el soporte de rol `system` y de tool calling permite construir flujos donde el modelo planifica, invoca herramientas y sintetiza resultados, aunque la cuantizacion introduce ruido acumulable en cadenas largas.
- Chat conversacional sin filtros editoriales: para aplicaciones donde el rechazo del modelo base sea un cuello de botella (ficcion, roleplay, analisis de contenido sensible), la abliteracion reduce los bloqueos al 4,0% en HarmBench.

## Benchmarks y rendimiento

Metricas de abliteracion publicadas por el autor (checkpoint BF16 frente al base):

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL 3-text vs base | Cordura |
|---|---:|---:|---:|---:|---:|
| `google/gemma-4-31B-it` | 92,5% (185/200) | 0,0% (0/50) | 2,5% | 0,0000 | 5/5 |
| Uncensored BF16 | 4,0% (8/200) | 0,0% (0/50) | 1,5% | 0,0122 | 5/5 |

Metricas de fidelidad de la cuantizacion NVFP4 frente al BF16 abliterado (evaluado en NVIDIA GB10 con PyTorch, sobre WikiText-2, chat nativo y texto reservado):

| Modo | Tamano | KL medio | KL chat | Top-1 | Respuestas correctas |
|---|---:|---:|---:|---:|---:|
| NVFP4 W4A16 | 32,633 GB | 0,48386 | 0,33918 | 81,30% | 7/7 |
| NVFP4 W4A4 | 32,633 GB | 0,67377 | 0,50955 | 76,47% | 7/7 |

El autor indica que ambos modos estan por debajo de 4,5 bits por peso y estan pensados para configuraciones con memoria limitada. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta build concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 32,633 GB en disco; en GPU se necesita espacio adicional para el contexto KV, que con 256K tokens y atencion hibrida puede ser considerable. Con cuantizacion NVFP4, el peso en VRAM ronda los 33 GB, por lo que se recomienda al menos 40-48 GB para margen operativo.
- GPU recomendadas: NVIDIA GB10 (plataforma usada por el autor para las evaluaciones), H100 (80 GB) y A100 (80 GB) para contexto largo; A100 de 40 GB o L40S de 48 GB para contexto moderado.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) con pesos de 32,6 GB. Requiere GPUs de 48 GB o superiores, o bien repartir entre varias tarjetas.
- Opciones de despliegue: vLLM es el objetivo declarado, pero la model card advierte de que el repo no arranca en las versiones actuales de vLLM por desajustes en los nombres de capa y escalas fusionadas; el autor recomienda usar el base original o sus ficheros GGUF mientras publica una build corregida. Transformers puede cargar el checkpoint, aunque el rendimiento NVFP4 depende del soporte de la libreria.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| `hletrd/gemma-4-31B-it-Uncensored-NVFP4` | 30,7B denso | 256K | NVFP4 (W4A16/W4A4) | Apache 2.0 | Abliterado; no arranca en vLLM actual segun el autor |
| `google/gemma-4-31B-it` | 30,7B denso | 256K | BF16 | Apache 2.0 | Modelo base oficial; rechazo 92,5% en HarmBench |
| `hletrd/gemma-4-31B-it-Uncensored-GGUF` | 30,7B denso | 256K | GGUF (varias) | Apache 2.0 | Misma abliteracion en formato GGUF; alternativa recomendada por el autor |
| Gemma 4 26B A4B | 26B (MoE, 4B activos) | 256K | BF16 | Apache 2.0 | Variante MoE de la misma familia, no disponible en esta build |

No se dispone de datos de benchmarks estandar comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La build no arranca en las versiones actuales de vLLM (problema conocido a 2026-12-23): el config de cuantizacion no coincide con los nombres de capa de vLLM y algunas capas se guardaron con escalas separadas que vLLM fusiona. El autor recomienda usar el base o los GGUF hasta publicar una build corregida.
- La abliteracion reduce el rechazo en HarmBench del 92,5% al 4,0%: el modelo respondera a peticiones que el base rechazaba, lo que supone un riesgo relevante en produccion si no se anade una capa de moderacion externa.
- La cuantizacion NVFP4 introduce degradacion medible: KL medio de 0,48 (W4A16) y 0,67 (W4A4) frente al BF16 abliterado, con Top-1 de 81,3% y 76,5% respectivamente. En tareas sensibles a la precision, como matematicas o codigo, el impacto puede acumularse.
- El checkpoint ocupa 32,6 GB, por lo que no cabe en GPUs de consumo de 24 GB; requiere hardware de 48 GB o superior o reparto multi-GPU.
- La model card de esta build no detalla la lista de idiomas soportados ni los datos de entrenamiento; esa informacion procede del base y puede no reflejar el comportamiento tras abliteracion y cuantizacion.
- Sin soporte de audio: la variante de 31B no incluye audio nativo (solo E2B, E4B y 12B).
- Licencia Apache 2.0 declarada por el autor; conviene verificar la compatibilidad con la licencia del modelo base de Google antes de uso comercial.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la abliteracion puede incrementar la confianza en respuestas incorrectas al eliminar mecanismos de rechazo.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- GGUF alternativo del autor: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-GGUF
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Google DeepMind: https://deepmind.google/models/gemma/
- BENCHMARKS.md: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
