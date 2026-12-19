# joaoalvarenga/Muse-Glimmer-1.5-30B-4bit-mlx

## Resumen

Muse-Glimmer-1.5-30B-4bit-mlx es una conversión a 4 bits en formato MLX del modelo multimodal Muse Glimmer 1.5 30B, desarrollado por Meta Superintelligence Lab. La conversión la firma el usuario joaoalvarenga y se ha generado con la herramienta mlx-vlm aplicando cuantización afín con tamaño de grupo 64. El resultado es un modelo de 19,5 GB de pesos en safetensors, pensado para ejecutarse en hardware Apple Silicon mediante la librería MLX.

El modelo original es un transformer causal denso de aproximadamente 29,6B parámetros que incorpora un codificador de percepción visual (ViT-G/14 de unos 1,8B parámetros) para aceptar entradas intercaladas de texto e imagen. Está diseñado específicamente para tareas agénticas autónomas en hardware de consumo: razonamiento multi-paso, uso fiable de herramientas, recuperación ante fallos y comprensión multimodal, con una ventana de contexto de 131.072 tokens o más.

Su relevancia radica en que comprime un modelo de 30B a menos de 20 GB manteniendo, según el autor original, una degradación mínima en tareas agénticas, lo que permite ejecutar agentes multimodales localmente sin infraestructura en la nube. No obstante, la model card advierte de que los benchmarks publicados corresponden al modelo original y no miden esta conversión cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14) |
| Parametros totales | ~29,6B (incluye codificador visual de ~1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072+ tokens |
| Tipos de cuantizacion | 4-bit afín, group size 64 (esta conversión); el original ofrece K-Quant-Dynamic y K-Quant-17GB |
| Idiomas soportados | Más de 100 idiomas según el modelo original; la ficha de esta conversión no detalla la lista |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX) |

Datos adicionales del modelo original: dimensión oculta 6656, 52 capas, patrón de atención [Local, Local, Local, Global] repetido con ventana deslizante de 2048, atención con compuerta, 32 cabezas Q y 2 KV (GQA 16:1), dimensión de cabeza 128, FFN SwiGLU con dimensión intermedia 19.968, RoPE con theta 500.000 solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales) y hasta 4.096 tokens visuales por imagen.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con un codificador de percepción visual dedicado. La atención alterna tres capas locales con ventana deslizante de 2048 y una capa global, con atención con compuerta y GQA de ratio 16:1. El codificador visual es un ViT-G/14 de 50 capas y anchura 1536 con parches de 14 píxeles, que aporta unos 1,8B parámetros. El modelo se destila de Muse Spark y está entrenado con datos multimodales de fuentes públicas, de terceros y de productos de Meta, curados por proveedores externos y personal de Meta. El corte de conocimiento es el 4 de enero de 2026.

Entre las innovaciones técnicas destacan la decodificación especulativa mediante un modelo "drafter" basado en DFlash, un modelo de difusión por bloques que propone bloques de 16 tokens en un solo pase y que el modelo principal verifica en paralelo. También incorpora un mecanismo de esfuerzo de razonamiento controlable para ajustar el equilibrio entre calidad y velocidad, y está optimizado para compatibilidad con scaffolds agénticos como OpenClaw y Hermes Agent. La cuantización de esta conversión concreta se realizó con mlx-vlm y cuantización afín de grupo 64.

## Capacidades

- Generación de texto y razonamiento multi-paso sobre horizontes largos, con planes coherentes en flujos de trabajo extensos.
- Comprensión multimodal de entrada: texto e imagen intercalados, incluyendo capturas de pantalla, gráficos y documentos.
- Uso de herramientas y function calling con esquemas precisos a lo largo de flujos extendidos.
- Ejecución agéntica de extremo a extremo: escritura y depuración de código, resolución de peticiones multi-turno y trabajo dentro de scaffolds.
- Recuperación ante fallos: diagnostica errores de llamadas a herramientas y reintenta en lugar de detenerse.
- Esfuerzo de razonamiento controlable para balancear calidad y velocidad.
- Capacidades multilingües en más de 100 idiomas (según el modelo original).
- Compatibilidad con patrones de orquestación agéntica como OpenClaw y Hermes Agent.
- Salida únicamente de texto.

## Casos de uso

- Agentes autónomos de búsqueda y QA: el modelo puede resolver tareas completas de DeepSearch QA encadenando búsquedas, lectura de resultados y síntesis, gracias a su contexto de 131.072+ tokens y su capacidad de mantener planes coherentes en flujos largos.
- Automatización de ingeniería de software: con soporte de tool calling y entrenamiento en SWE-Bench, puede integrarse en pipelines para escribir, depurar y corregir código dentro de un scaffold agéntico.
- Asistentes que interpretan capturas de pantalla: su codificador visual permite analizar interfaces, gráficos y documentos junto a la conversación, útil para agentes de soporte que diagnostican problemas a partir de imágenes del usuario.
- Orquestación de herramientas en flujos empresariales: el modelo invoca funciones con esquemas precisos y se recupera de errores, adecuado para procesos multi-paso como gestión de tickets o consultas a bases de datos.
- Despliegue local en estaciones de trabajo Apple Silicon: al estar en formato MLX 4-bit con 19,5 GB de pesos, permite ejecutar un agente multimodal sin conexión ni nube en equipos con memoria unificada de 24-32 GB.
- Evaluación de agentes en entornos de investigación: su compatibilidad con scaffolds como OpenClaw y Hermes Agent facilita reproducir benchmarks agénticos (tau3-Bench, MCP-Atlas) en local.
- Procesamiento de documentos con imágenes: extracción y razonamiento sobre informes con tablas y figuras, apoyándose en hasta 4.096 tokens visuales por imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta conversión. La model card indica explícitamente que los benchmarks del modelo original no miden esta conversión cuantizada. El autor original sí menciona evaluaciones en DeepSearch QA, MCP-Atlas, tau3-Bench y SWE-Bench, pero sin cifras en la información proporcionada.

Sí se incluye una tabla de degradación de la cuantización del modelo original (medida como media de precisión en 15 benchmarks comunes):

| | Full Precision | K-Quant-Dynamic | K-Quant-17GB |
|---|---|---|---|
| % Degradación | - | 0,2% | 1,0% |
| Hardware objetivo | 64 GB VRAM | 32 GB VRAM | 24 GB VRAM |

Esta tabla corresponde a las cuantizaciones del modelo original, no a la conversión MLX 4-bit de esta ficha.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 19,5 GB en 4-bit; se necesita margen adicional para la caché KV, el codificador visual y el drafter de decodificación especulativa. El autor original apunta a un envelope de 24 GB o 32 GB.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (memoria unificada de 24-32 GB o superior). Para el modelo original en precisión completa se indica hardware de 64 GB VRAM; las cuantizaciones K-Quant apuntan a 32 GB y 24 GB.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 24-32 GB de memoria unificada; no es un formato pensado para GPUs NVIDIA.
- Opciones de despliegue: mlx-vlm (librería indicada en la model card), con el comando `mlx_vlm.generate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: no disponibles. El modelo original incorpora decodificación especulativa con DFlash para acelerar la generación, pero no se aportan cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A modo orientativo, el modelo se sitúa en la categoría de modelos multimodales de ~30B parámetros para uso agéntico local; la información disponible no permite compararlo con cifras frente a otros modelos concretos.

## Limitaciones y advertencias

- Los benchmarks publicados corresponden al modelo original y no miden esta conversión cuantizada; el rendimiento real de la versión 4-bit MLX puede diferir.
- La cuantización introduce degradación: el autor original reporta 0,2% para K-Quant-Dynamic y 1,0% para K-Quant-17GB, pero no se reporta la degradación de esta conversión 4-bit afín.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se aportan tasas concretas.
- La lista de idiomas de esta conversión no está detallada; el modelo original menciona más de 100 idiomas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente portable a GPUs NVIDIA sin reconversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que la conversión no ha sido validada por la comunidad.
- El alcance del recuento de parámetros no está verificado; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.
- La model card de esta conversión remite al modelo fuente para la arquitectura y evaluaciones de la versión 1.5, ya que el texto incluido describe la versión anterior Muse Glimmer 30B.

## Enlaces

- Conversión MLX 4-bit: https://huggingface.co/joaoalvarenga/Muse-Glimmer-1.5-30B-4bit-mlx
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo original citado en la card: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Librería mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Paper de DFlash (decodificación especulativa): https://arxiv.org/abs/2602.06036
- Paper adicional referenciado en los tags: https://arxiv.org/abs/2610.24628
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
