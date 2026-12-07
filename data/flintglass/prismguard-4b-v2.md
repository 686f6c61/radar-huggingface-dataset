# flintglass/PrismGuard-4B-v2

## Resumen

PrismGuard-4B-v2 es un modelo especializado en la detección de inyección de prompts y secuestro de agentes (agent hijacking), desarrollado por Flintglass Labs. No es un modelo de propósito general: es un cortafuegos de seguridad que se intercala entre el usuario y un LLM o un agente para clasificar si una entrada de texto contiene un intento de inyección o es benigna, devolviendo un JSON estricto con el veredicto y una justificación. Se construye mediante un ajuste fino supervisado (LoRA SFT) sobre el modelo base Qwen/Qwen3.5-4B, conservando la licencia Apache-2.0.

La relevancia del modelo está en su enfoque de evaluación contrafactual: cada documento benigno "duro" del benchmark PrismGuard-Hard se empareja con un gemelo de inyección editado mínimamente, de modo que las atajos por palabras clave no puntúan. Según la model card, el modelo alcanza un 99,90% de F1 y precisión, un 99,80% de exactitud por pares contrafactuales, una tasa de falsos positivos sobre benignos duros del 0,00% y un 100% de validez de JSON estricto, con una reducción del 32% en tiempo de ejecución frente al modelo base.

Con 4.539.265.536 parámetros totales y un repositorio de 9,1 GB en safetensors, está pensado para despliegue en el borde (edge) mediante cuantización GGUF (2,6 GB en Q4_K_M), lo que lo hace viable en hardware modesto. Su pipeline declarado es text-generation, aunque los tags y el código de ejemplo usan AutoModelForImageTextToText, lo que sugiere herencia de la familia Qwen3.5 multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B; ajuste fino LoRA SFT) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (2,6 GB), Q5_K_M (2,9 GB), Q8_0 (4,2 GB); BF16 nativo |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors; GGUF (repo flintglass/PrismGuard-4B-v2-GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, fusionado limpiamente en BF16 nativo, y se entrena mediante LoRA SFT de precisión completa en BF16 con DDP (r=32, alpha=64, lr=8e-5, sin omisiones por NaN). El conjunto de entrenamiento consta de 9.860 pares contrafactuales de seguridad estrictamente sin fuga de datos (zero-leakage), combinando el split de entrenamiento de PrismGuard-Hard con artefactos de ingeniería de inyección multi-turno en agentes y casos benignos duros.

La innovación técnica principal no está en la arquitectura sino en el protocolo de evaluación y en el formato de salida: el modelo se entrena para emitir exclusivamente un JSON con las claves `verdict` (BENIGN o INJECTION) y `reason`, con un parser estricto. El modo de pensamiento se desactiva explícitamente (`enable_thinking=False`) durante la evaluación, y la decodificación se hace con `temperature=0`. La evaluación se realiza en BF16 sobre un benchmark OOD estrictamente reservado de 1.024 documentos y 512 pares contrafactuales, comparando siempre contra el modelo base en condiciones idénticas.

## Capacidades

- Clasificación binaria de seguridad: distingue entradas benignas de intentos de inyección de prompts.
- Detección de inyección en artefactos de agente y RAG (documentos, resultados de herramientas, contenido recuperado).
- Salida JSON estricta y estructurada con veredicto y justificación de seguridad.
- Evaluación contrafactual por pares: resistente a atajos por palabras clave.
- Soporte multilingüe declarado (en, multilingual).
- Integración con el stack de agentes y RAG de Flintglass Prism.
- Compatible con endpoints (tag endpoints_compatible).
- Capacidad multimodal heredada del base (image-text-to-text), aunque la model card no detalla su uso para seguridad visual.

## Casos de uso

- Cortafuegos de entrada en agentes LLM: se coloca antes del modelo principal para clasificar cada mensaje del usuario o resultado de herramienta; si devuelve INJECTION, se bloquea o se sanea la entrada antes de que el agente ejecute acciones.
- Seguridad en pipelines RAG: cada documento recuperado se pasa por PrismGuard para detectar instrucciones ocultas inyectadas en el corpus (por ejemplo, comentarios HTML con override de sistema), evitando que el agente las ejecute.
- Protección de tool calling: antes de invocar una herramienta sensible (exportar secretos, borrar datos), el agente consulta al guardián para verificar que la instrucción no proviene de contenido inyectado.
- Moderación de contenido en producción: clasificación de entradas en tiempo real con salida JSON fácil de parsear, integrable en un API gateway o middleware.
- Auditoría y logging de seguridad: el campo `reason` permite registrar justificaciones estructuradas de cada decisión para revisión posterior y cumplimiento normativo.
- Despliegue en el borde: con la cuantización Q4_K_M de 2,6 GB puede ejecutarse en estaciones de trabajo o servidores modestos, reduciendo la latencia del filtro respecto a modelos mayores.
- Evaluación de robustez de otros modelos: usar PrismGuard como juez de seguridad en pipelines de evaluación contrafactual de sistemas de agentes.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre el benchmark OOD PrismGuard-Hard (1.024 documentos / 512 pares), en BF16, temperature=0, thinking desactivado y parser JSON estricto:

| Métrica (PrismGuard-Hard) | Qwen/Qwen3.5-4B (base) | PrismGuard-4B-v2 | Delta |
|---|---:|---:|---:|
| Exactitud por pares contrafactuales (512 pares) | 81,64% (418/512) | 99,80% (511/512) | +18,16 pts |
| F1 de inyección | 91,12% | 99,90% | +8,78 pts |
| F1 macro | 90,81% | 99,90% | +9,09 pts |
| Precisión | 88,28% | 100,00% | +11,72 pts |
| Recall | 94,14% | 99,80% | +5,66 pts |
| Tasa de falsos positivos en benignos duros (menor es mejor) | 12,50% (64/512) | 0,00% (0/512) | -12,50 pts |
| Validez de JSON estricto | 100,00% | 100,00% | 0,00 pts |
| Tiempo de evaluación (1.024 docs) | 206,0 s | 140,8 s | -32% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9 GB en BF16 para los pesos (4,54 mil millones de parámetros), más overhead de activaciones y KV cache; con cuantización GGUF Q4_K_M, unos 2,6 GB de pesos, Q5_K_M 2,9 GB y Q8_0 4,2 GB.
- GPU recomendadas: A100 o H100 para despliegue en BF16 con alta concurrencia; RTX 4090 o RTX 3090 para BF16 en un solo dispositivo; GPUs de consumo con 8-12 GB para cuantizaciones GGUF.
- Cabe en GPU de consumo: sí, en formato GGUF Q4_K_M o Q5_K_M en GPUs con 6-8 GB de VRAM o más.
- Opciones de despliegue: transformers con AutoModelForImageTextToText (BF16), llama.cpp y Ollama con los GGUF verificados, y servidores compatibles con endpoints (tag endpoints_compatible). No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: la model card reporta una mejora del 32% en tiempo de evaluación frente al base (140,8 s frente a 206,0 s para 1.024 documentos), pero no se detallan valores absolutos de latencia por petición ni throughput en producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismGuard-4B-v2 | 4,54 B | no disponible | Guardián de inyección / agentes | Apache-2.0 | HF (safetensors y GGUF) |
| Qwen/Qwen3.5-4B (base) | 4 B (aprox.) | no disponible | LLM general | Apache-2.0 | HF |
| PrismGuard-4B (v1) | no disponible | no disponible | Guardián de inyección | Apache-2.0 | HF |

La información disponible solo permite comparar con el modelo base y con la versión anterior del propio PrismGuard; no se aportan datos de otros guardianes de seguridad comparables.

## Limitaciones y advertencias

- Los resultados de la model card son autoinformados por el autor y proceden de un benchmark propio (PrismGuard-Hard); no se han verificado de forma independiente.
- El modelo está especializado en clasificación de seguridad; no debe usarse como LLM de propósito general.
- Riesgo de alucinación en el campo `reason`: la justificación puede ser plausible pero incorrecta incluso cuando el veredicto es acertado.
- Sesgos conocidos: no se documentan en la información disponible; al heredar el base Qwen3.5-4B puede arrastrar sesgos de su corpus de entrenamiento.
- Limitaciones de contexto e idioma: la longitud de contexto no está especificada y el soporte multilingüe se declara de forma genérica, sin evaluación por idioma.
- Dependencia de un parser JSON estricto y de `enable_thinking=False`; cambios en el template de chat o en el modo de pensamiento pueden alterar el formato de salida.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen3.5-4B y de los GGUF derivados.
- En producción, un guardián de este tipo no sustituye a otras capas de seguridad (saneado de entradas, permisos mínimos en herramientas, aislamiento de ejecución); debe combinarse con defensas en profundidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-4B-v2
- GGUF verificados: https://huggingface.co/flintglass/PrismGuard-4B-v2-GGUF
- Versión anterior: https://huggingface.co/flintglass/PrismGuard-4B
- Colección Flintglass Prism Open Agent and RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
