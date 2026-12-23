# goodmai/Qwen3.5-9B-8bit

## Resumen

`goodmai/Qwen3.5-9B-8bit` es una conversión a formato MLX en cuantización de 8 bits del modelo Qwen3.5-9B, publicada por el usuario goodmai y derivada de la conversión intermedia `mlx-community/Qwen3.5-9B-8bit`, que a su vez parte de `Qwen/Qwen3.5-9B-Base`. Se trata, por tanto, de un artefacto de redistribución y empaquetado orientado a Apple Silicon, no de un modelo entrenado desde cero por este autor.

El pipeline declarado es `image-text-to-text`, lo que indica que el modelo base es multimodal (entrada de imagen y texto, salida de texto). La cuantización de 8 bits reduce el peso en disco y memoria respecto a los pesos originales en precisión completa, a cambio de una pérdida de precisión numérica que el usuario debe evaluar en su caso de uso.

Es relevante porque permite ejecutar un modelo de aproximadamente 9.000 millones de parámetros en Macs con Apple Silicon mediante MLX y la aplicación Basalt, sin depender de Python ni de GPUs NVIDIA. La licencia Apache 2.0 del modelo base facilita el uso comercial, aunque conviene revisar los términos del repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles en la información proporcionada |
| Parametros totales | Etiqueta del modelo: 9B (recuento sin verificar; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (formato MLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (librería `transformers`, compatible con `mlx-vlm`) |

Otros datos: tamaño del repositorio 10,4 GB; librería declarada `transformers`; conversión realizada con `mlx-vlm` versión 0.3.12; 56 descargas y 0 likes en el momento de la consulta; creado el 2026-11-15 y actualizado el 2026-12-22.

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Qwen3.5-9B más allá de su carácter multimodal (`image-text-to-text`) y de su etiqueta de tamaño (9B). No se han publicado en esta ficha datos sobre tipo de atención, número de capas, dimensión de las cabezas, uso de mezcla de expertos, ni sobre el corpus de entrenamiento, número de tokens, composición del dataset o técnicas de alineación como RLHF o DPO.

Lo que sí está documentado es el proceso de conversión: el autor tomó `mlx-community/Qwen3.5-9B-8bit` (convertido a su vez desde `Qwen/Qwen3.5-9B` con `mlx-vlm` 0.3.12) y lo redistribuyó con integración para Basalt v0.11.0/v0.23.0, una aplicación y CLI en Swift 6.4 para macOS 27+ sobre Apple Silicon. La cuantización de 8 bits es la única innovación técnica explícita del artefacto.

## Capacidades

- Generación de texto multimodal: el pipeline `image-text-to-text` indica que acepta imágenes junto con texto y produce texto, por ejemplo descripción de imágenes.
- Conversación: etiquetado como `conversational`, orientado a uso de chat multi-turno.
- Ejecución local en Apple Silicon mediante MLX y Basalt, sin Python.
- Compatibilidad con API local: Basalt expone endpoints compatibles con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP (`basalt serve --mcp`).
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes, multilingüismo o modo de pensamiento: no disponibles en la información proporcionada.

## Casos de uso

- Descripción y análisis de imágenes en local: el modelo acepta una imagen y un prompt de texto (`--prompt "Describe this image." --image <ruta>`) mediante `mlx-vlm`, adecuado para prototipos de visión por computador en Mac sin GPU dedicada.
- Asistente conversacional de escritorio en macOS: Basalt permite servir el modelo con `basalt serve --model goodmai/Qwen3.5-9B-8bit --rest` y consumirlo desde aplicaciones que hablan la API de OpenAI, lo que facilita integrar un chat privado sin salida a la nube.
- Integración con herramientas y agentes locales: el soporte MCP de Basalt permite conectar el modelo a servidores de herramientas locales para flujos de automatización en el escritorio.
- Evaluación comparativa de cuantizaciones: al ser una variante de 8 bits de un modelo de 9B, sirve para medir la degradación de calidad frente a los pesos originales en tareas de visión y texto dentro de un mismo entorno MLX.
- Prototipado de pipelines multimodales en investigación: investigadores con Mac pueden validar ideas de image-text-to-text antes de escalar a infraestructura con GPUs NVIDIA, reutilizando el mismo prompt y formato de entrada.
- Servicio REST local para aplicaciones internas: el endpoint compatible con OpenAI permite sustituir llamadas a APIs externas por un servidor local en pruebas de integración o entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 10,4 GB en disco; en ejecución cabe esperar un consumo del orden de esa cifra más la sobrecarga de contexto y del runtime MLX, aunque no se proporciona una medición oficial.
- Plataforma objetivo: Apple Silicon (macOS 27+ según la model card de Basalt), con MLX y Swift 6.4.
- GPU NVIDIA (A100, H100, RTX 4090): no es el objetivo del artefacto; los pesos están en formato MLX, no en GGUF ni en safetensors estándar para CUDA.
- Cabe en equipos consumer Apple: sí, en Macs con memoria unificada suficiente (orientativamente 16 GB o más), aunque el dato exacto no está publicado.
- Opciones de despliegue: `mlx-vlm` (`python -m mlx_vlm.generate ...`) y Basalt (`basalt serve --model goodmai/Qwen3.5-9B-8bit --rest`, con soporte MCP). vLLM, llama.cpp, Ollama y TGI no están documentados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `goodmai/Qwen3.5-9B-8bit` | 9B (etiqueta) | No disponible | MLX 8-bit | Apache 2.0 | Redistribución para Basalt/Apple Silicon |
| `mlx-community/Qwen3.5-9B-8bit` | 9B (etiqueta) | No disponible | MLX 8-bit | Apache 2.0 (según base) | Fuente upstream directa de esta conversión |
| `Qwen/Qwen3.5-9B` / `Qwen/Qwen3.5-9B-Base` | 9B (etiqueta) | No disponible | Safetensors originales | Apache 2.0 | Modelo original; referencia de calidad sin cuantizar |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas entre estas variantes.

## Limitaciones y advertencias

- Es una cuantización de 8 bits: puede degradar ligeramente la calidad frente a los pesos originales, especialmente en tareas sensibles a precisión numérica.
- Artefacto de terceros: el autor goodmai no es el desarrollador del modelo base; la ficha remite a la model card original de Qwen para detalles de entrenamiento y limitaciones.
- El recuento de parámetros (9B) no está verificado y no debe inferirse del tamaño de pesos.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto; deben consultarse en la documentación del modelo base.
- Licencia Apache 2.0 del modelo base, pero cada repositorio de Basalt puede llevar su propia licencia de pesos; verificar antes de uso comercial.
- Formato MLX: no es directamente portable a entornos CUDA sin reconversión.
- El repositorio tiene muy poca tracción (56 descargas, 0 likes), por lo que no hay validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Qwen3.5-9B-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Modelo original referenciado: https://huggingface.co/Qwen/Qwen3.5-9B
- Conversión upstream: https://huggingface.co/mlx-community/Qwen3.5-9B-8bit
- Lanzador Basalt: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3.5-9B-8bit&role=chat
- Web de Basalt: https://bas-alt.vercel.app
- Índice de agentes (llms.txt): https://bas-alt.vercel.app/llms.txt
- Repositorio Basalt v0.11.0: https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Repositorio Basalt v0.23.0: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Índice en ModelScope: https://www.modelscope.ai/models/goodmai/Basalt
- Licencia: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
