# johnlockejrr/Agent-Venus-35B-A3B-Basalt

## Resumen

Agent-Venus-35B-A3B-Basalt es un paquete de pesos cuantizados del modelo multimodal inclusionAI/Agent-Venus-35BA3B, creado por johnlockejrr para el motor de inferencia local Basalt, orientado a GPU NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. El modelo base es un MoE multimodal de 35B de parámetros totales y 3B activos, con visión y contexto de hasta 1.048.576 tokens, afinado por el Venus Team para uso de herramientas, navegadores, archivos y aplicaciones de escritorio.

El paquete agrupa en un único archivo de 34,3 GB los pesos, el tokenizador, el protocolo de chat qwen4, la torre de visión y los drafters del checkpoint (MTP y dari-ai/Qwen4-35B-A3B-DFlash2-Agent) para decodificación especulativa. La cuantización es heterogénea: expertos en NVFP4 calibrados con `--expert-stats` sobre 1.737.086 tokens, proyecciones densas y cabeza de salida en int8, filas de hyper-connection en FP8 y tabla n-gram IQ4_NL. Es relevante porque permite ejecutar un agente multimodal de 35B con contexto millonario en una sola tarjeta Blackwell, incluida una de 16 GB con derrame de expertos a RAM del sistema.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (texto + visión) sobre Qwen4-35B-A3B; transformer con hyper-connections |
| Parametros totales | 35B (modelo base Agent-Venus-35BA3B) |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192); imágenes hasta 16.384 tokens fusionados; vídeo 12.288 por defecto (hasta 262.144) |
| Tipos de cuantizacion | Expertos NVFP4 calibrados; proyecciones densas int8; cabeza de salida int8; hyper-connection FP8; tabla n-gram IQ4_NL; drafters cuantizados (NVFP4 + BF16) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (archivo único autocontenido de 34,3 GB); librería `basalt` 0.7.0 o superior |
| Pipeline | image-text-to-text |
| SHA-256 | `36f97584c293df2b1e2e8daf705670ac1411943450c2e8449c48fd977d48685f` |
| Muestreo por defecto | temperature 1.0, top-p 0.95, top-k 20; protocolo de chat `qwen4`; reasoning effort por defecto `xhigh` en la tarjeta fuente |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal de 35B totales y 3B activos construido sobre Qwen4-35B-A3B, con torre de visión y capacidad de procesar imágenes y vídeo. Agent-Venus añade un ajuste fino orientado a agentes: uso de herramientas, sistemas de archivos, navegadores y control de escritorio (computer use), además de razonamiento y cumplimiento de seguridad. La tarjeta fuente reporta un contexto de 1M tokens. La arquitectura exacta del transformer, la composición del dataset de entrenamiento, el número de tokens vistos y si hubo RLHF, DPO u otro método de alineación no se detallan en la información disponible.

La cuantización se realizó en cuatro pasos sobre el checkpoint BF16 local: recolección de estadísticas de activación de expertos por capa en las 40 capas (1.737.086 tokens con smoltalk / aya / sc2), conversión con `--expert-stats` y `--expert-device cuda` y tabla PLE en IQ4_NL, cuantización de proyecciones densas a int8, cuantización de cabeza de salida a int8 y hyper-connections a FP8 con drafter DFlash2-Agent, y consolidación en `--one-copy`. La decodificación especulativa usa un bloque de 8 tokens (7 nuevos por pasada) desde las capas 19, 23, 27, 31 y 35 del modelo objetivo; los tokens redactados se verifican, de modo que la salida greedy es idéntica bit a bit con o sin drafting. DFlash2 es el drafter por defecto en una tarjeta y MTP en modos multi-tarjeta (seleccionable con `--drafter mtp`).

## Capacidades

- Generación de texto y razonamiento en modo "thinking" configurable (reasoning effort, por defecto `xhigh` en el modelo fuente).
- Comprensión de imagen y vídeo en tareas image-text-to-text, con hasta 16.384 tokens fusionados por imagen y 12.288 por vídeo por defecto.
- Uso de herramientas: tool calling y function calling estilo MCP, con soporte específico para entornos MCP.
- Uso de agentes multi-paso: planificación y ejecución de tareas con archivos, navegador y aplicaciones de escritorio (computer use / GUI).
- Capacidades de seguridad conductual, evaluadas en la tarjeta fuente mediante una batería de 10 benchmarks.
- Multilingüe limitado a inglés y chino.
- Decodificación especulativa integrada (DFlash2 en una GPU, MTP en multi-GPU) con verificación de tokens.
- Concurrencia de hasta 64 peticiones simultáneas mediante la API de Basalt.

## Casos de uso

- Automatización de soporte técnico con acceso a herramientas: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 1M tokens) y llamar a APIs o funciones registradas vía tool calling, encajando en agentes de atención al cliente con historial extenso.
- Agentes de navegación web: la combinación de visión y computer use permite interpretar capturas de pantalla y operar interfaces web dentro de un bucle de agente multi-paso, útil para tareas de extracción o rellenado de formularios.
- Automatización de escritorio (RPA): el modelo puede reconocer ventanas y elementos gráficos y emitir acciones de ratón y teclado, sustituyendo scripts frágiles de automatización.
- Asistencia de programación en pipelines de CI/CD: con function calling puede invocar herramientas de compilación, análisis estático o generación de parches dentro de un flujo automatizado.
- Análisis de documentos con imágenes y vídeo: extracción de información de capturas, diagramas o grabaciones gracias a la torre de visión y al presupuesto de tokens multimedia configurable.
- Agentes de gestión de archivos: búsqueda, clasificación y edición de ficheros en entornos locales mediante herramientas de sistema de archivos.
- Evaluación de seguridad de agentes: el modelo incluye acciones de seguridad y puede usarse como referencia en pipelines de red-teaming o filtrado de acciones de riesgo.

## Benchmarks y rendimiento

Los únicos datos disponibles son las puntuaciones BF16 del modelo fuente (Venus Team), no del paquete cuantizado. No hay cifras publicadas para la versión Basalt NVFP4/int8.

| Benchmark (BF16 fuente) | Qwen4-35B-A3B | Agent-Venus-35BA3B |
|---|---:|---:|
| Media de capacidad (20 benchmarks) | 57,3 | 64,3 |
| MCP-Atlas | 83,0 | 85,7 |
| SkillsBench | 58,9 | 69,9 |
| OSWorld-Verified | 61,2 | 83,1 |
| Seguridad conductual (media de 10 benchmarks) | 77,7 | 81,6 |

## Requisitos de hardware

- Una sola GPU NVIDIA Blackwell (sm_120) es el requisito del motor Basalt; la tarjeta de 32 GB mantiene todos los expertos en VRAM.
- En tarjetas de 16 GB los expertos que no caben permanecen en RAM del sistema, con la penalización de latencia asociada.
- El archivo de pesos ocupa 34,3 GB (31,9 GiB) en disco; el espacio libre debe cubrir también la caché KV (`--kv int8` la reduce).
- Despliegue mediante Basalt 0.7.0 o superior, que expone API compatible con OpenAI y Anthropic y admite hasta 64 peticiones concurrentes.
- La decodificación especulativa DFlash2 reduce la latencia en una tarjeta; en multi-GPU se usa MTP por defecto.
- La visión requiere `--vision dynamic`; sin ella el modelo funciona solo en texto.
- VRAM y throughput exactos no están publicados en la información disponible; la tarjeta fuente no aporta cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Agent-Venus-35B-A3B-Basalt (este) | 35B totales, 3B activos | 1.048.576 | Apache-2.0 | Pack cuantizado NVFP4/int8 para Basalt, GPU Blackwell |
| inclusionAI/Agent-Venus-35BA3B | 35B totales, 3B activos | 1.048.576 | Apache-2.0 | Checkpoint BF16 fuente con visión y uso de agentes |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | No disponible | No disponible | Modelo base sin el ajuste de agentes; medias inferiores en los benchmarks fuente |
| inclusionAI/Agent-Venus-125BA6B | 125B totales, 6B activos | No disponible | No disponible | Variante mayor sobre Qwen3.8-Flash-Next |
| dari-ai/Qwen4-35B-A3B-DFlash2-Agent | Drafter (modelo auxiliar) | No aplica | Apache-2.0 | Drafting especulativo incluido en el paquete |

## Limitaciones y advertencias

- Solo se soportan inglés y chino; el rendimiento en otros idiomas, incluido el castellano, no está documentado.
- El paquete requiere Basalt 0.7.0 o superior y GPU NVIDIA Blackwell; no es portable a llama.cpp, vLLM, Ollama ni TGI sin reconversión.
- Los benchmarks disponibles corresponden al checkpoint BF16, no al archivo cuantizado; la cuantización NVFP4/int8 puede degradar ligeramente las puntuaciones reales.
- El modelo tiene una ventana muy grande (1M tokens), pero la tarjeta fuente fija 8.192 por defecto: sin ajustar `--max-context` no se aprovecha, y con valores altos el consumo de KV crece proporcionalmente.
- Riesgo de alucinación en acciones de agente (especialmente en computer use): cualquier operación destructiva debe ir acompañada de supervisión o herramientas con validación.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base lo es solo según la información del paquete; se recomienda verificar la licencia de inclusionAI/Agent-Venus-35BA3B antes de producción.
- En tarjetas de 16 GB la ejecución con derrame a RAM del sistema puede reducir el throughput de forma significativa; su magnitud no está documentada.
- Este repositorio tiene 0 descargas y 1 "like" en el momento de la consulta: es un pack recién publicado y sin validación comunitaria amplia.
- La información disponible no documenta sesgos específicos; al tratarse de un modelo entrenado mayoritariamente en inglés y chino, es previsible un sesgo lingüístico y cultural hacia esos idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/Agent-Venus-35B-A3B-Basalt
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Modelo Qwen4 base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante mayor: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Drafter DFlash2: https://huggingface.co/dari-ai/Qwen4-35B-A3B-DFlash2-Agent
- Drafter DFlash2 base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Página del proyecto Agent-Venus: https://www.inclusion-ai.org/Agent-Venus/
- Informe técnico: https://arxiv.org/abs/2612.39625
- Benchmarks del modelo fuente: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
