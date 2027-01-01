# luxfi/zen2

## Resumen
Zen 2 (7B) MLX 4-bit es una cuantización de 4 bits del modelo fundacional denso Zen 2, desarrollado por Hanzo AI, Inc. junto con la Zoo Labs Foundation, que distribuye `luxfi` como "Lux Network Edition" a partir del checkpoint canónico `zenlm/zen2`. El modelo está pensado para ejecución en Apple Silicon mediante la librería MLX y se orienta a nodos L0/L1 de Lux Network, con mención explícita a atestación post-cuántica e inferencia verificable on-chain.

Se trata de un transformer denso con atención GQA de 7B parámetros, 28 capas y tamaño oculto de 3.584, con una ventana de contexto de 32.768 tokens. El checkpoint original está en BF16 y esta edición lo recompila a MLX affine 4-bit con `group_size=64`, ocupando 5,85 GB repartidos en 4 shards `.safetensors`. La relevancia actual reside en que permite ejecutar un modelo de 7B y 32K de contexto en equipos Mac con memoria unificada, con licencia Apache 2.0 y sin dependencia de infraestructura GPU en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con GQA (Zen 2 Dense GQA Transformer) |
| Parametros totales | 7B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | MLX affine 4-bit (`group_size=64`); checkpoint original en BF16 |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en 4 shards (5,85 GB), libreria MLX |

## Arquitectura y entrenamiento
La arquitectura es un transformer denso con atención por grupos de consultas (GQA), 28 capas y tamaño oculto de 3.584, adecuada para 7B parámetros. El checkpoint canónico está entrenado en BF16 y esta edición de `luxfi` es un finetune/cuantización derivada de `zenlm/zen2` a MLX affine 4-bit con `group_size=64`, lo que reduce el peso en disco a 5,85 GB distribuidos en cuatro shards de safetensors.

No se dispone de información en la model card sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre el uso de fases de RLHF, DPO u otros métodos de alineación. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto autoregresiva en inglés, chino y cobertura multilingüe declarada.
- Conversación multiturno (pipeline `text-generation`, etiqueta `conversational`).
- Ventana de contexto de 32.768 tokens, adecuada para documentos largos y conversaciones extensas.
- Cuantización 4-bit nativa para MLX, ejecutable en Apple Silicon.
- No se documenta soporte de tool calling ni de function calling en la información disponible.
- No se documenta soporte de visión, audio, ni modo de razonamiento con etiquetas think.
- No se documenta explícitamente el soporte de agentes o razonamiento multi-paso.

## Casos de uso
- Inferencia local en Apple Silicon: ejecutar el modelo en un Mac con memoria unificada suficiente mediante `mlx_lm.generate`, sin depender de GPU en la nube, gracias a la cuantización MLX 4-bit de 5,85 GB.
- Nodos Lux Network L0/L1: distribuir el modelo como "Lux Network Edition" para inferencia verificable on-chain y atestación post-cuántica, según describe la model card.
- Asistentes conversacionales en inglés y chino: aprovechar la ventana de 32.768 tokens para gestionar conversaciones multiturno con historial extenso.
- Procesamiento de documentos largos: resumir o responder preguntas sobre textos que quepan en la ventana de contexto de 32K tokens en local.
- Prototipado rápido con `hanzo-engine`: servir el modelo con `hanzo-engine serve --model luxfi/zen2` para construir demos y validar pipelines de generación de texto.
- Despliegue en entornos con requisitos de soberanía de cómputo: la licencia Apache 2.0 y el formato safetensors permiten integrar el modelo en infraestructura propia con verificación de integridad mediante el archivo `SHA256SUMS`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Peso del checkpoint cuantizado: 5,85 GB en 4 shards `.safetensors` (con cuantización MLX 4-bit, `group_size=64`).
- VRAM/memoria estimada para inferencia: no disponible en la información proporcionada; como referencia práctica, el peso del modelo más la caché KV para 32K de contexto exige memoria unificada superior a los 5,85 GB del checkpoint.
- GPU recomendadas: no disponible; el modelo está empaquetado para MLX, orientado a Apple Silicon (chips de la serie M). No se listan GPUs NVIDIA ni AMD.
- Compatibilidad con consumer GPU: no se documenta; solo se indica compatibilidad con Apple Silicon vía MLX.
- Opciones de despliegue documentadas: `mlx-lm` (`mlx_lm.generate`) y `hanzo-engine serve`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/Libreria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| luxfi/zen2 (esta ficha) | 7B denso | 32.768 tokens | MLX 4-bit, safetensors | Apache 2.0 | Hugging Face `luxfi/zen2` |
| zenlm/zen2 (checkpoint base) | 7B denso | 32.768 tokens | BF16 (canonico) | Apache 2.0 | Hugging Face `zenlm/zen2` |
| Otros modelos 7B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible no incluye datos de rendimiento comparativos frente a otros modelos de la misma categoría, por lo que la comparativa se limita al checkpoint canónico del mismo autor.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinación: no evaluado; la información no incluye mediciones de fidelidad factual.
- Limitaciones de contexto o idioma: la ventana es de 32.768 tokens; los idiomas explícitamente listados son inglés y chino, con una etiqueta genérica "multilingual" sin detalle de cobertura.
- Restricciones de licencia: Apache 2.0 permite uso comercial; deben respetarse las atribuciones indicadas en el archivo NOTICE del repositorio base.
- La cuantización a 4-bit puede degradar la calidad respecto al checkpoint BF16 canónico; no se aportan métricas de la pérdida de precisión.
- El modelo está empaquetado para MLX (Apple Silicon); no es directamente ejecutable en GPUs NVIDIA ni en pilas como vLLM o llama.cpp sin conversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una distribución recién publicada y sin validación comunitaria.
- El alcance del recuento de parámetros está sin verificar según las notas de la información disponible; el tamaño de 7B es el declarado en la model card.

## Enlaces
- Hugging Face: https://huggingface.co/luxfi/zen2
- Modelo base: https://huggingface.co/zenlm/zen2
- Licencia Apache 2.0: https://huggingface.co/zenlm/zen2/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen2/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
- Lux Network: https://lux.network
