# haihengh/Qwen3.6-35B-A3B-finch-4bit-vision

## Resumen

Qwen3.6-35B-A3B-finch-4bit-vision es un empaquetado en formato `.finch` del modelo base `Qwen/Qwen3.6-35B-A3B`, una arquitectura Mixture of Experts (MoE) de Qwen. El autor, `haihengh`, lo ha reempaquetado con el motor de inferencia out-of-core FinchMoE, orientado al ecosistema de sus aplicaciones para Mac e iOS y su CLI. No es un checkpoint compatible con Transformers, sino una instalación completa con manifiesto, pesos residentes, expertos empaquetados, tokenizador y torre de visión en un único directorio.

La relevancia de esta ficha reside en la ingeniería de cuantización: los expertos enrutados (256 por capa × 40 capas) se almacenan en 4 bits con escala afín por grupo de 64 y escalas/sesgos en BF16, mientras que la atención, los expertos compartidos, el router y el embedding usan precisiones específicas (4 o 8 bits). El resultado ocupa 19,51 GiB declarados, con un pool de expertos de 16,88 GiB que se mapea de forma no residente, lo que permite ejecutar un modelo MoE grande en máquinas con memoria unificada moderada como los Apple Silicon, aunque de momento no hay métricas de rendimiento publicadas en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal (GDN) y capa visual independiente |
| Parámetros totales | No disponible en la información proporcionada; el nombre del modelo indica 35B de parámetros totales |
| Parámetros activos | No disponible en la información proporcionada; el nombre del modelo indica ~35B totales, el sufijo A3B sugiere ~3B activos |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits en expertos enrutados (afín por grupo de 64, escalas BF16) y en embedding; 4 bits en atención y expertos compartidos; 8 bits en atención lineal y router; torre de visión en BF16 (333 tensores, 851,8 MiB) |
| Idiomas soportados | No disponibles en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | `.finch` (manifiesto JSON + `model_weights.bin` + `packed_experts/layer_XX.bin` + `tokenizer/` + `vision/`) |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen3.6-35B-A3B`, un MoE de Qwen con atención lineal (los ficheros de pesos referencian módulos `GDN`, probablemente Gated DeltaNet) y 256 expertos enrutados por capa durante 40 capas. Los pesos del texto en este repositorio son byte-idénticos al build 4-bit local `Qwen3.6-35B-A3B-4bit.finch` según el manifiesto, de modo que el reempaquetado no altera el comportamiento del modelo de texto; solo cambia el contenedor y añade la torre de visión.

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si el modelo base pasó por RLHF, DPO u otras etapas de alineamiento. La innovación técnica del repositorio es doble: por un lado, el formato de almacenamiento FinchMoE, con un pool de expertos no residente (18.119.393.280 bytes) que se carga bajo demanda y pesos residentes de 1.894.721.536 bytes; por otro, la inclusión de la torre de visión del modelo fuente (333 tensores BF16, 851,8 MiB) en `vision/vision.safetensors`, que solo se mapea durante la codificación de una imagen.

## Capacidades

- Generación de texto y razonamiento con el modelo base Qwen3.6-35B-A3B (según las capacidades declaradas del modelo fuente; no verificadas de forma independiente en la información disponible).
- Capacidad multimodal imagen-texto: el repositorio añade la torre de visión del modelo fuente y el pipeline declarado es `image-text-to-text`.
- Soporte de ventana de contexto larga en el modelo base: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se lista ningún idioma en la metadata).
- Etiquetas `think` en la model card: no se mencionan en la información disponible.
- Inferencia out-of-core con el motor FinchMoE, con CLI (`FinchMoECLI`) y aplicación de escritorio/móvil para Mac e iOS.

## Casos de uso

- Analista de imágenes en documento: el modelo puede procesar capturas de pantalla o diagramas y generar descripciones textuales detalladas, aprovechando que la torre de visión solo se carga mientras se codifica la imagen.
- Asistente de línea de comandos local: la CLI `FinchMoECLI` permite procesar ficheros JSON de mensajes y generar respuestas de hasta 128 tokens o más, adecuado para utilidades de escritorio sin conexión.
- Prototipado de sistemas MoE con cuantización agresiva: útil para investigadores que quieran evaluar la degradación de calidad de un MoE 4-bit frente al checkpoint BF16 manteniendo idénticos los pesos de texto.
- Aplicación nativa en Mac/iOS: la aplicación FinchMoE lista este build como opción "Qwen 3.6 35B-A3B 4-bit (Vision)", útil para asistentes locales con entrada de imagen.
- Generación de descripciones de producto y metadatos: procesar imágenes de e-commerce para generar descripciones textuales combinando la torre de visión y el modelo de lenguaje.
- Investigación en decodificación no residente: el formato permite estudiar el rendimiento de latencia de los pesos out-of-core en distintos tipos de almacenamiento (SSD NVMe, disco externo) sin necesidad de cargar todo el modelo en RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al informe `docs/QWEN4_35B.md` del repositorio FinchApp para métricas de throughput, pero esas cifras no se incluyen aquí.

## Requisitos de hardware

- VRAM/RAM: el pool de expertos ocupa 16,88 GiB y no es residente; los pesos residentes suman 1,89 GiB. En una máquina con memoria unificada de 24 GB es razonable esperar que quepa cómodamente en formato out-of-core; la model card no detalla umbrales mínimos.
- Torre de visión: 851,8 MiB adicionales, mapeados solo mientras se codifica una imagen.
- GPU recomendadas: no disponibles. El diseño está orientado a Apple Silicon (Mac e iOS) mediante el runtime FinchMoE, no a GPUs NVIDIA.
- Cabe en GPU consumer: no disponible; no hay referencias a CUDA, CUDA-compatible GPUs ni cuantizaciones GGUF.
- Opciones de despliegue: FinchMoE CLI (`FinchMoECLI`) y aplicación FinchMoE para Mac/iOS. No hay soporte anunciado para vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Motor |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-finch-4bit-vision (este) | ~35B totales, ~3B activos (sugerido por el nombre) | No disponible | `.finch` | Apache 2.0 | FinchMoE |
| Qwen3.6-35B-A3B-finch-3bit-vision (hermano del mismo autor) | ~35B totales | No disponible | `.finch` | Apache 2.0 | FinchMoE |
| Qwen/Qwen3.6-35B-A3B (modelo base) | ~35B totales, ~3B activos (sugerido por el nombre) | No disponible | Safetensors (BF16) | Apache 2.0 | Transformers / vLLM |
| Qwen3.6-35B-A3B-4bit.finch (build de texto, mismo autor) | ~35B totales | No disponible | `.finch` | Apache 2.0 | FinchMoE |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. El modelo base Qwen3.6-35B-A3B tiene sus propios sesgos heredados, no documentados en esta ficha.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje; agravado potencialmente por la cuantización 4-bit de expertos y atención, aunque no se han medido efectos de la cuantización.
- Limitaciones de contexto o idioma: el campo de idiomas no está relleno; no se garantiza soporte multilingüe documentado.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial. Conviene revisar la licencia del modelo base Qwen3.6-35B-A3B y de la torre de visión, ya que esta última se incluye byte a byte del modelo fuente.
- Compatibilidad: este repositorio NO es un checkpoint de Transformers y no se puede cargar con `AutoModel` ni `AutoProcessor`. Solo funciona con el motor FinchMoE.
- La aplicación FinchMoE rechaza de forma explícita el directorio `vision/` cuando se selecciona una fila de solo texto; es necesario apuntar la CLI o el selector de carpeta directamente al directorio.
- Los repositorios Qwen 3.6 omiten `verified-install.json` porque el recibo de instalación no sería válido en otra ruta; el instalador debe regenerarlo verificando cada fichero contra `manifest.json`.
- La cuantización 4-bit con grupo de 64 y escalas BF16 es un compromiso; no hay evaluación de calidad publicada frente al modelo base BF16.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/haihengh/Qwen3.6-35B-A3B-finch-4bit-vision
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Hermano 3-bit con visión: https://huggingface.co/haihengh/Qwen3.6-35B-A3B-finch-3bit-vision
- Motor FinchMoE: https://github.com/haihengh/finchMoE
- Repositorio FinchApp (donde se menciona `docs/QWEN4_35B.md`): no disponible como enlace concreto en la información proporcionada
