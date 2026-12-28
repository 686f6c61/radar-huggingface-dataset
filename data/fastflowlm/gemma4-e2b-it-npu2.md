# FastFlowLM/Gemma4-E2B-IT-NPU2

## Resumen

FastFlowLM/Gemma4-E2B-IT-NPU2 es un paquete cuantizado en formato Q4_1 del modelo Gemma 4 E2B instruction-tuned de Google DeepMind, empaquetado por FastFlowLM para su ejecución en las NPU AMD Ryzen AI XDNA2. El modelo original pertenece a la familia Gemma 4, que combina arquitecturas densas y Mixture-of-Experts con soporte multimodal (texto, imagen y audio en los modelos pequeños) y una ventana de contexto de 128K tokens en la variante E2B.

La relevancia de este empaquetado concreto radica en que traslada un modelo de 2.300 millones de parámetros efectivos (5.100 millones contando las tablas de embeddings PLE) al ecosistema de aceleradores dedicados integrados en procesadores AMD Ryzen AI, permitiendo inferencia local en portátiles sin depender de GPU dedicada. El paquete se distribuye bajo licencia Apache 2.0 según los metadatos del repositorio, aunque la model card enlaza a la licencia propia de Gemma 4 en ai.google.dev, lo que conviene verificar antes de un despliegue comercial.

El modelo resuelve el problema de ejecutar razonamiento, código y comprensión multimodal en hardware de consumo con restricciones térmicas y de memoria, ofreciendo velocidades medidas de hasta 11,2 tok/s en decodificación con contexto de 32K y más de 11.600 tok/s en prefill para peticiones de 2.048 tokens en un Ryzen AI 9 HX 370.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (sliding window local + atención global intercalada), 35 capas, Per-Layer Embeddings (PLE), encoder de visión |
| Parámetros totales | 2,3B efectivos / 5,1B con embeddings (según model card de Gemma 4 E2B) |
| Parámetros activos | No aplica (variante densa; la familia incluye un MoE 26B A4B con 3,8B activos) |
| Longitud de contexto | 128K tokens (ventana deslizante de 512 tokens en capas locales) |
| Tipos de cuantización | Q4_1 (formato propietario del paquete FastFlowLM para NPU XDNA2) |
| Idiomas soportados | Más de 140 idiomas según la familia Gemma 4 (no se detalla lista específica para este paquete) |
| Licencia | Apache 2.0 en metadatos HF; model card enlaza a Gemma 4 License en ai.google.dev |
| Formato de pesos | Paquete FastFlowLM para NPU XDNA2 (repo de 13,1 GB); etiqueta library_name: transformers |

## Arquitectura y entrenamiento

El modelo emplea un transformer de 35 capas con un mecanismo de atención híbrido que intercala atención local con ventana deslizante de 512 tokens y atención global completa, garantizando que la última capa sea siempre global. Las capas globales usan claves y valores unificados y RoPE proporcional (p-RoPE) para reducir el consumo de memoria en contextos largos. La variante E2B incorpora Per-Layer Embeddings (PLE): cada capa del decoder dispone de su propia tabla de embeddings por token, lo que infla el número total de parámetros hasta 5,1B pero mantiene la carga computacional efectiva en 2,3B, ya que esas tablas solo se consultan mediante lookups rápidos.

El paquete incluye un vocabulario de 262K tokens, encoder de visión de aproximadamente 150M de parámetros y encoder de audio de aproximadamente 300M de parámetros. Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La model card menciona soporte nativo del rol `system`, modos de razonamiento configurables con etiquetas think y soporte nativo de function calling como avances de la familia Gemma 4.

Este repositorio concreto es un empaquetado de terceros (FastFlowLM), no el release original de Google DeepMind: contiene los pesos cuantizados a Q4_1 y las utilidades para ejecutarlos sobre NPU AMD XDNA2.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Comprensión de imágenes con soporte de relación de aspecto y resolución variables.
- Procesamiento de audio nativo (los modelos E2B y E4B incluyen encoder de audio de ~300M de parámetros).
- Capacidades de código y resolución de problemas matemáticos, con mejoras notables respecto a generaciones anteriores según la model card.
- Soporte nativo de function calling / tool calling para agentes autónomos.
- Conversaciones multi-turno con rol `system` nativo.
- Multilingüismo en más de 140 idiomas.
- Ejecución en dispositivo (on-device) optimizada para portátiles y dispositivos móviles mediante NPU XDNA2.
- Pipeline `any-to-any`: entrada de texto, imagen y audio con salida de texto.

## Casos de uso

- Asistente local en portátil AMD Ryzen AI: el paquete se ejecuta con `flm run gemma4-it:e2b` sobre la NPU XDNA2, ofreciendo 23,8 tok/s de decodificación con 1K de contexto y TTFT de 135 ms, ideal para usuarios que quieren un asistente sin enviar datos a la nube.
- Análisis de documentos con imágenes: el encoder de visión permite extraer información de capturas, facturas o gráficos en un flujo local, manteniendo los datos en el dispositivo.
- Atención al cliente offline: la ventana de 128K tokens y la decodificación sostenida (11,2 tok/s a 32K) permiten gestionar conversaciones largas con historial extenso en entornos sin conectividad garantizada.
- Agentes de automatización con tool calling: el soporte nativo de function calling y modo razonamiento permite encadenar llamadas a herramientas en workflows locales (correo, calendario, ficheros).
- Transcripción y análisis de audio: el encoder de audio integrado permite procesar notas de voz y reuniones sin servicios externos.
- Generación de código asistida en IDE: el modelo puede integrarse en plugins locales que aprovechan el prefill rápido (>11.600 tok/s en peticiones de 2.048 tokens) para autocompletado y revisión de código.
- Prototipado de aplicaciones multimodales: desarrolladores que necesitan validar pipelines `any-to-any` en hardware de consumo antes de escalar a GPU o servidores.

## Benchmarks y rendimiento

La información proporcionada no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí se incluyen mediciones de rendimiento específicas del paquete en NPU AMD Ryzen AI 9 HX 370 (Strix Point, 64 GB DRAM), modo NPU Performance por defecto, con FastFlowLM v1.0.18 y `-c 32768`:

| Contexto | Prefill (tok/s) | Decodificación (tok/s) | TTFT (s) |
|---|---:|---:|---:|
| 1K | 7.385 | 23,8 | 0,135 |
| 2K | 9.499 | 23,6 | 0,209 |
| 4K | 9.597 | 21,6 | 0,411 |
| 8K | 9.420 | 19,1 | 0,833 |
| 16K | 7.555 | 15,4 | 2,070 |
| 32K | 5.580 | 11,2 | 5,607 |

En peticiones exactas de 2.048 tokens a `/api/chat` con caché de prefijo desactivada, el prefill mediano alcanza 11.676 tok/s con TTFT de 175,4 ms.

## Requisitos de hardware

- NPU AMD XDNA2 (AMD Ryzen AI 300 series) obligatoria para este paquete; no está pensado para GPU NVIDIA/AMD convencionales.
- Referencia de rendimiento medida en Ryzen AI 9 HX 370 (Strix Point), 64 GB DRAM.
- Repositorio de 13,1 GB: el almacenamiento local debe tener al menos ese tamaño libre.
- Requiere FastFlowLM v1.0.18 o superior para las velocidades de prefill publicadas.
- Ejecución mediante FastFlowLM (`flm run gemma4-it:e2b`); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI para este paquete cuantizado específico.
- Consumo de memoria DRAM compartida con la NPU; no se detalla la huella exacta en RAM.
- No es compatible con GPU consumer tradicionales en este formato; para usar el modelo en CUDA o ROCm habría que recurrir a los pesos originales de Gemma 4 E2B, no disponibles en este repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalid. | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B (este paquete) | 2,3B efectivos / 5,1B totales | 128K | Texto, imagen, audio | Apache 2.0 (metadatos) / Gemma 4 License | HF, ejecución NPU AMD |
| Gemma 4 E4B | 4,5B efectivos / 8B totales | 128K | Texto, imagen, audio | Gemma 4 License | HF |
| Gemma 4 26B A4B MoE | 25,2B totales / 3,8B activos | 256K | Texto, imagen | Gemma 4 License | HF |
| Gemma 4 31B Dense | 30,7B | 256K | Texto, imagen | Gemma 4 License | HF |

No se dispone de datos comparativos de benchmarks frente a alternativas equivalentes de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Licencia ambigua en la ficha: los metadatos declaran Apache 2.0, pero la model card enlaza a la Gemma 4 License de Google; verificar antes de uso comercial en producción.
- Paquete específico de terceros (FastFlowLM): no es el release oficial de Google y puede no reflejar el comportamiento exacto del modelo original sin cuantizar.
- La cuantización Q4_1 introduce degradación de precisión frente a los pesos en BF16/FP16 originales; no se han publicado métricas de calidad tras la cuantización.
- Dependencia estricta del ecosistema FastFlowLM y de la NPU XDNA2; no es portable a GPU ni a CPU con las herramientas habituales.
- Ventana deslizante de 512 tokens en capas locales: el modelo puede perder matices de contexto medio dentro de conversaciones muy largas pese a la ventana declarada de 128K.
- Riesgo de alucinación inherente a modelos de este tamaño; conviene validación en aplicaciones sensibles.
- No se detalla la lista exacta de idiomas soportados por esta variante ni su calidad por idioma.
- El rendimiento medido depende de la RAM del sistema (64 GB en la referencia); configuraciones con menos memoria pueden reducir el contexto efectivo o la velocidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FastFlowLM/Gemma4-E2B-IT-NPU2
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub oficial de Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Página de modelos Gemma en Google DeepMind: https://deepmind.google/models/gemma/
