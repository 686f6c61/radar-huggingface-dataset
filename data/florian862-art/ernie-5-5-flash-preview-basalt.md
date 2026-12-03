# florian862-art/ERNIE-5.5-Flash-Preview-Basalt

## Resumen

ERNIE-5.5-Flash-Preview-Basalt es una conversión comunitaria no oficial del modelo `baidu/ERNIE-5.5-Flash-Preview` al formato de fichero único `.basalt`, pensado para el motor de inferencia local Basalt sobre GPUs NVIDIA Blackwell (sm_120). No lo publica Baidu, sino el usuario `florian862-art`, y su función es empaquetar los pesos originales en un único contenedor autocontenido que incluye pesos, tokenizador, plantilla de chat y un drafter especulativo DSpark de tres etapas.

El modelo base es un transformer de mezcla de expertos (MoE) de gran tamano, con 42 capas MoE y 512 expertos enrutados por capa, cuantizados en MXFP4 con escalas UE8M0. La conversión preserva esos códigos MXFP4 bit a bit y dequantiza las proyecciones densas FP8 a Q8_0. El resultado es un fichero de 166,7 GB (155,3 GiB) que se carga con aproximadamente 152,6 GiB de memoria, repartiendo los expertos entre VRAM de una o varias GPUs Blackwell y RAM del sistema.

La relevancia actual está en que permite ejecutar un modelo de escala frontier en hardware de consumo o estaciones de trabajo modestas mediante offloading de expertos, con contexto nativo de hasta 1.048.576 tokens, modo de razonamiento configurable y tool calling paralelo. Es una pieza de infraestructura para desarrolladores que quieran probar ERNIE-5.5-Flash en local sin depender de la API de Baidu.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (42 capas MoE, 512 expertos enrutados por capa; componentes HCA, MLA-DSA, Lightning Indexer, shared experts) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (YaRN nativo; `--max-context`) |
| Tipos de cuantizacion | MXFP4 para expertos enrutados (bit a bit); Q8_0 para proyecciones densas; BF16 para embeddings, cabeza de salida y claves de compresor/indexer; F32 para normas, mHC, sinks y routers |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` v2 (fichero único; contiene pesos, tokenizador, plantilla de chat y drafter DSpark) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 42 capas MoE y 512 expertos enrutados por capa, junto con expertos compartidos y proyecciones densas. La conversión conserva los códigos MXFP4 nativos de Baidu (tipo 39: una escala UE8M0 y 16 bytes E2M1 de mitad partida por cada 32 valores) sin recalibración ni reentrenamiento. Las proyecciones densas de 128×128 en FP8 se dequantizan a F32 y se redondean una sola vez a Q8_0 con el redondeo de referencia de ggml. El fichero incluye además un drafter especulativo DSpark de tres etapas (SWA-mHC) con cabeza Markov y de confianza, empaquetado como sección `dspark` verificada por SHA-256.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. La innovación técnica destacable de esta conversión es el empaquetado en un único fichero con drafter integrado, la decodificación especulativa de hasta 7 tokens por ventana (`--spec 8`, verificados contra el modelo principal) y la gestión de memoria que reparte expertos entre GPU 0, GPUs peer opcionales y RAM del sistema paginada.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento explícito mediante `<ernie:think>` con `reasoning_effort` configurable en cinco niveles: `none`, `low`, `medium`, `high`, `max`.
- Tool calling paralelo mediante XML `<ernie:tool_call>` a través del servidor.
- API compatible con OpenAI y Anthropic, lo que facilita la integración con clientes existentes.
- Decodificación especulativa con drafter DSpark de tres etapas (hasta 7 tokens por ventana, verificados).
- Contexto largo nativo de hasta 1.048.576 tokens con YaRN.
- Sin capacidades de visión: la release preview de Baidu es solo texto.
- No se documentan capacidades de audio ni otras modalidades.

## Casos de uso

- Procesamiento de documentos largos: con hasta 1.048.576 tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de código extensas en una sola pasada sin chunking, usando `--kv fp8` para mantener el coste de KV en ~4,5 KB por token.
- Asistente de razonamiento configurable: el `reasoning_effort` permite ajustar el coste computacional por consulta, usando `low` o `none` para tareas simples y `high` o `max` para problemas de análisis complejos, lo que resulta útil en pipelines con presupuesto de latencia variable.
- Automatización de agentes con herramientas: el soporte de `<ernie:tool_call>` paralelo y la API compatible con OpenAI/Anthropic permiten conectarlo a frameworks de agentes existentes para orquestar llamadas a APIs, consultas a bases de datos o ejecución de comandos.
- Desarrollo y pruebas en local: al ejecutarse sobre GPUs Blackwell de consumo (16–32 GB) con offloading a RAM, sirve para validar prompts, plantillas y flujos de agente contra un modelo de escala grande antes de desplegar en infraestructura mayor.
- Atención al cliente bilingüe inglés-chino: el modelo cubre ambos idiomas de forma nativa, adecuado para entornos de soporte con clientes en esas dos lenguas y conversaciones multi-turno largas.
- Investigación en cuantización e inferencia: al preservar los códigos MXFP4 bit a bit y documentar la conversión FP8 a Q8_0, el fichero sirve como referencia reproducible para estudiar el impacto de la cuantización en modelos MoE grandes.
- Generación de código y análisis técnico: aunque no se documentan benchmarks específicos, el modelo base está orientado a generación de texto y razonamiento, y su integración con tool calling permite usarlo en pipelines de revisión o generación asistida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~9,1 GiB en GPU 0 para pesos densos, KV y DSpark; el resto de expertos (~152,6 GiB en total cargado) se reparte entre GPU 0, GPUs peer opcionales y RAM del sistema.
- GPU recomendadas: NVIDIA Blackwell (sm_120). Para GPUs de 16–32 GB se recomienda al menos 192 GB de RAM del sistema.
- Cabe en GPU de consumo Blackwell de 16 GB en modo peer con dos tarjetas, o en una sola tarjeta con offloading masivo a RAM.
- Opciones de despliegue: exclusivamente el motor Basalt (`bin/basalt serve`), con API compatible con OpenAI y Anthropic. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- KV cache: `--kv fp8` (por defecto) usa ~4,5 KB por token (~1,13 GiB a 262.144 de contexto); `--kv fp16` usa ~8,7 KB por token.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-Basalt | no disponible (MoE, 42 capas × 512 expertos) | 1.048.576 | Apache-2.0 | `.basalt` | Conversión comunitaria, solo motor Basalt, solo GPUs Blackwell |
| baidu/ERNIE-5.5-Flash-Preview | no disponible | no disponible en la información | Apache-2.0 | safetensors | Modelo original de Baidu, texto solo, en/zh |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada, patrocinada ni respaldada por Baidu ni por los mantenedores de Basalt; cualquier problema de calidad debe atribuirse a la conversión y no al modelo original.
- Solo texto: la release preview de Baidu no incluye visión, por lo que esta conversión tampoco.
- Solo inglés y chino: no se documenta soporte para castellano ni otros idiomas.
- Dependencia de hardware: requiere GPUs NVIDIA Blackwell (sm_120); no funciona en arquitecturas anteriores ni en CPU.
- Dependencia de software: solo se ejecuta con el motor Basalt, lo que limita la portabilidad frente a ecosistemas como llama.cpp, vLLM u Ollama.
- Requisitos de memoria elevados: ~152,6 GiB cargados; en GPUs de 16–32 GB se necesitan al menos 192 GB de RAM del sistema y el rendimiento dependerá del ancho de banda de la RAM para los expertos offloaded.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de fidelidad en esta conversión.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero el aviso de la model card recuerda que los derechos de autor del modelo original son de Baidu y que la conversión debe cumplir las secciones 4(b) y 6 de la licencia.
- Integridad del fichero: se proporciona un SHA-256 para verificar la descarga; conviene comprobarlo antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-Basalt
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Sitio de Basalt: https://basalt.jgulfo.com
- PR de soporte ERNIE-5.5-Flash: https://github.com/jesdga95/basalt/pull/687
- Documentación del modelo en Basalt: https://github.com/florian862-art/basalt/blob/feat/ernie55/docs/models/ernie55.md
- Documentación de precisión: https://github.com/florian862-art/basalt/blob/feat/ernie55/docs/precision/ernie55.md
- Licencia Apache-2.0: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview/blob/main/LICENSE
