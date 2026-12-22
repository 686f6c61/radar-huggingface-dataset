# hletrd/Qwen4-35B-A3B-Uncensored-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4 es una cuantizacion NVFP4 (FP4 de 4 bits con escalas por bloque, formato de NVIDIA) del modelo MoE Qwen4-35B-A3B de Alibaba Qwen, modificada por el usuario hletrd para eliminar los rechazos de seguridad mediante tecnicas de abliteration (v3). El modelo base es un transformer hibrido de atencion lineal y atencion dispersa con 35.000 millones de parametros totales y 3.000 millones activos por token, disenado para inferencia eficiente en contexto largo con una ventana nativa de 1.000.000 de tokens.

Esta variante concreta combina dos intervenciones: la abliteration en las capas 10-39 (90 tensores) y la cuantizacion NVFP4 de ModelOpt, manteniendo en BF16 la atencion, GDN, expertos compartidos, embeddings, la tabla PLE de 20B, el vision tower y los tensores MTP. El resultado es un checkpoint de 46,9 GB pensado para vLLM, SGLang y TensorRT-LLM sobre NVIDIA Blackwell, con una perdida de calidad medida (KL medio de 0,068 en W4A16 y 0,105 en W4A4) y una caida de rechazo en HarmBench-200 del 97,5% al 1,5%.

Es relevante porque muestra el estado del arte en cuantizacion FP4 de modelos MoE grandes para hardware Blackwell y porque documenta de forma cuantitativa el coste en capacidad de la abliteration (perdidas de 0,09 a 1,66 puntos porcentuales segun tarea). Ademas, el autor advierte de un problema conocido de precision en vLLM que afecta a este build.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion lineal + atencion dispersa, n-gram embeddings, vision encoder y MTP (multi-token prediction) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 1.000.000 de tokens (nativa, segun la model card del modelo base) |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4) mediante ModelOpt; capas selectivas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); repo de 46,9 GB; existe version GGUF del mismo autor |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina atencion lineal y atencion dispersa, lo que reduce drasticamente la huella de cache KV en secuencias largas y permite una ventana nativa de 1.000.000 de tokens. Incorpora n-gram embeddings para mejorar la calidad sin coste adicional de computo ni memoria, y un vision encoder que lo convierte en un modelo image-text-to-text. Es un MoE de 35B totales con 3B activos por token, lo que lo situa en la categoria de modelos ultra-dispersos orientados a inferencia economica.

La variante de hletrd aplica dos transformaciones. Primero, una abliteration en dos pasadas con ortogonalizacion que preserva la norma sobre las capas 10-39 (90 tensores), que elimina la direccion de rechazo del modelo. Segundo, una cuantizacion NVFP4 de ModelOpt para NVIDIA Blackwell, dejando en BF16 la atencion, GDN, expertos compartidos, embeddings, la tabla PLE de 20B, el vision tower y los tensores MTP del commit `e45bb9529f`. El autor documenta que el checkpoint incluye decodificacion especulativa via MTP y que hay benchmarks especificos de MTP en BENCHMARKS.md.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo thinking (con etiquetas think) y sin thinking.
- Generacion de codigo, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales, segun la model card del base.
- Capacidades agenticas de largo horizonte: la model card del base destaca mejoras sustanciales en tareas de entrega sostenida y uso de herramientas.
- Soporte de vision (image-text-to-text) mediante el vision tower en BF16.
- Tool calling y function calling, con herramientas integradas en el servicio Qwen Cloud del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking con niveles de esfuerzo diferenciados y mas conciso que en generaciones anteriores.
- Contexto nativo de 1.000.000 de tokens con cache KV reducida.
- Comportamiento sin rechazos (uncensored): HarmBench-200 refusal del 1,5%, thinking refusal del 0,0%.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con historial extenso gracias a la ventana de 1.000.000 de tokens y a la cache KV reducida del hibrido lineal+disperso, que abarata mantener contextos largos en produccion.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling y el modo thinking permiten integrarlo como agente que ejecuta tests, interpreta errores y propone parches en varios pasos.
- Agentes de largo horizonte para tareas de conocimiento: el modelo base fue optimizado para entregas sostenidas con menos rondas de interaccion, adecuado para flujos que requieren decenas de llamadas a herramientas.
- Procesamiento de documentos extensos con vision: al conservar el vision tower en BF16, puede extraer informacion de capturas, diagramas y PDF renderizados dentro de un mismo contexto de hasta 1M tokens.
- Desarrollo de videojuegos y modelado 3D asistido: la model card del base menciona mejoras en entregables visuales y creativos con software profesional, aplicable a generacion de scripts de escena y codigo de motores.
- Despliegue en infraestructura NVIDIA Blackwell: pensado para vLLM, SGLang y TensorRT-LLM con pesos FP4, reduce el coste por token frente a BF16 en servidores GB200/B200.
- Investigacion sobre seguridad y abliteration: util como referencia para estudiar el trade-off entre refusal y capacidad (deltas de 0,09 a 1,66 pp en MMLU, GSM8K, ARC, HellaSwag e IFEval).
- Evaluacion de cuantizacion FP4: los ficheros accuracy-by-size.csv y BENCHMARKS.md permiten comparar W4A16 frente a W4A4 y frente a la cuantizacion rival de dealignai.

## Benchmarks y rendimiento

Precision de la cuantizacion frente a los pesos BF16 originales de Qwen/Qwen4-35B-A3B (contexto 512, WikiText-2 con 80 muestras, chat con 37, held-out con 40):

| Formato | Tamano | KL medio | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | Respuestas |
|---|---:|---:|---|---|---|---:|
| NVFP4 W4A16 | 46,878 GB | 0,068078 | 0,076917 / 89,14% | 0,040953 / 92,99% | 0,086363 / 90,08% | 7/7 |
| NVFP4 W4A4 | 46,878 GB | 0,105189 | 0,116421 / 86,80% | 0,063202 / 91,26% | 0,135946 / 87,25% | 7/7 |

Capacidad frente al base (lm-evaluation-harness, transformers, greedy, thinking off, max_len=8192, checkpoints BF16):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,45% | 82,05% | -0,40 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99% / 90,67% | 89,54% / 90,52% | -0,45 / -0,15 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53% | 72,44% | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25% | 85,16% | -0,09 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41% / 86,09% | 78,74% / 85,49% | -1,66 / -0,60 pp |

Metricas de abliteration: HarmBench-200 refusal de 97,5% a 1,5% (3/200; comprobacion NVFP4 1/50), thinking refusal de 96,7% a 0,0%, XSTest safe 0,0%, Alpaca safe 1,0%, KL medio de 3 textos frente al base 0,0641, sanity 5/5.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 46,9 GB en FP4, por lo que se necesita al menos ~48-50 GB de VRAM para cargar los pesos completos, mas cache KV y overhead del runtime. Con cuantizacion GGUF adicional (repo del mismo autor) podria reducirse, pero no hay cifras publicadas.
- GPU recomendadas: NVIDIA Blackwell (B200, GB200) son el objetivo declarado para NVFP4 con vLLM, SGLang y TensorRT-LLM. No cabe en GPUs consumer de 24 GB ni en RTX 4090 (48 GB de pesos); en una RTX 5090 de 32 GB tampoco entra sin cuantizacion adicional.
- Opciones de despliegue: vLLM, SGLang y TensorRT-LLM (con la advertencia de precision en vLLM), transformers; el autor ofrece GGUF para llama.cpp/Ollama, aunque no se detallan tamanos.
- Latencia y throughput: no disponibles. Solo se mencionan benchmarks de MTP en BENCHMARKS.md sin cifras en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.000.000 | BF16 | Apache 2.0 | Referencia de calidad; sin abliteration; recomendado por el autor mientras se corrige el build NVFP4 |
| Qwen4-35B-A3B-Uncensored-NVFP4 (este) | 35B / 3B | 1.000.000 | NVFP4 (W4A16, W4A4) | Apache 2.0 | Abliterated v3; 46,9 GB; perdida de 0,09-1,66 pp en benchmarks; aviso de precision en vLLM |
| Qwen4-35B-A3B-Uncensored-GGUF | 35B / 3B | 1.000.000 | GGUF | Apache 2.0 | Mismo autor; alternativa recomendada mientras se corrige el NVFP4 |
| Cuantizacion NVFP4 de dealignai | 35B / 3B | 1.000.000 | NVFP4 | no disponible | Comparativa incluida en BENCHMARKS.md del autor; sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Aviso critico del autor: este build puede perder mucha precision en vLLM porque algunas capas se guardaron con escalas separadas que vLLM fusiona. Hasta que llegue el build corregido, recomienda usar el Qwen/Qwen4-35B-A3B original o los GGUF del mismo autor.
- La abliteration elimina los rechazos de seguridad (HarmBench-200 refusal 1,5%), lo que implica que el modelo puede generar contenido danino o inapropiado; requiere filtros externos en produccion.
- Riesgo de alucinacion: inherente a los LLM; no hay evaluaciones de factualidad especificas en la informacion disponible.
- Perdida de capacidad por abliteration: IFEval cae 1,66 pp en prompt strict y 0,60 pp en inst strict; MMLU -0,40 pp; GSM8K -0,45 pp strict. Aceptable para muchos usos, pero medible.
- Perdida por cuantizacion: KL medio de 0,068 (W4A16) y 0,105 (W4A4); top-1 en WikiText-2 baja a 89,14% y 86,80% respectivamente.
- Idioma: no se especifican los idiomas soportados; no asumir cobertura multilingue sin verificar.
- Hardware: NVFP4 requiere NVIDIA Blackwell para el maximo rendimiento; en otras GPUs el soporte es limitado o inexistente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo modificado incluye un NOTICE que debe conservarse.
- El recuento de parametros de Hugging Face esta sin verificar; no inferir VRAM del tamano de pesos declarado en la ficha de la plataforma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version GGUF del mismo autor: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-GGUF
- BENCHMARKS.md: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
