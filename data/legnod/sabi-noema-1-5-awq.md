# legnod/sabi-noema-1.5-AWQ

## Resumen

Sabi-Noema-1.5-AWQ es una cuantización W4A16 AWQ del modelo sabicap/sabi-noema-1.5, un modelo de 27B parámetros con arquitectura híbrida de atención y Gated DeltaNet, desarrollado por Aryan Seth, Siddhant Kharbanda y Atmadeep Banerjee y publicado en el repositorio legnod. La cuantización ha sido generada con llm-compressor (AWQModifier + QuantizationModifier, pipeline secuencial) en esquema int4 simétrico por grupos de 128, orientada a servir en vLLM mediante el kernel Marlin.

El interés principal de esta variante es la reducción de huella: pasa de unos 50,2 GB en BF16 a 16,91 GiB en VRAM, lo que permite ejecutar un modelo de 27B en una única GPU de 24 GB o superior (RTX 3090, 4090, A5000, L4, CMP 170HX). La cuantización preserva sin cuantizar el adaptador LoopRes, las proyecciones de compuerta de Gated DeltaNet, la cabeza lm_head y el codificador visual, y mantiene la alineación k % 128 necesaria para Marlin en las 256 capas lineales cuantizadas.

El modelo base está construido sobre Qwen/Qwen3.8-27B y está orientado a cargas agénticas, generación de código y uso de herramientas, con una ventana de contexto configurada en 65.536 tokens en los ejemplos de despliegue. Se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención híbrida, Gated DeltaNet y LoopRes (R=2) |
| Parametros totales | 27B (según la model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (configurado en el ejemplo de vLLM) |
| Tipos de cuantizacion | W4A16 AWQ, int4 simétrico, group_size=128, formato pack-quantized; capas no cuantizadas en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors); repo de 18,6 GB |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que combina atención estándar con Gated DeltaNet (un mecanismo de atención lineal con compuertas de proyección) y un mecanismo LoopRes con R=2, que ejecuta dos pasadas por capa almacenada mediante un adaptador de enrutamiento. Esta segunda pasada requiere el plugin vllm-loopres: vLLM estándar ejecuta cada capa una sola vez y omitiría silenciosamente la segunda pasada de LoopRes si no se instala el plugin y se pasa --loopres-adapter.

La cuantización se realizó con llm-compressor usando AWQModifier y QuantizationModifier en pipeline secuencial, con 256 muestras de calibración mezcladas de tres fuentes: razonamiento (open-thoughts/OpenThoughts-114k), ingeniería de software (SWE-smith) y function calling (bfcl). Las 256 capas lineales cuantizadas despachan a MarlinLinearKernel en vLLM 0.35.0 o superior. Se mantienen sin cuantizar el adaptador loopres_adapter (23 tensores FP32, unos 23 MB), linear_attn.in_proj_a y linear_attn.in_proj_b (compuertas de Gated DeltaNet en BF16), lm_head (BF16) y el codificador visual model.visual.* (BF16/FP32). No se dispone de datos sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso.
- Generación de código en Python, con resultados medidos en HumanEval y MBPP.
- Razonamiento matemático (GSM8K, MATH-500).
- Tool calling y function calling, con parser qwen3_coder y soporte de auto-tool-choice en vLLM.
- Flujos agénticos y uso de herramientas en varios pasos (etiquetas del repo: agentic, tool-use).
- Capacidades visuales: el codificador visual model.visual.* se conserva sin cuantizar, lo que indica soporte de entrada de imagen.
- Seguimiento de instrucciones (IFEval).
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con hasta 65.536 tokens de contexto, suficiente para arrastrar historial de cliente y documentación de producto en una sola ventana.
- Generación de código en producción: con soporte de tool calling y el parser qwen3_coder, puede integrarse en pipelines de CI/CD para revisión de cambios, generación de tests o corrección de errores.
- Agentes autónomos con herramientas: las etiquetas loopres y agentic, junto con el rendimiento de 98,0% en BFCL v3, lo hacen adecuado para agentes que encadenan llamadas a APIs en varios pasos.
- Razonamiento matemático asistido: con 90,0% en GSM8K y 62,0% en MATH-500, es utilizable para resolución de problemas de nivel escolar y preuniversitario en entornos educativos o de análisis.
- Análisis de documentos con imagen: la presencia del codificador visual sin cuantizar permite procesar capturas, diagramas o documentos escaneados junto con texto.
- Despliegue en infraestructura limitada: al ocupar 16,91 GiB en VRAM, puede servirse en una sola RTX 4090 o L4 para prototipos, demos internas o entornos de desarrollo con presupuesto de GPU reducido.
- Evaluación de instrucciones y extracción estructurada: con 96,0% en IFEval, es adecuado para tareas de extracción de campos y transformación de texto con formatos estrictos.

## Benchmarks y rendimiento

Resultados de la prueba de humo publicada por el autor: 400 prompts, 8 suites de 50 prompts cada una, ejecutados en una NVIDIA CMP 170HX con vLLM 0.35.0, MarlinLinearKernel, max-model-len 65536 y concurrencia por lotes.

| Suite (n=50 cada una) | Resultado |
|---|---:|
| BFCL v3 (tool calling) | 98,0% (49/50) |
| IFEval (seguimiento de instrucciones) | 96,0% (48/50) |
| GSM8K (razonamiento matemático) | 90,0% (45/50) |
| ARC-Challenge (ciencia) | 90,0% (45/50) |
| HumanEval (Python Pass@1) | 86,0% (43/50) |
| MBPP Sanitized (Python Pass@1) | 72,0% (36/50) |
| MATH-500 | 62,0% (31/50) |
| MMLU-Pro | 50,0% (25/50) |
| Global (n=400) | 80,5% (322/400) |

El throughput de decodificación por lotes durante la ejecución de 400 prompts promedió 166,4 tok/s. No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 16,91 GiB con la cuantización W4A16 AWQ incluida en este repositorio (frente a unos 50,2 GB en BF16, reducción aproximada del 66%).
- GPU recomendadas: cualquier GPU con 24 GB o más de VRAM, como RTX 3090, RTX 4090, A5000, L4 o CMP 170HX. El autor indica que cabe cómodamente en 24 GB o más.
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090 (24 GB). No cabe en GPUs de 16 GB o menos con esta configuración.
- Opciones de despliegue: vLLM 0.35.0 o superior con --quantization compressed-tensors y el plugin vllm-loopres obligatorio; no se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 166,4 tok/s de decodificación por lotes en CMP 170HX durante la prueba de 400 prompts. No se publican datos de latencia por petición.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base se construye sobre Qwen/Qwen3.8-27B, pero no se han publicado métricas comparativas entre ambos ni frente a otras alternativas de 27B.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sabi-noema-1.5-AWQ | 27B | 65.536 tokens (configurado) | Apache 2.0 | Hugging Face (legnod/sabi-noema-1.5-AWQ) |
| sabicap/sabi-noema-1.5 (base, BF16) | 27B | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (referencia base) | 27B | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Requiere el plugin vllm-loopres y el parámetro --loopres-adapter. Sin ellos, vLLM estándar omite la segunda pasada de LoopRes y el modelo produce resultados degradados de forma silenciosa.
- La cuantización W4A16 introduce pérdida de precisión frente al modelo base en BF16; los benchmarks publicados corresponden a la versión cuantizada y no hay comparación directa con el original.
- Los benchmarks son pruebas de humo con 50 prompts por suite (400 en total), por lo que la incertidumbre estadística es alta y los resultados deben interpretarse como orientativos.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano ni en otros idiomas distintos del inglés.
- MMLU-Pro con 50,0% indica un rendimiento moderado en conocimiento general avanzado, inferior al de las tareas de código y tool calling.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de licencia y atribución correspondientes.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él; la cifra de 16,91 GiB proviene de la model card.
- El modelo tiene muy poca tracción en Hugging Face (0 descargas, 1 like en el momento de la consulta), por lo que el soporte de la comunidad y la validación independiente son limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/legnod/sabi-noema-1.5-AWQ
- Modelo base: https://huggingface.co/sabicap/sabi-noema-1.5
- Modelo de referencia Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de calibración OpenThoughts-114k: https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k
- Dataset de calibración SWE-smith: https://huggingface.co/datasets/SWE-smith
- Dataset de calibración BFCL: https://huggingface.co/datasets/bfcl
