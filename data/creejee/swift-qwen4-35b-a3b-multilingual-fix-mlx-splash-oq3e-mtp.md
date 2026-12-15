# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp es una cuantización híbrida de 3 bits publicada por el usuario CreeJee sobre la familia Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con capacidad de entrada imagen-texto y salida de texto. El artefacto combina el checkpoint base `mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp` con dos LoRA de corrección multilingüe (`Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`) y una fusión de precisión mixta: expertos MoE en 3 bits, proyecciones de atención y `lm_head` en 8 bits, y PLE (N-gram) en 4 bits con `group_size=32`.

El objetivo declarado es ejecutar el modelo en Macs con memoria unificada de 24 a 32 GB, con un peso total de aproximadamente 28,8 GiB repartidos en 7 shards y una residencia en memoria de unos 17-19 GiB cuando se activa el offload de PLE a SSD. Está empaquetado para la librería MLX de Apple y se sirve mediante la herramienta `splash` con formato de caché KV `int8`. La licencia es Apache 2.0.

Su relevancia es acotada pero concreta: demuestra una receta reproducible de cuantización MoE agresiva (3 bits en expertos) combinada con correcciones LoRA de fuga de idioma, orientada a despliegue local en hardware Apple Silicon. No es un modelo original, sino un derivado de cuantización y fusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con proyecciones de atención y DeltaNet; familia Qwen4 |
| Parametros totales | 35B (según el nombre del modelo; no verificado) |
| Parametros activos | A3B, aproximadamente 3B activos (según el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits en expertos MoE; 8 bits (`group_size=64`) en proyecciones de atención/DeltaNet y `lm_head`; 4 bits (`group_size=32`) en N-gram PLE; caché KV `int8` |
| Idiomas soportados | no disponible (etiquetas: `korean`, `multilingual-fix`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors, 7 shards, ~28,8 GiB totales |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia Qwen4-35B-A3B, una arquitectura de mezcla de expertos con atención y capas DeltaNet en el tronco, y con módulos PLE (N-gram) asociados a la representación de tokens. El artefacto publicado no entrena el modelo desde cero: parte de `ukisai/Swift-Qwen4-35B-A3B` en BF16 puro, le fusiona dos LoRA de corrección multilingüe (Baguvics v1.0 con `scale=1.0` y LPFchan v3.2 con `r=37, scale=0.80`) y aplica una cuantización por capas: expertos MoE a 3 bits, 190 proyecciones del tronco (atención y DeltaNet) más `lm_head` a 8 bits en una sola pasada con `group_size=64`, y PLE a 4 bits con `group_size=32`.

La innovación técnica destacable es la receta de cuantización híbrida con precisión diferenciada por tipo de capa y el soporte de offload de PLE a SSD, que reduce la memoria residente a 17-19 GiB en Macs de 24-32 GB. El nombre incluye `mtp` (multi-token prediction) y `splash`, que corresponden a la herramienta de servicio y a la variante de checkpoint base, aunque no se detalla su configuración en la información disponible. No se han publicado datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada de imagen y texto con salida de texto (`image-text-to-text`), según el pipeline declarado.
- Razonamiento y generación de código: presumible de la familia Qwen4, no verificado con benchmarks en esta ficha.
- Capacidades multilingües reforzadas mediante las LoRA de corrección de fuga de idioma, con etiqueta específica `korean`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Ejecución local en Apple Silicon mediante MLX y servicio con `splash`.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede servir conversaciones multi-turno directamente en un Mac de 24-32 GB con memoria unificada, usando el offload de PLE a SSD para mantener la residencia en 17-19 GiB y evitar el swap del sistema.
- Procesamiento de documentos con imagen: al declarar el pipeline `image-text-to-text`, puede recibir capturas, escaneos o diagramas junto con una pregunta en texto y devolver una descripción o extracción, útil en flujos de digitalización en local sin enviar datos a la nube.
- Corrección multilingüe en producción: las LoRA de `langleak-fix` y `Multilingual-Fix` están orientadas a reducir la fuga de idioma, por lo que encaja en aplicaciones que atienden a usuarios en varios idiomas, incluido el coreano, y necesitan respuestas en el idioma solicitado.
- Prototipado de agentes en local: con MLX y `splash` se puede levantar un endpoint de inferencia en un portátil Apple para probar prompts, herramientas y cadenas de razonamiento antes de mover la carga a un servidor.
- Evaluación de cuantizaciones para despliegue: sirve como referencia para medir la pérdida de calidad de una cuantización 3-bit en expertos frente a BF16 en tareas concretas de la organización.
- Investigación sobre fuga de idioma en MoE: al documentar la fusión de dos LoRA con escalas distintas (`scale=1.0` y `scale=0.80`), es un caso práctico para estudiar cómo se combinan correcciones de idioma sobre un mismo checkpoint base.
- Servicio de chat con caché KV `int8`: la opción `--kv-format int8` de `splash` permite atender sesiones con contexto más largo reduciendo el coste de memoria de la caché, adecuado para entornos con varios usuarios concurrentes en un solo Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el autor indica un objetivo de 24-32 GB en Mac con memoria unificada; peso total de ~28,8 GiB en 7 shards y ~17-19 GiB residentes con offload de PLE a SSD.
- GPU recomendadas: Apple Silicon con 24-32 GB de memoria unificada (Mac). No se indica compatibilidad con GPU NVIDIA ni AMD en la información disponible.
- Cabe en GPU de consumo: sí, en Macs de 24-32 GB; no hay datos para RTX 4090 ni otras GPU de consumo.
- Opciones de despliegue: MLX (librería `mlx`) y el servidor `splash` con `splash serve ... --kv-format int8`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Este modelo (CreeJee, oQ3e-mtp) | 35B MoE / ~3B activos (no verificado) | no disponible | 3-bit expertos, 8-bit tronco, 4-bit PLE, KV int8 | Apache 2.0 | MLX / Apple Silicon |
| `mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp` | 35B MoE / ~3B activos | no disponible | 3-bit expertos, PLE 4-bit | no disponible | MLX / Apple Silicon |
| `ukisai/Swift-Qwen4-35B-A3B` | 35B MoE / ~3B activos | no disponible | BF16 | no disponible | MLX / Apple Silicon |
| `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` | LoRA sobre 35B MoE | no disponible | LoRA | no disponible | MLX / Apple Silicon |

La comparativa se limita a los checkpoints de la cadena de derivación; no se dispone de datos de modelos alternativos de otros proveedores con los que contrastar rendimiento.

## Limitaciones y advertencias

- Es una cuantización de 3 bits en expertos: la pérdida de calidad frente a BF16 no está cuantificada en la información disponible.
- El recuento de parámetros (35B totales, ~3B activos) procede del nombre del modelo y no está verificado; no debe usarse para inferir tamaño de pesos ni VRAM.
- Las etiquetas de idioma no están declaradas formalmente (`Idiomas: no disponibles`); el soporte multilingüe se infiere de las etiquetas `korean` y `multilingual-fix`, sin evaluación publicada.
- Riesgo de alucinación no evaluado; no hay benchmarks que lo midan.
- La fusión de dos LoRA con escalas distintas (`scale=1.0` y `scale=0.80`) puede alterar el comportamiento del checkpoint base de forma no documentada.
- Dependencia de MLX y `splash`: no es un formato portable a otros motores de inferencia sin conversión.
- El offload de PLE a SSD introduce latencia dependiente del almacenamiento; no se han publicado cifras de throughput.
- Licencia Apache 2.0 en el artefacto, pero las licencias de los checkpoints base y LoRA de origen no están confirmadas en la información disponible; conviene verificarlas antes de uso comercial.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni informes de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Checkpoint base MLX: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp
- Base BF16: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA de corrección de idioma: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
