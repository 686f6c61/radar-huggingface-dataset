# AkshaXA/vayu-ai-router-v1

## Resumen

Aegis Router v1 (también publicado como vayu-ai-router-v1) es un modelo de clasificación y enrutamiento construido sobre ModernBERT-base, con 149 millones de parámetros y exportado a ONNX en FP16. Lo desarrolla el usuario AkshaXA y resuelve un problema concreto de las arquitecturas de agentes: decidir, antes de gastar tokens en un LLM grande, qué nivel de modelo necesita un prompt, si es un intento de inyección de prompt y qué herramienta debe invocarse. Todo ello en un único forward bidireccional, sin generación de tokens y sin llamadas externas.

El modelo actúa como puerta de enlace (gateway) de sistema 1: clasifica el prompt en tres niveles de modelo (SLM, Mid, Frontier) con un umbral de confianza calibrado de 0,85 que escala automáticamente a Frontier cuando hay incertidumbre, bloquea prompts adversariales antes de que lleguen al LLM de destino y despacha la intención en cinco clases de herramienta (DIRECT_CHAT, CODE_OPS, RAG_RETRIEVAL, STRUCTURED_SQL, EXTERNAL_API).

Es relevante ahora porque el coste de inferencia y la superficie de ataque de los agentes crecen con cada salto de modelo: un router de 149M que corre en 5,91 ms p50 en una T4 y que se distribuye como proxy compatible con OpenAI permite ahorrar coste y filtrar inyecciones sin añadir latencia perceptible. La licencia Apache 2.0 y la exportación ONNX facilitan su despliegue dentro de VPC sin egreso de datos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional (ModernBERT-base) exportado a ONNX |
| Parámetros totales | 149M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (heredada de ModernBERT) |
| Tipos de cuantización | FP16 (ONNX); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (aegis_router_v1_fp16.onnx) |

## Arquitectura y entrenamiento

El modelo parte de answerdotai/ModernBERT-base, un transformer encoder bidireccional con atención flash y contexto extendido a 8K tokens, y lo exporta a ONNX FP16 para inferencia de baja latencia. No genera texto: en un único forward produce simultáneamente tres cabezas de clasificación (nivel de modelo, guardrail de inyección y clase de herramienta). La innovación técnica principal es el uso de un encoder bidireccional como router de sistema 1, con calibración explícita (ECE de 0,0572) y un umbral de escalado fail-safe a Frontier.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La model card menciona una hoja de ruta hacia una v2 de 300M con backbone híbrido 3:1 Mamba + FlashAttention-2 para enrutamiento lineal en O(N) y defensa contra inyección indirecta en trayectorias de agente de 64K–128K tokens.

## Capacidades

- Clasificación calibrada de nivel de modelo (SLM, Mid, Frontier) con umbral de confianza 0,85 y escalado automático a Frontier ante incertidumbre.
- Guardrail de inyección de prompt: bloqueo duro de prompts adversariales antes de consumir tokens del LLM de destino.
- Despacho de herramientas en cinco clases: DIRECT_CHAT, CODE_OPS, RAG_RETRIEVAL, STRUCTURED_SQL y EXTERNAL_API.
- Inferencia en un único forward bidireccional, sin generación de tokens ni llamadas a APIs externas.
- Ejecución 100% local, incluida en navegador vía WebGPU/WASM.
- Despliegue como proxy compatible con OpenAI (paquete aegis-ai-router) con telemetría SQLite de ROI y precios dinámicos.
- Capacidades multilingües: no disponible.

## Casos de uso

- Gateway de enrutamiento de coste en producción: como proxy compatible con OpenAI, el router decide si un prompt va a un SLM, a un modelo Mid o a Frontier, reduciendo el gasto en prompts simples sin degradar la calidad en los complejos.
- Defensa perimetral contra inyección de prompt: se coloca delante del LLM de destino y bloquea prompts adversariales con una precisión reportada del 99,07%, evitando que lleguen a consumir tokens o a ejecutar herramientas no autorizadas.
- Despacho de herramientas en agentes: clasifica la intención en cinco clases para dirigir la petición al pipeline adecuado (consulta SQL, recuperación RAG, llamada a API externa o chat directo) sin coste de generación.
- Atención al cliente automatizada: el router separa conversaciones triviales (SLM) de las que requieren razonamiento (Frontier) y filtra intentos de manipulación del sistema en el mismo salto.
- Enrutamiento en el borde (edge) o en navegador: con WebGPU/WASM corre íntegramente en el cliente a ~100 ms, útil para asistentes web que no pueden enviar prompts a un servidor externo.
- Telemetría de ahorro en pipelines de CI/CD: el comando `aegis-router report` agrega ahorros contrafactuales, percentiles de latencia e inyecciones bloqueadas, lo que permite auditar el coste del gateway por periodo.
- Filtro previo en pipelines RAG: clasifica consultas como RAG_RETRIEVAL antes de lanzar la búsqueda vectorial, evitando recuperaciones innecesarias en prompts conversacionales.

## Benchmarks y rendimiento

Medidos en una NVIDIA T4 con onnxruntime-gpu (FP16, batch_size=1):

| Métrica | Resultado |
|---|---|
| Latencia p50 / p95 / p99 | 5,91 ms / 8,44 ms / 9,08 ms |
| Throughput (BS=1) | 157,3 req/s |
| Guardrail de inyección de prompt | 99,07% acc (F1 0,9841) |
| Despacho de herramientas (5 clases) | 98,75% acc (Macro-F1 0,9878) |
| Calibración (ECE) | 0,0572 |

No se han publicado comparativas con otros routers en la información disponible. La inferencia en navegador vía WebGPU/WASM ronda los 100 ms por la sobrecarga del entorno.

## Requisitos de hardware

- VRAM estimada: el repo pesa 0,9 GB en FP16; la huella en GPU es inferior a 1 GB, por lo que cabe en cualquier GPU consumer con 2 GB o más.
- GPU recomendadas: NVIDIA T4 para producción de bajo coste (latencia medida de 5,91 ms p50); A100/H100 no aportan ventaja significativa dado el tamaño del modelo; RTX 4090 sobrada para múltiples instancias.
- Cabe en GPU consumer: sí, en cualquier GPU con soporte CUDA (RTX 20xx en adelante) e incluso en CPU con ExecutionProvider de CPU.
- Opciones de despliegue: onnxruntime-gpu, proxy aegis-ai-router (pip install aegis-ai-router), WebGPU/WASM en navegador. No se documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: 5,91 ms p50 y 157,3 req/s en T4 con batch 1.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de routers comparables en la información proporcionada. A modo de referencia estructural:

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| Aegis Router v1 | 149M | 8K | Enrutamiento + guardrail + tool dispatch | Apache 2.0 |
| ModernBERT-base (base) | 149M | 8K | Encoder general | Apache 2.0 |
| Routers propietarios de gateway | no disponible | no disponible | Enrutamiento | propietaria |

No disponible para comparativas de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Techo de contexto de 8K tokens heredado de ModernBERT: adecuado para turnos únicos y multi-turno corto, no para trayectorias de agente largas.
- No defiende contra inyección indirecta en trayectorias multi-turno de 64K–128K; esa capacidad se anuncia para la v2.
- Los benchmarks publicados proceden del propio autor y no se han replicado de forma independiente; tratar las cifras con cautela.
- Riesgo de alucinación de clasificación: un prompt ambiguo puede enrutarse a un nivel incorrecto; el umbral de 0,85 mitiga pero no elimina el fallo.
- Idiomas soportados no documentados; el rendimiento fuera del inglés no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de ModernBERT-base y conviene conservar los avisos de atribución.
- Al ser un clasificador y no un generador, no sustituye al LLM de destino: requiere integrarse en un gateway o proxy.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; madurez y mantenimiento no verificados.

## Enlaces

- Hugging Face: https://huggingface.co/AkshaXA/vayu-ai-router-v1
- Demo en navegador (WebGPU/WASM): https://devxa2602.github.io/AegisRouter/aegisRouter.html
- Repositorio GitHub (gateway y benchmarks): https://github.com/devxa2602/AegisRouter
- Paquete PyPI: https://pypi.org/project/aegis-ai-router/
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
