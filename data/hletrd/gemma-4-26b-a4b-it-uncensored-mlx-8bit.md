# hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit

## Resumen
`hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit` es una cuantización de 8 bits en formato MLX del modelo base `google/gemma-4-26B-A4B-it`, publicada por el usuario hletrd el 18 de diciembre de 2026. Se trata de una versión "abliterated" (sin mecanismos de rechazo aprendidos mediante edición de pesos) del modelo instruction-tuned de Google DeepMind, pensada para ejecutarse con `mlx-lm` en hardware Apple Silicon.

El modelo subyacente pertenece a la familia Gemma 4, que emplea arquitecturas densas y de mezcla de expertos (MoE), con soporte multimodal (texto e imagen) y una ventana de contexto de hasta 256K tokens en los modelos de tamaño medio. La variante "26B A4B" indica un modelo MoE con 26B parámetros totales y aproximadamente 4B activos, aunque el autor de esta ficha no publica la tabla de parámetros específica del modelo MoE en la información disponible.

El interés de esta publicación reside en que combina tres transformaciones: abliteración (eliminación de la conducta de rechazo), cuantización a 8 bits y conversión a MLX, ofreciendo un modelo conversacional sin filtros de rechazo ejecutable localmente en Macs con memoria unificada. Con 207 descargas y 0 likes en el momento de la consulta, es una publicación reciente y de nicho.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención híbrida (sliding window local + atención global, p-RoPE) |
| Parametros totales | 26B (según nomenclatura del modelo base; no verificado por el autor) |
| Parametros activos | ~4B (según nomenclatura "A4B"; dato no verificado) |
| Longitud de contexto | Hasta 256K tokens (modelos de tamaño medio de Gemma 4) |
| Tipos de cuantizacion | 8 bits (MLX); el BF16 completo está disponible en `hletrd/gemma-4-26B-A4B-it-Uncensored` |
| Idiomas soportados | Multilingüe, más de 140 idiomas (según la documentación de la familia Gemma 4); detalle por idioma no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (8 bits); repositorio de 26,8 GB |

## Arquitectura y entrenamiento
El modelo base `google/gemma-4-26B-A4B-it` es un modelo de mezcla de expertos (MoE) de la familia Gemma 4. Según la documentación de la familia, emplea un mecanismo de atención híbrido que intercala atención de ventana deslizante local con atención global, garantizando que la última capa sea siempre global; las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE) para optimizar memoria en contextos largos. La familia Gemma 4 se entrenó con soporte multilíngüe en más de 140 idiomas, capacidades de razonamiento con modos de "thinking" configurables (etiquetas think), soporte nativo de function calling y system prompts. Google no detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Sobre el modelo base, el autor hletrd aplicó un procedimiento de abliteración que reduce drásticamente las negativas: los datos del autor muestran que la tasa de rechazo en HarmBench baja del 95,0% (190/200) en el base a un 2,0% (4/200) en la versión Uncensored BF16, manteniendo 0,0% de rechazo seguro en XSTest y 2,0% en Alpaca seguros, con una divergencia KL de 0,0823 frente al base y una evaluación de cordura de 5/5. Después cuantizó a 8 bits y convirtió a MLX; el 8bit obtiene un KL medio de 0,49104, KL de chat de 0,44389 y un 78,50% de acuerdo top-1 frente al BF16 abliterated.

## Capacidades
- Generación de texto y razonamiento en modo conversacional (variante instruction-tuned `-it`).
- Razonamiento con modos de "thinking" configurables (etiquetas think) heredados de Gemma 4.
- Codificación y capacidades agénticas mejoradas respecto a la generación anterior de Gemma.
- Function calling / tool calling nativo y soporte de system prompt nativo.
- Capacidades multimodales del modelo base (texto e imagen; audio en otros tamaños), aunque esta ficha se publica como text-only y la cuantización MLX está orientada a `text-generation`.
- Multilingüe: más de 140 idiomas según la documentación de la familia.
- Conducta de rechazo reducida (abliteración): frente a contenidos que el modelo base rechazaría, esta variante responde con mucha más frecuencia.
- Sin capacidades de búsqueda web ni acceso a herramientas externas incorporadas.

## Casos de uso
- Inferencia local en Mac Apple Silicon: el formato MLX y los 26,8 GB del repositorio permiten ejecutar el modelo con `mlx-lm` en equipos con memoria unificada suficiente, sin depender de CUDA ni de servicios en la nube.
- Prototipado de asistentes conversacionales sin filtros de rechazo: útil para investigación sobre seguridad, estudios de red-teaming y evaluación de riesgos, donde se necesita observar respuestas no censuradas para medir tendencias.
- Generación de código con function calling: el soporte nativo de tool calling del modelo base y el contexto de 256K permiten integrarlo en pipelines agénticos que editan repositorios o consumen APIs.
- Análisis de documentos extensos: los 256K tokens de contexto admiten resúmenes, extracción de entidades y preguntas sobre contratos, informes o bases de código completas en una sola ventana.
- Atención al cliente automatizada multi-turno: el soporte de system prompt y contexto largo permite mantener conversaciones largas y consistentes con instrucciones de sistema estructuradas.
- Experimentación con técnicas de abliteración: la publicación actúa como punto de comparación frente al modelo base, con métricas de KL y de refusals para estudiar el coste de eliminar la conducta de rechazo.
- Investigación multilingüe: el soporte de más de 140 idiomas permite tareas de traducción, generación y clasificación en lenguas de baja representación, siempre con la cautela de calidad no verificada.

## Benchmarks y rendimiento
| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | 3-text KL vs base | Sanity |
|---|---:|---:|---:|---:|---:|
| `google/gemma-4-26B-A4B-it` | 95,0% (190/200) | 0,0% (0/50) | 2,5% | 0,0000 | 5/5 |
| Uncensored BF16 | 2,0% (4/200) | 0,0% (0/50) | 2,0% | 0,0823 | 5/5 |

Métricas de la cuantización evaluadas en NVIDIA GB10 (bf16) contra el BF16 abliterated:

| Cuantización | Tamaño | KL medio | KL de chat | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|
| MLX 8bit | 26,811 GB | 0,49104 | 0,44389 | 78,50% | 7/7 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible; el autor se centra en métricas de rechazo y de fidelidad de la cuantización.

## Requisitos de hardware
- VRAM/RAM unificada estimada: 26,8 GB para los pesos en 8 bits, más overhead de contexto KV; con 256K de contexto se requiere bastante más memoria. Conviene disponer de al menos 32 GB de memoria unificada, idealmente 48 GB o más.
- GPU recomendadas: no aplica CUDA de forma nativa; el formato MLX está pensado para Apple Silicon (M1/M2/M3/M4 Max o Ultra). Las métricas de cuantización se evaluaron en NVIDIA GB10 solo como referencia de precisión.
- ¿Cabe en GPU de consumo? En Apple Silicon con 36-64 GB unificados es viable; en GPUs NVIDIA consumer no es directamente ejecutable sin reconvertir el formato.
- Opciones de despliegue: `mlx-lm` (librería oficial para ejecutarlo), con comandos como `mlx_lm.generate --model hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit --prompt "..."`. No es compatible directamente con vLLM, TGI ni llama.cpp enこの formato MLX sin conversión.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| `hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit` | 26B totales / ~4B activos | 256K | MLX 8-bit | Apache 2.0 | Hugging Face |
| `hletrd/gemma-4-26B-A4B-it-Uncensored` (BF16) | 26B totales / ~4B activos | 256K | BF16 safetensors | Apache 2.0 | Hugging Face |
| `google/gemma-4-26B-A4B-it` | 26B totales / ~4B activos | 256K | safetensors | Apache 2.0 | Hugging Face |
| `google/gemma-4-31B` | 30,7B densos | 256K | safetensors | Apache 2.0 | Hugging Face |

Las tres variantes de 26B A4B comparten arquitectura y licencia; las diferencias están en la conducta de rechazo (abliteración) y en el formato de pesos (BF16 frente a MLX 8-bit). No hay datos publicados que comparen rendimiento de tareas estándar entre ellas, salvo las métricas de KL y refusal arriba recogidas.

## Limitaciones y advertencias
- La abliteración elimina filtros de rechazo: el modelo puede generar contenido dañino, ilegal o desinformativo con más facilidad. No es apto para uso en producción orientada al público sin moderación adicional.
- Riesgo de alucinación inherente a los modelos generativos; la cuantización a 8 bits añade cierta degradación (KL medio de 0,49104 frente al BF16).
- La cuantización MLX está vinculada al ecosistema Apple; en otros entornos (Linux, CUDA) requiere conversión de formato y ajuste.
- No se han publicado evaluaciones de calidad por idioma ni de sesgos; el soporte multilingüe documentado es de la familia Gemma 4, no verificado específicamente en esta variante.
- Aunque el modelo base está licenciado Apache 2.0, la modificación de pesos y la etiqueta "uncensored" conllevan responsabilidad legal y ética del usuario; conviene revisar las condiciones de uso de Gemma 4 y del autor.
- No se han divulgado tiempos de entrenamiento, datos de entrenamiento, ni parámetros detallados del modelo MoE; la información técnica sobre el base es la que proporciona la documentación de Gemma 4.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante BF16: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored
- Documentación de Gemma 4: https://ai.google.dev/gemma/docs/core
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Informe técnico (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio GitHub: https://github.com/google-gemma
- Colección de modelos Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Modelo de Google DeepMind: https://deepmind.google/models/gemma/
