# Nanthasit/sakthai-context-1.5b-tools

## Resumen

SakThai Context 1.5B Tools es un adaptador LoRA de PEFT entrenado sobre Qwen2.5-1.5B-Instruct para especializar al modelo base en selección de herramientas y generación de argumentos en formato JSON (tool calling y function calling). Lo desarrolla el usuario de Hugging Face Nanthasit dentro de la colección SakThai Model Family, orientada a asistentes conversacionales con acceso a herramientas.

El adaptador emplea un ajuste supervisado con enmascarado de prompt (prompt-masked SFT) sobre tres conjuntos de datos propios (sakthai-combined-v6, sakthai-combined-v7 y sakthai-irrelevance-supplement) con el objetivo de enseñar al modelo base a interpretar bloques de definición de herramientas y emitir llamadas estructuradas con las etiquetas tool_call que documenta la model card. El artefacto pesa 8,75 MB (unos 8,6 millones de parámetros entrenables, el 0,56 % de los 1,54B del modelo base) y está pensado para fusionarse con Qwen2.5-1.5B-Instruct, no para inferencia independiente.

Es relevante por su tamaño reducido y por su licencia Apache-2.0, que permite integrarlo en despliegues de bajo coste. No obstante, el propio autor marca el repositorio como obsoleto (versión v1) y recomienda migrar al adaptador sakthai-context-1.5b-tools-sft-v7, que según la model card es el mejor modelo de la familia en 1,5B.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA PEFT; r=16, alpha=32, dropout=0.1 sobre q_proj, k_proj, v_proj y o_proj |
| Parametros totales | 1,54B en el modelo base; 8,6M entrenables en el adaptador (0,56 % del base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; hereda las cuantizaciones del base (bfloat16 recomendado; GGUF solo tras fusionar y exportar) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, 8,75 MB); requiere el base en safetensors |

## Arquitectura y entrenamiento

El modelo no es una arquitectura nueva, sino un adaptador LoRA sobre Qwen2.5-1.5B-Instruct. El entrenamiento es SFT con enmascarado de prompt: la pérdida se calcula únicamente sobre las respuestas objetivo, de modo que el modelo aprende a emitir llamadas a herramientas sin degradar su comportamiento conversacional general. Los datos combinan los conjuntos combinados v6 y v7 con un suplemento específico de irrelevancia (sakthai-irrelevance-supplement), presumiblemente diseñado para que el modelo se abstenga de invocar herramientas cuando la petición no lo requiere.

La fragmentación del entrenamiento en varias versiones de dataset sugiere iteraciones de curación y limpieza de datos. La model card menciona también la capacidad de interpretar bloques de definiciones de herramientas en el prompt. No se documentan datos sobre número total de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Selección de herramientas (tool selection) a partir de definiciones incluidas en el prompt.
- Generación de argumentos en formato JSON, con la etiqueta tool_call descrita en la model card.
- Abstención ante peticiones irrelevantes, gracias al dataset de suplemento de irrelevancia.
- Conversación multi-turno básica, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Operación en inglés; no se declara soporte multilingüe.
- Sin capacidades de visión, audio ni modo de razonamiento (thinking) declaradas.

## Casos de uso

- Enrutamiento de herramientas en asistentes de bajo coste: el adaptador decide qué función invocar y con qué argumentos; sus 1,5B de parámetros permiten ejecutarlo junto al base en una sola GPU consumer.
- Prototipado de agentes conversacionales: la carga con PEFT permite iterar rápidamente en entornos de desarrollo antes de pasar a la versión fusionada o a sft-v7.
- Automatización de consultas a APIs REST sencillas (meteorología, calendario, búsqueda): el formato de salida JSON reduce la lógica de parseo en el lado servidor.
- Filtrado de peticiones irrelevantes en pipelines de función calling: el modelo puede responder sin llamada cuando la consulta no encaja con ninguna herramienta disponible.
- Educación e investigación sobre LoRA: el tamaño de 8,75 MB y la configuración documentada (r=16, alpha=32) lo convierten en un ejemplo reproducible de adaptación SFT de un modelo de 1,5B.
- Despliegue edge o embebido: una vez fusionado con el base, puede convertirse a GGUF y ejecutarse con llama.cpp en CPU o en una GPU modesta con cuantización de 4 bits.
- Evaluación comparativa interna: sirve como referencia (v1) para medir la mejora de sft-v7 sobre las mismas métricas de selección y argumentos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre SakThai Bench v2 (500 filas, scorer multiset-selection-v2). Todos los valores están marcados como no verificados en el model-index.

| Metrica | Valor (%) | Verificado |
|---|---|---|
| Selection Accuracy | 55,8 | No |
| Arguments Accuracy | 11,0 | No |
| Strict Accuracy | 11,0 | No |
| Held-Out Tool Accuracy | 31,7 | No |
| Degenerate Outputs | 0 | No |

El autor indica además que este checkpoint (v1) queda superado por sakthai-context-1.5b-tools-sft-v7, que reporta un 65,6 % de AST en BFCL v3 Non-Live y un 90,6 % de selección en bench-v2. Esos datos no se han incluido como benchmarks de este modelo concreto, sino como referencia contextual de la familia.

## Requisitos de hardware

- VRAM estimada para inferencia con el adaptador cargado sobre el base: aproximadamente 3-4 GB en bfloat16 (1,54B de parámetros más el adaptador de 8,75 MB y la caché KV); unos 1-1,5 GB con cuantización de 4 bits tras fusionar y exportar.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, como RTX 3060, RTX 4060 o RTX 4090; también cabe en A100, H100 o T4 para despliegues de mayor concurrencia.
- Sí cabe en GPU consumer: sí, desde tarjetas de 4 GB en bfloat16 y de menos con cuantización.
- Opciones de despliegue: Hugging Face Transformers con PEFT (carga directa del adaptador), vLLM y TGI tras fusionar el adaptador con el base, llama.cpp y Ollama tras exportar a GGUF, y el endpoint de Hugging Face si el modelo base está disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | BFCL v3 AST | bench-v2 selection | Licencia | Estado |
|---|---|---|---|---|---|---|
| sakthai-context-1.5b-tools (este) | 1,5B base + 8,6M LoRA | Adaptador LoRA | No disponible | 55,8 % | Apache-2.0 | Obsoleto (v1) |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B base + LoRA | Adaptador LoRA | 65,6 % | 90,6 % | Apache-2.0 | Recomendado por el autor |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6 % | 84,4 % | Apache-2.0 | Activo (edge) |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos | 86,5 % | 86,0 % | Apache-2.0 | Activo (flagship) |

Datos tomados de la tabla de recomendaciones de la model card del autor. No se dispone de comparación con alternativas de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Repositorio marcado como obsoleto (DEPRECATED, v1) por el autor: el propio README recomienda sft-v7 para cualquier trabajo nuevo.
- Es un adaptador, no un modelo autónomo: exige cargar Qwen2.5-1.5B-Instruct y, para despliegues productivos, fusionarlo antes de exportar.
- Precisión estricta y de argumentos muy baja en el bench del autor (11,0 %): el modelo puede seleccionar la herramienta correcta pero producir argumentos incorrectos o incompletos en la mayoría de los casos, por lo que conviene validar la salida contra un esquema JSON.
- Exactitud en herramientas no vistas (held-out) de 31,7 %, lo que sugiere generalización limitada fuera del dominio de entrenamiento.
- Solo inglés declarado; su comportamiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación en argumentos y de llamadas a herramientas inexistentes, especialmente ante peticiones ambiguas.
- Licencia Apache-2.0 en el adaptador, pero el uso comercial también depende de la licencia del modelo base Qwen2.5-1.5B-Instruct, que debe verificarse por separado.
- Métricas no verificadas externamente (verified: false en el model-index); el benchmark SakThai Bench v2 es propiedad del autor.
- Longitud de contexto no documentada en la ficha del adaptador; no asumir la ventana del base sin confirmarla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools
- Modelo recomendado (sft-v7): https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo fusionado v1: Nanthasit/sakthai-context-1.5b-merged (referenciado en la model card)
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Colección SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Perfil del autor: https://huggingface.co/Nanthasit
- Leaderboard: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Datasets: Nanthasit/sakthai-combined-v6, Nanthasit/sakthai-combined-v7, Nanthasit/sakthai-irrelevance-supplement
- Benchmark: Nanthasit/sakthai-bench-v2
