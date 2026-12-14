# drcain/Qwen4-35B-A3B-Unbound-NInfer-V100

## Resumen

Qwen4-35B-A3B-Unbound-NInfer-V100 es un artefacto de inferencia empaquetado en formato NInfer v3, derivado del fine-tune sin censura Qwen4-35B-A3B-Unbound (v1.4) publicado por nokeep. Lo desarrolla el usuario drcain y está construido específicamente para ejecutarse en GPUs NVIDIA Tesla V100 de 32 GB con arquitectura Volta (sm_70), usando el port comunitario ninfer-volta. El modelo base es un transformer de tipo mezcla de expertos (MoE) de la familia Qwen4, con 35 000 millones de parámetros totales y aproximadamente 3 000 millones activos por token, según la nomenclatura A3B.

El problema que resuelve es la incompatibilidad entre los formatos modernos de cuantización (NVFP4, FP8) y el hardware Volta, que carece de las instrucciones nativas de cuantización de Blackwell y Hopper. Para ello, el autor emplea una receta de cuantización A16Only que ejecuta los expertos MoE en W4A16 mediante instrucciones HMMA.884, mientras que las proyecciones restantes se almacenan en FP8 con escalado por fila y se ejecutan en FP16/BF16 en la V100. El resultado es un único fichero autocontenido de 31,86 GiB con decodificación especulativa integrada (MTP nativo y DFlash2), tabla PLE de n-gramas paginada en RAM de host y codificador de visión, lo que permite servir un modelo multimodal de 35B en hardware Volta de forma íntegra.

Es relevante ahora porque demuestra que es posible desplegar modelos MoE multimodales de última generación en GPUs con varios años de antigüedad, sin recalibración offline ni pérdida de perplejidad respecto al original en BF16, y con velocidades de decodificación de entre 199 y 237 tokens por segundo. El contexto máximo configurable alcanza los 262 144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + visión), con MTP nativo y cabezas de decodificación especulativa DFlash2 |
| Parametros totales | 35B (aproximado, según nomenclatura del modelo base) |
| Parametros activos | ~3B (MoE, nomenclatura A3B) |
| Longitud de contexto | 262 144 tokens (configurable vía `--max-context`) |
| Tipos de cuantizacion | NVFP4 W4A16 para expertos MoE enrutados; FP8 e4m3fn con escalado por fila para proyecciones; NF4 paginado para tabla PLE; q8/q6/q5/q4 con grupo para visión y cabezas especulativas |
| Idiomas soportados | Inglés, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer v3 (fichero único `.ninfer`, 31,86 GiB, 1 361 objetos) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atención y componentes propios de la familia Qwen4 (proyecciones GDN, QSA y HC mencionadas en la model card), al que se añade un codificador de visión de 27 capas y una cabeza MTP nativa de una capa (versión `1207`). El fine-tune Unbound de nokeep elimina la capa de seguridad del modelo original, de modo que sigue instrucciones que el Qwen4-35B-A3B estándar rechaza. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset del fine-tune.

La innovación técnica principal de este artefacto es la receta de cuantización `qwen4_35b_a3b_a16`: los expertos MoE enrutados (40 bancos principales más 1 banco MTP) se almacenan en NVFP4 con escalas de bloque (`batched_block_scale_k16_m128x4_v1`, optimizadas por error cuadrático medio en FP64) y se ejecutan en Volta mediante W4A16, que es el único modo posible en sm_70 y por tanto óptimo sin calibración offline. Las proyecciones restantes, embeddings y cabeza de salida usan FP8 con escala por fila en W8A16. La tabla PLE de n-gramas de 10 millones de filas (unos 10,73 GiB) se pagina en RAM de host con NF4, liberando VRAM. Se incluyen dos mecanismos de decodificación especulativa sin pérdida: MTP nativo (3 tokens de borrador) y DFlash2 de 5 capas causales con ventana deslizante (7 tokens de borrador), ambos con cabeza de propuesta completa. El entrenamiento del modelo base no se documenta en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262 144 tokens.
- Razonamiento y cadena de pensamiento, con modo de pensamiento preservable (`--preserve-thinking`) mediante etiquetas think.
- Capacidades multimodales de imagen a texto: el codificador de visión de 27 capas procesa imágenes con un presupuesto de memoria configurable (1 GiB por defecto).
- Ejecución de herramientas y agentes: la model card reporta Tool-Eval-Bench del 91,7 % y BFCL de 94/100 en la versión v1.4.
- Generación de código, con LiveCodeBench de 73/150 en modo de bajo esfuerzo.
- Capacidades multilingües en inglés, chino y otros idiomas, con mejora del 87 % en respuestas con script incorrecto según la model card.
- Decodificación especulativa integrada con MTP y DFlash2, conmutables sin reconversión.
- Servidor compatible con las APIs de OpenAI y Anthropic (`ninfer-serve`), además de CLI de un solo disparo.
- Reutilización de prefijo (`--prefix-reuse`) y gráficos CUDA para reducir latencia.

## Casos de uso

- Asistente conversacional de contexto largo: con 262 144 tokens de ventana puede mantener conversaciones multi-turno sobre documentos extensos o historiales completos, y la reutilización de prefijo evita recalcular el contexto en cada turno.
- Procesamiento de documentos con imágenes: el codificador de visión integrado permite extraer información de capturas, formularios o diagramas y combinarla con texto en la misma respuesta, con un presupuesto de VRAM acotado de 1 GiB.
- Agentes autónomos con tool calling: los resultados de BFCL (94/100) y Tool-Eval-Bench (91,7 %) lo hacen adecuado para pipelines de agentes que encadenan llamadas a funciones y razonamiento multi-paso.
- Generación de código en producción: puede integrarse en pipelines de CI/CD mediante el servidor compatible con OpenAI, generando parches o tests con la cabeza MTP para reducir latencia en modo de bajo esfuerzo.
- Despliegue en infraestructura heredada: organizaciones con clústeres de Tesla V100 de 32 GB pueden servir un modelo multimodal de 35B sin renovar hardware, gracias al formato W4A16 y a la paginación de la tabla PLE en RAM de host.
- Investigación sobre alineación y seguridad: al ser un fine-tune sin censura con tasa de rechazo del 0,2 %, sirve para estudiar comportamientos no filtrados, siempre con una capa de moderación propia por delante.
- Servicio de inferencia de alto rendimiento en una sola GPU: con 199-237 tok/s de decodificación y concurrencia de 4 (`--max-concurrency 4`), es viable para prototipos y cargas medias en una única V100.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del artefacto y reflejan el modelo base Unbound v1.4, no necesariamente una evaluación independiente del artefacto cuantizado:

| Benchmark | Resultado (v1.4) |
|---|---|
| Tool-Eval-Bench | 91,7 % |
| BFCL | 94/100 |
| LiveCodeBench (bajo esfuerzo) | 73/150 |
| MMLU | 81,3 % |
| Tasa de rechazos | 0,2 % |
| Perplejidad (wikitext/00.txt) | 6,7778 |
| Velocidad de decodificación (V100, MTP K=3) | 199-237 tok/s |

No se han publicado en la información disponible resultados de HumanEval, GSM8K ni comparativas directas con otros modelos.

## Requisitos de hardware

- VRAM: el artefacto ocupa 31,86 GiB en disco; en ejecución requiere una Tesla V100 de 32 GB, con la tabla PLE (unos 10,73 GiB) paginada en RAM de host para no consumir VRAM. Se recomienda dejar al menos 512 MiB de margen (`--memory-headroom 512MiB`).
- GPU compatibles: Tesla V100 32 GB (sm_70) es el objetivo principal. El formato también carga en objetivos Blackwell (RTX 5090, DGX Spark) mediante fallback W4A16, aunque sin el rendimiento W4A4 óptimo.
- GPU de consumo: no cabe en GPUs de consumo convencionales por el tamaño del artefacto y la necesidad de instrucciones Volta o superiores con soporte de cuantización; no se documenta compatibilidad con RTX 4090 u otras.
- Despliegue: servidor `ninfer-serve` (compatible con OpenAI y Anthropic) y CLI `ninfer`, ambos del port `drcain1/ninfer-volta` compilado para sm_70. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 199-237 tok/s de decodificación con MTP K=3; prefill por chunks de 4 096 tokens; concurrencia máxima configurada de 4; KV cache en FP8 y estado lineal en FP32.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-NInfer-V100 (este) | 35B totales / ~3B activos | 262 144 | Apache 2.0 | Hugging Face, formato NInfer | Cuantizado para V100, multimodal, sin censura |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face, BF16 | Modelo base sin cuantizar; requiere hardware con BF16 |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | no disponible | Hugging Face | Versión estándar con capa de seguridad |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / ~3B activos | no disponible | no disponible | Hugging Face | Componente de decodificación especulativa usado en este artefacto |

No se dispone en la información proporcionada de comparativas de rendimiento frente a modelos de otros fabricantes con el mismo tamaño.

## Limitaciones y advertencias

- El modelo es un fine-tune sin censura: sigue instrucciones dañinas que el Qwen4 estándar rechaza y no incorpora capa de seguridad. No debe exponerse directamente a usuarios finales sin moderación propia.
- Riesgo de alucinación inherente a los modelos de lenguaje; la cuantización agresiva (NVFP4 en expertos) puede ampliar la degradación en casos límite, aunque la model card declara perplejidad sin pérdida en V100.
- La evaluación de benchmarks corresponde al modelo base v1.4 en BF16, no al artefacto cuantizado; los resultados pueden diferir en el formato NInfer.
- Idiomas documentados limitados a inglés, chino y multilingüe genérico; no hay garantías de calidad en castellano ni en otras lenguas específicas.
- Restricciones de hardware: depende de una V100 de 32 GB y del port comunitario `ninfer-volta`; no funciona en GPUs de consumo ni en stacks de inferencia estándar.
- La tabla PLE paginada en RAM de host introduce dependencia de la memoria del sistema y de la configuración `--ple-placement auto`; un ajuste incorrecto puede degradar el rendimiento o agotar la VRAM.
- Licencia Apache 2.0 permite uso comercial, pero el carácter sin censura traslada al desplegador toda la responsabilidad legal y ética sobre el contenido generado.
- El artefacto se actualizó por última vez el 13 de diciembre de 2026 y tiene solo 1 like y 1 810 descargas, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/drcain/Qwen4-35B-A3B-Unbound-NInfer-V100
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Componente DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Port NInfer para Volta: https://github.com/drcain1/ninfer-volta
- Página del fine-tune en nokeep labs: https://nokeep.ai/labs/models/qwen4-unbound/
- Sitio de nokeep: https://nokeep.ai
