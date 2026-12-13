# florian862-art/ERNIE-5.5-Flash-Preview-Basalt

## Resumen

ERNIE-5.5-Flash-Preview-Basalt es una conversión no oficial, realizada por la comunidad, del checkpoint `baidu/ERNIE-5.5-Flash-Preview` al formato de archivo único `.basalt`, pensado para el motor de inferencia local Basalt sobre GPUs NVIDIA Blackwell (sm_120). No es un modelo nuevo ni un fine-tune: es un repaquetado determinista de los pesos de Baidu, sin calibración ni reentrenamiento, que preserva los códigos MXFP4 originales de los expertos enrutados bit a bit. El autor del paquete es el usuario de Hugging Face `florian862-art`, sin afiliación con Baidu ni con los mantenedores de Basalt.

Se trata de un modelo de mezcla de expertos (MoE) de gran tamano: 42 capas MoE con 512 expertos cada una, pesos densos en FP8 de bloque 128×128 convertidos a Q8_0, y un drafter especulativo DSpark de 3 etapas incluido en el mismo contenedor. El archivo pesa 166,7 GB (155,3 GiB) y requiere aproximadamente 152,6 GiB de memoria al cargarse, repartidos entre VRAM y RAM del sistema. La ventana de contexto nativa alcanza 1.048.576 tokens mediante YaRN.

Su relevancia es práctica: permite ejecutar un modelo de escala frontier en hardware de consumo (por ejemplo, 2× RTX 5070 Ti de 16 GB) usando RAM del sistema como nivel de expertos, con API compatible con OpenAI y Anthropic. Está publicado bajo licencia Apache-2.0 y soporta únicamente inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA-DSA, Lightning Indexer, HCA y mHC; drafter especulativo DSpark de 3 etapas |
| Parametros totales | no disponible (42 capas MoE × 512 expertos; cifra total no publicada en la información disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (YaRN nativo) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, bit a bit), Q8_0 (proyecciones densas), BF16 (embeddings, cabeza de salida, claves de compresor e indexer), F32 (normas, mHC, sinks, routers) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` v2 (contenedor único: pesos, tokenizador, plantilla de chat y drafter DSpark) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de ERNIE-5.5-Flash-Preview de Baidu: un transformer de mezcla de expertos con 42 capas MoE y 512 expertos por capa, atención MLA-DSA (Multi-head Latent Attention con atención dispersa), un componente denominado Lightning Indexer, y las variantes HCA y mHC en las capas densas. Los pesos densos originales vienen en FP8 con bloques de 128×128; la conversión los dequantiza a F32 y los redondea una sola vez a Q8_0 con el redondeo de referencia de ggml. Los expertos enrutados conservan los códigos MXFP4 nativos (tipo 39: una escala UE8M0 más 16 bytes E2M1 de mitad partida por cada 32 valores) sin modificación.

No se realizó calibración, fine-tuning ni reentrenamiento: todas las etapas son conversiones deterministas de formato. El paquete incluye además el drafter DSpark del mismo checkpoint, con 3 etapas SWA-mHC más una cabeza Markov y de confianza, empaquetado como sección `dspark` verificada por SHA-256. La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original de Baidu.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable mediante `reasoning_effort` (valores `none`, `low`, `medium`, `high`, `max`) y etiquetas think en la plantilla de Baidu.
- Llamada a herramientas en paralelo mediante XML `<ernie:tool_call>`, expuesta a través del servidor de Basalt.
- Decodificación especulativa con el drafter DSpark integrado (hasta 7 tokens por ventana con `--spec 8`); los tokens redactados se verifican, por lo que la salida es la del propio modelo.
- Contexto largo de hasta 1.048.576 tokens, útil para documentos extensos y conversaciones multi-turno.
- Capacidades multilingües limitadas a inglés y chino.
- Sin visión: la release preview de Baidu es solo texto.
- API compatible con OpenAI y Anthropic a través del servidor Basalt.

## Casos de uso

- Procesamiento de documentos extensos: con hasta 1.048.576 tokens de contexto, se puede ingerir un corpus completo (por ejemplo, un expediente o una base de código) en una sola ventana y hacer preguntas sobre él sin chunking.
- Asistentes de código en local: el soporte de tool calling paralelo permite integrar el modelo en flujos de edición y ejecución de herramientas dentro de un IDE o pipeline, manteniendo los datos en hardware propio.
- Atención al cliente bilingüe inglés-chino: conversaciones multi-turno con contexto largo y razonamiento configurable según la complejidad de la consulta, con la API compatible con OpenAI para integrarse en backends existentes.
- Investigación sobre MoE y cuantización: el paquete permite estudiar el comportamiento de un MoE de 512 expertos por capa con expertos en MXFP4 y densos en Q8_0 en una estación de trabajo, sin necesidad de un clúster.
- Despliegue en estaciones con GPUs de consumo: con 2× RTX 5070 Ti de 16 GB y 192 GB de RAM recomendados, se puede servir el modelo en local para prototipado y evaluación.
- Generación aumentada por recuperación (RAG) con contexto masivo: la ventana de 1M tokens y el modo de razonamiento permiten concatenar muchos fragmentos recuperados y razonar sobre ellos en una sola pasada.
- Automatización de agentes multi-paso: el razonamiento con `reasoning_effort` y las llamadas a herramientas XML permiten construir agentes que planifican, invocan funciones y verifican resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que existen notas de arquitectura y benchmarks en la documentación de Basalt (`docs/models/ernie55.md`), pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- Memoria al cargar: aproximadamente 152,6 GiB en total (unos 9,1 GiB en GPU 0 para densos, KV y DSpark; el resto de expertos repartidos entre GPU 0, GPUs peer opcionales y RAM del sistema paginada).
- VRAM: el archivo completo no cabe en una sola GPU de consumo; el motor está diseñado para usar RAM del sistema como nivel de expertos. Con GPUs de 16–32 GB se recomiendan 192 GB de RAM del sistema.
- GPUs: exclusivamente NVIDIA Blackwell (sm_120); el motor Basalt no soporta otras arquitecturas según la información disponible.
- Configuración de referencia del autor: 2× RTX 5070 Ti de 16 GB en modo `peer`.
- KV cache: con `--kv fp8` (por defecto) unos 4,5 KB por token (aproximadamente 1,13 GiB a 262.144 tokens); con `--kv fp16` unos 8,7 KB por token.
- Despliegue: servidor `bin/basalt serve` con configuración JSON; API compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; la decodificación especulativa DSpark reduce el número de pasos de verificación, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-Basalt | MoE 42 capas × 512 expertos (total no disponible) | 1.048.576 tokens | Apache-2.0 | `.basalt` único, solo motor Basalt (Blackwell) |
| baidu/ERNIE-5.5-Flash-Preview (original) | mismos pesos | no disponible en la información | no disponible en la información | safetensors en Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

La información disponible no permite comparar con otros modelos de la misma categoría ni con resultados de rendimiento.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada, patrocinada ni respaldada por Baidu ni por los mantenedores de Basalt; para producción conviene evaluar el checkpoint original.
- Solo texto: la release preview de Baidu no incluye visión.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Requiere hardware NVIDIA Blackwell (sm_120) y el motor Basalt; no es portable a otros runtimes sin reconversión.
- Huella de memoria muy alta (unos 152,6 GiB cargados) y dependencia de RAM del sistema para los expertos que no caben en VRAM, lo que puede degradar la latencia.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de sesgo ni de robustez en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el aviso de la model card recuerda las obligaciones de las secciones 4(b) y 6 sobre modificaciones y marcas.
- El paquete incluye un drafter especulativo; si se desactiva (`--spec 0`) se pierde la aceleración, y su verificación añade complejidad al despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-Basalt
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Motor Basalt (GitHub): https://github.com/jesdga95/basalt
- Sitio de Basalt: https://basalt.jgulfo.com
- PR de soporte ERNIE-5.5-Flash: https://github.com/jesdga95/basalt/pull/687
- Documentación del modelo en Basalt: https://github.com/florian862-art/basalt/blob/feat/ernie55/docs/models/ernie55.md
- Documentación de precisión: https://github.com/florian862-art/basalt/blob/feat/ernie55/docs/precision/ernie55.md
- Ko-fi del autor de la conversión: https://ko-fi.com/florian862art
