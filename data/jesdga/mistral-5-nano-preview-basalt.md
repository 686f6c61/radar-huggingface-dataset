# jesdga/Mistral-5-Nano-Preview-Basalt

## Resumen

Mistral-5-Nano-Preview-Basalt es una publicación de `jesdga` que consiste en una cuantización del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` para su uso con la librería `basalt`, una librería de inferencia orientada a GPUs Blackwell. El modelo pertenece a la familia Mistral-5 (etiqueta `mistral5`) y emplea una arquitectura de mezcla de expertos (MoE), a juzgar por las etiquetas `moe` y por el sufijo `95B-A7B` del modelo base, que indica aproximadamente 95.000 millones de parámetros totales con unos 7.000 millones activos por token.

La model card es mínima: únicamente incluye una imagen de cabecera, el enlace a `basaltllm.com` y el texto "Coming soon", sin descripción técnica, datos de entrenamiento ni resultados de benchmarks. El repositorio tiene un tamaño de 0,0 GB, lo que sugiere que los pesos no están subidos o que el repositorio solo contiene metadatos. No obstante, la ficha se publica porque la combinación de un MoE de ~95B con ~7B activos y una licencia abierta de ecosistema Mistral es relevante para desarrolladores que evalúan modelos de razonamiento de alto rendimiento con coste de inferencia reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), según etiquetas `moe` y sufijo `95B-A7B` del modelo base |
| Parametros totales | ~95.000 millones (según nombre del modelo base `NemoChonk-Nano-95B-A7B-Preview`; no confirmado en model card) |
| Parametros activos | ~7.000 millones (según sufijo `A7B`; no confirmado en model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo es en sí una cuantización del base, según `base_model_relation: quantized`) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight (etiquetada como `other` en Hugging Face) |
| Formato de pesos | no disponible (librería: `basalt`) |

## Arquitectura y entrenamiento

El modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` es un transformer de mezcla de expertos con aproximadamente 95.000 millones de parámetros totales y unos 7.000 millones activos por token, según la nomenclatura del propio nombre. La publicación de `jesdga` es una cuantización de ese base para la librería `basalt`, orientada a GPUs Blackwell. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO, ni sobre innovaciones técnicas específicas (attention lineal, decodificación especulativa, etc.). La model card no incluye ningún detalle al respecto.

## Capacidades

- Generación de texto y razonamiento: el modelo base pertenece a la familia Mistral-5, orientada a tareas de razonamiento, aunque no hay confirmación explícita en la model card.
- Código y matemáticas: no disponible (no se documenta en la información proporcionada).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación de inferencia en GPUs Blackwell: el modelo está empaquetado para la librería `basalt`, por lo que su uso principal documentado es probar el rendimiento de un MoE de ~95B con ~7B activos en hardware Blackwell, midiendo throughput y latencia frente a otras librerías.
- Servicio de razonamiento de alto rendimiento con coste reducido: al activar solo ~7B parámetros por token, un despliegue de este MoE permite atender cargas de razonamiento complejo con un coste de cómputo por token muy inferior al de un modelo denso de 95B, siempre que se confirme el rendimiento real.
- Prototipado de aplicaciones de código y matemáticas: si el modelo base mantiene las capacidades de la familia Mistral-5, podría emplearse en asistentes de programación y resolución de problemas, aunque la ausencia de benchmarks impide garantizarlo.
- Integración en pipelines de agentes: un MoE de este tamaño con activación reducida es adecuado para orquestar agentes multi-paso en entornos con presupuesto de GPU limitado, siempre que se valide el soporte de tool calling.
- Investigación sobre cuantización y librerías de inferencia: el repositorio sirve como caso de estudio de cuantización de un MoE de ~95B para `basalt`, útil para comparar precisión y velocidad frente a GGUF, vLLM o llama.cpp.
- Despliegue en clústeres con GPUs Blackwell: al estar optimizado para esa arquitectura, encaja en entornos de datacenter con B100/B200 para servir cargas de razonamiento a gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un MoE de ~95B en cuantización de 4 bits requiere del orden de 50-60 GB de VRAM solo para pesos, más KV cache; en 8 bits, del orden de 100 GB. Estas cifras son estimaciones basadas en el tamaño del modelo base y no están confirmadas por el autor.
- GPU recomendadas: el modelo está orientado a GPUs Blackwell (B100/B200) según la model card ("for Basalt, on Blackwell"). No se documentan otras GPU compatibles.
- ¿Cabe en consumer GPU? No disponible. Con ~95B parámetros totales, no cabría en una RTX 4090 (24 GB) ni en una RTX 5090 (32 GB) en cuantizaciones habituales, salvo cuantizaciones extremas no documentadas.
- Opciones de despliegue: librería `basalt` (según `library_name: basalt`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparativa rigurosa.

## Limitaciones y advertencias

- La model card está prácticamente vacía ("Coming soon"), por lo que no hay documentación sobre capacidades, idiomas, contexto ni rendimiento.
- El repositorio tiene un tamaño de 0,0 GB, lo que sugiere que los pesos pueden no estar disponibles o que el repositorio solo contiene metadatos; conviene verificarlo antes de intentar su descarga.
- La licencia `mistral-5-ecosystem-open-weight` está etiquetada como `other` en Hugging Face; es necesario revisar los términos completos antes de cualquier uso comercial, ya que las licencias de ecosistema de Mistral suelen incluir condiciones específicas.
- Al ser una cuantización de un modelo base en preview, puede presentar degradación de precisión frente al original; no se documenta el método de cuantización ni la pérdida asociada.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones de contexto o idioma.
- El soporte está restringido a la librería `basalt` y a GPUs Blackwell según la model card, lo que limita su portabilidad a otros entornos.
- El autor (`jesdga`) no es el desarrollador original del modelo base (`mistralai`), por lo que la trazabilidad y el soporte son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/jesdga/Mistral-5-Nano-Preview-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Website de Basalt: https://basaltllm.com
