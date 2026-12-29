# Chargezen/Chargezen-Gate-4B-GGUF

## Resumen

Chargezen-Gate-4B-GGUF es un modelo de lenguaje especializado en actuar como puerta de cumplimiento (compliance gate) y de aprobación humana para servidores MCP con OAuth 2.1, orientado a despliegues locales sin salida de datos a la nube (zero-egress). Lo desarrolla el proyecto Chargezen y se publica como cuantizaciones GGUF de un modelo base Qwen/Qwen3.5-4B al que se ha fusionado un adaptador LoRA específico (Chargezen-Gate-4B-LoRA) para tareas de validación de esquemas JSON, decisión binaria de aprobación/rechazo y control de acceso multi-inquilino.

El modelo tiene 4.326.350.848 parámetros (4,3 mil millones) y se distribuye en tres cuantizaciones GGUF (F16, Q8_0 y Q4_K_M), generadas en una sola pasada desde el checkpoint fusionado en bfloat16 para evitar la degradación de precisión de la doble cuantización. La versión Q4_K_M ocupa 2,82 GB de memoria, lo que permite ejecutarlo en estaciones de trabajo o nodos VPC de cliente con Ollama o llama.cpp.

Su relevancia actual radica en que combina el rendimiento de un modelo de 4B con una precisión declarada del 89,64% en decisión exacta sobre un benchmark propio de 1.100 casos (SovereignGateBench-2027), superando según el autor a modelos mucho mayores como Qwen3.6-35B-A3B (49,64%), un patrón habitual en modelos ajustados para una tarea concreta frente a modelos genéricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B) con adaptador LoRA fusionado en BF16 |
| Parametros totales | 4.326.350.848 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 (sin cuantizar), Q8_0, Q4_K_M (5,19 BPW) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (F16, Q8_0, Q4_K_M) |

Tamaños de los ficheros publicados:

| Fichero | Cuantizacion | Tamano |
|---|---|---:|
| Chargezen-Gate-4B-Q4_K_M.gguf | Q4_K_M (5,19 BPW) | 2,82 GB (2.815.892.160 B) |
| Chargezen-Gate-4B-Q8_0.gguf | Q8_0 | 4,61 GB (4.610.585.280 B) |
| Chargezen-Gate-4B-F16.gguf | F16 | 8,67 GB (8.665.617.696 B) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y le aplica un adaptador LoRA con rango r = 16, lora_alpha = 32, sobre 62 proyecciones correspondientes a las capas 24 a 31 del transformer. Ese adaptador se fusiona directamente sobre los tensores oficiales en bfloat16 (FP32 a BF16) antes de convertir a GGUF mediante llama.cpp, de modo que todos los ficheros publicados provienen del checkpoint fusionado en BF16 y no de un intermedio en 8 bits. Según el autor, esta ruta conserva todos los 393 tensores del modelo, incluido blk.32.nextn.*, y mantiene 2.837 valores BF16 únicos en la capa 0 (256x256) y 2.788 en la capa adaptada 24.

No se detalla la composición del dataset de entrenamiento ni si se emplearon RLHF o DPO. El autor referencia el conjunto Chargezen/SovereignGateBench-2027 como banco de evaluación, con 1.100 casos retenidos y una remuestreo bootstrap de 10.000 iteraciones para intervalos de confianza al 95%. Las curvas de entrenamiento reportadas en el repositorio de la LoRA indican una pérdida de validación que desciende de 0,757 a 0,010 sin valores NaN, aunque esos datos no vienen acompañados de la descripción del corpus. El autor también menciona análisis de escapada residual (14,00% en perturbaciones multi-salto) mitigados en producción con calibración P(PASS) >= 0,92 y un módulo Chargezen-Pulse-10M-ONNX en la capa 0, así como pruebas formales en TLA+ con 4.644 estados TLC y cero errores.

## Capacidades

- Generación de JSON estructurado y validación de esquemas, con un 99,82% de salida JSON válida según esquema en Q4_K_M.
- Toma de decisiones binarias de aprobación o rechazo (gate) sobre solicitudes de acceso y acciones MCP.
- Soporte de MCP (Model Context Protocol) y de flujos de aprobación humana para autenticación OAuth 2.1.
- Verificación de afirmaciones ancladas en documentos (grounded claims) y control de acceso por inquilino (tenant ACL).
- Retención de operaciones reguladas (regulated hold) en flujos de cumplimiento.
- Ejecución local sin egreso de prompts a servicios en la nube (zero-egress).
- No se documentan capacidades de razonamiento extenso: las evaluaciones se realizan con `--reasoning-budget 0` para suprimir el presupuesto de razonamiento.
- Capacidades multilingües: no disponible.

## Casos de uso

- Pasarela de cumplimiento para RAG multi-inquilino: el modelo actúa como filtro intermedio entre el recuperador y el generador, validando que cada fragmento recuperado pertenezca al inquilino solicitante y cumpliendo políticas ACL antes de permitir la respuesta.
- Aprobación humana en servidores MCP con OAuth 2.1: en un servidor MCP local, el modelo clasifica cada llamada a herramienta como aprobada o pendiente de revisión según la política configurada, sustituyendo revisiones manuales en flujos de cierta frecuencia.
- Verificación de afirmaciones ancladas: el modelo comprueba si una respuesta generada está respaldada por el documento fuente y devuelve un veredicto estructurado apto para auditoría regulatoria.
- Retención de operaciones reguladas: en sectores con retención obligatoria, el modelo decide qué solicitudes deben pararse y marcarse para revisión humana, con salida JSON consumible por un sistema de tickets.
- Despliegue en nodos VPC de cliente con requisitos de residencia de datos: gracias a su tamaño de 2,82 GB en Q4_K_M, cabe en un portátil o servidor pequeño y no requiere conexión saliente, lo que encaja en entornos con estrictas prohibiciones de egreso de datos.
- Evaluación reproducible de pipelines: el modelo se distribuye junto a un benchmark y una API compatible con OpenAI en loopback (`llama-server`), facilitando pruebas deterministas en inspección continua.
- Integración con `inspect_ai` y `lm_eval`: el autor documenta que la API en loopback es compatible con estos frameworks, por lo que puede usarse como modelo de referencia en baterías de evaluación internas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre SovereignGateBench-2027 (1.100 casos, intervalo de confianza al 95% por bootstrap de 10.000 remuestreos), evaluados con `llama-server --reasoning-budget 0`:

| Modelo | Precision de decision exacta |
|---|---:|
| Chargezen-Gate-4B-Q4_K_M | 89,64% [87,82%, 91,45%] |
| Qwen/Qwen3.6-35B-A3B (35B MoE) | 49,64% |
| Qwen/Qwen3.5-2B | 41,91% |
| Qwen/Qwen3.5-4B (sin adaptar) | 39,36% |

Desglose por tarea del modelo Q4_K_M:

| Tarea | Precision |
|---|---:|
| GroundedClaim-350 | 95,71% |
| MCPActionGate-300 | 95,33% |
| TenantACL-250 | 82,00% |
| RegulatedHold-200 | 80,00% |

Métricas adicionales declaradas: 99,82% de JSON válido según esquema y 0,00% de falsos bloqueos en casos limpios (clean-pass false holds) en la versión Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia (Q4_K_M, 2,82 GB): puede ejecutarse en CPU con 4 a 6 GB de RAM libre; en GPU consume aproximadamente 3 a 3,5 GB incluyendo contexto y overhead.
- VRAM estimada para Q8_0 (4,61 GB): alrededor de 5 a 6 GB.
- VRAM estimada para F16 (8,67 GB): alrededor de 9 a 10 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4, A100 o H100; el modelo cabe en cualquier GPU consumer con 8 GB o más en Q4_K_M.
- Despliegue: Ollama, llama.cpp (`llama-server` con API compatible OpenAI en 127.0.0.1), y presumiblemente cualquier backend que cargue GGUF estándar (no disponible un listado formal).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en SovereignGateBench-2027 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Chargezen-Gate-4B-GGUF (Q4_K_M) | 4,3B | No disponible | 89,64% | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base, sin adaptar) | 4,3B | No disponible | 39,36% | Apache-2.0 (según metadatos del base) | Pesos originales |
| Qwen/Qwen3.5-2B | 2B | No disponible | 41,91% | No disponible | Pesos originales |
| Qwen/Qwen3.6-35B-A3B | 35B (MoE, ~3B activos por nombre) | No disponible | 49,64% | No disponible | Pesos originales |

La comparación debe interpretarse con cautela: el benchmark es propiedad del autor del modelo y el resto de entradas son el propio base o variantes de Qwen sin ajuste para esta tarea. No se dispone de comparaciones independientes ni de otros modelos de la misma categoría (por ejemplo, clasificadores especializados de menor tamaño).

## Limitaciones y advertencias

- El benchmark SovereignGateBench-2027 está desarrollado por el propio autor del modelo; los números reportados no han sido replicados de forma independiente.
- El autor señala un 14,00% de escapada residual en perturbaciones multi-salto sutiles; en producción sugiere mitigarla con calibración P(PASS) >= 0,92 y un módulo externo (Chargezen-Pulse-10M-ONNX).
- La salida debe consumirse como JSON con esquema estricto; fallos estructurales, aunque raros (0,18% en Q4_K_M), siguen siendo posibles en producción.
- La ventana de contexto no está declarada en la model card, por lo que el desarrollador debe verificarla empíricamente antes de usarla con documentos largos.
- El modelo ha sido ajustado para una tarea estrecha (gate de cumplimiento); fuera de ese dominio su comportamiento puede no ser competitivo frente al base Qwen/Qwen3.5-4B.
- No se publica información sobre idiomas soportados: la tokenización multilingüe del base Qwen no está validada específicamente tras el ajuste.
- La licencia Apache-2.0 no impone restricciones de uso comercial, pero el modo "zero-egress" y las garantías de cumplimiento dependen del entorno de despliegue (aislamiento de red, control de acceso) y no del modelo por sí solo.
- Al tratarse de un modelo de 4B, la profundidad de razonamiento es limitada; el autor desactiva explícitamente el presupuesto de razonamiento (`--reasoning-budget 0`) en las evaluaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-Gate-4B-GGUF
- Adaptador LoRA: https://huggingface.co/Chargezen/Chargezen-Gate-4B-LoRA
- Version MLX 4-bit: https://huggingface.co/Chargezen/Chargezen-Gate-4B-MLX-4bit
- Dataset de evaluacion: https://huggingface.co/datasets/Chargezen/SovereignGateBench-2027
- Space del leaderboard: https://huggingface.co/spaces/Chargezen/SovereignGateBench-Leaderboard
- Modulo de mitigacion: https://huggingface.co/Chargezen/Chargezen-Pulse-10M-ONNX
- Repositorio con curvas, analisis y pruebas TLA+: https://github.com/Chargezen/sovereign-gate-bench
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
