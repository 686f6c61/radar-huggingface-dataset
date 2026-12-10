# boostedplayer/qwen3.5-4b-insurance-router

## Resumen

Qwen3.5-4B Hybrid Insurance Intent & Tool Router es un ajuste fino mediante LoRA del modelo base unsloth/Qwen3.5-4B, desarrollado por el usuario boostedplayer. Resuelve un problema muy concreto: la clasificación estructurada de intenciones en el dominio de seguros y el enrutado hacia herramientas de entrada en cinco flujos de negocio (claim, general, purchase, renewal y support), además de la gestión de abstención (ask_user, defer, reply). No es un modelo de propósito general, sino un componente especializado pensado para orquestadores de agentes conversacionales.

El modelo parte de una arquitectura transformer densa de aproximadamente 4.326 millones de parámetros (4,3B), heredada del Qwen3.5-4B. Sobre ella se aplica un adaptador PEFT con rango 16 y alpha 32, entrenado con QLoRA en 4 bits sobre el dataset boostedplayer/orchestrator_routing_3k. Se distribuye tanto el adaptador LoRA original (safetensors) como una cuantización Q4_K_M en formato GGUF, lo que permite su despliegue en entornos con recursos limitados.

Su relevancia actual radica en que demuestra un patrón habitual en producción: tomar un modelo pequeño y abierto, ajustarlo con datos sintéticos o curados de un dominio vertical y obtener mejoras medibles en métricas de enrutado (hasta +18,89 puntos en coincidencia de argumentos y +20,51 en F1 de no-herramienta) manteniendo una latencia p95 inferior a 4 segundos. Es un ejemplo de especialización estrecha frente al uso de modelos generalistas de mayor tamaño.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-4B), ajuste fino LoRA (PEFT) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el entrenamiento usó secuencia de 2048 tokens) |
| Tipos de cuantizacion | Q4_K_M (GGUF incluido); adaptador LoRA en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adapter_model.safetensors), GGUF |
| Modelo base | unsloth/Qwen3.5-4B |
| Dataset de entrenamiento | boostedplayer/orchestrator_routing_3k |
| Método de ajuste | QLoRA 4 bits, r=16, lora_alpha=32, todas las proyecciones lineales |
| Precisión de cómputo | torch.float16 |
| Longitud de secuencia | 2048 (enable_thinking=False) |
| Épocas | 1, cosine decay, lr=0,0002, batch efectivo 8 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-4B, un transformer denso de aproximadamente 4,3B parámetros. Sobre esta base se entrena un adaptador LoRA con rango 16 y alpha 32 aplicado a todas las proyecciones lineales, utilizando QLoRA con cuantización de 4 bits del modelo base. El entrenamiento emplea enmascarado de pérdida solo sobre la respuesta (response-only loss masking), de modo que el modelo aprende únicamente a generar la salida estructurada y no a reproducir el prompt.

Los datos provienen del dataset boostedplayer/orchestrator_routing_3k, orientado a tareas de enrutado en el dominio de seguros. El entrenamiento se realizó en una sola época con decaimiento coseno y una tasa de aprendizaje de 2e-4, con un tamaño de lote efectivo de 8 y una longitud de secuencia de 2048 tokens. Un detalle técnico relevante es que Unsloth convierte el modelo a fp32 en GPUs sin soporte bf16, lo que condiciona el hardware de entrenamiento. No se documenta el uso de RLHF ni DPO; se trata de un ajuste supervisado (SFT) puro.

## Capacidades

- Clasificación de intención estructurada en el dominio de seguros, con salida en JSON validable contra un esquema.
- Enrutado hacia cinco flujos de negocio: claim, general, purchase, renewal y support.
- Selección de herramienta de entrada (tool calling / function calling) dentro de cada flujo.
- Generación de argumentos estructurados para cada herramienta, con coincidencia exacta en campos estructurados y por solapamiento de tokens en campos de texto libre.
- Gestión de abstención: ask_user (solicitar parámetros faltantes), defer (derivar) y reply (responder sin herramienta).
- Cumplimiento de guardrails y esquema de validación de la salida.
- Capacidad multilingüe limitada: el modelo está entrenado y etiquetado solo en inglés.
- Modo de razonamiento desactivado durante el entrenamiento (enable_thinking=False), por lo que no se espera un modo thinking funcional en esta especialización.

## Casos de uso

- Orquestador de atención al cliente en seguros: el modelo recibe el mensaje del usuario y devuelve un JSON con flujo, herramienta y argumentos, permitiendo enrutar la conversación al backend adecuado (gestión de siniestros, renovaciones, compras o soporte) con una precisión de flujo del 96,67% en el conjunto de test.
- Clasificación de intenciones en pipelines de contact center: integrado como primer paso de un sistema multiagente, reduce la ambigüedad antes de invocar herramientas costosas y mejora la coincidencia de argumentos en un 18,89% frente al modelo base sin ajustar.
- Detección de parámetros faltantes y abstención: gracias a su F1 de abstención de 79,17% en la acción ask_user, puede solicitar al usuario los datos que faltan antes de ejecutar una acción, evitando llamadas a herramientas con argumentos incompletos.
- Enrutado en asistentes de venta de pólizas: distingue entre consultas de compra (purchase) y consultas generales (general), derivando al flujo comercial o informativo según corresponda.
- Automatización de soporte postventa: clasifica solicitudes de soporte (support) y decide si requiere herramienta o una respuesta directa (reply), reduciendo la carga de agentes humanos en consultas simples.
- Despliegue en entornos con recursos limitados: la cuantización Q4_K_M en GGUF permite ejecutar el modelo en CPU o GPUs de consumo, adecuado para prototipos y despliegues edge en oficinas o sucursales.
- Evaluación y monitorización de guardrails: al incluir métricas de validez de esquema y guardrails (99,33% en el modelo ajustado), sirve como componente verificable en pipelines que exigen salidas conformes a un contrato JSON.

## Benchmarks y rendimiento

Evaluación en conjunto de test retenido (n = 150), comparando el modelo base sin ajustar (zero-shot) con el ajuste fino:

| Métrica | Zero-shot (Qwen3.5-4B) | Fine-tuned (Option C SFT) | Delta |
|---|---|---|---|
| Validez JSON | 100,00% | 100,00% | +0,00% |
| Validez de esquema y guardrails | 94,00% | 99,33% | +5,33% |
| Precisión de flujo | 88,00% | 96,67% | +8,67% |
| Precisión de acción | 74,67% | 88,67% | +14,00% |
| Precisión de herramienta | 81,11% | 87,78% | +6,67% |
| Coincidencia de argumentos | 66,67% | 85,56% | +18,89% |
| Coincidencia estricta de argumentos | 44,44% | 62,22% | +17,78% |
| F1 de abstención (ask_user) | 59,26% | 79,17% | +19,91% |
| F1 de no-herramienta | 66,67% | 87,18% | +20,51% |
| Latencia p95 (ms) | 4064,64 | 3599,35 | -465,29 |

Notas de las métricas: la F1 de abstención solo puntúa ask_user (trampas de parámetros faltantes); la F1 de no-herramienta puntúa cualquiera de ask_user, defer o reply; la coincidencia de argumentos compara campos estructurados de forma exacta y campos de texto libre por solapamiento de tokens; la coincidencia estricta exige diccionarios de argumentos idénticos.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en fp16 sobre el modelo base de 4,3B requiere aproximadamente 9-10 GB en fp16; la versión GGUF Q4_K_M reduce el requisito a unos 2,5-3 GB de memoria.
- GPU recomendadas: para fp16, una RTX 3090, RTX 4090, A10G, L4 o superiores; para la versión Q4_K_M, es viable en GPUs de consumo con 4-8 GB de VRAM (RTX 3060, RTX 4060, GTX 1660 con suficiente memoria).
- Cabe en GPU de consumo: sí, especialmente con la cuantización Q4_K_M incluida en el repositorio.
- Opciones de despliegue: llama.cpp u Ollama para el GGUF; vLLM o TGI para el adaptador PEFT en fp16; también es posible cargar el adaptador con la librería PEFT sobre el modelo base.
- Latencia y throughput estimados: la model card reporta una latencia p95 de 3599,35 ms para el modelo ajustado en su entorno de evaluación; no se documentan cifras de throughput (tokens/s) ni el hardware exacto empleado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| boostedplayer/qwen3.5-4b-insurance-router | 4,3B | No disponible (entrenado a 2048) | Router de dominio seguros (LoRA) | No disponible | Hugging Face (96 descargas) |
| unsloth/Qwen3.5-4B (base) | 4,3B | No disponible | Modelo generalista | No disponible | Hugging Face |
| Modelos generalistas de 3-8B (p. ej., familias Llama, Mistral, Qwen) | 3-8B | Variable | Propósito general | Variable | Hugging Face |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada; el modelo base sin ajustar es el único punto de referencia documentado, y los resultados de la tabla de benchmarks muestran la mejora del ajuste frente a él.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo está especializado en enrutado de seguros y puede degradarse fuera de ese ámbito.
- Idioma: solo entrenado y etiquetado en inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Licencia no disponible: no se puede confirmar si permite uso comercial; es imprescindible verificarla antes de un despliegue en producción.
- Riesgo de alucinación en los argumentos: aunque la coincidencia estricta de argumentos alcanza el 62,22%, un 37,78% de los casos no reproduce exactamente el diccionario esperado, por lo que se recomienda validación posterior contra el esquema.
- Contexto limitado: el entrenamiento usó 2048 tokens y no se documenta la ventana nativa del modelo base; conversaciones largas pueden requerir truncado o resumen previo.
- Dataset de entrenamiento pequeño y específico (orchestrator_routing_3k): posible sobreajuste a los patrones y distribución del dataset; no se documentan evaluaciones fuera de dominio.
- Modo thinking desactivado durante el entrenamiento: no se espera razonamiento extendido ni cadenas de pensamiento en esta especialización.
- Sin datos de sesgos: no se han publicado análisis de sesgo ni de robustez frente a entradas adversarias.
- Métricas reportadas por el autor: los benchmarks proceden de la model card y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/boostedplayer/qwen3.5-4b-insurance-router
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/boostedplayer/orchestrator_routing_3k
- Métricas de evaluación: qwen35_4b_eval_metrics.json (incluido en el repositorio del modelo)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
