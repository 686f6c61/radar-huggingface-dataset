# gpustack/Muse-Glimmer-1.5-30B-MLX-8bit-dynamic

## Resumen

Muse-Glimmer-1.5-30B-MLX-8bit-dynamic es una cuantización dinámica de 8 bits del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por gpustack en formato MLX nativo para Apple Silicon. El checkpoint combina precisión mixta con empaquetado afín estándar de MLX (group_size = 64, método rtn) y per-module precision overrides definidos en config.json, con un peso total de aproximadamente 33,49 GiB repartido en 12 shards de safetensors alineados a cabeceras de 64 bytes.

El modelo resuelve la necesidad de ejecutar un modelo de 30.000 millones de parámetros con capacidades de visión (pipeline image-text-to-text) en hardware Apple Silicon, manteniendo el vision tower completo en BF16 sin cuantizar y preservando lm_head y embed_tokens en BF16 para no degradar la calidad de proyección de vocabulario y de entrada. Además, incluye bajo el directorio speculator/ el drafter meta-models/Muse-Glimmer-1.5-30B-assistant, habilitando decodificación especulativa automática mediante Genie, el motor de inferencia de gpustack para Apple Silicon.

Es relevante ahora porque permite desplegar localmente un modelo multimodal de 30B en Macs con memoria unificada, con licencia Apache 2.0 en el modelo base y en el drafter, y con un runtime de un solo binario que gestiona el tamaño de contexto UMA, la caché de prefijos radix sin copia y la carga automática del speculator.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (muse_glimmer) con vision tower; cuantizacion MLX affine group_size=64, method rtn |
| Parametros totales | 30B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit dynamic (preset q8-dynamic); BF16 sin cuantizar en lm_head, embed_tokens, vision_tower, norms, vision adapter/projection y 4 layer RMSNorms |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (12 shards, cabeceras alineadas a 64 bytes), ~33,49 GiB |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo base meta-models/Muse-Glimmer-1.5-30B, que emplea la arquitectura muse_glimmer con un vision tower acoplado para tareas de image-text-to-text. La cuantización aplica empaquetado affine de MLX con group_size = 64 y método rtn a las proyecciones restantes, mientras que las capas críticas (lm_head, embed_tokens, vision_tower completo, normas, adaptador/proyección de visión y 4 layer RMSNorms) se conservan en BF16 mediante overrides por módulo en config.json. Los tensores se empaquetan en safetensors alineados a bloques de 64 bytes sin claves de relleno virtual.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La innovación destacable del paquete es la inclusión del drafter meta-models/Muse-Glimmer-1.5-30B-assistant en speculator/ para decodificación especulativa, junto con la integración nativa en Genie, que enruta kernels Metal/Metal 4 según hardware, ajusta automáticamente el contexto en memoria unificada y aplica caché de prefijos radix sin copia.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline image-text-to-text).
- Comprensión de imágenes y texto combinados mediante el vision tower preservado en BF16.
- Decodificación especulativa automática con el drafter incluido en speculator/.
- Inferencia local en Apple Silicon mediante MLX y mlx-vlm.
- Soporte de cuantización mixta con overrides por módulo para preservar capas sensibles.
- Capacidades de tool calling, agentes, razonamiento extendido o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede procesar imágenes junto con instrucciones de texto en un flujo conversacional, aprovechando el vision tower en BF16 para mantener fidelidad visual sin depender de la nube.
- Análisis de documentos con imágenes: descripción y extracción de información de capturas, gráficos o diagramas en un entorno de escritorio con memoria unificada, usando Genie como servidor local.
- Prototipado de aplicaciones image-text-to-text: desarrolladores que necesitan validar pipelines multimodales en Apple Silicon antes de escalar a GPU, con el checkpoint ya cuantizado y listo para mlx-vlm.
- Servicio de inferencia local con caché de prefijos: despliegue con `genie serve` para atender peticiones repetidas con prompts largos compartidos, reduciendo recomputación gracias a la caché radix sin copia.
- Generación asistida con decodificación especulativa: escenarios de baja latencia interactiva donde el drafter incluido acelera la generación token a token en hardware Apple.
- Evaluación comparativa de cuantizaciones: referencia para medir el impacto de q8-dynamic frente a BF16 en tareas de visión y texto, con overrides por módulo documentados en config.json.
- Integración en flujos de CI para pruebas de modelos: validación automatizada de checkpoints MLX con `genie generate` en runners macOS con Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~33,49 GiB de pesos en 8-bit dynamic, más overhead de contexto y del drafter; requiere Mac con memoria unificada amplia (64 GB o más como referencia práctica).
- GPU recomendadas: Apple Silicon (M-series) con macOS 14.0+ (macOS 26.0+ recomendado) y Node.js 18+ para instalar Genie.
- GPU consumer NVIDIA: no aplica de forma nativa; el checkpoint es MLX y está orientado a Apple Silicon (no se indica compatibilidad con CUDA).
- Opciones de despliegue: Genie (recomendado, `npm install -g --ignore-scripts @gpustack/genie`), con `genie serve`, `genie start`, `genie generate`; también mlx-vlm por la librería declarada.
- Latencia y throughput: no disponibles; depende del chip Apple Silicon, del tamaño de contexto y del uso del drafter especulativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpustack/Muse-Glimmer-1.5-30B-MLX-8bit-dynamic | 30B (no verificado) | no disponible | MLX safetensors 8-bit dynamic | apache-2.0 | Hugging Face, 0 descargas |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B (no verificado) | no disponible | no disponible | apache-2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-assistant (drafter) | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir del nombre del modelo.
- Restringido a Apple Silicon y al ecosistema MLX/Genie; no hay soporte documentado para CUDA, vLLM, llama.cpp u Ollama.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar comportamiento multilingüe o ventanas largas.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse antes de uso en producción.
- La cuantización 8-bit dynamic puede degradar tareas sensibles pese a los overrides BF16; conviene validar frente al modelo base.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria conocida.
- El drafter en speculator/ consume memoria adicional y debe cargarse con un runtime compatible (Genie lo hace automáticamente).
- Licencia Apache 2.0 en modelo base y drafter; verificar obligaciones de atribución en redistribuciones.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Muse-Glimmer-1.5-30B-MLX-8bit-dynamic
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Genie (repositorio): https://github.com/gpustack/genie
