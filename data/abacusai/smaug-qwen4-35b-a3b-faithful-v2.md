# abacusai/Smaug-Qwen4-35B-A3B-Faithful-v2

## Resumen

Smaug-Qwen4-35B-A3B-Faithful-v2 es un ajuste del modelo Qwen/Qwen4-35B-A3B publicado por Abacus.AI, orientado específicamente a la generación de resúmenes fieles al documento fuente. Su particularidad es que no se trata de un fine-tuning tradicional ni de un adaptador: el autor aplica una técnica propia denominada DIAL (Dynamic Inference-Time Activation Levels), un fichero de niveles de activación de 21 MB que modula el comportamiento del modelo y que aquí ya está fusionado en los pesos, por lo que se usa exactamente igual que el modelo base.

El modelo resuelve un problema concreto y medible: la tasa de alucinación en tareas de resumen. Según la model card, la tasa HHEM-2.1-Open de Vectara baja del 5,49 % al 1,39 % sin que el modelo se limite a copiar el texto fuente (la proporción de secuencias de cinco palabras copiadas pasa del 19,9 % al 21,2 %). La arquitectura es un transformer MoE de Qwen4 con 35B de parámetros totales y 3B activos, lo que permite ejecutarlo con requisitos de memoria moderados para su tamaño.

Es relevante ahora porque demuestra que se pueden corregir fallos de fidelidad en modelos de razonamiento sin degradar capacidades generales (MMLU-Pro pasa de 81,0 a 81,8; IFEval de 79,5 a 82,3; TriviaQA de 74,7 a 74,2) y sin necesidad de reentrenar. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, tag `qwen4_moe`) |
| Parametros totales | 56.823.261.843 (metadatos del Hub); la model card indica 35B |
| Parametros activos | 3B (según la model card) |
| Longitud de contexto | No disponible de forma explícita; la model card menciona configuraciones de 32K en los ejemplos de GGUF |
| Tipos de cuantizacion | bf16, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (113,7 GB en bf16); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35B de parámetros totales y 3B activos por token. Sobre esa base, Abacus.AI aplica DIAL (Dynamic Inference-Time Activation Levels), un mecanismo que introduce un fichero de niveles de activación de 21 MB y modifica el comportamiento del modelo en inferencia sin necesidad de fine-tuning, adaptador ni system prompt. En esta versión el DIAL ya está fusionado en los pesos mediante el script `dial/merge_dial.py` con fuerza 1.0.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card indica que el modelo base "piensa" por defecto (modo thinking) y que este ajuste solo se ha medido con el modo thinking desactivado, por lo que se recomienda desactivarlo en producción mediante `enable_thinking: False`. El tokenizador es código personalizado y requiere `--trust-remote-code`.

## Capacidades

- Generación de texto y resumen extractivo y abstractivo con alta fidelidad al documento fuente.
- Reducción de alucinaciones: la tasa HHEM-2.1-Open baja del 5,49 % al 1,39 %.
- Escritura con palabras propias: mantiene un 21,2 % de secuencias de cinco palabras copiadas, frente al 19,9 % del base.
- Cobertura completa: tasa de respuesta del 100 % (frente al 99,5 % del base).
- Capacidades generales preservadas: MMLU-Pro 81,8, IFEval 82,3, TriviaQA 74,2.
- Modo thinking del modelo base (desactivado en las mediciones; se recomienda desactivarlo).
- Capacidad multimodal aparente: el repo GGUF incluye un proyector `mmproj` F16, lo que sugiere soporte de visión en la familia base, aunque la model card no lo detalla.
- Decodificación especulativa mediante ficheros MTP (Multi-Token Prediction) en el repo GGUF.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Resumen de documentación técnica y contractual: el modelo genera resúmenes que no inventan cifras, nombres ni causas, lo que lo hace adecuado para contratos, informes financieros y documentación regulatoria donde una alucinación tiene coste legal.
- Resumen de historiales de atención al cliente: con 32K de contexto en las configuraciones GGUF, puede condensar conversaciones multi-turno largas manteniendo las referencias al cliente y a las incidencias sin añadir hechos externos.
- Pipeline de resumen de noticias o informes internos: la tasa de error real medida por jueces independientes baja del 29,8 % al 11,0 % y del 14,3 % al 6,1 %, lo que reduce la revisión humana necesaria en volúmenes altos.
- Generación de actas y resúmenes de reuniones transcritas: el modelo cubre más contenido del fuente (tasa de respuesta del 100 %) y escribe con palabras propias, evitando copiar literalmente fragmentos confidenciales.
- Resumen de historiales clínicos o legales en entornos con requisitos de trazabilidad: al no introducir hechos externos, facilita la auditoría de cada afirmación contra el documento original.
- Evaluación comparativa de modelos de resumen: el repo incluye el modelo base sin modificar en los mismos niveles de cuantización (`abacusai/Qwen4-35B-A3B-GGUF`), lo que permite montar experimentos A/B controlados.
- Despliegue en servidor con vLLM y API compatible con OpenAI: la model card proporciona el comando Docker y el cliente Python listos para producción.
- Ejecución local con llama.cpp, Ollama o LM Studio usando los GGUF IQ4_XS (19,5 GiB de VRAM a 32K de contexto) o Q4_K_M (21,8 GiB).

## Benchmarks y rendimiento

Evaluación sobre los 1.006 documentos públicos de Vectara con su prompt actual, decodificación greedy y thinking desactivado.

| Metrica | Modelo base | Con DIAL | Cambio |
|---|---:|---:|---:|
| Tasa de alucinación HHEM-2.1-Open (menor es mejor) | 5,49 % | 1,39 % | −4,30 puntos |
| Resúmenes con error real, juez 1 (menor es mejor) | 29,8 % | 11,0 % | −18,8 puntos |
| Resúmenes con error real, juez 2 (menor es mejor) | 14,3 % | 6,1 % | −8,3 puntos |
| Afirmaciones no soportadas por 100 palabras, juez 1 | 0,74 | 0,21 | −72 % |
| Secuencias de cinco palabras copiadas del fuente | 19,9 % | 21,2 % | +1,3 puntos |
| Tasa de respuesta | 99,5 % | 100 % | +0,5 puntos |

| Capacidad general | Modelo base | Con DIAL |
|---|---:|---:|
| MMLU-Pro | 81,0 | 81,8 |
| IFEval | 79,5 | 82,3 |
| TriviaQA | 74,7 | 74,2 |

Prueba de generalización fuera del benchmark: sobre 300 diálogos e informes externos, los errores reales bajan del 38,7 % al 18,0 % y del 9,7 % al 4,0 % según el juez.

## Requisitos de hardware

- Pesos en bf16: 113,7 GB, por lo que la inferencia en precisión completa requiere al menos dos GPU de 80 GB (A100/H100) o una H200/B200.
- GGUF IQ4_XS: 31,02 GB de fichero y 19,5 GiB de VRAM a 32K de contexto; cabe en una RTX 4090 de 24 GB con margen ajustado.
- GGUF Q4_K_M: 36,01 GB de fichero y 21,8 GiB de VRAM a 32K; también cabe en una RTX 4090 de 24 GB.
- GGUF Q5_K_M: 25,0 GiB de VRAM a 32K; requiere RTX 4090 o superior.
- GGUF Q6_K: 28,5 GiB de VRAM a 32K; requiere GPU de 32 GB o más (A6000, A100 40 GB).
- GGUF Q8_0: 36,2 GiB de VRAM a 32K; requiere A100 40 GB o H100.
- Ficheros adicionales: `imatrix.gguf` (0,39 GB), proyector `mmproj` F16 (0,90 GB) y drafts MTP Q4_K_M (1,29 GB) y Q8_0 (2,02 GB) para decodificación especulativa.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`), llama.cpp (`llama-server -hf ... --jinja`), Ollama, LM Studio.
- Requisito obligatorio: `--trust-remote-code` por el tokenizador personalizado.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-Faithful-v2 | 35B (3B activos) | 32K en ejemplos GGUF | HHEM 1,39 %; MMLU-Pro 81,8 | Apache 2.0 | HF (safetensors + GGUF) |
| Smaug-Qwen4-35B-A3B-Faithful (v1) | 35B (3B activos) | no disponible | Según la model card, la tasa de error más baja y más cercana al texto fuente | Apache 2.0 | HF |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | HHEM 5,49 %; MMLU-Pro 81,0 | Apache 2.0 | HF |

La versión v2 se diferencia de la v1 en que escribe con palabras propias y cubre más contenido del fuente, mientras que la v1 prioriza la mínima tasa de error y la cercanía al texto original. Frente al base, la mejora en fidelidad es de 4,30 puntos en HHEM sin pérdida medible en capacidades generales.

## Limitaciones y advertencias

- Solo se ha evaluado con el modo thinking desactivado; el comportamiento con thinking activado no está medido y puede diferir.
- El tokenizador es código personalizado: es obligatorio `--trust-remote-code`, lo que implica ejecutar código del repositorio y conviene revisarlo antes de desplegar.
- Los datos de benchmarks proceden del propio autor del modelo; no hay evaluación independiente publicada en la información disponible.
- El ajuste está orientado a resumen fiel: no hay evidencia de que mejore otras tareas como código, matemáticas o tool calling, y el rendimiento en esas áreas sería el del modelo base.
- Idiomas soportados no disponibles: la fidelidad medida se limita al conjunto de Vectara, mayoritariamente en inglés.
- Riesgo residual de alucinación del 1,39 % según HHEM: no es cero, por lo que en dominios críticos sigue siendo recomendable revisión humana.
- Los 56.823.261.843 parámetros de los metadatos del Hub no coinciden con los 35B que indica la model card; conviene verificar el tamaño real antes de dimensionar hardware.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero debe conservarse el aviso de licencia y la atribución.
- El repo pesa 113,7 GB en bf16; el despliegue en precisión completa exige infraestructura multi-GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Faithful-v2
- Versión GGUF: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Faithful-v2-GGUF
- Modelo base sin modificar en GGUF: https://huggingface.co/abacusai/Qwen4-35B-A3B-GGUF
- Versión v1: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Faithful
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Página del autor: https://abacus.ai
- Perfil del autor en Hugging Face: https://huggingface.co/abacusai
