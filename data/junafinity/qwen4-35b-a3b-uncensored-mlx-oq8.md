# junafinity/Qwen4-35B-A3B-Uncensored-MLX-oQ8

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-oQ8 es una cuantización de 8 bits en formato MLX del modelo Qwen4-35B-A3B-Uncensored, una versión "abliterated" (con los mecanismos de rechazo eliminados) del Qwen4-35B-A3B de Alibaba. El modelo original es un Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales con unos 3.000 millones activos por token, arquitectura híbrida de atención lineal y completa, ventana de contexto de 1.048.576 tokens y capacidad de entrada de imagen. Esta conversión la publica junafinity bajo el sello VeriSafe.Live, con el objetivo de ofrecer inferencia nativa en Apple Silicon mediante memoria unificada.

La relevancia de esta ficha está en que combina tres elementos poco habituales en un mismo artefacto: cuantización de 8 bits específica para MLX (oQ8, con grupo de tamaño 64 y unos 8,74 bits por peso), preservación de la torre de visión de 27 capas y de la cabeza MTP (multi-token prediction) de una capa para decodificación especulativa, y eliminación de los rechazos del modelo base. El resultado ocupa 57,8 GiB en disco (62,05 GB) repartidos en 13 shards.

Es importante señalar que el `config.json` de salida declara `model_type: qwen4_exp`, porque la versión 0.8.2 de oMLX solo implementa ese tipo. El modelo carga en oMLX pero no en mlx-vlm estándar ni en transformers. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con atención híbrida lineal/completa (Gated DeltaNet 3:1), hyper-connections y tabla de embeddings n-gram |
| Parametros totales | 56.823.261.843 (≈35B según model card; 56,8B reales en safetensors) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | oMLX oQ8 (afín 8 bits, grupo 64, ~8,74 bits por peso); torre de visión en bf16; capas lineales MTP en 8 bits. Existe variante MXFP4 de ~36,5 GB |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 13 shards, 3.260 tensores totales (333 de visión en BF16, 32 tensores `mtp.*`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas y un patrón de atención híbrido de 3 capas de atención lineal (Gated DeltaNet) por cada capa de atención completa. Cada capa contiene 256 expertos enrutados, de los cuales 8 están activos, más un experto compartido. Incorpora hyper-connections con 4 flujos residuales con compuerta de anchura 2.048 cada uno, y una tabla de embeddings n-gram. La torre de visión es un ViT de 27 capas con patch size 16. La cabeza MTP de una capa se conserva íntegra para permitir decodificación especulativa (Lightning MTP).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original Qwen4-35B-A3B, más allá de lo que declare su model card oficial. La innovación técnica destacable de esta conversión es la preservación conjunta de visión y MTP tras la cuantización, junto con el uso del formato oQ8 de oMLX, que mantiene la torre de visión en bf16 para no degradar la calidad multimodal. La abliteración del modelo intermedio elimina los mecanismos de rechazo mediante modificación de direcciones de activación, un procedimiento que no se detalla en la información disponible.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento (reasoning) declarado en los tags del modelo.
- Entrada de imagen y texto (pipeline `image-text-to-text`), gracias a la torre de visión de 27 capas preservada.
- Generación de código y matemáticas: no hay benchmarks publicados en la información disponible que lo confirmen con cifras.
- Decodificación especulativa mediante la cabeza MTP (Lightning MTP), que acelera la generación.
- Capacidades multilingües limitadas al inglés según la model card.
- Comportamiento sin rechazos: responde a peticiones que el modelo original declinaría.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la información disponible.

## Casos de uso

- Investigación en interpretabilidad y mecanismos de rechazo: el modelo permite estudiar qué direcciones de activación codifican la negativa a responder, comparando con el Qwen4 original. Es adecuado porque la abliteración está documentada como punto de partida y el contexto de 1M tokens permite analizar trazas largas.
- Red-teaming y evaluación de robustez: sirve para generar ataques y respuestas adversarias en pipelines de seguridad, ya que no aplica guardarraíles propios y expone el comportamiento del modelo base sin alineamiento.
- Experimentos controlados de seguridad de IA: al ser una cuantización fiel (8 bits) del modelo abliterated, permite reproducir resultados en Apple Silicon sin depender de GPUs dedicadas.
- Procesamiento de documentos largos con imagen: la ventana de 1.048.576 tokens y la entrada visual permiten analizar informes extensos con figuras en una sola pasada, útil en investigación documental.
- Prototipado local en Mac: con unos 82 tok/s en un M4 Max sin MTP y 96-120 tok/s con Lightning MTP, es viable para desarrollo y pruebas de concepto en memoria unificada de Apple Silicon.
- Estudio comparativo de cuantizaciones: la existencia de la variante MXFP4 (36,5 GB, ~60 tok/s) permite medir el compromiso entre fidelidad y velocidad en el mismo hardware.
- Análisis multimodal de imágenes en investigación: la torre ViT en bf16 conserva la calidad visual para tareas de descripción y extracción de información de imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de velocidad de decodificación:

| Métrica | Valor |
|---|---|
| Decodificación sin MTP (M4 Max) | ~82 tok/s |
| Decodificación con Lightning MTP (M4 Max) | 96-120 tok/s |
| Tamaño en disco (oQ8) | 57,8 GiB (62,05 GB) |
| Tamaño en disco (MXFP4, variante) | ~36,5 GB |
| Velocidad MXFP4 (M4 Max) | ~60 tok/s |

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 62 GB libres para cargar los 57,8 GiB de pesos más overhead de contexto y caché KV. Con contexto de 1M tokens, el consumo adicional de caché puede ser muy elevado.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M4 Max con 64 GB o más; M3/M2 Ultra con 128 GB o más para contexto largo). No se ha validado en GPUs NVIDIA según la información disponible.
- ¿Cabe en GPU de consumo? En Apple Silicon de gama alta sí; en GPUs dedicadas de consumo (RTX 4090 con 24 GB) no cabe en oQ8. La variante MXFP4 de 36,5 GB tampoco cabe en 24 GB.
- Opciones de despliegue: exclusivamente oMLX 0.8.2 (probado). No carga en mlx-vlm estándar ni en transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: ~82 tok/s sin MTP y 96-120 tok/s con Lightning MTP en M4 Max, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-oQ8 (este) | ~35B (56,8B reales) | ~3B | 1.048.576 | Apache-2.0 | MLX oQ8, solo oMLX |
| Qwen4-35B-A3B-Uncensored-MLX-MXFP4 | ~35B | ~3B | 1.048.576 | Apache-2.0 | MLX MXFP4, ~36,5 GB |
| Qwen/Qwen4-35B-A3B (base original) | ~35B | ~3B | 1.048.576 | Apache-2.0 | Pesos originales, con alineamiento |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~35B | ~3B | 1.048.576 | Apache-2.0 | Pesos abliterated sin cuantizar |

No se dispone de datos de rendimiento comparativo en benchmarks entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Alineamiento de seguridad eliminado: el modelo cumple peticiones dañinas, poco éticas, ofensivas o ilegales que el Qwen4 original rechazaría. No tiene guardarraíles internos significativos.
- Uso previsto exclusivamente de investigación: interpretabilidad, seguridad de IA, red-teaming, evaluación de robustez y experimentos controlados. El autor desaconseja explícitamente desplegarlo ante usuarios finales o en producto.
- Responsabilidad plena del usuario sobre el uso y todo lo generado.
- Compatibilidad restringida: solo carga en oMLX 0.8.2; no funciona en mlx-vlm estándar ni en transformers. El `model_type: qwen4_exp` es un parche de compatibilidad, no el tipo original (`qwen4_moe`).
- Idiomas: solo inglés declarado; el rendimiento en castellano no está documentado.
- Riesgo de alucinación: no cuantificado en la información disponible, pero es esperable en un modelo sin alineamiento y sin benchmarks publicados.
- Sesgos: no documentados en la información disponible; la abliteración puede amplificar sesgos al eliminar filtros.
- Contexto de 1M tokens: el consumo de memoria de la caché KV a esa longitud puede exceder la memoria disponible incluso en equipos de 128 GB.
- Licencia Apache-2.0 permite uso comercial, pero las advertencias del autor y la ausencia de alineamiento hacen desaconsejable el despliegue en producción orientado a usuarios.

## Enlaces

- Hugging Face: https://huggingface.co/junafinity/Qwen4-35B-A3B-Uncensored-MLX-oQ8
- Modelo base abliterated: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MXFP4: https://huggingface.co/junafinity/Qwen4-35B-A3B-Uncensored-MLX-MXFP4
- Runtime oMLX: https://github.com/jundot/omlx
- VeriSafe.Live: https://verisafe.live
