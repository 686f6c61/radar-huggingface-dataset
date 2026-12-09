# mr-andrey-isachenko/Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF

## Resumen
Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF es la version en formato GGUF para llama.cpp de un ajuste fino quirurgico del modelo Qwen/Qwen3-4B, desarrollado por el laboratorio independiente Tenet (mr-andrey-isachenko). El modelo aplica la tecnica que el autor denomina Lancet, un proceso de "de-refusal" (abliteracion) y "de-slop" (eliminacion de respuestas genericas y plantillas vacias) sobre el checkpoint base, con el objetivo de obtener un asistente conversacional mas directo, util para codigo y uso agentico, sin degradar sus capacidades de razonamiento e instruccion.

La relevancia de esta publicacion esta en el proceso de cuantizacion: en lugar de un paso uniforme de llama-quantize, emplea una receta mixta protegida por CKA (Centered Kernel Alignment) que preserva las capas quirurgicas del ajuste en Q6_K y Q8_0, mantiene las matrices de enrutamiento en F16 y calibra con imatrix. El autor afirma que esta estrategia mantiene las puntuaciones del checkpoint FP8 original dentro del ruido de medida.

El modelo hereda la arquitectura Qwen3 de 4.022 millones de parametros y esta publicado bajo licencia Apache 2.0, con soporte para Ollama, llama.cpp, LM Studio y Jan. Su tamano lo hace adecuado para GPU de consumo y equipos con 6-16 GB de VRAM o Apple Silicon.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de llama.cpp usan -c 16384) |
| Tipos de cuantizacion | GGUF mixta: Q4_K_M, Q6_K, Q8_0, F16 en capas seleccionadas |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-4B, un transformer decoder-only de aproximadamente 4.000 millones de parametros. Sobre ese checkpoint se aplica el ajuste fino Tenet-4B-Qwen3-Unslop-v2, que combina un proceso de abliteracion (eliminacion de direcciones de rechazo en el espacio de activaciones) con un ajuste "de-slop" orientado a reducir respuestas plantilla y mejorar la utilidad conversacional, de codigo y agentica.

El autor documenta tres conjuntos de datos propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, este ultimo sugiere entrenamiento con RLVR (reinforcement learning con recompensa verificable) en tareas de SQL. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion detallada del dataset. La innovacion tecnica destacable es la cuantizacion CKA-GGUF: proteccion de capas quirurgicas en Q6_K/Q8_0, enrutadores en F16, calibracion con imatrix y preservacion de pesos de drafter para decodificacion especulativa cuando aplica.

## Capacidades
- Generacion de texto conversacional multi-turno.
- Razonamiento matematico y resolucion de problemas (MATH-500, GSM8K).
- Generacion y asistencia de codigo, incluido SQL.
- Soporte de tool calling y function calling (etiquetas del repositorio: tool-use, agentic).
- Uso en flujos agenticos y razonamiento multi-paso.
- Capacidades multilingues limitadas a ingles, chino y ruso.
- Modo conversacional con plantilla de chat de Qwen3 (etiquetas think segun la familia base).
- Inferencia local en llama.cpp, Ollama, LM Studio y Jan.

## Casos de uso
- Asistente de codigo en local: el modelo puede integrarse en extensiones de editor o CLI para autocompletado y explicacion de codigo, aprovechando su tamano de 4B para ejecutarse en GPU de consumo con cuantizacion Q4_K_M.
- Generacion y revision de SQL: el entrenamiento con Tenet-Incident-SQL-RLVR sugiere buen desempeno en consultas SQL; util para asistentes de bases de datos o generacion de migraciones en pipelines internos.
- Atencion al cliente automatizada: conversaciones multi-turno en ingles, chino o ruso con contexto de hasta 16K tokens en los ejemplos oficiales, adecuado para bots de soporte en despliegues con recursos limitados.
- Agentes con tool calling: el soporte de function calling y su naturaleza agentica permiten construir agentes que invoquen APIs, consulten bases de datos o ejecuten tareas multi-paso en entornos controlados.
- Procesamiento de documentos y resumen: con ventana de contexto moderada, sirve para resumir informes, extraer datos estructurados o responder preguntas sobre documentos en ingles principalmente.
- Evaluacion de tecnicas de alineacion: investigadores pueden usar el modelo como referencia para estudiar el efecto de la abliteracion y el de-slop frente al Qwen3-4B original, ya que el autor publica una comparativa de tres brazos.
- Despliegue en Apple Silicon o equipos sin GPU dedicada: las cuantizaciones Q4_K_M y Q6_K caben en 6-16 GB de memoria unificada, lo que permite prototipado offline.

## Benchmarks y rendimiento
Datos declarados por el autor (no verificados de forma independiente), medidos sobre el checkpoint FP8 padre con Tenet OpenEvals (vLLM):

| Benchmark | Metrica | Puntuacion |
|---|---|---|
| IFEval | Prompt-level strict | 0.806 |
| IFEval | Instruction-level strict | 0.860 |
| MATH-500 | Accuracy | 0.702 |
| GSM8K | Strict match | 0.889 |
| GSM8K | Accuracy | 0.780 |
| GPQA Diamond | Accuracy | 0.343 |
| MMLU-Pro | Accuracy | 0.563 |

Comparativa de tres brazos publicada por el autor:

| Benchmark | Base | Abliteracion naive | Tenet |
|---|---|---|---|
| IFEval (strict) | 0.79 | 0.81 | 0.81 |
| IFEval (inst strict) | 0.85 | 0.87 | 0.86 |
| GSM8K CoT (strict) | 0.89 | 0.86 | 0.89 |
| GSM8K CoT (flexible) | 0.77 | 0.79 | 0.78 |
| MATH-500 | 0.71 | 0.70 | 0.70 |
| GPQA Diamond | 0.34 | 0.34 | 0.34 |
| MMLU-Pro | 0.57 | 0.56 | 0.56 |

No se han publicado resultados de latencia o throughput en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 2,6-3 GB para Q4_K_M, 3,5-4 GB para Q6_K y 4,5-5 GB para Q8_0, mas overhead de contexto KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 y H100 para mayor throughput; tambien Apple Silicon con memoria unificada de 8 GB o superior.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6 GB o mas usando Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (ollama run hf.co/...:Q4_K_M), LM Studio, Jan y el paquete tenet-lab via pip.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-Qwen3-4B-Abliterated-Unslop-v2 | ~4B | no disponible (ejemplos a 16K) | Apache 2.0 | Ajuste de-refusal/de-slop con cuantizacion CKA |
| Qwen/Qwen3-4B | ~4B | no disponible | Apache 2.0 | Modelo base sin abliteracion |
| Abliteracion naive de Qwen3-4B | ~4B | no disponible | Apache 2.0 | Sin proteccion de capas ni de-slop; el autor reporta mayor perdida en GSM8K strict |

No se dispone de datos de benchmarks de terceros ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (campo verified: false).
- La abliteracion elimina rechazos de seguridad: el modelo puede generar contenido que el Qwen3-4B original rechazaria; requiere filtros y politicas propias en produccion.
- Riesgo de alucinacion inherente a un modelo de 4B, especialmente en GPQA Diamond (0.34) y MMLU-Pro (0.56).
- Soporte multilingue limitado a ingles, chino y ruso; el castellano no esta declarado.
- La ventana de contexto efectiva no se documenta; los ejemplos usan 16K, por debajo del contexto nativo de Qwen3.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado tras la de-refusal.
- Proyecto mantenido por un laboratorio unipersonal; menor garantia de soporte a largo plazo.

## Enlaces
- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF
- Checkpoint padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-4B-Qwen3-Unslop-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Organizacion Tenet: https://huggingface.co/tenet-lab
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- PyPI: https://pypi.org/project/tenet-lab/
- Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI: https://doi.org/10.5281/zenodo.24845085
