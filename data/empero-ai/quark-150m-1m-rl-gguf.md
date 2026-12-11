# empero-ai/Quark-150M-1M-RL-GGUF

## Resumen
Quark-150M-1M-RL-GGUF es la distribucion cuantizada en formato GGUF del modelo Quark-150M-1M-RL, desarrollado por empero-ai. Se trata de un modelo de lenguaje de 165 millones de parametros (165.254.560 exactos) disenado para investigacion sobre contexto largo: su ventana de entrenamiento alcanza 1.048.576 tokens, una cifra excepcional para su tamano. La arquitectura combina 16 capas, de las cuales 12 son de ventana deslizante local con convolucion corta y 4 son de atencion global, lo que permite mantener un coste de KV cache contenido pese al contexto millonario.

El modelo resuelve el problema de ejecutar inferencia de contexto ultralargo en hardware modesto: con cuantizacion Q8_0 el archivo pesa 244 MiB y la cache KV F16 para las 4 capas globales ocupa unos 4 GiB, de modo que cabe en GPUs de consumo. Incorpora un modo de razonamiento interno delimitado por etiquetas de tipo monologo, que puede desactivarse para obtener respuestas directas.

Es relevante ahora porque es un snapshot de un entrenamiento por refuerzo en curso y porque su arquitectura `quark` aun no forma parte de llama.cpp upstream: requiere compilar una rama especifica del fork del autor. Esta ficha documenta tanto las capacidades del modelo como las particularidades de su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido `quark`: 16 capas (12 locales de ventana deslizante + convolucion corta, 4 de atencion global), con attention sinks y YaRN en rope_freqs |
| Parametros totales | 165.254.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (entrenamiento); ventana local de 256 tokens en las 12 capas locales |
| Tipos de cuantizacion | F32, BF16, Q8_0, Q4_K_M (con importance matrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales en Transformers en el repo base |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura transformer hibrida denominada `quark`. De sus 16 capas, 12 son locales: usan ventana deslizante de 256 tokens y un estado de convolucion de 3 tokens, por lo que su coste no crece con la longitud de contexto. Las 4 capas restantes son de atencion global y concentran el coste de la KV cache (4 GiB en F16 para el contexto completo de 1.048.576 tokens). Incluye mecanismos adicionales como attention sinks, normalizacion q_norm/k_norm, mezclas pre/post para atencion y MLP, y un residuo de valor (`w_z`, `lam`) forzado a F32 en la conversion.

El modelo base es el resultado de un run de aprendizaje por refuerzo (RL) en curso, segun indica el autor, por lo que pueden aparecer checkpoints nuevos. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO mas alla de la mencion generica al RL. La model card no aporta innovaciones adicionales como decodificacion especulativa.

## Capacidades
- Generacion de texto conversacional en ingles, con plantilla de chat incluida en el GGUF.
- Modo de razonamiento interno (thinking) delimitado por etiquetas de tipo monologo, que devuelve el contenido en `reasoning_content`; desactivable con `--reasoning off` o `enable_thinking: false`.
- Procesamiento de contexto ultralargo de hasta 1.048.576 tokens, adecuado para documentos extensos o conversaciones muy largas.
- Continuacion de texto plano mediante `llama-completion`.
- Servidor compatible con la API de OpenAI a traves de `llama-server` con `--jinja`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible.
- Capacidades multilingues: limitadas al ingles.

## Casos de uso
- Analisis de documentos muy extensos: el modelo puede ingerir hasta 1.048.576 tokens en una sola pasada, lo que permite resumir o extraer informacion de libros completos o expedientes largos sin fragmentacion.
- Investigacion sobre atencion de contexto largo: su combinacion de capas locales y globales lo convierte en un banco de pruebas economico para estudiar el comportamiento de modelos pequenos con ventanas millonarias.
- Despliegue en entornos con recursos limitados: con Q8_0 (244 MiB) y una KV cache de unos 4 GiB, puede ejecutarse en GPUs de consumo para tareas de generacion de texto.
- Prototipado de asistentes conversacionales en ingles: la plantilla de chat y el modo de razonamiento permiten alternar entre respuestas directas y razonadas segun la tarea.
- Experimentacion con cuantizacion: el repo incluye cuatro variantes (F32, BF16, Q8_0, Q4_K_M) y la matriz de importancia, utiles para medir el impacto de la cuantizacion en perplexity y divergencia de salidas.
- Evaluacion de pipelines llama.cpp con arquitecturas no upstream: sirve para validar el soporte de la rama `quark` antes de su merge en llama.cpp.
- Generacion de texto creativo o continuaciones: mediante `llama-completion` se puede usar como modelo de continuacion de prompts literarios o tecnicos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card unicamente aporta datos de calidad de cuantizacion relativos al modelo F32:

| Variante | Tamano | Perplexity relativa a F32 | Notas |
|---|---|---|---|
| F32 | 632 MiB | referencia | identico al modelo PyTorch |
| BF16 | 319 MiB | igual que F32 | matrices y embedding BF16, resto F32 |
| Q8_0 | 244 MiB | +0,2% | mejor relacion calidad/tamano |
| Q4_K_M | 182 MiB | +3,9% | divergencia temprana en salidas greedy; no mas rapido que Q8_0 |

## Requisitos de hardware
- VRAM estimada: con Q8_0 y contexto completo, unos 4 GiB de KV cache F16 para las capas globales, mas aproximadamente 1 GiB de buffers de GPU y 1 GiB de host. Con contextos menores la KV cache se reduce proporcionalmente.
- GPU recomendadas: cualquier GPU con soporte CUDA, HIP (AMD) o Vulkan; en macOS se usa Metal por defecto. Para contexto completo conviene disponer de al menos 6-8 GiB de VRAM.
- Cabe en GPU de consumo: si, gracias a los 244 MiB de pesos en Q8_0 y la KV cache moderada; con `-c 32768` el uso es mucho menor.
- Opciones de despliegue: llama.cpp compilado desde la rama `quark` del fork `empero-org/llama.cpp-quark` (el PR upstream #34041 no esta mergeado). Binarios `llama-cli`, `llama-server`, `llama-completion`, `llama-quantize`, `llama-perplexity`.
- Latencia y throughput: no disponibles. La model card advierte que en maquinas con muchisimos nucleos conviene limitar hilos (`-t 8` a `-t 16`), ya que con 144 vCPU el lookup de embedding en CPU ralentizo el prompt processing unas 40 veces.

## Comparativa con modelos similares
No se dispone de datos de benchmarks que permitan una comparacion cuantitativa fiable con alternativas. A modo orientativo estructural:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Quark-150M-1M-RL | 165M | 1.048.576 | apache-2.0 | GGUF, Transformers |
| Alternativas de ~150M | ~100-200M | tipicamente 2K-32K | variable | GGUF, safetensors |
| Modelos de contexto largo de mayor tamano | varios miles de millones | 128K-1M | variable | variable |

La principal diferencia de Quark frente a modelos de su tamano es la ventana de 1M tokens, aunque su soporte en llama.cpp requiere una rama no upstream. No se dispone de comparaciones de rendimiento publicadas.

## Limitaciones y advertencias
- Solo soporta ingles; no se han documentado capacidades multilingues.
- Riesgo de alucinacion propio de un modelo de 165M parametros, especialmente en tareas de conocimiento factual.
- Requiere compilar llama.cpp desde una rama especifica: los binarios de release no cargan la arquitectura `quark` hasta que se mergee el PR #34041.
- Es un snapshot de un entrenamiento RL en curso; el comportamiento puede cambiar entre checkpoints.
- Q4_K_M pierde calidad de forma apreciable (perplexity +3,9%) y diverge de F32 en salidas greedy; el autor recomienda Q8_0.
- Para reproducir exactamente el F32 de PyTorch hay que usar `-ctk f32 -ctv f32 -fa off` y `NVIDIA_TF32_OVERRIDE=0` o ejecutar en CPU.
- No hay informacion sobre tool calling, agentes o capacidades multimodales; no deben asumirse.
- Licencia apache-2.0 permite uso comercial, pero la falta de benchmarks y el estado experimental del soporte en llama.cpp desaconsejan produccion sin evaluacion previa.

## Enlaces
- Hugging Face (GGUF): https://huggingface.co/empero-ai/Quark-150M-1M-RL-GGUF
- Modelo base (Transformers): https://huggingface.co/empero-ai/Quark-150M-1M-RL
- Fork de llama.cpp con la rama `quark`: https://github.com/empero-org/llama.cpp-quark/tree/quark
- Pull request upstream de la arquitectura `quark`: https://github.com/ggml-org/llama.cpp/pull/34041
