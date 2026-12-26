# Chargezen/Chargezen-CalmDesk-4B-GGUF

## Resumen

Chargezen-CalmDesk-4B-GGUF es una version cuantizada en GGUF de un ajuste fino por LoRA realizado sobre Qwen/Qwen3.5-4B, orientada a triaje de atencion al cliente y desescalada de churn (cancelaciones de suscriptores). Lo desarrolla Chargezen y se distribuye bajo licencia Apache 2.0, con artefactos listos para Ollama y llama.cpp.

El modelo resuelve un problema concreto de ingenieria: convertir un adaptador MLX (formato de Apple) a GGUF sin romper la inferencia en llama.cpp, ya que la conversion directa sin revertir el desplazamiento +1,0 de las RMSNorm y la disposicion de ejes de las conv1d produce fallos silenciosos. El autor documenta una secuencia de dequantize-fuse, des-saneamiento de tensores, cuantizacion dual y verificacion con `llama-simple`.

El ajuste se realizo con LoRA de rango 24 sobre 460 hilos conversacionales disjuntos de CalmDeskBench-2027, pasando una precision de triaje y respuesta conforme a politica del 23,33% al 90,00% en el conjunto de validacion (McNemar p = 1.819e-12). Los pesos completos del modelo base son de 4.205.751.296 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (2.614,3 MB) y Q8_0 (4.274,8 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con adaptadores PEFT/MLX publicados por separado) |
| Pipeline | text-generation |
| Libreria | gguf |
| Modelo base | Qwen/Qwen3.5-4B |
| Dataset de entrenamiento | Chargezen/CalmDeskBench-2027 |
| Tamano del repositorio | 7,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4.205.751.296 parametros. Sobre el se aplico un ajuste fino LoRA de rango 24 sobre 460 hilos conversacionales disjuntos de CalmDeskBench-2027, un benchmark propio orientado a triaje conforme a politica y desescalada de churn. Los adaptadores se fusionaron en pesos bfloat16 dequantizados.

La parte tecnica destacable del repositorio es el pipeline de conversion de MLX a GGUF. El codigo `unsanitize_mlx_for_hf_gguf()` resta 1,0 a los 81 vectores de peso RMSNorm y transpone 24 kernels conv1d a la orientacion estandar de Hugging Face antes de exportar un GGUF F16 temporal, a partir del cual se cuantizan las versiones Q4_K_M y Q8_0. Tras la cuantizacion se ejecutan dos puertas de coherencia obligatorias con `llama-simple`: retencion factual (la respuesta a "The capital of France is" es "Paris", marcada como verificada) y generacion de JSON estructurado de soporte. No se indica que el ajuste haya incluido RLHF o DPO; el procedimiento descrito es supervisado con LoRA.

## Capacidades

- Generacion de texto conversacional orientada a soporte al cliente.
- Triaje conforme a politica y desescalada de churn: respuestas alineadas con limites de credito y reembolso.
- Generacion de JSON estructurado para integraciones de soporte (verificado en las puertas de coherencia).
- Cumplimiento de cotas de reembolso estrictas del tipo `max_auto_credit_usd`, si bien el autor recomienda aplicar limites en la base de datos.
- Soporte de etiquetas think (heredado de la familia Qwen3.5, segun el tag `qwen3.5`).
- Capacidad multilingue: no disponible (no se declare en la informacion proporcionada).
- No se documenta soporte de vision, audio ni tool calling explicito.

## Casos de uso

- Triaje de tickets de suscripcion: el modelo clasifica y responde conversaciones de cancelacion conforme a politica, usando el checkpoint Q4_K_M en un servicio Ollama local.
- Desescalada de clientes enfadados: genera respuestas de soporte con tono calibrado y referencias a limites de credito, evitando promesas fuera de politica.
- Automatizacion de reembolsos acotados: emite JSON estructurado con la credito propuesta dentro de `max_auto_credit_usd`, para que un sistema posterior valide los topes en base de datos.
- Atendimiento con cero egreso de datos: equipos que no pueden compartir conversaciones con APIs externas pueden ejecutar `ollama run hf.co/Chargezen/Chargezen-CalmDesk-4B-GGUF:Q4_K_M` en local en Linux, macOS o Windows.
- Experimentacion en estaciones de trabajo modestas: el Q4_K_M de 2.614,3 MB permite prototipar y evaluar el comportamiento en portatiles, con Q8_0 para mayor fidelidad cuando se busca menos degradacion por cuantizacion.
- Evaluacion de calidad de un pipeline LLM en soporte: el modelo sirve de referencia junto al router ONNX ChurnPulse-10M para medir velocidad de churn y calidad de respuestas en una demo WASM.

## Benchmarks y rendimiento

| Metrica | Antes (base) | Chargezen-CalmDesk-4B | Notas |
|---|---|---|---|
| Precision de triaje y respuesta conforme a politica (validacion) | 23,33% | 90,00% | 460 hilos disjuntos; McNemar p = 1.819e-12 |
| Puerta de coherencia factual Q4_K_M | no disponible | Paris, verify = True | Evaluada con `llama-simple` |
| Puerta de coherencia JSON estructurado Q4_K_M | no disponible | PASS | Generacion de JSON de soporte |

No se publihan resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Q4_K_M (2.614,3 MB): inferencia factible en GPU consumer con 4 GB de VRAM o mas; cabe en RTX 3060 12GB, RTX 4060/4070/4090 y en portatiles Apple MLX.
- Q8_0 (4.274,8 MB): requiere aproximadamente 5 GB de VRAM; adecuado para RTX 4060 Ti 16GB, RTX 4090, A10G o superiores. En GPUs de 8 GB puede ejecutarse con offload parcial en llama.cpp.
- Despliegue: Ollama (`ollama run hf.co/Chargezen/Chargezen-CalmDesk-4B-GGUF:Q4_K_M`) y llama.cpp (`llama-cli -hf Chargezen/Chargezen-CalmDesk-4B-GGUF:Q4_K_M -cnv`), con `endpoints_compatible` para integraciones compatibles.
- vLLM, TGI y otros servidores de alta concurrencia: no se documentan en la model card; llama.cpp y Ollama son las rutas verificadas por el autor.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Chargezen-CalmDesk-4B-GGUF | 4.205.751.296 | no disponible | Apache 2.0 | GGUF en Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | Apache 2.0 (segun licencia del base) | Hub Hugging Face |
| Chargezen/Chargezen-ChurnPulse-10M-ONNX | ~10M (router) | estado INT8 de 2.048 B | no disponible | Hub Hugging Face |

No se dispone de resultados comparativos frente a otros modelos especializados en soporte churn, por lo que la comparativa se limita a los artefactos del mismo autor y al modelo base.

## Limitaciones y advertencias

- Riesgo de alucinacion y de respuestas fuera de politica: el autor recomienda explicitamente aplicar `[COMPUTED_FACTS]` aguas abajo y forzar los topes de reembolso en base de datos, no confiar solo en la salida del modelo.
- El modelo cuenta con muy poca traccion en el Hub (0 descargas, 0 likes) y fue creado y actualizado en minutos; es un lanzamiento muy reciente sin validacion externa.
- Los benchmarks publicados (90% de precision) se miden en su propio benchmark CalmDeskBench-2027 sobre 460 hilos; no hay evaluacion independiente ni resultados en benchmarks de proposito general.
- Idiomas soportados no declarados; aunque el base Qwen3.5 es multilingue, el ajuste se ha realizado sobre conversaciones presumiblemente en ingles, por lo que el rendimiento en castellano o testimonios no es verificable.
- La conversion de MLX a GGUF es sensible: si se reutilizan adaptadores MLX con otros scripts sin aplicar `unsanitize_mlx_for_hf_gguf()` la inferencia falla de forma silenciosa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo genera contenido de soporte y debe integrarse con validacion de negocio antes de ejecutar acciones economicas.
- No se documenta longitud de contexto; si se hereda del base Qwen3.5-4B, no se indica en este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-CalmDesk-4B-GGUF
- Adaptadores LoRA: https://huggingface.co/Chargezen/Chargezen-CalmDesk-4B-LoRA
- Router ONNX ChurnPulse-10M: https://huggingface.co/Chargezen/Chargezen-ChurnPulse-10M-ONNX
- Demo WASM en Spaces: https://huggingface.co/spaces/Chargezen/CalmDesk-Churn-Velocity-and-DeEscalator
- Blog tecnico: https://chargezen.com/blog/calmdesk-subscriber-churn-deescalator-macbook-mlx
- Sitio del autor: https://chargezen.com/subscriptions
