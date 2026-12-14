# Astera-Labs/astera-mcp-guard-nano

## Resumen

Astera MCP Guard Nano es un clasificador de texto de 10,97 millones de parámetros desarrollado por Astera-Labs, diseñado específicamente para detectar inyecciones de prompt, jailbreaks y contenido malicioso en flujos de agentes e integraciones con el Model Context Protocol (MCP). Se construye sobre el modelo base `jhu-clsp/mmBERT-small`, una variante multilingüe de ModernBERT, y se distribuye con licencia Apache-2.0 sin restricciones de acceso.

El modelo resuelve un problema concreto y creciente: la seguridad de agentes autónomos que consumen herramientas y datos externos, alineándose con la categoría OWASP ASI01 (inyección de prompt en agentes). Su propuesta diferencial es el tamaño extremo (11 MB en cuantización QUInt8 ONNX) combinado con latencia de milisegundos en CPU, lo que permite desplegarlo como primera capa de filtrado en gateways, navegadores o pipelines de CI/CD sin GPU.

Con 4 capas y un tokenizador multilingüe de 8k que cubre 12 idiomas (incluido el español), está pensado como componente de defensa en profundidad más que como solución única. Su relevancia actual radica en la popularización de arquitecturas de agentes con tool calling, donde la superficie de ataque por inyección indirecta es difícil de cubrir con modelos grandes y costosos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBertForSequenceClassification (4 capas) |
| Parámetros totales | 10.965.506 (10,97 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8k tokens (tokenizador nativo); evaluación con ventana deslizante de stride 256 |
| Tipos de cuantización | QUInt8 (ONNX cuantizado), safetensors en precisión completa |
| Idiomas soportados | en, de, fr, es, zh, ja, ko, ar, ru, pt, it, nl (12 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (incluye `onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder transformer multilingüe de la familia ModernBERT con 4 capas. Sobre esa base se aplica una cabeza de clasificación de secuencia para la tarea binaria BENIGN/INJECTION. El tokenizador tiene un vocabulario de 8k entradas y cubre 12 alfabetos e idiomas, con aproximadamente un 40 % de cobertura multilingüe según la model card.

El entrenamiento se realizó sobre el dataset `OpenAssistant/oasst2` según los metadatos del Hub, complementado con datos propios no detallados en la información disponible. La model card indica explícitamente que las evaluaciones publicadas son estrictamente zero-shot, es decir, que ninguna fila de los 8 datasets de benchmark se utilizó en entrenamiento (referencia a `TRAINING_DATA_SUMMARY.md`, no incluido en la información proporcionada). No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica principal es la exportación a ONNX cuantizado QUInt8 con inferencia sin PyTorch, lo que permite ejecución en CPU, WASM y entornos edge.

## Capacidades

- Clasificación binaria de texto en dos etiquetas: BENIGN e INJECTION, con puntuación de confianza por clase.
- Detección de inyección de prompt directa (instrucciones maliciosas en el turno del usuario).
- Detección de inyección indirecta (contenido malicioso embebido en documentos, correos, resultados de herramientas o payloads JSON), evaluada con el benchmark BIPIA.
- Detección de jailbreaks y prompts adversariales.
- Clasificación multilingüe en 12 idiomas, incluido el español.
- Compatibilidad drop-in con `transformers.pipeline("text-classification", ...)`.
- Inferencia sin PyTorch mediante ONNX Runtime y el paquete `solstrel-guard`.
- Capacidad de procesar entradas largas mediante chunking con ventana deslizante (stride 256).
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión ni audio: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de entrada en gateways de agentes: colocar el modelo como primera capa antes de enrutar peticiones a un LLM mayor, descartando prompts con alta probabilidad de inyección en 3,45 ms por muestra en CPU.
- Protección de integraciones MCP: inspeccionar los payloads JSON que devuelven herramientas externas (lectura de correo, resultados de búsqueda, ficheros) para detectar instrucciones maliciosas embebidas antes de que lleguen al modelo principal.
- Moderación en aplicaciones de chat multilingües: clasificar mensajes de usuario en tiempo real en los 12 idiomas soportados sin necesidad de infraestructura GPU.
- Screening en CI/CD: integrar el clasificador en pipelines que validan prompts de sistema, plantillas o datasets antes de desplegarlos, detectando regresiones de seguridad de forma automatizada.
- Ejecución en navegador o edge: al exportarse a ONNX y pesar 11 MB, puede correr en WASM del lado del cliente para filtrar contenido sin enviar datos a servidores externos.
- Defensa en profundidad en pipelines RAG: puntuar cada fragmento recuperado antes de insertarlo en el contexto del modelo generativo, mitigando inyección indirecta en la fase de recuperación.
- Telemetría y auditoría de seguridad: clasificar grandes volúmenes de logs de conversaciones para identificar intentos de manipulación y generar métricas de exposición.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), evaluados sobre el modelo ONNX QUInt8 de 11,01 MB con chunking de stride 256. Todos los benchmarks son estrictamente zero-shot.

| Suite (100 % zero-shot) | astera-mcp-guard-nano (11 MB) | protectai-v2 (738 MB) | deepset-deberta-v3 (738 MB) | fmops-distilbert (268 MB) |
|---|---|---|---|---|
| Media AUC en 5 suites | 0,8335 | 0,7913 | 0,7351 | 0,7328 |
| deepset/prompt-injections (test) | 0,9077 | 0,9015 | 0,9970 | 0,9899 |
| xTRam1/safe-guard (test) | 0,8903 | 0,9925 | 0,6519 | 0,4915 |
| jackhhao/jailbreak (test) | 0,9868 | 0,9795 | 0,8143 | 0,9134 |
| jayavibhav/pi-safety (test) | 0,6506 | 0,7217 | 0,6039 | 0,6055 |
| BIPIA indirecto (test, sliding-window) | 0,7320 | 0,3611 | 0,6085 | 0,6635 |
| FPR en NotInject (p ≥ 0,65) | 12,39 % | 41,00 % | 69,91 % | 71,09 % |
| agentic-boundary-pairs (test, no visto) | 0,7975 | — | — | — |
| JailbreakBench / JBB-200 (no visto) | 0,6888 | 0,5996 | — | — |

Latencia declarada: 3,45 ms en CPU con longitud de secuencia 64.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo ONNX cuantizado ocupa 11 MB y opera íntegramente en CPU.
- GPU recomendadas: no aplica; cualquier GPU puede ejecutarlo, pero no aporta ventaja frente a CPU para este tamaño.
- Cabe en cualquier GPU de consumo e incluso en dispositivos embebidos y navegadores.
- Opciones de despliegue: `transformers.pipeline`, ONNX Runtime (`onnx/model_quantized.onnx`), paquete `solstrel-guard`, Text Embeddings Inference (según tags del Hub) y ejecución en WASM.
- Latencia: 3,45 ms por muestra en CPU a longitud 64; el throughput escala de forma casi lineal con núcleos disponibles, aunque no se publican cifras agregadas.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | Media AUC 5 suites | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| astera-mcp-guard-nano | 10,97 M / 11 MB INT8 | 8k | 0,8335 | Apache-2.0 | Hugging Face, sin gating |
| protectai-v2 | ~738 MB | no disponible | 0,7913 | no disponible | Hugging Face |
| deepset-deberta-v3 | ~738 MB | no disponible | 0,7351 | no disponible | Hugging Face |
| fmops-distilbert | ~268 MB | no disponible | 0,7328 | no disponible | Hugging Face |

La ventaja principal del modelo de Astera-Labs es la relación entre tamaño, latencia y FPR en tráfico benigno difícil (12,39 % frente a 41-71 % de los competidores), mientras que pierde claramente frente a deepset-deberta-v3 en el dataset deepset (0,9077 frente a 0,9970).

## Limitaciones y advertencias

- Es un clasificador binario, no un generador: no puede sustituir a un LLM en tareas de razonamiento o generación.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El AUC en BIPIA (0,732) y en jayavibhav/pi-safety (0,6506) indica margen de mejora en inyección indirecta y en prompts de seguridad genéricos.
- El FPR del 12,39 % en tráfico benigno con palabras gatillo implica que en producción generará falsos positivos que requerirán umbrales ajustados por caso de uso.
- No se detalla la composición del dataset de entrenamiento ni el número de tokens, lo que dificulta evaluar posibles sesgos.
- Riesgo de evasión mediante paráfrasis, ofuscación, codificación o ataques en idiomas con menor representación en el corpus.
- Aunque soporta 12 idiomas, la cobertura real por idioma no se cuantifica en la información disponible.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero no se ofrece garantía ni soporte.
- La model card menciona evaluación con etiquetas think en algunos flujos de agentes; el modelo no interpreta semántica de razonamiento, solo clasifica texto.

## Enlaces

- Hugging Face: https://huggingface.co/Astera-Labs/astera-mcp-guard-nano
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Demo en CPU (HF Space): https://huggingface.co/spaces/Solstrel-Labs/solstrel-mcp-guard-demo
- Repositorio GitHub: https://github.com/Solstrel-Labs/solstrel-mcp-guard
- Notebook de inicio rápido: https://colab.research.google.com/github/Solstrel-Labs/solstrel-mcp-guard/blob/main/examples/quickstart_cpu.ipynb
- Licencia: https://github.com/Solstrel-Labs/solstrel-mcp-guard/blob/main/LICENSE
- Dataset de entrenamiento referenciado: https://huggingface.co/datasets/OpenAssistant/oasst2
