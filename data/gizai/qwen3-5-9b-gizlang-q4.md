# gizai/Qwen3.5-9B-Gizlang-Q4

## Resumen

Qwen3.5-9B-Gizlang-Q4 es un paquete de pesos cuantizados del modelo Qwen/Qwen3.5-9B, publicado por el usuario gizai bajo el formato propietario gizstack. No se trata de un checkpoint estándar en safetensors, GGUF ni NVFP4: emplea lineales de 4 bits con codebook, cabeza LM de 6 bits y decodificación especulativa MTP integrada, y solo puede cargarse con el motor de inferencia @giz/llm, un binario cerrado distribuido bajo la GizStack Inference Free License. La arquitectura subyacente del modelo base combina 24 capas de atención lineal Gated DeltaNet con 8 capas de atención completa, una torre de visión nativa y una cabeza MTP para predicción multi-token.

El paquete ocupa 7,43 GB y reduce el checkpoint BF16 original de aproximadamente 19 GB en un factor de 2,6, permitiendo que los pesos y más de 120.000 posiciones de caché KV de 4 bits quepan en una GPU de consumo de 8 GB. Según el autor, alcanza unos 193 tok/s en decodificación de un solo flujo y 359 tok/s en concurrencia 2 sobre una RTX 4060 Laptop, con una tasa de aceptación MTP del 56 % frente a los 51 tok/s sin borrador.

Es relevante ahora porque demuestra una vía de despliegue de un modelo multimodal de 9B con contexto largo en hardware muy modesto, a costa de atarse a un runtime cerrado y a un ecosistema propio (GizStack, Gizlang, API compatible con OpenAI, Anthropic y MCP). Para evaluación técnica conviene separar el modelo base Qwen3.5-9B, de licencia Apache-2.0, del formato y motor de gizai, cuyos términos de uso son distintos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 24 capas Gated DeltaNet (atención lineal) + 8 capas de atención completa + 1 capa MTP; torre de visión nativa (Qwen3_5ForConditionalGeneration) |
| Parametros totales | 5.425.826.960 (metadatos del Hub); el autor cita 9B como denominación comercial del modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 131.072 tokens según configuración de servidor; el autor reporta 118K–122,5K posiciones KV de 4 bits en 8 GB de VRAM |
| Tipos de cuantizacion | Q4 (lineales de 4 bits con codebook) + cabeza LM de 6 bits; caché KV conmutable a 2, 4 u 8 bits (--kv 2/4/8) |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | apache-2.0 (pesos); el motor de inferencia @giz/llm es binario cerrado bajo GizStack Inference Free License |
| Formato de pesos | gizstack (ramas cb4/main); safetensors internos (model.safetensors 6.510.158.272 B, visual.safetensors 912.053.704 B); no compatible con GGUF, NVFP4 ni FP8 estándar |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura híbrida de 32 capas: 24 capas de Gated DeltaNet, un mecanismo de atención lineal con estado recurrente que reduce el coste de contexto largo, y 8 capas de atención completa que preservan la capacidad de recuperación exacta. Incorpora además una cabeza de Multi-Token Prediction (MTP) que actúa como borrador para decodificación especulativa, y una torre de visión que habilita la entrada image-text-to-text. El paquete de gizai no reentrena el modelo: cuantiza los lineales a 4 bits con codebook y la cabeza LM a 6 bits, y reorganiza los pesos por niveles (lineales residentes en GPU, embeddings y visión en niveles separados).

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base en la información proporcionada. La innovación destacable del paquete es la combinación de cuantización codebook con decodificación especulativa MTP nativa, que el autor cifra en una aceleración de 3,8× en decodificación sobre una GPU de 8 GB, junto con el soporte de caché KV de 2 bits (--kv 2) y la opción --script-guard para bloquear fugas entre alfabetos sin ralentizar el borrador MTP.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno en inglés, chino, coreano, japonés y otros idiomas.
- Comprensión de imágenes (image-text-to-text) mediante torre de visión nativa.
- Entrada de vídeo a través de las APIs compatibles con OpenAI y Anthropic (añadido en v0.2.2).
- Tool calling y function calling, con soporte del protocolo MCP (Model Context Protocol).
- Razonamiento multi-paso y modo thinking (el autor menciona etiquetas think preservadas durante el filtrado de script-guard).
- Decodificación especulativa MTP integrada para acelerar la generación.
- Servidor compatible con las APIs de OpenAI y Anthropic, con reporte de capacidades en /v1/models (vision, video, tool_calling, reasoning).
- Concurrencia mediante slots (hasta 16 en configuraciones de 12–24 GB) y cancelación instantánea de conexión.

## Casos de uso

- Asistente local con contexto largo: con 65.536 tokens de contexto y 4 slots en una GPU de 8 GB, permite mantener conversaciones multi-turno extensas o procesar documentos largos sin salir del equipo.
- Análisis de documentos con imágenes: la torre de visión permite extraer información de capturas, diagramas o páginas escaneadas combinadas con texto en el mismo prompt.
- Automatización de agentes con herramientas: el soporte de tool calling y MCP facilita integrar el modelo en flujos de agente que consultan APIs externas o ejecutan acciones multi-paso.
- Procesamiento de vídeo en pipelines de análisis: la entrada de vídeo vía API compatible con OpenAI permite clasificar o resumir clips en aplicaciones de monitorización o archivado.
- Desarrollo sobre hardware de consumo: un equipo con RTX 4060 Laptop puede servir un modelo multimodal de 9B a velocidades interactivas, útil para prototipado y demos sin infraestructura cloud.
- Atención al cliente multilingüe: el soporte de en, zh, ko, ja y otros idiomas permite desplegar un asistente que responde en el idioma del usuario con contexto de conversación amplio.
- Evaluación comparativa de runtimes: sirve como banco de pruebas para medir latencia de prefill (1.532 tok/s reportados en 1K prefill) y throughput en distintos hardwares (NVIDIA, ROCm, Metal).

## Benchmarks y rendimiento

Datos de rendimiento reportados por el autor (no son benchmarks académicos estándar):

| Escenario | Hardware | Configuración | Decodificación 1 flujo | Multi-flujo / prefill | KV en VRAM |
|---|---|---|---|---|---|
| Gizstack Q4 / Q6-head + MTP | RTX 4060 Laptop (sm_89, 8 GB) | --slots 4 --context 65536 --kv 4 | ~193 tok/s (MTP 56 % aceptación) | 359 tok/s (c2); 1.532 tok/s (prefill 1K) | 118K–122,5K posiciones (1,47 GB libres) |
| Gizstack Q4 / Q6-head + MTP | AMD Radeon 8060S (Strix Halo, gfx1151) | --slots 4 --context 32768 --kv 4 | ~48 tok/s (greedy) | 886–895 tok/s (prefill 1K) | Contexto UMA completo |
| Sin borrador MTP | RTX 4060 Laptop | — | 51 tok/s | — | — |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 8 GB suficientes para pesos (6,51 GB) y 118K–122,5K posiciones KV de 4 bits con 1,47 GB libres; 12–24 GB permiten 16 slots y caché KV de 8 bits.
- GPU recomendadas: RTX 4060 Laptop, RTX 3060 Ti, RTX 4070 Laptop (8 GB); RTX 4090 y A100/H100 para mayor concurrencia y contexto completo.
- Cabe en GPU de consumo: sí, en GPUs de 8 GB; también en AMD Strix Halo (ROCm) y Apple Silicon (Metal).
- Opciones de despliegue: exclusivamente el motor @giz/llm mediante el CLI giz (npm install -g @gizai/cli o instalador directo). No carga en vLLM, Transformers ni llama.cpp.
- Latencia y throughput: ~193 tok/s en decodificación de un solo flujo y 1.532 tok/s en prefill de 1K sobre RTX 4060 Laptop; ~48 tok/s en Radeon 8060S. El autor reporta reducción de latencia de prefill en /monitor de 1,4 s a 0,07 s en la versión v0.1.8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Gizlang-Q4 | 5.425.826.960 (metadatos) | Hasta 131.072 (según configuración) | gizstack, solo @giz/llm | Pesos Apache-2.0; motor cerrado | Hugging Face (95 descargas) |
| Qwen/Qwen3.5-9B (base) | 9B (denominación) | no disponible en la información | safetensors BF16 (~19 GB), Transformers/vLLM | Apache-2.0 | Hugging Face |
| gizai/Qwen4-35B-A3B-Gizlang-NV4 | MoE 35B-A3B | no disponible | gizstack NV4 | no disponible | Hugging Face (citado por el autor) |
| Ornith-1.5-9B-Gizlang-Q4 | 9B (mismas formas tensoriales) | no disponible | gizstack Q4 | no disponible | Hugging Face (citado por el autor) |

## Limitaciones y advertencias

- El formato gizstack no es estándar: vLLM, Transformers y llama.cpp no pueden cargarlo, lo que impide reutilizar tooling habitual y ata el despliegue al runtime de gizai.
- El motor de inferencia @giz/llm es un binario cerrado bajo la GizStack Inference Free License; el compilador, runtime y CLI son Apache-2.0, pero el motor no es auditable ni modificable.
- La licencia Apache-2.0 se aplica a los pesos; conviene verificar los términos del motor cerrado antes de un uso comercial en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad ni benchmarks académicos en la información disponible.
- Idiomas soportados limitados a en, zh, ko, ja y multilingüe genérico; el rendimiento en castellano no está documentado.
- El paquete depende de la arquitectura Qwen3.5-9B; los datos de rendimiento proceden del autor y no de una evaluación independiente.
- La cuantización a 4 bits con codebook y la caché KV a 2 bits pueden degradar la calidad respecto al BF16 original; el autor no publica métricas de degradación.
- El repositorio tiene 95 descargas y 0 likes, lo que indica una adopción muy baja y escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gizai/Qwen3.5-9B-Gizlang-Q4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del toolchain: https://github.com/gizai/gizlang
- Documentación de formatos: https://gizstack.com/docs/platform/llm-formats
- Licencia del motor: https://gizstack.com/license
- Changelog: https://gizstack.com/changelog
- Benchmarks del autor: https://bench.gizstack.com
- Servicio giz.ai: https://giz.ai
- Modelo MoE relacionado: https://huggingface.co/gizai/Qwen4-35B-A3B-Gizlang-NV4
- Instalador: https://gizstack.com/install
