# knosence/Qwen4-35B-A3B-Unbound-Basalt

## Resumen

Qwen4-35B-A3B-Unbound-Basalt es un empaquetado en formato NVFP4 del modelo Qwen4-35B-A3B-Unbound v1.4, una variante sin censura (abliterated) del Qwen4-35B-A3B. Lo publica el usuario knosence y deriva del trabajo de nokeep labs, que a su vez parte del modelo base de Qwen. El paquete está diseñado específicamente para el runtime Basalt (versión 0.7.3 o superior) sobre GPUs NVIDIA Blackwell, e incluye la torre de visión, 1207 MTP y DFlash 2.

El modelo resuelve el problema de desplegar un modelo MoE multimodal de 35B parámetros totales con cuantización de 4 bits de punto flotante nativa (NVFP4) en hardware Blackwell, ofreciendo dos packs diferenciados por la precisión de la tabla de embeddings: uno con IQ4_NL (34,38 GB) y otro con Q8_0 (44,62 GB). La variante Unbound corrige asperezas del modelo original: menos respuestas en idioma incorrecto, llamadas a herramientas más estables y margen para responder después del razonamiento.

Es relevante porque combina un MoE multimodal con tool calling, capacidades multilingües y de código, en un formato optimizado para inferencia de bajo consumo de memoria en la nueva generación de GPUs profesionales de NVIDIA. La licencia es Apache 2.0, aunque el modelo base incorpora un término de atribución para uso alojado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE), multimodal image-text-to-text, con torre de visión, MTP y DFlash 2 |
| Parametros totales | 35B (según denominación del modelo) |
| Parametros activos | 3B (según denominación A3B) |
| Longitud de contexto | no disponible (la configuración de ejemplo usa 8.192 tokens, no el máximo) |
| Tipos de cuantizacion | NVFP4 con tabla de embeddings IQ4_NL o Q8_0; también existen BF16, FP8, GGUF, MLX-4bit/6bit/8bit, Strata y LoRA en el modelo base |
| Idiomas soportados | no disponible (etiqueta multilingual; verificado en inglés, alemán y ruso en pruebas del autor) |
| Licencia | Apache 2.0 (con término de atribución de uso alojado del upstream) |
| Formato de pesos | .basalt (packs NVFP4 para runtime Basalt); otros formatos en el modelo base |
| Tamano del repo | 79,0 GB |
| Runtime | Basalt 0.7.3+ |
| Hardware objetivo | NVIDIA Blackwell (probado en RTX PRO 6000 Blackwell Server Edition) |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura Mixture of Experts (MoE) de 35B parámetros totales y 3B activos por token, según la nomenclatura del nombre. Incorpora una torre de visión que lo habilita para tareas image-text-to-text, además de componentes MTP (multi-token prediction) con 1207 unidades y DFlash 2, que el autor incluye en cada pack. La variante Unbound parte de Qwen4-35B-A3B y aplica un proceso de abliteration (eliminación de direcciones de rechazo) para producir una versión sin censura, con ajustes posteriores en la versión 1.4 orientados a reducir respuestas en idioma incorrecto, estabilizar el tool calling y permitir respuestas tras el razonamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. El empaquetado Basalt se generó con un conversor a partir de la misma revisión BF16 de Unbound 1.4; los 20 secciones de cada pack pasaron sus comprobaciones de checksum internas y se verificaron contra la lista SHA-256. Las pruebas de verificación se limitaron a generación de texto: no se midió visión, velocidad de drafting ni contexto máximo utilizable.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento configurable (parámetro reasoning_effort, incluido "none").
- Capacidades multimodales image-text-to-text gracias a la torre de visión incluida.
- Tool calling y function calling, con mejoras de estabilidad en la versión 1.4 (Tool-Eval-Bench del 87,0% al 91,7% en BF16).
- Generación de código (etiqueta coding).
- Escritura creativa (etiqueta creative-writing).
- Capacidades multilingües (etiqueta multilingual; verificado en inglés, alemán y ruso).
- Comportamiento sin censura (abliterated/uncensored): responde a solicitudes que el modelo original rechazaría.
- Soporte de agentes y razonamiento multi-paso a través del tool calling.
- Respuestas después del bloque de razonamiento (etiquetas think), con margen para contestar tras el thinking.

## Casos de uso

- Asistente multimodal de atención al cliente: el modelo puede procesar imágenes junto con texto (pipeline image-text-to-text) para resolver consultas sobre productos, capturas o documentos, con tool calling para consultar sistemas internos.
- Generación de código en producción: la capacidad de coding y el tool calling estable permiten integrarlo en pipelines de CI/CD para sugerir parches, generar tests o invocar herramientas de build.
- Agentes autónomos multi-paso: el soporte de function calling y razonamiento permite orquestar flujos con varias llamadas a herramientas, adecuado para automatización de tareas internas.
- Escritura creativa y generación de contenido: la variante sin censura y la etiqueta creative-writing lo hacen útil para redacción literaria, guiones o contenido que el modelo original rechazaría por filtros.
- Procesamiento multilingüe: con soporte verificado en inglés, alemán y ruso, sirve para traducción, atención al cliente internacional o análisis de documentos en varios idiomas.
- Despliegue en hardware Blackwell con memoria limitada: los packs NVFP4 de 34,38 GB o 44,62 GB permiten ejecutar un MoE de 35B en una sola GPU profesional Blackwell con caché KV INT8 y contexto de 8.192 tokens.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, es útil para estudiar comportamientos sin rechazo, aunque requiere moderación externa en producción.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (modelo base BF16, no los packs NVFP4):

| Benchmark | Unbound 1.3 | Unbound 1.4 |
|---|---|---|
| Tool-Eval-Bench | 87,0% | 91,7% |
| MMLU (aciertos sobre 300) | 233 | 244 |

No se han publicado resultados de benchmarks de los packs NVFP4 en la información disponible. Las verificaciones de runtime se limitaron a respuestas correctas en aritmética (391), alemán (Berlin) y ruso (Париж) en una RTX PRO 6000 Blackwell Server Edition con Basalt 0.7.3.

## Requisitos de hardware

- VRAM estimada: el pack IQ4_NL ocupa 34,38 GB en disco y el Q8_0 44,62 GB; se requiere VRAM suficiente para el pack más la caché KV (INT8 en la configuración de ejemplo) y el contexto.
- GPU recomendadas: NVIDIA Blackwell, probado en RTX PRO 6000 Blackwell Server Edition. No hay datos de funcionamiento en A100, H100 ni RTX 4090 en la información disponible.
- Cabe en consumer GPU: no disponible; el formato NVFP4 y el runtime Basalt están orientados a Blackwell, por lo que las GPUs de consumo con esa arquitectura podrían ser compatibles, pero no se confirma.
- Opciones de despliegue: runtime Basalt 0.7.3+ (servidor en http://127.0.0.1:8090 con API compatible con /v1/chat/completions). Otros formatos del modelo base (GGUF, MLX, FP8) permiten usar llama.cpp, Ollama o MLX, pero no se detallan en esta ficha.
- Latencia y throughput: no disponible; el autor no midió velocidad de drafting ni contexto máximo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Basalt (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | NVFP4 para Basalt en Blackwell |
| Qwen4-35B-A3B-Unbound (BF16) | 35B totales / 3B activos | no disponible | Apache 2.0 | BF16, GGUF, FP8, NVFP4, MLX, Strata, LoRA |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura (abliterated): puede responder a solicitudes dañinas. El autor recomienda moderación independiente y aprobación explícita para efectos secundarios fuera del modelo.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado métricas de fiabilidad factual más allá de MMLU.
- Solo se verificó la generación de texto; visión, velocidad de drafting y contexto máximo no se midieron.
- El contexto de la configuración de ejemplo es de 8.192 tokens, no el máximo del modelo; el límite real no está documentado.
- Idiomas soportados no documentados formalmente; solo se verificaron inglés, alemán y ruso.
- Licencia Apache 2.0, pero el upstream incorpora un término de atribución para uso alojado que debe respetarse.
- Formato .basalt ligado al runtime Basalt y a hardware Blackwell; no es portable a otros runtimes sin conversión.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.
- El modelo base Unbound corrige asperezas del original, pero persisten riesgos de respuestas en idioma incorrecto y tool calls inestables en casos límite.

## Enlaces

- Hugging Face: https://huggingface.co/knosence/Qwen4-35B-A3B-Unbound-Basalt
- Modelo base Unbound v1.4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo base GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Modelo base FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Modelo base NVFP4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Modelo base MLX-4bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- Modelo base MLX-6bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit
- Modelo base MLX-8bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- Modelo base Strata: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- Modelo base LoRA: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Runtime Basalt 0.7.3: https://github.com/jesdga95/basalt/releases/tag/v0.7.3
- Conversor Basalt: https://github.com/jesdga95/basalt/tree/2a1335883
- Informe de benchmarks: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/v1.4/docs/BENCHMARKS.md
- Changelog: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/v1.4/docs/CHANGELOG.md
- Página de nokeep labs: https://nokeep.ai/labs/models/qwen4-unbound/
