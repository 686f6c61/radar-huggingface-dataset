# IteraCompute/IteraCoder-2B-v2-GGUF

## Resumen

IteraCoder-2B-v2-GGUF es la distribucion en formato GGUF del modelo IteraCoder-2B-v2, un modelo de lenguaje de 2.000 millones de parametros especializado en generacion de codigo, uso de herramientas y flujos de agente, desarrollado por IteraCompute sobre el modelo base Qwen/Qwen3.5-2B. La version GGUF esta pensada para ejecucion local en hardware modesto: el archivo Q4_K_M ocupa 1,23 GiB y cabe en portatiles de 8 GB de RAM o GPU de 2 a 4 GB, con soporte directo para Ollama, LM Studio y llama.cpp.

El modelo se ofrece en tres cuantizaciones (Q4_K_M, Q6_K y Q8_0) con hashes SHA-256 verificados, y la model card destaca una mejora de 8,33 puntos porcentuales en Pass@1 global frente al modelo base Qwen3.5-2B en su evaluacion determinista de 36 tareas, ademas de una reduccion del 71,96 % en tokens de razonamiento (etiquetas think) y una latencia 2,35 veces menor. Su licencia Apache 2.0 y su tamano lo convierten en una opcion relevante para agentes de codigo embebidos en entornos locales o edge con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-2B (detalles de capas y atencion no disponibles) |
| Parametros totales | 1.942.653.248 (~2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (segun ejemplo de llama-server con --ctx-size 32768) |
| Tipos de cuantizacion | GGUF Q4_K_M (1,232 GiB), Q6_K (1,496 GiB), Q8_0 (1,934 GiB) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

IteraCoder-2B-v2 parte de Qwen/Qwen3.5-2B como modelo base y aplica un pipeline de ajuste que, segun las etiquetas de la model card, incluye rslora, ORPO (optimizacion por preferencias sin recompensa explicita) y RLVR (refuerzo con recompensas verificables). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni la arquitectura interna exacta (numero de capas, dimensiones, tipo de atencion).

La innovacion principal documentada es la optimizacion del modo de razonamiento: frente al modelo base, el modelo reduce drasticamente los tokens dedicados a etiquetas think (de 508,9 a 142,7 de media en las 36 tareas, un -71,96 %) y mejora la tasa de cierre limpio de esas etiquetas del 52,78 % al 94,44 %. Esto se traduce en una latencia media de 10,86 s frente a 25,56 s del base en BF16, es decir, 2,35 veces mas rapido. La version GGUF es una cuantizacion de la version BF16 fusionada (IteraCompute/IteraCoder-2B-v2) realizada por IteraCompute.

## Capacidades

- Generacion de codigo en Python y tareas de tipo SWE (software engineering).
- Razonamiento algoritmico y matematico de sistemas (mejora de +25 pp sobre el base en la categoria Algorithmic/Systems Math).
- Uso estructurado de herramientas (structured tool-use) con soporte de function calling.
- Flujos de agente y razonamiento multi-paso, con modo de razonamiento controlado (etiquetas think) optimizado para baja latencia.
- Capacidad conversacional multi-turno (pipeline text-generation, tag conversational).
- Soporte multilingue limitado a ingles y chino.
- Ejecucion local en entornos sin GPU dedicada mediante cuantizacion GGUF.

## Casos de uso

- Agente de codigo en portatil: con el archivo Q4_K_M de 1,23 GiB se puede ejecutar un asistente de codigo local en cualquier portatil de 8 GB o Mac sin GPU dedicada, usando Ollama o LM Studio, ideal para desarrollo offline o en entornos con restricciones de privacidad.
- Autocompletado y generacion de funciones en IDE: el modelo puede integrarse como backend local de extensiones de editor mediante llama-server con API compatible con OpenAI, ofreciendo baja latencia (10,86 s de media en BF16 en la evaluacion del autor) para sugerencias de codigo.
- Automatizacion de tareas con tool calling: gracias a su rendimiento en structured tool-use (91,67 % en la evaluacion del autor), es adecuado para pipelines que requieren que el modelo invoque funciones o APIs de forma estructurada, como consultas a bases de datos o ejecucion de comandos.
- Prototipado de agentes multi-paso en entornos edge: su contexto de 32.768 tokens y su modo de razonamiento compacto permiten construir agentes que encadenan varios pasos sin agotar el presupuesto de tokens ni la memoria.
- Servicio de inferencia en GPU de gama baja: con Q6_K (1,50 GiB) o Q8_0 (1,93 GiB) cabe en GPU de 4 a 6 GB, lo que permite desplegar un endpoint local de generacion de codigo en tarjetas como RTX 3050 o T4 para equipos pequenos.
- Evaluacion e investigacion de tecnicas de ajuste: al estar disponible la version BF16, FP8 y GGUF con licencia Apache 2.0, sirve como base para experimentos de fine-tuning, comparativas de cuantizacion o estudio de tecnicas como ORPO y RLVR en modelos de 2B.

## Benchmarks y rendimiento

Datos de la evaluacion determinista del autor (IteraCoder-36-Deterministic-Eval-v1, BF16 fusionado, do_sample=False, max_new_tokens=768):

| Metrica | Base Qwen3.5-2B | IteraCoder-2B-v2 | Delta |
|---|---|---|---|
| Overall Pass@1 (36 tareas) | 38,89 % | 47,22 % | +8,33 pp |
| Executable Python / SWE (12 tareas) | 25,00 % | 25,00 % | +0,00 pp |
| Algorithmic / Systems Math (12 tareas) | 0,00 % | 25,00 % | +25,00 pp |
| Structured Tool-Use (12 tareas) | 91,67 % | 91,67 % | +0,00 pp |
| Fast-Tier Accuracy (14 tareas) | 57,14 % | 78,57 % | +21,43 pp |
| Deep-Tier Accuracy (22 tareas) | 27,27 % | 27,27 % | +0,00 pp |
| Tasa de cierre limpio de etiquetas think | 52,78 % | 94,44 % | +41,66 pp |
| Tokens think medios (Fast-Tier) | 387,5 | 80,1 | -79,32 % |
| Tokens think medios (Deep-Tier) | 586,2 | 182,5 | -68,87 % |
| Tokens think medios (36 tareas) | 508,9 | 142,7 | -71,96 % |
| Latencia media (BF16 fusionado) | 25,56 s | 10,86 s | 2,35x mas rapido |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores corresponden a la evaluacion propia del autor y no son directamente comparables con suites publicas.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,23 GiB con Q4_K_M, ~1,50 GiB con Q6_K y ~1,93 GiB con Q8_0 (mas overhead de contexto KV cache).
- GPU recomendadas: cualquier GPU de 2 a 4 GB para Q4_K_M; GPU de 4 GB para Q6_K; GPU de 4 a 6 GB para Q8_0. La version BF16 de referencia requiere 1x 8 GB (RTX 4060 o T4).
- Cabe en GPU consumer: si, en tarjetas de gama de entrada (2-4 GB) y en cualquier portatil de 8 GB o Mac con 8-16 GB de RAM unificada.
- Opciones de despliegue: Ollama (`ollama run hf.co/IteraCompute/IteraCoder-2B-v2-GGUF:Q4_K_M`), LM Studio, llama.cpp / llama-server con API compatible con OpenAI, y vLLM o SGLang para las versiones BF16 y FP8.
- Latencia y throughput estimados: latencia media de 10,86 s en BF16 fusionado segun la evaluacion del autor; no se proporcionan cifras de throughput (tokens/s) en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-2B-v2-GGUF | ~2B | 32.768 tokens | Pass@1 47,22 % (eval propia del autor) | Apache 2.0 | Hugging Face, Ollama, LM Studio |
| Qwen3.5-2B (base) | ~2B | no disponible | Pass@1 38,89 % (misma eval) | no disponible en la informacion | Hugging Face |
| IteraCoder-2B-v2 (BF16) | ~2B | 32.768 tokens | Referencia de maxima precision | Apache 2.0 | Hugging Face, vLLM, SGLang |
| IteraCoder-2B-v2-FP8 | ~2B | 32.768 tokens | 2,96 GiB, 31,55 dB SQNR | Apache 2.0 | Hugging Face, vLLM, SGLang |

No se dispone de datos de otros modelos de codigo de tamano similar (por ejemplo, alternativas de 1-3B) en la informacion proporcionada, por lo que la comparativa se limita a la propia familia IteraCoder y a su modelo base Qwen3.5-2B.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de Qwen3.5-2B hereda los sesgos del modelo base y de sus datos de entrenamiento.
- Riesgo de alucinacion: presente como en cualquier modelo de 2B; en tareas de codigo puede generar APIs o funciones inexistentes, especialmente en el nivel "Deep-Tier" donde la precision se mantiene en 27,27 %.
- Limitaciones de contexto e idioma: solo ingles y chino; el contexto maximo documentado es de 32.768 tokens y no se garantiza su calidad en todos los casos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-2B, cuya licencia no se detalla en la informacion disponible.
- Caveats para produccion: los benchmarks son una evaluacion propia del autor (36 tareas deterministas) y no equivalen a suites estandar; el modelo no mejora al base en tareas SWE ejecutables (25 % en ambos), por lo que su ventaja se concentra en matematicas algoritmicas, precision en tareas rapidas y eficiencia de razonamiento. El numero de descargas (14) y likes (0) indica que es un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/IteraCompute/IteraCoder-2B-v2-GGUF
- Version BF16: https://huggingface.co/IteraCompute/IteraCoder-2B-v2
- Version FP8: https://huggingface.co/IteraCompute/IteraCoder-2B-v2-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Coleccion IteraCoder Family: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Web del autor: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Archivo de evaluacion: https://huggingface.co/IteraCompute/IteraCoder-2B-v2-GGUF/blob/main/eval_comparison.json
- Sumas SHA-256: https://huggingface.co/IteraCompute/IteraCoder-2B-v2-GGUF/blob/main/SHA256SUMS
