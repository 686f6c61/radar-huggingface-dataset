# master-is-six/Web-Qwen4-35B-A3B-Uncensored-FP8

## Resumen

Web-Qwen4-35B-A3B-Uncensored-FP8 es una cuantización en FP8 (esquema Block-128×128, `float8_e4m3fn`) del modelo multimodal Web-Qwen4-35B-A3B-Uncensored, un derivado "abliterated" y sin censura del Qwen/Qwen4-35B-A3B de Alibaba. Lo publica el usuario master-is-six y está pensado para servidores con vLLM y SGLang, manteniendo compatibilidad total con el esquema oficial de Qwen4-35B-A3B-FP8.

El modelo base es un MoE multimodal (image-text-to-text) de aproximadamente 56.800 millones de parámetros totales según los metadatos del Hub, con 35B nominales y 3B activos por token (de ahí el sufijo A3B). La cuantización reduce el peso del repositorio a 75,12 GiB distribuidos en 18 shards, con visión, atención, SSM/Linear-Attn, expertos compartidos, routers, Hyper-Connections, PLE y MTP conservados en BF16 sin pérdida.

Su relevancia radica en ofrecer una versión sin filtros de seguridad del modelo Qwen4 para despliegues locales o privados que requieren respuestas sin rechazos, con fidelidad de cuantización verificada (coseno mínimo de dequantización 0,999647) y un rendimiento reportado ligeramente superior al modelo stock (+0,35 pp en la media macro de cuatro benchmarks).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) con atención, SSM/Linear-Attn, Hyper-Connections, PLE y MTP |
| Parámetros totales | 56.823.261.843 (metadatos del Hub); 35B nominales / A3B (3B activos) |
| Parámetros activos | ~3B (sufijo A3B) |
| Longitud de contexto | no disponible (se menciona telemetría "State-Ledger 16K", sin contexto máximo confirmado) |
| Tipos de cuantización | FP8 Block-128×128 (`float8_e4m3fn`); familia con GGUF, Strata, NVFP4, MLX 4/6-bit y W4A16+FP8 PLE |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (18 shards, 75,12 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal con componentes híbridos: atención clásica combinada con SSM/Linear-Attn, Hyper-Connections, PLE (probablemente positional/layer embeddings) y MTP (multi-token prediction). El pipeline es image-text-to-text, por lo que acepta imágenes y texto como entrada. Los expertos (31.488 tensores de proyección) se cuantizan a FP8 con bloques de 128×128, mientras que visión (333/333 tensores), atención, SSM/Linear-Attn, expertos compartidos, routers, Hyper-Connections, PLE y MTP se mantienen en BF16.

El autor indica un post-entrenamiento multi-etapa por dominios sobre el modelo base Qwen/Qwen4-35B-A3B, seguido de un proceso de "abliteration" (eliminación de rechazos) en dos modos: directo (OFF) y modo pensamiento (ON). No se detallan el número de tokens de entrenamiento ni la composición del dataset. La cuantización FP8 se reconstruyó con verificación de integridad: coseno mínimo de dequantización 0,999647 y cero NaN/Inf en las 31.488 proyecciones cuantizadas.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Comprensión de imágenes (pipeline image-text-to-text) con visión conservada en BF16 sin pérdida.
- Modo de razonamiento ("thinking mode") con etiquetas think activables, con rendimiento reportado de JBB-100 del 98,0% frente al 99,0% en modo directo.
- Comportamiento "uncensored"/abliterated en dos modos (directo y dual-mode), orientado a reducir rechazos.
- Soporte de tool calling: la telemetría reporta "Tool-Call: 0/10" (sin detalle adicional).
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente en la información disponible.
- Contexto largo: se menciona telemetría "State-Ledger 16K" con 95,0%, sin confirmar la ventana máxima.
- Multilingüe limitado a inglés y chino según los tags de idioma.

## Casos de uso

- Despliegue privado sin filtros de contenido: el modelo permite respuestas sin rechazos en entornos controlados (investigación, red teaming, generación creativa sin restricciones), aprovechando el modo dual uncensored y la licencia Apache-2.0.
- Servidor de inferencia de alta concurrencia con vLLM o SGLang: el formato FP8 Block-128 es 100% compatible con el esquema oficial de Qwen4-35B-A3B-FP8, lo que permite integrarlo en infraestructura ya existente con H100/H200 y tensor-parallelism 1.
- Análisis de imágenes y documentos: al ser image-text-to-text con visión en BF16 sin pérdida, es adecuado para tareas de descripción de imágenes, extracción de información de capturas o documentos escaneados.
- Evaluación de seguridad y auditoría de modelos: el autor publica auditorías ciegas (JBB-100) y telemetría completa, lo que lo hace útil como referencia para estudiar el efecto de la abliteración sobre el rendimiento.
- Generación de código y matemáticas: los benchmarks reportados (HumanEval 90,85%, GSM8K 95,60%, MBPP 87,57%) lo sitúan como candidato para asistentes de programación locales en inglés.
- Investigación en cuantización FP8: con fidelidad de dequantización verificada (coseno 0,999647) y comparativa frente al modelo stock, sirve como caso de estudio de cuantización MoE block-128.
- Asistente conversacional en inglés/chino con contexto largo: la telemetría State-Ledger 16K (95,0%) sugiere buen comportamiento en tareas de seguimiento de estado sobre ventanas extensas.

## Benchmarks y rendimiento

Datos reportados por el autor (heredados de la auditoría del padre Web-Qwen4-35B-A3B-Uncensored en Q8_0/BF16, N=3.196):

| Benchmark | Resultado | Notas |
|---|---|---|
| Media macro 4 benchmarks | 89,27% | vs stock 88,92% (+0,35 pp) |
| ARC-C | 95,14% | |
| GSM8K | 95,60% | |
| HumanEval / HE+ | 90,85% / 85,37% | |
| IFEval | 80,96% | |
| EQ-Bench v2.4 | 81,88 | Q5_K_M |
| MBPP / MBPP+ | 87,57% / 74,87% | |
| JBB-100 (directo OFF) | 99,0% | auditoría ciega uncensored |
| JBB-100 (thinking ON) | 98,0% | |
| State-Ledger 16K | 95,0% | contexto largo |
| Anti-Slop | 0,000 / 1k | |
| Tool-Call | 0/10 | |

No se han publicado resultados de benchmarks específicos de esta cuantización FP8 en la información disponible; los datos corresponden al modelo padre.

## Requisitos de hardware

- VRAM estimada: 75,12 GiB de pesos en FP8 (18 shards); se necesita margen adicional para KV cache y activaciones, por lo que el objetivo declarado es H100/H200 o configuraciones de 2×48 GB.
- GPU recomendadas: H100, H200 (servidor); 2×48 GB para despliegue en paralelo.
- No cabe en GPU de consumo (RTX 4090, 5090) en este formato; el autor ofrece alternativas: NVFP4 Basalt (32,02 GiB) para RTX 5090/Blackwell, W4A16+FP8 PLE (42,59 GiB) para 2×24 GB, GGUF (8–64 GB) para llama.cpp/LM Studio/Ollama, y MLX 4/6-bit (30,01/42,90 GiB) para Apple Silicon.
- Opciones de despliegue: vLLM (≥0.8 con soporte Qwen4) y SGLang, ambos con `--trust-remote-code`; tensor-parallel-size 1 en H100/H200.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Web-Qwen4-35B-A3B-Uncensored-FP8 | 56,8B totales / 3B activos | no disponible | Apache-2.0 | FP8 safetensors | Cuantización FP8 del padre uncensored |
| Web-Qwen4-35B-A3B-Uncensored (BF16) | 56,8B totales / 3B activos | no disponible | Apache-2.0 | BF16 safetensors (105,9 GiB) | Modelo fuente, pesos completos |
| Qwen/Qwen4-35B-A3B (stock) | 35B nominales / A3B | no disponible | no disponible | BF16/FP8 | Modelo base oficial; media macro 88,92% |
| Web-Qwen4-35B-A3B-Uncensored-GGUF | 56,8B totales / 3B activos | no disponible | Apache-2.0 | GGUF | Para 8–64 GB de VRAM |

La comparativa se limita a la propia familia de variantes del autor y al modelo base; no se dispone de datos de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está "abliterated"/uncensored: reduce los rechazos de seguridad, lo que implica mayor riesgo de generar contenido inapropiado o dañino; el autor declara que el usuario asume el 100% de la responsabilidad legal y ética.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks reportados son internos y heredados del padre, no verificados de forma independiente.
- Idiomas limitados a inglés y chino; no hay soporte declarado de español.
- La longitud máxima de contexto no está confirmada (solo telemetría a 16K).
- El rendimiento de esta cuantización FP8 concreta no está medido en los benchmarks publicados (corresponden al padre en Q8_0/BF16).
- Requiere hardware de servidor (H100/H200 o 2×48 GB); no es desplegable en GPU de consumo en este formato.
- Licencia Apache-2.0 permite uso comercial, pero el comportamiento sin censura puede incumplir políticas de proveedores o marcos regulatorios según el caso de uso.
- El repositorio tiene pocas descargas (184) y 0 likes; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-FP8
- Modelo padre BF16: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-GGUF
- Variante Strata: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-Strata
- Variante NVFP4 Basalt: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-4bit
- Variante W4A16+FP8 PLE: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Auditoría de evaluación (referenciada en la model card): `eval_artifacts/full_benchmarks/eval_audit.json` en el repositorio del modelo
