# abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-BASALT

## Resumen

Qwen3.8-27B-Heretic-FITQ2-2.5bpw-BASALT es un paquete de pesos cuantizados del modelo Qwen3.8 27B en su variante Heretic (edición de rechazo por ablación direccional realizada por Umranz), distribuido por abliter8-ai para el motor de inferencia Basalt. El modelo subyacente tiene 27,36 mil millones de parámetros, acepta texto e imágenes como entrada y maneja una ventana de contexto de 262.144 tokens.

Se trata de la versión cuantizada a 2,5 bits por peso mediante FITQ 2.0 (Fewest-Instruction Trellis Quantisation), empaquetada en un único contenedor nativo `.basalt` de 14,81 GB (13,80 GiB) con un borrador especulativo DFlash2 emparejado. El objetivo explícito es ejecutar un modelo de 27B dentro de una sola GPU de 16 GB, algo relevante ahora porque los modelos de este tamaño suelen requerir 48-80 GB en BF16 o 16-24 GB en cuantizaciones de 4-6 bits.

La cuantización mantiene una perplejidad de 5,5481 frente a 5,3747 del modelo BF16 de referencia y un KLD medio de 0,1057 sobre 400 matrices, lo que permite evaluar el coste real de comprimir a 2,5 bpw con esta técnica de trellis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet + atención (modelo base Qwen3.8 27B) |
| Parametros totales | 27,36 mil millones |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (16.384 en la prueba registrada) |
| Tipos de cuantizacion | FITQ 2.0 a 2,5 bpw (trellis, 400 matrices: fitq_q4k6 x173, fitq_fq2 x146, fitq_fq3 x82) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.basalt` (contenedor nativo FITQ 2.0 de archivo único, 14,81 GB); hermanos `-SNAP-GGUF` en Q8_0 para ARM64 |

## Arquitectura y entrenamiento

El modelo base combina capas Gated DeltaNet con atención, una arquitectura híbrida de Qwen para secuencias muy largas (262.144 tokens). Sobre ese base, Umranz aplicó una edición de rechazo "Heretic" mediante ablación direccional, que elimina los mecanismos de negativa del modelo según mide el propio autor con un juez LLM (0,0 % de rechazo y 0,0 % de exceso de rechazo sobre n=40+40).

La innovación de este repositorio no está en el entrenamiento sino en la compresión: FITQ 2.0 asigna códigos de cuantización distintos a matrices según su sensibilidad (trellis allocation) para reducir a 2,5 bpw con pérdida controlada de calidad. Se ofrece KLD medio de 0,1057, mediano 0,0538 y p90 0,2564. El paquete incluye decodificación especulativa DFlash2 optimizada, que en el motor Basalt lleva el throughput de 54,1/66,0 tok/s (antes de la optimización) a 119,8/161,9 tok/s. No se disponen de detalles sobre el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento en contexto largo (hasta 262.144 tokens en el modelo base).
- Procesamiento de imágenes junto con texto (pipeline `image-text-to-text`).
- Sentido común y matemáticas: 10/10 en MATH y 10/10 en MMLU con el conjunto de evaluación del autor.
- Programación: 9/10 en LCB (LiveCodeBench) según la misma evaluación.
- Seguimiento de instrucciones: 9/10 en IFEval.
- Recuperación en contexto largo: supera la prueba NIAH a 16K con 1.018 pp/s.
- Decodificación especulativa DFlash2 integrada en el contenedor para acelerar la inferencia sobre GPU consumer.
- Comportamiento sin rechazos coherente con la edición Heretic aplicada al modelo base.
- Tool calling, agentes y capacidades multilingües: no se documentan en la información disponible.

## Casos de uso

- **Asistente de código en un portátil o torre con RTX 5070 Ti**: el paquete de 14,81 GB cabe en 16 GB VRAM y ofrece 119,8/161,9 tok/s, suficiente para generación interactiva de código en un editor integrado sin depender de la nube.
- **Atención al cliente con documentos largos**: los 262.144 tokens de contexto del modelo base permiten cargar manuales o historiales extensos; la edición Heretic evita negativas innecesarias ante consultas comerciales legítimas.
- **Análisis de imágenes con texto**: al aceptar imagen y texto como entrada, sirve para extraer información de capturas, facturas o diagramas y responder preguntas sobre ellos.
- **Evaluación de modelos cuantizados**: los datos de PPL, KLD y la matriz de cuantización permiten usar este paquete como referencia para medir la degradación a 2,5 bpw frente al BF16.
- **Despliegue en ARM64 Linux**: con los pesos GGUF Q8_0 del repositorio hermano `-SNAP-GGUF` se puede llevar el modelo a equipos Snapdragon, aunque la ejecución física está pendiente de verificar.
- **Servicio en lotes con throughput agregado**: con `B=4` el motor alcanza 173,8 tok/s en una RTX 5070 Ti, adecuado para procesar colas de solicitudes en una máquina individual.
- **Investigación sobre ediciones de rechazo**: útil para estudiar la diferencia entre modelos con y sin ablación direccional sin necesitar hardware profesional.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre RTX 5070 Ti (16 GB GDDR7), Linux x86_64, motor `basalt-fitq2-7096f58500`, contexto 16.384:

| Benchmark | Resultado |
|---|---|
| Conjunto "Uniform 4K & Judge Refusal" (40 pruebas) | 95,0 % (38/40) |
| LCB | 9/10 |
| MATH | 10/10 |
| MMLU | 10/10 |
| IFEval | 9/10 |
| Tasa de rechazo (juez LLM, n=40+40) | 0,0 % dañino / 0,0 % exceso |
| PPL (FITQ 2.0, 2,5 bpw) | 5,5481 (referencia BF16: 5,3747) |
| KLD medio / mediano / p90 | 0,1057 / 0,0538 / 0,2564 |
| Throughput s8 (optimizado DFlash2) | 119,8 / 161,9 tok/s |
| Throughput agregado B=4 | 173,8 tok/s |
| Prestaciones NIAH 16K | 1.018 pp/s (PASS) |
| RTX 5060 Ti (448 GB/s) | 33,7 tok/s prosa / 59,4 tok/s código (s8) |

No hay comparativa con otros modelos publicados en la información disponible.

## Requisitos de hardware

- **VRAM**: el contenedor pesa 13,80 GiB (14,81 GB); a eso hay que sumar caché de contexto y búferes del motor, por lo que el conjunto requiere una GPU de 16 GB o superior.
- **GPU recomendadas probadas o verificadas**: RTX 5070 Ti (16 GB, `sm_120`, probada), RTX 5060 Ti (16 GB, probada), RTX 3090 y DGX Spark GB10 (verificadas a nivel de kernel, 678,1 y 495,9 GB/s con paridad 18/18 y 0 spills).
- **GPU consumer**: cabe en RTX 5070 Ti y RTX 5060 Ti de 16 GB. Por debajo de 16 GB queda sin probar.
- **Despliegue**: motor Basalt (repositorio `abliter8-ai/basalt`); para ARM64 existe el hermano `-SNAP-GGUF` en Q8_0. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- **Rendimiento medido**: RTX 5070 Ti, 119,8/161,9 tok/s en s8 y 173,8 tok/s agregados con B=4; RTX 5060 Ti, 33,7 tok/s en prosa y 59,4 tok/s en código.
- **Latencia**: no disponible de forma explícita; el NIAH de 16K rinde a 1.018 pp/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen3.8-27B-Heretic-FITQ2-2.5bpw-BASALT | 27,36B | 262.144 tokens | FITQ 2.0, 2,5 bpw | apache-2.0 | publicado (este repo) |
| Umranz/Qwen3.8-27B-heretic | 27,36B | 262.144 tokens | BF16 | no disponible en este repo | publicado |
| Qwen3.8 27B (modelo original de Qwen) | 27,36B | 262.144 tokens | BF16 y otras | no disponible en este repo | publicado |
| Variantes FITQ2 de mayor bitrate en la colección de abliter8-ai | 27,36B | 262.144 tokens | FITQ 2.0, bpw superior | apache-2.0 | publicadas |

El repositorio indica que cada motor de la familia tiene su propio repositorio y que un bitrate superior consume más memoria a cambio de una mayor fidelidad al modelo original. No se proporcionan datos numéricos de esas variantes ni modelos no-Qwen comparables.

## Limitaciones y advertencias

- **Cuantización agresiva a 2,5 bpw**: la degradación frente al BF16 es medible (PPL +3,2 %, KLD medio 0,1057, p90 0,2564); para tareas sensibles a precisión conviene evaluar variantes de mayor bitrate.
- **Sin censura**: la edición Heretic elimina rechazos; el 0 % de rechazo dañino implica que el modelo responderá a peticiones que otros modelos rechazarían, con implicaciones de uso responsable.
- **Idiomas**: no se documenta la lista de idiomas soportados; no se puede asumir seguridad para castellano u otros idiomas minoritarios.
- **Cobertura de pruebas**: solo hay una ejecución registrada en una única GPU (RTX 5070 Ti) y motor (Basalt), con 40 pruebas de calidad; no son datos comparables a un benchmark estándar.
- **Emportamiento con herramientas**: no se documenta soporte de tool calling ni funcionamiento en modo agente; las evaluaciones disponibles no lo cubren.
- **Dependencia del motor Basalt**: el archivo `.basalt` es propietario del motor; para otros motores hay que recurrir a repositorios hermanos (por ejemplo, `-SNAP-GGUF`).
- **Licencia apache-2.0**: permite uso comercial, pero conviene verificar los términos del modelo base y de la edición Heretic antes de producción.
- **ARM64**: el export GGUF Q8_0 no se ha ejecutado físicamente en Snapdragon; estado pendiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-BASALT
- Archivos en la revisión `47e356b08f5c`: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-BASALT/tree/47e356b08f5c8f1fdbbb24d22223e1441f89acd1
- Modelo de partida (Umranz/Qwen3.8-27B-heretic): https://huggingface.co/Umranz/Qwen3.8-27B-heretic
- Revisión del modelo de partida: https://huggingface.co/Umranz/Qwen3.8-27B-heretic/tree/0db6877ba3
- Motor Basalt: https://github.com/abliter8-ai/basalt
- Colección FITQ2 Qwen 3.8 e Inkling 2: https://huggingface.co/collections/abliter8-ai/fitq2-qwen-38-and-inkling-2-6b2e6164acf6dcaacef2426a
- Familia de repositorios: https://huggingface.co/abliter8-ai
