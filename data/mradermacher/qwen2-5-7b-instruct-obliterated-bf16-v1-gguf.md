# mradermacher/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1-GGUF

## Resumen

Este repositorio contiene cuantizaciones estáticas en formato GGUF del modelo Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1, un derivado del modelo Qwen2.5-7B-Instruct de Alibaba. El autor de las cuantizaciones es mradermacher, un conocido generador de versiones GGUF de la comunidad, mientras que el modelo base "OBLITERATED" procede del usuario OBLITERATUS. El propósito de estas cuantizaciones es reducir los requisitos de memoria del modelo original de 7.000 millones de parámetros para que pueda ejecutarse en hardware de consumo mediante llama.cpp y herramientas compatibles.

Se trata, por tanto, de un artefacto de distribución más que de un modelo nuevo: no se aportan datos sobre el proceso de entrenamiento, el dataset utilizado ni las modificaciones concretas aplicadas por OBLITERATUS respecto al Qwen2.5-7B-Instruct original. La model card es extremadamente escasa y se limita a listar los tipos de cuantización generados.

La relevancia de este repositorio es limitada: al no documentarse qué significa "OBLITERATED" ni qué capacidades o comportamientos se han alterado, su evaluación rigurosa resulta imposible sin pruebas empíricas. Para uso en producción se recomienda partir del Qwen2.5-7B-Instruct oficial, que sí cuenta con documentación completa, licencia clara y benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct; no confirmada en la model card) |
| Parametros totales | 7.000 millones (según el nombre del modelo; no verificado en la card) |
| Parametros activos | no disponible (no es MoE según la nomenclatura) |
| Longitud de contexto | no disponible en la card (el Qwen2.5-7B-Instruct base soporta hasta 131.072 tokens, pero no se confirma para esta variante) |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas generadas con llama.cpp; el original es BF16 en safetensors) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, el proceso de entrenamiento ni las modificaciones aplicadas por OBLITERATUS sobre el modelo base. Por el nombre se infiere que parte de Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parámetros entrenado por Alibaba con aproximadamente 18 billones de tokens, con fases de preentrenamiento, ajuste supervisado y optimización por preferencias (DPO). Sin embargo, el término "OBLITERATED" sugiere una intervención no documentada (posiblemente ablación de direcciones de rechazo, modificación de capas o fine-tuning específico) cuyos detalles, datos y metodología no se recogen en la model card.

Las cuantizaciones han sido generadas con la herramienta de mradermacher (etiquetas `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`), lo que indica conversión desde pesos Hugging Face a GGUF y cuantización estática por tensor. No hay información sobre calibración, datos de validación de perplejidad ni verificación de calidad de las cuantizaciones.

## Capacidades

- Generación de texto y razonamiento: capacidades heredadas del Qwen2.5-7B-Instruct base, aunque no verificadas en esta variante.
- Generación de código y matemáticas: el modelo base destaca en estas áreas, pero no hay confirmación de que la variante "OBLITERATED" las preserve.
- Soporte de tool calling / function calling: presente en Qwen2.5-7B-Instruct; no confirmado aquí.
- Razonamiento multi-paso y uso como agente: no confirmado.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible; el modelo base no incluye visión ni audio.

## Casos de uso

- Experimentación local en hardware de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar un modelo de 7.000 millones de parámetros en GPUs con 6-8 GB de VRAM mediante llama.cpp u Ollama, útil para pruebas de concepto.
- Investigación sobre modificación de comportamientos: si "OBLITERATED" implica ablación de rechazos o edición de pesos, el modelo puede servir para estudiar cómo afectan esas intervenciones a las respuestas, siempre con supervisión humana.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 variantes, lo que permite medir el impacto de la cuantización en perplejidad y calidad de salida sobre un mismo modelo base.
- Prototipado de asistentes conversacionales offline: con la variante Q5_K_M o Q6_K puede desplegarse en un portátil con GPU integrada para demos sin conexión.
- Fines educativos: estudio de pipelines de conversión HF a GGUF y de los formatos de cuantización K-quant e I-quant.
- Generación de texto creativo o lluvia de ideas en entornos controlados: uso de bajo riesgo donde la ausencia de garantías sobre sesgos o alineamiento no sea crítica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (solo pesos, sin overhead de contexto):
  - x-f16: ~14 GB
  - Q8_0: ~7,5 GB
  - Q6_K: ~5,8 GB
  - Q5_K_M: ~5,1 GB
  - Q4_K_M: ~4,4 GB
  - Q3_K_M: ~3,5 GB
  - Q2_K: ~2,7 GB
  - IQ4_XS: ~4,1 GB
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones altas; A100 o H100 solo si se busca throughput elevado con f16.
- Cabe en GPU de consumo: sí, desde una GTX 1660 6 GB con Q4_K_M (con contexto reducido) hasta una RTX 4090 con Q8_0 sin problemas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp. No es compatible directamente con vLLM o TGI en formato GGUF (requerirían los pesos originales en safetensors).
- Latencia y throughput: no disponibles; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Documentacion |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct (oficial) | 7.000 M | 131.072 tokens | Apache 2.0 | safetensors, GGUF oficiales | Completa, con benchmarks |
| Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1-GGUF (este) | 7.000 M (inferido) | no disponible | no disponible | GGUF | Mínima |
| Llama 3.1 8B Instruct | 8.000 M | 131.072 tokens | Llama 3.1 Community License | safetensors, GGUF | Completa, con benchmarks |
| Mistral 7B Instruct v0.3 | 7.200 M | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Completa, con benchmarks |

## Limitaciones y advertencias

- Ausencia total de documentación sobre qué modifica "OBLITERATED": no se puede garantizar que el modelo mantenga el alineamiento, las capacidades de rechazo de contenido dañino ni las habilidades del Qwen2.5-7B-Instruct original.
- Licencia no declarada: no hay certeza de que se permita uso comercial; el modelo base Qwen2.5 es Apache 2.0, pero las modificaciones podrían introducir restricciones no indicadas.
- Riesgo elevado de alucinación y de comportamientos impredecibles al desconocerse el proceso de modificación.
- Idiomas soportados no confirmados; el multilingüismo del modelo base no está garantizado tras la intervención.
- Contexto máximo no confirmado: no se puede asumir la ventana de 131.072 tokens del modelo original.
- Sin benchmarks ni validación de calidad de las cuantizaciones: la variante Q2_K podría degradar notablemente la coherencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación por parte de la comunidad.
- No apto para producción sin una evaluación previa exhaustiva y sin aclaración de la licencia por parte del autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1-GGUF
- Modelo base de la variante: https://huggingface.co/OBLITERATUS/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1
- Modelo original Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
