# InVRAM-Labs/Muse-Glimmer-1.5-30B-Gauss8D-12GB-1M

## Resumen

Muse-Glimmer-1.5-30B-Gauss8D-12GB-1M es una compresión propietaria del modelo multimodal denso Muse-Glimmer-1.5-30B de Meta, publicada por InVRAM Labs en diciembre de 2026. El objetivo declarado es ejecutar un modelo denso de 29,78B parámetros con capacidades de texto, imagen y vídeo, además de una ventana de contexto de 1.048.576 tokens, dentro de una única GPU de 12 GB de VRAM (RTX 3060) sin descargar capas a CPU ni SSD.

La pieza técnica central es el formato propietario `.g8d` (Gauss8D), que reduce los pesos del backbone de texto de 55,46 GiB a aproximadamente 8,35 GiB, y un sidecar opcional de visión de 1,80 GiB que se carga capa a capa durante la codificación del prompt y libera toda la VRAM al terminar. Para compensar la penalización de velocidad de un modelo denso en una GPU de 12 GB, InVRAM empaqueta el borrador paralelo DFlash-2 de 5 capas de Meta dentro del mismo contenedor, aplicando decodificación especulativa sin pérdida.

Es relevante ahora porque propone un compromiso poco habitual: contexto de un millón de tokens y multimodalidad completa en hardware de consumo, a cambio de una pérdida medible de calidad en conocimiento enciclopédico amplio (MMLU-200 cae de 84,5% a 75,0%) y de una licencia binaria propietaria que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (backbone de texto + encoder de visión de 50 capas con adaptador), con borrador DFlash-2 de 5 capas para decodificación especulativa |
| Parametros totales | 29,78B (backbone de texto denso); encoder de visión no cuantificado en número de parámetros |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Formato propietario Gauss8D (`.g8d`); pesos de destino ~8,35 GiB, contenedor total 9,17 GiB |
| Idiomas soportados | No disponible (la model card no publica lista de idiomas; los benchmarks citados son en inglés) |
| Licencia | `invram-binary-license` (licencia binaria propietaria de InVRAM Labs); pesos base de Meta bajo licencia Apache según el texto truncado de la model card |
| Formato de pesos | `.g8d` (contenedor propietario InVRAM); requiere el runtime `invram-run >= 0.2.10`; sidecar de visión `Muse-Glimmer-1.5-30B-vision.g8d` (1,80 GiB) |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B de Meta, un transformer denso de 29,78B parámetros con pipeline `image-text-to-text` y `video-text-to-text`. InVRAM Labs no entrena desde cero: aplica una compresión con pérdida sobre los pesos de Meta (factor aproximado de 6,6× en el backbone de texto) y añade un mecanismo de decodificación especulativa. El borrador DFlash-2 es un bloque paralelo de 5 capas que propone bloques de hasta 16 tokens y el modelo objetivo los verifica en paralelo sobre Tensor Cores; según el autor, la distribución de salida es matemáticamente idéntica a la del modelo objetivo, con 4,4–6,4 tokens aceptados por paso en código, matemáticas y OCR visual.

No hay información en la model card sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre fases de RLHF o DPO. El modelo base se distribuye como `Muse-Glimmer-1.5-30B` y `Muse-Glimmer-1.5-30B-assistant`, lo que sugiere una variante afinada para uso conversacional o de asistente, pero no se detalla el proceso.

La innovación destacable es la gestión de memoria: el encoder de visión de 50 capas se transmite capa a capa bajo demanda durante la codificación del prompt (0,69–0,88 s en RTX 3060) y se libera por completo antes de la decodificación (0,0 MiB de VRAM en reposo). Para contextos superiores a 768K tokens en tarjetas de 12 GB, el runtime aparca automáticamente el borrador de 0,81 GiB en RAM del host para que la caché KV completa quepa en 11,30 GiB.

## Capacidades

- Generación de texto conversacional en inglés según los benchmarks publicados.
- Razonamiento matemático: 49/50 en GSM8K-50 (98,0%).
- Generación de código: 36/40 en HumanEval-40 (90,0%).
- Tool calling y function calling con JSON estricto: 20/20 en ToolCall-20, sin bucles.
- Comprensión de imagen: preguntas y respuestas visuales con codificación de ~0,7 s.
- Comprensión de vídeo: clips de múltiples fotogramas (probado con 10 fotogramas).
- Recuperación en contexto largo: 4/4 en NIAH en 16K, 32K, 64K y 128K.
- Decodificación especulativa sin pérdida mediante DFlash-2 integrado.
- Compatibilidad con clientes OpenAI-compatible (bloques `image_url` y `video`) y Anthropic-compatible (por ejemplo, Claude Code).
- Modo de contexto ultra-largo de hasta 1.048.576 tokens con gestión automática de memoria.
- No se documentan capacidades de audio, thinking mode explícito ni otros idiomas distintos del inglés.

## Casos de uso

- Asistentes de código en local: el modelo mantiene 90% en HumanEval-40 y 20/20 en tool calling estricto, por lo que puede integrarse como backend de agentes de programación (Claude Code, Cursor, Cline) mediante el endpoint Anthropic-compatible en `http://127.0.0.1:8088`, sin salida de datos a la nube.
- Análisis de documentos extensos en una sola pasada: con 1.048.576 tokens de contexto y 4/4 en NIAH hasta 128K, permite resumir o consultar contratos, informes o bases de código completas sin trocear, algo inviable en GPUs de 12 GB con modelos densos convencionales.
- Preguntas y respuestas sobre imágenes en estaciones de trabajo modestas: el sidecar de visión codifica la imagen en 0,69–0,75 s y libera la VRAM antes de decodificar, lo que permite OCR, descripción de capturas o inspección de documentos escaneados en una RTX 3060.
- Análisis de vídeo de clips cortos: con 23,11 tok/s y 0,88 s de codificación para 10 fotogramas, es adecuado para revisión de clips de vigilancia, extracción de información de grabaciones breves o moderación de contenido en entornos sin GPU de datacenter.
- Automatización de tareas con herramientas en entornos air-gapped: el tool calling 20/20 sin bucles y el despliegue completamente local permiten orquestar APIs internas, consultas a bases de datos o ejecución de comandos en redes aisladas con requisitos de cero retención.
- Tutoría o resolución de problemas matemáticos paso a paso: el 98% en GSM8K-50 lo hace viable para asistencia educativa en problemas aritméticos de varios pasos, siempre que se acepte la pérdida de calidad en conocimiento general.
- Prototipado multimodal en investigación con presupuesto de hardware limitado: permite validar pipelines de imagen-texto y vídeo-texto con un modelo de 30B denso en una sola GPU de consumo, antes de escalar a hardware mayor.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en una RTX 3060 de 12 GB con límite de potencia de 115 W en estado P2:

| Benchmark | Muse-Glimmer-1.5-30B BF16 | InVRAM 12GB-1M |
|---|---|---|
| MMLU-200 | 84,5% | 75,0% |
| GSM8K-50 | No disponible | 49/50 (98,0%) |
| HumanEval-40 | No disponible | 36/40 (90,0%) |
| ToolCall-20 (JSON estricto) | 20/20 (100%) | 20/20 (100%, sin bucles) |
| NIAH (16K/32K/64K/128K) | No disponible | 4/4 (100%) |
| Perplejidad WT2-8K | 8,30 | 10,18 |
| Paridad de embedding de visión vs BF16 | 1,000 | 0,973 (imagen) / 0,977 (vídeo) |

Rendimiento medido en RTX 3060 12GB a 115 W:

| Escenario | Tokens por segundo | VRAM pico |
|---|---|---|
| Preguntas sobre imagen | 44,37–49,88 | 9,95 GiB |
| Preguntas sobre vídeo (10 fotogramas) | 23,11 | 10,13 GiB |
| Matemáticas (texto) | 45,63 | No disponible |
| Código (texto) | 33,97–39,04 | No disponible |
| Chat en inglés (texto) | 25,80–33,47 | 9,78 GiB |

El autor indica que la decodificación especulativa acepta más tokens por paso en código, matemáticas y OCR visual (4,4–6,4 tok/paso) que en prosa abierta (aproximadamente 3,3–4,5 tok/paso). No hay benchmarks comparativos con modelos de terceros en la información disponible.

## Requisitos de hardware

- VRAM mínima para inferencia solo de texto: 9,17 GiB de pesos más caché KV; el contenedor completo ocupa 11,86 GiB en disco.
- VRAM con visión: 9,95 GiB de pico en preguntas sobre imagen y 10,13 GiB en vídeo de 10 fotogramas; el sidecar de visión suma 1,80 GiB en disco.
- Contexto completo de 1M tokens: 11,30 GiB asignados y 11,63 GiB utilizables en una tarjeta de 12 GB; por encima de 768K el borrador de 0,81 GiB se aparca en RAM del host.
- GPU mínima recomendada: RTX 3060 de 12 GB, RTX 4070, RTX 5070.
- GPUs de mayor gama (4070, 4090, 5090) escalan en velocidad según el ancho de banda de memoria, según el autor.
- No cabe en GPUs de 8 GB ni en tarjetas de 12 GB con menos memoria utilizable que 11,63 GiB.
- Opciones de despliegue: exclusivamente el runtime propietario `invram-run >= 0.2.10` (`invram-run serve`), con API OpenAI-compatible en `/v1` y API Anthropic-compatible. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: 25,80–49,88 tok/s según la modalidad en RTX 3060 a 115 W; latencia de codificación visual de 0,69–0,88 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | VRAM mínima | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InVRAM Muse-Glimmer-1.5-30B-12GB-1M | 29,78B densos (comprimidos a ~8,35 GiB) | 1.048.576 | 12 GB | InvRAM binary license (propietaria) | Hugging Face, runtime propietario |
| Meta Muse-Glimmer-1.5-30B BF16 | 29,78B densos | No especificado | 80 GB (59,04 GiB con visión) | Apache (según model card base) | Hugging Face, ecosistema estándar |
| Meta Muse-Glimmer-1.5-30B INT4/NVFP4 | 29,78B densos | No especificado | 24 GB (14,9–16,2 GiB) | Apache (según model card base) | Hugging Face, ecosistema estándar |

La comparativa se limita a las variantes del mismo modelo base porque la model card no cita alternativas de otros fabricantes. Frente a las versiones oficiales de Meta, la propuesta de InVRAM reduce la VRAM mínima de 80 GB o 24 GB a 12 GB, pero pierde 9,5 puntos en MMLU-200 y aproximadamente 1,9 puntos de perplejidad en WT2-8K, y queda atada a un runtime propietario. Para usuarios con GPU de 24 GB o superior, las versiones oficiales en INT4/NVFP4 ofrecen mejor calidad con licencia Apache.

## Limitaciones y advertencias

- Pérdida de calidad medible en conocimiento general: MMLU-200 baja de 84,5% a 75,0% y la perplejidad WT2-8K sube de 8,30 a 10,18 respecto al BF16.
- La licencia `invram-binary-license` es propietaria y el texto de licencia completo no está disponible en la información proporcionada; el uso comercial, la redistribución y el entrenamiento derivado requieren revisión legal antes de producción.
- Dependencia total del runtime propietario `invram-run`: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, lo que impide integrarlo en stacks estándar y crea riesgo de bloqueo con el proveedor.
- El formato `.g8d` no es un estándar abierto; la compatibilidad futura con versiones de runtime o con otros modelos no está garantizada.
- La velocidad depende de la predictibilidad del prompt: la decodificación especulativa rinde menos en prosa abierta (3,3–4,5 tok/paso) que en código o matemáticas.
- Por encima de 768K tokens en tarjetas de 12 GB, el borrador se aparca en RAM del host, lo que puede degradar la latencia en contextos cercanos al millón de tokens.
- No se publica lista de idiomas soportados; los benchmarks son en inglés y no hay evidencia de rendimiento en castellano.
- La model card no documenta sesgos, tasas de alucinación ni evaluación de seguridad.
- El modelo tiene 17 descargas y 0 likes en Hugging Face; el ecosistema de usuarios y la validación independiente son mínimos.
- El texto de la licencia base de Meta aparece truncado en la model card ("licensed under Ap"), por lo que no se puede confirmar la compatibilidad exacta entre la licencia upstream y la binaria de InVRAM.
- La cifra de 20/20 en tool calling y los benchmarks propios están medidos por el autor; no hay verificación independiente disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InVRAM-Labs/Muse-Glimmer-1.5-30B-Gauss8D-12GB-1M
- Sitio del autor: https://invram.ai
- Contacto comercial: enterprise@invram.ai
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card, sin URL directa disponible)
- Modelo base asistente: meta-models/Muse-Glimmer-1.5-30B-assistant (referenciado en la model card, sin URL directa disponible)
- Guía para agentes de código: AGENTS.md (referenciado en la model card, sin URL directa disponible)
- Licencia: archivo LICENSE en el repositorio de Hugging Face (enlace no disponible)
