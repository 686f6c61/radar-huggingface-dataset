# gizai/Inkling-2-Mini-Gizlang-Q4

## Resumen

Inkling-2-Mini-Gizlang-Q4 es una conversión cuantizada a 4 bits del modelo multimodal `thinkingmachines/Inkling-2-Mini`, publicada por el usuario `gizai` bajo licencia Apache-2.0. El modelo base es un transformer de tipo MoE con arquitectura "looped" (48 visitas de capa), 26.270.601.600 parámetros totales y aproximadamente 3.400 millones de parámetros activos por token, según la model card. Incluye un codificador de visión ViT nativo, lo que lo sitúa en la categoría image-text-to-text.

La conversión emplea el formato propietario `gizlang.llm.2` de codebook de 4 bits y se distribuye empaquetada junto al drafter especulativo `incoai/Inkling-2-Mini-DFlash2`, con el objetivo de reducir el peso de 20,2 GB a 15,54 GB y acelerar la decodificación en GPUs no Blackwell. El paquete se sirve mediante el runtime Gizlang (`@giz/llm`), un binario cerrado gratuito con CLI y toolchain de compilación open source, y expone APIs compatibles con OpenAI y Anthropic.

Su relevancia actual radica en que permite ejecutar un MoE multimodal de 26B con visión en GPUs de consumo de 16-24 GB (RTX 4090, 4080, 5070 Ti) con velocidades de decodificación reportadas de hasta ~237 tok/s en RTX 4090, algo que el checkpoint original en NVFP4/MXFP8/BF16 no consigue con comodidad. No obstante, conviene señalar que los datos de rendimiento proceden exclusivamente de la model card del autor de la cuantización y no de una evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con arquitectura looped (48 visitas de capa) y codificador de visión ViT nativo |
| Parametros totales | 26.270.601.600 (dato real de safetensors) |
| Parametros activos | ~3.400 millones (según model card) |
| Longitud de contexto | Hasta 65.536 tokens en configuración de servicio (`--context 65536`); configuraciones reducidas de 16.384 y 32.768 según VRAM |
| Tipos de cuantizacion | Q4 codebook (`gizlang.llm.2`), 4 bits; el modelo base original usa NVFP4/MXFP8/BF16 mixto |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en el repo; paquete nativo `gizlang.llm.2` para el runtime Gizlang |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con una innovación estructural denominada "looped transformer": las capas se reutilizan en 48 visitas, lo que permite aumentar la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. Con 26,27B parámetros totales y ~3,4B activos por token, la relación de activación es de aproximadamente el 13 %, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. Incorpora además un codificador de visión ViT nativo para entrada de imágenes.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO en el modelo base. La cuantización a Q4 la realiza el autor de esta ficha mediante un codebook por warp-lane que, según la model card, preserva la precisión de razonamiento del upstream (6/6 en AIME y 62/67 en un examen interno multidominio, idénticos al checkpoint NVFP4 original). El paquete incluye un drafter de decodificación especulativa por bloques (DFlash 2) que se activa automáticamente en GPUs de 24 GB o más.

## Capacidades

- Generación de texto y razonamiento multi-paso, incluyendo modo de razonamiento configurable mediante `reasoning_effort`.
- Comprensión de imágenes (image-text-to-text) gracias al codificador ViT nativo.
- Generación de código y matemáticas, con soporte de decodificación especulativa para acelerar estas cargas.
- Tool calling y function calling, expuesto a través de la API compatible con OpenAI Chat Completions.
- Soporte de agentes y flujos multi-paso mediante el protocolo MCP (Model Context Protocol) y compatibilidad con Anthropic (Claude Code).
- Capacidades multilingües en inglés, chino, coreano y japonés, además de cobertura multilingüe general.
- Modo de razonamiento con etiquetas think (mencionado en la model card como soporte de razonamiento).
- API compatible con OpenAI y Anthropic, lo que facilita la integración con clientes existentes.

## Casos de uso

- Asistencia de código en local: un desarrollador puede ejecutar el modelo en una RTX 4090 con 65K de contexto y obtener decodificación de ~200-237 tok/s en Python, integrándolo en editores o terminales mediante la API compatible con OpenAI sin enviar código a la nube.
- Análisis de documentos con imágenes: gracias al codificador ViT, el modelo puede procesar capturas, diagramas o páginas escaneadas junto con texto, útil para extracción de información en pipelines internos con requisitos de privacidad (el runtime declara cero telemetría).
- Agentes autónomos con MCP: la compatibilidad con el Model Context Protocol permite conectarlo a herramientas externas (sistemas de ficheros, APIs) para tareas multi-paso en entornos controlados.
- Atención al cliente multilingüe: con soporte de inglés, chino, coreano y japonés y ventanas de hasta 65K tokens, puede gestionar conversaciones multi-turno con historial largo en mercados asiáticos.
- Razonamiento matemático y verificación: el modo de razonamiento y los resultados reportados en AIME (6/6) lo hacen adecuado para tutoría o resolución asistida de problemas, siempre con verificación humana.
- Despliegue en hardware de consumo: en GPUs de 16 GB (RTX 4070 Ti SUPER, 4080, 5070 Ti) puede servirse con contexto de 16K y 2 slots, lo que habilita prototipado y demos locales sin infraestructura de datacenter.
- Procesamiento por lotes en AMD: en Strix Halo (Radeon 8060S, ROCm) se reportan 47,7 tok/s con decodificación especulativa, suficiente para tareas de generación por lotes en estaciones de trabajo con memoria unificada.

## Benchmarks y rendimiento

Los datos disponibles proceden únicamente de la model card del autor de la cuantización. No se han publicado resultados independientes de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información proporcionada.

| Metrica | RTX 4090 (24 GB) | Radeon 8060S (Strix Halo) | H200 (referencia externa) |
|---|---|---|---|
| Decodificación mono-stream (código/matemáticas) | ~200-237 tok/s (hasta 6,11 tok/step en Python) | 47,7 tok/s (+60 % frente a 29,8 tok/s del NVFP4 original) | 2,0-2,8x de aceleración con drafter (GSM8K 4,96 / HumanEval 4,80 tok/step) |
| Decodificación mono-stream (mediana mixta) | 174 tok/s (frente a 150 tok/s sin drafter) | 40,7 tok/s (sin drafter) | — |
| Throughput de prefill | 2.250-3.088 tok/s (8K-16K); 2.843 tok/s (32K) | 862-882 tok/s (1K); 196 ms TTFT en multi-turno con caché | — |
| Huella de memoria | 15,54 GB | 15,54 GB UMA | — |

Precisión reportada: 6/6 en AIME y 62/67 en un examen interno multidominio, idénticos al upstream NVFP4 según el autor.

## Requisitos de hardware

- VRAM estimada: 15,54 GB para los pesos en Q4; el contexto adicional requiere KV cache (configurable con `--kv 4`).
- GPU recomendadas: RTX 4090/5090 (24 GB) para la configuración completa con 65K de contexto y 8 slots; RTX 4070 Ti SUPER, 4080 o 5070 Ti (16 GB) con contexto de 16K y 2 slots; H200 para referencia con SGLang en BF16.
- AMD: Radeon 8060S (Strix Halo, gfx1151) con ROCm/HIP y 32+ GiB de memoria unificada.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB o más con configuraciones reducidas de contexto y slots.
- Opciones de despliegue: runtime Gizlang (`giz serve`, `giz ai chat`) mediante `npm install -g @gizai/cli` o instalación directa del binario; expone endpoints compatibles con OpenAI y Anthropic. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este formato propietario.
- Latencia y throughput: ver tabla de benchmarks; TTFT de 196 ms en multi-turno con caché en Radeon 8060S.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Gizlang-Q4 | 26,27B totales / ~3,4B activos | Hasta 65.536 | Apache-2.0 | `gizlang.llm.2` (runtime Gizlang) | Cuantización Q4 con drafter DFlash 2 incluido |
| thinkingmachines/Inkling-2-Mini (upstream) | 26,4B totales / 3,4B activos | No disponible | No disponible en la información | NVFP4/MXFP8/BF16 (~20,2 GB) | Checkpoint original; requiere más VRAM y dequantización en GPUs no Blackwell |
| incoai/Inkling-2-Mini-DFlash2 | No disponible | No disponible | No disponible | Drafter especulativo | Complemento de decodificación, no un modelo completo |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Los datos de rendimiento y precisión proceden exclusivamente de la model card del autor de la cuantización; no hay evaluación independiente disponible.
- El runtime `@giz/llm` es un binario cerrado propietario, aunque la CLI y el toolchain sean Apache-2.0; esto limita la auditabilidad completa del stack de inferencia.
- El formato `gizlang.llm.2` es propietario y no es compatible con vLLM, llama.cpp, Ollama o TGI, lo que restringe la portabilidad y el despliegue en infraestructuras estándar.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan medidas específicas de mitigación.
- Sesgos conocidos: no documentados en la información disponible; la cobertura lingüística se limita a en, zh, ko, ja y multilingüe general, sin garantías para otras lenguas.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones de uso del binario cerrado `@giz/llm` deben verificarse por separado.
- El modelo base tiene 26,27B parámetros totales; aunque los activos sean ~3,4B, la memoria requerida para los pesos completos en Q4 es de 15,54 GB, lo que deja poco margen en GPUs de 16 GB para contexto largo.
- Los resultados de AIME (6/6) y del examen interno (62/67) son muestras pequeñas y no constituyen una evaluación robusta de capacidades generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gizai/Inkling-2-Mini-Gizlang-Q4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter especulativo: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Repositorio del toolchain Gizlang: https://github.com/gizai/gizlang
- Plataforma de inferencia: https://gizstack.com/inference
- Manifiestos de releases: https://gizstack.com/api/releases
- Paquetes firmados: https://gizstack.com/packages
- Servicio giz.ai: https://giz.ai
