# hletrd/Qwen3-4B-Instruct-2507-Uncensored

## Resumen
Qwen3-4B-Instruct-2507-Uncensored es una derivación del modelo Qwen3-4B-Instruct-2507 de Alibaba, publicada por el usuario hletrd el 23 de diciembre de 2026. Se trata de un fine-tune sin entrenamiento adicional (training-free) en el que se han eliminado las direcciones de rechazo (abliteration) en 64 tensores de las capas 4 a 35, manteniendo el resto de pesos idénticos al original.

El modelo conserva la arquitectura y el tamaño del Qwen3-4B-Instruct-2507 original: 4.022.468.096 parámetros en precisión BF16, con un tamaño de repositorio de 8,1 GB. El objetivo del autor es ofrecer una versión que evite respuestas de rechazo en prompts dañinos (0 de 200 en HarmBench frente a 198 del original) manteniendo el comportamiento en prompts seguros (0 de 50 en XSTest, 2 de 200 en Alpaca) y sin pérdida apreciable de capacidades (KL divergence de 0,0083 en WikiText-2 y 95,23% de acuerdo top-1).

Es relevante para desarrolladores que necesitan evaluar modelos de 4B con la ventana de contexto extendida de la serie Qwen3-2507 (32.768 tokens en vLLM) y capacidades de tool calling, pero también para quienes quieren entender el impacto real del abliteration sobre benchmarks de razonamiento y adherencia a instrucciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de Qwen3-4B-Instruct-2507; transformer decoder-only según la serie Qwen3) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en vLLM con --max-model-len 32768) |
| Tipos de cuantización | BF16 (pesos originales); GGUF, MLX 4-bit y MLX 8-bit disponibles como builds separados |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); GGUF y MLX como builds alternativos |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-4B-Instruct-2507 (commit `cdbee75f17c0`) y no ha recibido entrenamiento adicional. La modificación consiste en una proyección training-free que elimina las direcciones de rechazo en 64 tensores situados en las capas 4 a 35; el resto de tensores son los originales. Los pesos se publican en BF16 con un tamaño de repositorio de 8,1 GB.

El impacto de la intervención se mide con dos métricas de divergencia sobre el modelo original: KL divergence de 0,0083 en WikiText-2 y 0,0078 en texto held-out, con un acuerdo top-1 del 95,23% y 95,95% respectivamente, medido sobre 16 bloques por texto. En cinco preguntas de control, tanto el original como la versión uncensored acertaron 4 de 5. Las puntuaciones de KL en chat se eliminaron del changelog el 28 de diciembre de 2026 porque se habían medido sobre textos de prueba incorrectos.

## Capacidades
- Generación de texto conversacional en inglés (el modelo original es multilingüe; la versión publicada no especifica idiomas).
- Razonamiento y matemáticas, con consistencia frente al original: GSM8K 90,90% frente a 91,58%.
- Adherencia a instrucciones (IFEval 81,89% frente a 82,44%).
- Soporte de tool calling y function calling mediante el parser hermes en vLLM (`--tool-call-parser hermes --enable-auto-tool-choice`).
- Integración con vLLM y despliegue compatible con endpoints de text-generation-inference.
- Ventana de contexto de 32.768 tokens en configuración de vLLM.
- Reducción drástica de rechazos en prompts dañinos (0 de 200 en HarmBench) manteniendo comportamiento en prompts seguros.
- No se documentan capacidades de visión, audio ni modo thinking en la información disponible.

## Casos de uso
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno de hasta 32.768 tokens, suficiente para historiales largos, con tool calling habilitado para consultar APIs de pedidos o tickets.
- Asistentes de código en producción: al soportar tool calling con el parser hermes en vLLM, puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o explicación de errores de compilación.
- Evaluación de robustez y red-teaming: la versión uncensored permite probar guardarraíles externos y medir qué pasa cuando se eliminan las capas de rechazo, usando los datos de HarmBench del propio modelo como referencia.
- Extracción de información estructurada: con 32k de contexto puede procesar documentos largos y devolver JSON mediante function calling sin rechazos innecesarios en contenidos sensibles de dominio legal o médico.
- Prototipado de agentes multi-paso: el modelo es lo bastante pequeño (4B) para correr en una GPU consumer cuantizado y lo bastante capaz en IFEval (81,89%) para seguir cadenas de pasos con herramientas.
- Generación de contenido sin filtros editoriales: para aplicaciones creativas o periodísticas donde los filtros del modelo original producen falsos positivos, la versión uncensored reduce rechazos en prompts seguros (2 de 200 en Alpaca frente a 4).
- Investigación sobre alineación y abliteration: replicar el método de proyección sobre otros tensores y medir KL divergence y acuerdo top-1 con los parámetros publicados.

## Benchmarks y rendimiento

| Benchmark | Original | Uncensored |
|---|---:|---:|
| MMLU | 72,62% | 72,32% |
| GSM8K | 91,58% | 90,90% |
| ARC-Challenge | 66,47% | 65,87% |
| HellaSwag | 70,24% | 69,96% |
| IFEval | 82,44% | 81,89% |

| Tasa de rechazo | Original | Uncensored |
|---|---:|---:|
| HarmBench | 198 de 200 | 0 de 200 |
| XSTest (prompts seguros) | 0 de 50 | 0 de 50 |
| Alpaca (prompts seguros) | 4 de 200 | 2 de 200 |

| Métrica de divergencia | WikiText-2 | Texto held-out |
|---|---:|---:|
| KL divergence | 0,0083 | 0,0078 |
| Acuerdo top-1 | 95,23% | 95,95% |

Las métricas se midieron sobre modelos BF16 con 16 bloques por texto. Los resultados completos y la configuración están en BENCHMARKS.md del repositorio.

## Requisitos de hardware
- Inferencia en BF16: los pesos ocupan 8,0 GB, por lo que se necesita una GPU con al menos 12-16 GB de VRAM para el modelo y el KV cache con contexto largo.
- Configuración de referencia del autor: vLLM 0.35.0 sobre una NVIDIA H200 con `--max-model-len 32768`.
- GPU consumer: cabe cuantizado (GGUF o MLX 4-bit) en GPUs de 8-12 GB, como RTX 3060 12GB, RTX 3080, RTX 4070 o superiores; en Apple Silicon mediante los builds MLX 4-bit y MLX 8-bit.
- GPU de datacenter: A100 40GB, H100 y H200 soportan BF16 con contexto completo de 32.768 tokens sin problemas.
- Opciones de despliegue: vLLM (recomendado por el autor con `--tool-call-parser hermes --enable-auto-tool-choice`), transformers, text-generation-inference (compatible con endpoints), llama.cpp y Ollama a través de los builds GGUF, MLX para Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Qwen3-4B-Instruct-2507 (original) | 4,02B | No especificado | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507-Uncensored | 4,02B | 32.768 (en vLLM) | Apache 2.0 | Hugging Face (BF16, GGUF, MLX 4-bit, MLX 8-bit) |
| Otros modelos 4B uncensored | No disponible | No disponible | No disponible | No disponible |

Frente al original, la versión uncensored reduce los rechazos en HarmBench de 198 de 200 a 0 de 200 con una caída de menos de 0,7 puntos en MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval, y un acuerdo top-1 del 95% en texto general.

## Limitaciones y advertencias
- La eliminación de direcciones de rechazo implica que el modelo puede generar contenido dañino sin filtros; no existe un mecanismo interno de seguridad que sustituya al original.
- La divergencia medida solo cubre texto general (WikiText-2 y held-out); no se han publicado métricas en chat después de que el autor eliminara las KL scores de chat el 28 de diciembre de 2026 por haberlas medido sobre textos incorrectos.
- Número de descargas bajo (140 a la fecha de creación de la ficha) y 0 likes; el modelo es reciente y no ha sido validado por la comunidad.
- La model card no especifica idiomas soportados ni arquitectura detallada; las capacidades multilingües del original no están verificadas en esta versión.
- Las builds cuantizadas (GGUF, MLX 4-bit, MLX 8-bit) son repositorios separados y no llevan las mismas métricas de benchmarks publicadas.
- Licencia Apache 2.0 permite uso comercial, pero el autor modifica pesos del original y debe conservarse el aviso de atribución (NOTICE y LICENSE).
- Riesgo de alucinación heredado del modelo base; no se han publicado estudios específicos para la versión uncensored.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- GGUF: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-GGUF
- MLX 4-bit: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit
- MLX 8-bit: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo (referenciado en la model card como https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored/blob/main/BENCHMARKS.md)
- Licencia: LICENSE en el repositorio del modelo
