# just-in-metal/gemma-4-E2B-it-MLX-4bit

## Resumen

`just-in-metal/gemma-4-E2B-it-MLX-4bit` es una cuantización a 4 bits del modelo `google/gemma-4-E2B-it`, publicada por el usuario `just-in-metal` y derivada del trabajo del equipo de LM Studio con la herramienta `mlx_vlm`. Se trata de una conversión optimizada para Apple Silicon que mantiene el pipeline `any-to-any` (entrada y salida multimodal) del modelo original de Google. El repo ocupa 4,4 GB y contiene 5.123.178.051 parámetros reales almacenados en safetensors.

El modelo resuelve el problema de ejecutar un modelo multimodal de la familia Gemma 4 en hardware de Apple con memoria unificada limitada, reduciendo el peso de los pesos mediante cuantización de 4 bits sobre el framework MLX. La relevancia actual radica en que permite desplegar localmente un modelo `any-to-any` (texto e imagen) en Macs, algo que la versión completa en bf16 no permite con comodidad en equipos de consumo.

La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks del modelo base es escasa en la model card proporcionada: esta se limita a indicar que es una cuantización MLX 4-bit del modelo de Google y a remitir a la ficha original. Por tanto, los detalles arquitectónicos y de rendimiento se marcan como no disponibles cuando no se pueden confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-E2B-it; pipeline any-to-any) |
| Parametros totales | 5.123.178.051 (según safetensors del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (cuantización MLX) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base `google/gemma-4-E2B-it`. Se sabe que el pipeline declarado es `any-to-any`, lo que implica capacidades multimodales de entrada y salida (image-text-to-text según los tags). El nombre "E2B" sugiere una variante de eficiencia dentro de la familia Gemma 4, pero no se confirma en la información disponible si se trata de un transformer denso, un MoE o una arquitectura híbrida.

Respecto al entrenamiento, no se proporcionan datos sobre número de tokens, composición del dataset ni si hubo RLHF o DPO. La model card únicamente indica que la cuantización fue realizada por el equipo de LM Studio usando `mlx_vlm`, una herramienta para convertir modelos vision-language a MLX. No se documenta ninguna innovación técnica adicional más allá de la propia cuantización 4-bit para Apple Silicon.

## Capacidades

- Generación de texto y conversación multi-turno (modelo etiquetado como `-it`, instruction-tuned).
- Procesamiento de imagen y texto de entrada (`image-text-to-text`), con salida any-to-any según el pipeline declarado.
- Ejecución local en Apple Silicon mediante MLX.
- Capacidades de razonamiento y código: no confirmadas en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponibles (no se listan idiomas).
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en Mac: el formato MLX 4-bit permite ejecutar un modelo multimodal de ~5.100 millones de parámetros en equipos Apple Silicon con memoria unificada, sin depender de GPUs dedicadas ni de servicios en la nube.
- Prototipado de aplicaciones image-text-to-text: al ser un modelo `any-to-any`, sirve para experimentar con pipelines que reciben imágenes y texto y generan respuestas, aprovechando la cuantización para iterar rápido en local.
- Desarrollo y pruebas offline: útil en entornos sin conexión o con requisitos de privacidad, donde no se pueden enviar imágenes o texto a APIs externas.
- Integración en LM Studio: al estar destacado en el programa Community Models de LM Studio, se puede cargar directamente en esa aplicación para pruebas interactivas de chat multimodal.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la pérdida de calidad de una cuantización 4-bit MLX frente al modelo base en tareas de visión y lenguaje.
- Fines educativos y de investigación: permite estudiar el comportamiento de un modelo Gemma 4 multimodal en hardware de consumo, con un peso de repo de 4,4 GB manejable para descarga y almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 4,4 GB en cuantización 4-bit; se recomienda al menos 8 GB de memoria unificada libre para cargar el modelo con margen para el contexto y las imágenes.
- Hardware objetivo: Apple Silicon (MLX). No está pensado para GPUs NVIDIA/AMD ni para CPU x86 con CUDA.
- GPU recomendadas: chips Apple M-series (M1, M2, M3, M4 y variantes Pro/Max/Ultra). En modelos con 16 GB o más de memoria unificada debería caber con holgura; en configuraciones de 8 GB puede ser ajustado.
- ¿Cabe en GPU de consumo? Sí, en Apple Silicon de consumo; no aplica a GPUs dedicadas convencionales por el formato MLX.
- Opciones de despliegue: MLX (`mlx_vlm`), LM Studio (soporte MLX), y potencialmente `mlx-lm`/`mlx-vlm` para scripts propios. No es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin reconversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| just-in-metal/gemma-4-E2B-it-MLX-4bit | 5.123.178.051 | no disponible | safetensors MLX 4-bit | apache-2.0 | Cuantización comunitaria para Apple Silicon |
| google/gemma-4-E2B-it | no disponible | no disponible | safetensors | licencia Gemma 4 | Modelo base original de Google |
| Otras cuantizaciones 4-bit del mismo base (GGUF, AWQ, etc.) | ~5.100 M | no disponible | GGUF / varios | según autor | No disponibles en la información proporcionada |

La comparación con alternativas de la misma categoría queda limitada porque no se dispone de datos de rendimiento ni de otras cuantizaciones documentadas en la información proporcionada.

## Limitaciones y advertencias

- La model card es mínima: no documenta sesgos, datos de entrenamiento ni evaluación, por lo que no se puede garantizar el comportamiento en dominios sensibles.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluación publicada que lo cuantifique.
- La cuantización 4-bit puede degradar la calidad frente al modelo base en tareas exigentes, especialmente en razonamiento y percepción visual fina.
- Idiomas soportados no declarados: no se puede asumir un rendimiento multilingüe uniforme.
- Licencia: aunque el repo declara `apache-2.0`, enlaza a la licencia de Gemma 4 de Google; conviene revisar los términos del modelo base antes de uso comercial, ya que pueden imponer restricciones adicionales.
- Formato MLX: no es portable a otros runtimes sin conversión; limita el despliegue a ecosistema Apple.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni informes de calidad.
- LM Studio declina explícitamente cualquier garantía sobre los modelos comunitarios; el soporte y la responsabilidad recaen en el autor de la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/just-in-metal/gemma-4-E2B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- MLX (Apple Machine Learning Research): https://github.com/ml-explore
- mlx_vlm: https://github.com/Blaizzy/mlx-vlm
- LM Studio: https://lmstudio.ai
- Discord de LM Studio: https://discord.gg/aPQfnNkxGC
