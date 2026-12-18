# aakaashj/Hydra-1-Flash-TFQ5-Ultra

## Resumen

Hydra-1-Flash-TFQ5-Ultra es una cuantización comunitaria del modelo Perplexity Hydra 1 Flash, un transformer de tipo Mixture of Experts (MoE) desarrollado por Perplexity AI a partir de GLM-5.3-Flash y orientado a investigación y uso de herramientas. La conversión la firma el usuario aakaashj y emplea el formato propietario TensorFold TFQ5, que combina 4,5 bits por peso en los expertos enrutados y 5 bits en los expertos compartidos, con el objetivo de reducir el peso en disco sin recalibración de Hessian.

El modelo base cuenta con aproximadamente 16.917 millones de parámetros en los metadatos del Hub, aunque el autor advierte que el recuento genérico puede omitir los pesos TFQ5. El paquete completo ocupa unos 200,4 GB y no puede ejecutarse únicamente con los seis ficheros safetensors: requiere los ficheros `.tffp5` de expertos enrutados y proyecciones compartidas, además de tablas `pw_v5_tables.bin`, índice, tokenizador y plantilla. Está pensado para despliegues con TensorFold GLM CUDA y, según las pruebas del autor, soporta contextos configurados de hasta 1.048.576 tokens.

Su relevancia radica en que demuestra un flujo de cuantización mixta (FP8-GPTQ de origen, TFQ5 en destino) para un MoE de gran contexto orientado a agentes y tool calling, con licencia MIT heredada del modelo original, aunque su utilidad práctica queda condicionada a disponer del runtime TensorFold específico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `glm5_next`, base GLM-5.3-Flash) |
| Parámetros totales | 16.917.224.286 (metadatos Hub; el autor indica que el recuento puede omitir pesos TFQ5) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens configurados (prueba local con paged FP8 KV) |
| Tipos de cuantización | TFQ5: 4,5 bits/peso en expertos enrutados, 5 bits/peso en expertos compartidos; tensores residuales en precisión original con metadatos FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors + ficheros TensorFold `.tffp5` (`moe_L03` a `moe_L45`, `nonmoe.tffp5`) + `pw_v5_tables.bin` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos derivada de GLM-5.3-Flash, con expertos enrutados por capa (`moe_L03.tffp5` a `moe_L44.tffp5`) y proyecciones compartidas separadas en `nonmoe.tffp5`. La capa adicional de predicción se incluye como `moe_L45.tffp5` con sus tensores originales para compatibilidad del cargador. El checkpoint fuente es la revisión `0932da0b01300e77c6e7fdbe536d16ab147b2a9f` en formato FP8-GPTQ fusionado.

La conversión se realizó con el convertidor CUDA TFQ v4.2.0, aplicando búsqueda exacta, ecualización de Sinkhorn y pulido de escalas, sin calibración de Hessian. Las proyecciones compartidas se separaron de los shards enrutados sin recuantizar para ajustarse al número de tensores esperado por TensorFold. El autor menciona un drafter DFlash2 opcional (GLM-5.3-Flash-DFlash2 de incoai) para decodificación especulativa de 4 bits, aunque no se detalla su integración en el entrenamiento.

## Capacidades

- Generación de texto conversacional y de tipo agente, con soporte de modo de razonamiento (thinking) activable y desactivable mediante plantilla.
- Uso de herramientas y function calling: el autor reporta una prueba simulada de consulta de stock completada con éxito.
- Recuperación exacta en contextos muy largos: en dos pruebas sintéticas de despacho devolvió los tres códigos solicitados situados al inicio, medio y final de la entrada.
- Razonamiento matemático básico: corrigió un error de división al activar el modo thinking.
- Capacidad multimodal de visión: la plantilla de chat GLM usada localmente incluye soporte de visión, aunque no se realizó evaluación de visión.
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Agentes de recuperación documental con contexto masivo: el modelo procesó una entrada de 1.023.151 tokens y devolvió códigos exactos en posiciones extremas, lo que lo hace apto para búsqueda sobre corpus extensos en una sola pasada, a costa de tiempos de prefill de horas.
- Automatización de atención al cliente con tool calling: la prueba de consulta de stock sugiere que puede encadenar llamadas a funciones para resolver peticiones transaccionales, siempre que el harness multiagente del modelo original esté disponible.
- Asistente de razonamiento con modo thinking conmutable: permite alternar entre respuestas rápidas (38,9–50,5 tokens/s en prosa) y respuestas razonadas (46,9–61,8 tokens/s) según la tarea, útil para pipelines que ajustan coste y precisión.
- Análisis de documentos regulatorios o contratos largos: con ventana de 1M tokens puede ingerir expedientes completos sin troceado, aunque el coste de prefill (6.639 s para 1M tokens en el hardware del autor) obliga a planificar el uso por lotes.
- Investigación en cuantización MoE: el paquete sirve como referencia reproducible de conversión TFQ5 con separación de expertos compartidos y sin Hessian, útil para estudiar el impacto de la cuantización en modelos GLM.
- Despliegue en clústeres con TensorFold: equipos con DGX Spark o nodos similares pueden servir el modelo con TP4 y KV en FP8 paginado para cargas internas de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta pruebas funcionales y de velocidad:

| Métrica | Valor |
|---|---|
| Tokens generados/s (prosa, thinking off, 3 tareas) | 38,9–50,5 |
| Tokens generados/s (razonamiento, thinking on, 3 tareas) | 46,9–61,8 |
| Time to first token, prompt de 61.129 tokens | 385,9 s |
| Time to first token, prompt de 1.023.151 tokens | 6.639,2 s (≈1 h 51 min) |
| Decode tokens/s en pruebas de recuperación | 57,4 y 48,3 |

Estas cifras corresponden a cuatro DGX Sparks con TensorFold 1.3.8 personalizado, TP4, contexto de 1.048.576, KV FP8 paginado y DFlash2 de 4 bits, con temperatura cero y peticiones únicas. El autor advierte que no establecen una mejora frente a otro formato.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete completo ocupa 200,4 GB en disco, por lo que la inferencia requiere repartir pesos entre varias GPU (el autor usó TP4 sobre cuatro DGX Sparks).
- GPU recomendadas: DGX Spark en configuración de cuatro nodos con TensorFold GLM CUDA; no se reportan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en una GPU consumer individual dado el tamaño del paquete y la necesidad de un cargador TensorFold específico.
- Opciones de despliegue: TensorFold 1.3.8 (build GLM CUDA personalizado) con lanzador TFQ5; el drafter DFlash2 de incoai es opcional. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; el prefill de 1M tokens ronda las dos horas en el hardware del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hydra-1-Flash-TFQ5-Ultra (este) | 16,9B (metadatos) | 1.048.576 | TFQ5 (4,5/5 bits) | MIT | Hugging Face, requiere TensorFold |
| perplexity-ai/hydra-1-flash | no disponible | no disponible | FP8-GPTQ | MIT | Hugging Face |
| incoai/GLM-5.3-Flash-DFlash2 | no disponible | no disponible | 4 bits (drafter) | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Dependencia fuerte del runtime: los safetensors por sí solos no ejecutan el modelo; se necesita TensorFold GLM CUDA y todos los ficheros `.tffp5` y `pw_v5_tables.bin`.
- Riesgo de alucinación no evaluado: el autor no realizó comparación con el checkpoint original ni benchmarks de investigación.
- Idiomas soportados no documentados, lo que impide garantizar calidad multilingüe.
- El modo thinking desactivado produjo al menos un error aritmético (división) que se corrigió al activarlo; conviene activar razonamiento en tareas numéricas.
- Coste de prefill muy alto en contextos largos (más de hora y media para 1M tokens), lo que limita su uso interactivo.
- El recuento de parámetros del Hub puede no reflejar los pesos TFQ5, por lo que las estimaciones de tamaño deben basarse en los 200,4 GB del repositorio.
- Licencia MIT heredada del modelo original; el autor declara que se trata de una conversión independiente y no oficial de Perplexity AI.
- El harness multiagente mencionado en la model card original no se incluye en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aakaashj/Hydra-1-Flash-TFQ5-Ultra
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Revisión fuente del modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash/tree/0932da0b01300e77c6e7fdbe536d16ab147b2a9f
- Convertidor TFQ v4.2.0: https://github.com/ashhart/TFQ/tree/79dacbbad42b09cab4264052e53b81d267616d35
- TensorFold 1.3.8 (build GLM CUDA): https://github.com/ashhart/TensorFold/tree/fb00ac31e4823c7370006a51f60b2727c997a205
- Drafter DFlash2 opcional: https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2/tree/7d74cdd881ed7e32c31175984a67823127b66cfe
