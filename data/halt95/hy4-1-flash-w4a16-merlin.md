# halt95/Hy4.1-flash-W4A16-Merlin

## Resumen
Hy4.1-flash-W4A16-Merlin es una cuantización W4A16 del modelo Hy4.1 Flash de Tencent, un modelo mixto de expertos (MoE) de tipo latente con 220B parámetros totales y 512 expertos enrutados por capa (capas 1 a 41), preparado por halt95 para ejecutarse en GPUs Ampere con 24 GB de VRAM. Convierte los expertos en INT4 g128 simétrico mediante GPTQ sobre pesos rotados y mantiene en FP8 y BF16 los demás bloques, lo que reduce el tamaño total a 142 GiB y permite servir una ventana de contexto de 262.144 tokens sobre 4× RTX 3090.

Su relevancia radica en hacer viable en hardware de consumo y semiprofesional un modelo de razonamiento multimodal (texto e imagen) con contexto largo, mediante el motor Merlin 3.0.3.4, decodificación especulativa DFly2.1, caché KV en FP8 (`fp8_ds_mla`) y tablas Engram empaquetadas. Los resultados de la model card indican 136 tok/s de decodificación en un solo hilo (4K de contexto), 439 tok/s con ocho peticiones simultáneas y 4.113 tok/s de prefill con prompts de 100K.

El checkpoint se publica en safetensors con el formato compressed-tensors y está orientado a vLLM y al motor Merlin, con licencia Tencent Hy License 1.0 e idiomas inglés y chino. Su estado declarado es "testing", por lo que conviene tratarlo como candidato de evaluación antes de producción.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE latente (latent-MoE) sobre transformer, 512 expertos enrutados por capa en capas 1 a 41, con decodificación especulativa DFly2.1 y tablas Engram |
| Parametros totales | 220B (según model card del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | W4A16 (expertos enrutados INT4 g128 simétrico GPTQ; proyecciones de atención y linear_gate en FP8 bloque-128; Engram en FP8; capa 0, proyecciones restantes, expertos compartidos, routers, indexers, embeddings, lm_head y encoder visual en BF16; KV cache FP8 `fp8_ds_mla`) |
| Idiomas soportados | en, zh |
| Licencia | tencent-hy-license (Tencent Hy License 1.0) |
| Formato de pesos | safetensors con compressed-tensors; runs on Merlin 3.0.3.4 y vLLM |

## Arquitectura y entrenamiento
La arquitectura es un MoE latente de 220B parámetros con 512 expertos enrutados por capa entre las capas 1 y 41, proyecciones latentes y tablas Engram de 4 de 660M filas × 96 dimensiones con una escala por fila. Incluye un drafter DFly2.1 de cinco capas para decodificación especulativa (atención q_b, linear_gate, o_proj y fusión MLP en INT4 g128; q_a, kv_a, kv_b, corrección de logit, puertas de fusión, cabeza de confianza y normas en BF16) y soporte de visión mediante un encoder visual en BF16, activable con `--vision`.

En cuanto al entrenamiento, no se dispone de datos sobre tokens de entrenamiento ni de composición del dataset: la información aportada corresponde a la cuantización. Sí se detalla el calibrado de esta versión: 296 filas de texto (1.011.210 tokens), 253 procedentes de un pool de datasets públicos (chat, código, tool calling, matemáticas, JSON, resúmenes de noticias) con la última respuesta generada por Qwen4-35B-A3B en BF16, y 43 prompts propios con texto en chino y conversaciones con resultados de herramientas respondidos por Hy4.1 Flash, todo renderizado con la plantilla de chat y sin imágenes. La cuantización de expertos se realizó con GPTQ sobre pesos rotados y calibrado propio de halt95.

## Capacidades
- Generación de texto en inglés y chino con razonamiento en modo "thinking" y nivel de esfuerzo alto por defecto.
- Entrada multimodal imagen-texto (encoder visual incluido, desactivado por defecto y activable con `--vision`).
- Tool calling y conversación multi-turno con plantilla de chat propia.
- Capacidades de agente y razonamiento en varios pasos (la calibración incluye agent logs y JSON de herramientas).
- Contexto largo de 262.144 tokens con pool KV de 609.398 tokens en 4× RTX 3090.
- Decodificación especulativa integrada mediante el drafter DFly2.1.
- Ajuste de muestreo recomendado: temperature 0.9, top_p 1 y min_p 0.1 (Merlin aplica min_p 0.1 automáticamente).
- Procesamiento en streaming OpenAI-compatible servido por Merlin en `127.0.0.1:8000`.

## Casos de uso
- Atención al cliente multi-turno en inglés y chino: la ventana de 262K permite mantener historiales largos y documentos de referencia en un mismo contexto sin resumir.
- Análisis de repositorios y generación de código en pipelines de CI/CD: la calibración cubre Python, C++, SQL y tool calling, y el modelo puede invocar funciones para operar en flujos automatizados.
- Agentes con contexto masivo (logs de sistema, trazas de herramientas): el pool KV de 609.398 tokens permite dos sesiones completas de 262K simultáneas o cuatro de 131K.
- Procesamiento de documentos con imágenes: con el encoder visual activado, la pipeline `image-text-to-text` permite extraer información de capturas y diagramas junto al texto.
- Asistentes de razonamiento en local con tarjetas de 24 GB: el paquete W4A16 está orientado a 4× RTX 3090 y permite servir un modelo de 220B sin GPUs de centro de datos.
- Evaluación comparativa de cuantizaciones: la model card proporciona divergencia KL frente al BF16 (0,234 global, 0,100 en textos cortos, 0,248 en textos largos) para decidir si el ahorro de 142 GiB compensa la pérdida de fidelidad.
- Generación de JSON estructurado para integraciones: la calibración incluyó salidas JSON y tool JSON, lo que reduce la tasa de errores de formato en llamadas a API.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente publica una evaluación de fidelidad de la cuantización frente al modelo BF16 (divergencia KL sobre 38 textos, 95.639 tokens), sin métricas estándar de MMLU, HumanEval o GSM8K:

| Metrica | Este paquete | Release INT4 de Tencent | BF16 (perturbación de una fila BF16) |
|---|---:|---:|---:|
| KL divergencia, todos los textos | 0,234 | 0,246 | 0,134 |
| KL divergencia, 31 textos cortos (9.623 tokens) | 0,100 | 0,114 | 0,054 |
| KL divergencia, 7 textos largos (86.016 tokens) | 0,248 | 0,261 | 0,143 |
| Misma primera opción (%) | 88,2 % | 87,9 % | 92,5 % |

Rendimiento medido (thinking alto, 4× RTX 3090, Merlin 3.0.3.4):

| GPUs | Decode un hilo (4K / 262K) | 8 simultáneos | Prefill (100K) | Contexto máximo |
|---|---|---|---|---|
| 4× RTX 3090 (24 GB) | 136 / 117 tok/s | 439 tok/s | 4.113 tok/s | 262K |

Con `--swarm` (experimental) se sirven 16 peticiones simultáneas con un pool KV de 542.135 tokens.

## Requisitos de hardware
- VRAM recomendada: 4× RTX 3090 (24 GB cada una) para el contexto completo de 262K, con un pool KV de 609.398 tokens.
- Tamaño del peso: 142 GiB, más las tablas Engram (FP8, 660M filas × 96) alojadas en RAM de host fija.
- GPUs compatibles: Ampere sm86 (RTX 3090); el paquete se etiqueta como apto para Ampere.
- No cabe en una única GPU de consumo: requiere reparto multi-GPU (4 tarjetas de 24 GB) para el contexto completo.
- Opciones de despliegue: Merlin 3.0.3.3 o superior (recomendado, con `./setup.sh --model hy4.1flash` y servidor OpenAI-compatible) y vLLM como librería principal; `--swarm` experimental para 16 peticiones concurrentes.
- Throughput y latencia declarados: 136 tok/s en un hilo (4K), 117 tok/s a 262K, 439 tok/s agregados en ocho peticiones simultáneas de 16K, 4.113 tok/s de prefill con 100K de prompt.
- Recomendación de inferencia: ajustar min_p 0.1 además de temperature 0.9 y top_p 1 si no se usa el lanzador de Merlin, para evitar mezcla de palabras en chino en texto en inglés.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-W4A16-Merlin | 220B (MoE, INT4) | 262.144 | Decode 136 tok/s en 4× RTX 3090; KL 0,234 frente a BF16 | tencent-hy-license | Hugging Face (halt95) |
| tencent/Hy4.1-flash (BF16) | 220B (MoE) | 262.144 | No disponible; referencia en KL | tencent-hy-license | Hugging Face (Tencent) |
| tencent/Hy4.1-flash-INT4 | 220B (MoE, INT4) | 262.144 | KL 0,246 | tencent-hy-license | Hugging Face (Tencent) |

No hay datos públicos comparables de otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias
- Estado declarado "testing": el propio autor advierte de que la versión está en pruebas.
- La evaluación de calidad es de fidelidad de cuantización (divergencia KL 0,234 frente a BF16), no de rendimiento de tarea; el modelo reacciona fuertemente a perturbaciones mínimas de pesos, sobre todo en textos largos (KL 0,248, 88,2 % de coincidencia en la primera opción).
- Riesgo de alucinación propio de todo MoE de gran escala; no se publican benchmarks de tarea ni tasas de error.
- Idiomas limitados a inglés y chino; sin datos sobre soporte de castellano u otras lenguas.
- La cuantización INT4 de los expertos enrutados y la caché KV FP8 pueden degradar aún más la precisión en tareas numéricas o de código sensibles.
- Sin `min_p` 0.1 aparecen palabras chinas sueltas en texto en inglés.
- Tablas Engram de 660M filas en RAM fija de host: requisito adicional de memoria del sistema no cuantificado en la model card.
- La licencia Tencent Hy License 1.0 es "other" y no es una licencia OSI; conviene revisar los términos de uso comercial antes de desplegar en producción.
- El modo visión está desactivado por defecto y la cuantización se calibró sin imágenes.
- La ventana de 262K solo se alcanza con el reparto recomendado; en configuraciones menores el contexto efectivo se reduce.

## Enlaces
- Hugging Face: https://huggingface.co/halt95/Hy4.1-flash-W4A16-Merlin
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Cuantización INT4 de Tencent: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Motor Merlin: https://github.com/halt95/merlin-engine
- Bench card: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.4/benchmarks/2026-12-30/Hy4.1-Flash-BENCH-CARD.md
- Matriz de hardware: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.4/docs/merlin/hardware-matrix.md
- Licencia: https://huggingface.co/halt95/Hy4.1-flash-W4A16-Merlin/blob/main/LICENSE
