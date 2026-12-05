# mavis-ai/Gemma4-12B-Q4T

## Resumen

mavis-ai/Gemma4-12B-Q4T es una compilación cuantizada del modelo multimodal denso Gemma 4 12B de Google, publicada por mavis-ai como derivado sin entrenamiento (data-free) y redistribuida bajo licencia Apache 2.0. El paquete no es un fine-tune: parte del checkpoint oficial `google/gemma-4-12B-it` (revision `707f0a3b`) y aplica una receta de cuantización propia denominada Q4T, que combina proyecciones MLP codificadas en trellis de 4 bits (K4, estilo EXL3) con proyecciones de atención en 6 bits afines y embeddings en 8 bits.

El modelo base es un transformer denso de 48 capas (40 de atención con ventana deslizante de 1.024 tokens y 8 de atención completa), tamaño oculto 3840, MLP intermedio de 15360 y vocabulario de 262.144 tokens, con una longitud de contexto declarada de 262.144 tokens. Acepta texto, imágenes, vídeo y audio como entrada; el motor de inferencia R.E.V.I.S. todavía no admite audio.

Su relevancia es acotada pero específica: está empaquetado para R.E.V.I.S., un "Cognitive OS" local para IA multiagente en Mac, e incluye un drafter de decodificación especulativa (MTP) de 0,58 GB. El precio de esa optimización es una compatibilidad muy restringida: los tensores MLP en trellis requieren kernels propios y el modelo no funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM, solo en R.E.V.I.S. v1.3.4 o posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (40 capas de atención con ventana deslizante de 1.024 tokens + 8 de atención completa) |
| Parametros totales | 5.592.395.824 (según safetensors del repo; el nombre comercial indica 12B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q4T: MLP en trellis K4 (4 bits, codebook EXL3, receta `v3-gss110`, rotación Hadamard de 128 puntos), atención 6 bits afín (g64), embeddings y LM head 8 bits afín (g64), normas y `layer_scalar` en BF16, embedders de visión y audio en BF16, KV cache 8 bits en runtime |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (1 archivo core de 3,13 GB + 6 archivos trellis de 0,71 GB), más drafter MTP en `drafts/` |

## Arquitectura y entrenamiento

El modelo base Gemma 4 12B es un transformer denso multimodal con 48 capas, hidden size 3840, MLP intermedio de 15360 y vocabulario de 262.144 tokens. La atención alterna 40 capas con ventana deslizante de 1.024 tokens y 8 capas de atención completa, lo que abarata el coste de contexto largo manteniendo capacidad de atención global. Los embedders de visión y audio están en BF16 y no hay torre de visión separada.

Esta compilación no aplica entrenamiento de ningún tipo: es una cuantización data-free. Las 144 proyecciones MLP (gate, up y down de las 48 capas) se codifican en trellis de 4 bits con un codebook MCG estilo EXL3, rotación Hadamard de 128 puntos y vectores de signo por canal (`suh`, `svh`); el encoder minimiza el MSE sobre pesos rotados, sin conjunto de calibración, sin redondeo Hessiano, sin matriz de importancia y sin QAT. Las proyecciones de atención se cuantizan a 6 bits afines (g64) con `mx.quantize` (redondeo al más cercano) desde el BF16 original. La regla R1 del conversor prevé almacenar en 8 bits afines cualquier tensor MLP cuyo error relativo MSE supere 1,5 veces la mediana de su clase, pero ningún tensor de este paquete cae bajo esa regla. El paquete incluye además un drafter MTP en 8 bits (0,46 GB) y su `ProposalHead` (0,12 GB) para decodificación especulativa.

## Capacidades

- Generación de texto conversacional y razonamiento general sobre el modelo base Gemma 4 12B.
- Entrada multimodal de imagen y vídeo (image-text-to-text); el modelo base admite audio, pero el motor R.E.V.I.S. no lo acepta todavía.
- Contexto largo de hasta 262.144 tokens, útil para documentos extensos o conversaciones multi-turno prolongadas.
- Decodificación especulativa integrada mediante el drafter MTP incluido, que acelera la generación en el motor R.E.V.I.S.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistente local en Mac para desarrolladores: el paquete está pensado para R.E.V.I.S. en Apple silicon, con pesos de 7,38 GB y KV cache de 8 bits, lo que permite ejecutar un modelo multimodal de contexto largo en un equipo de sobremesa sin GPU dedicada.
- Procesamiento de documentos largos con imágenes: la ventana de 262.144 tokens y la entrada de imagen permiten analizar informes, contratos o manuales con figuras intercaladas en una sola pasada.
- Análisis de vídeo en local: el modelo acepta vídeo como entrada, adecuado para resumen de grabaciones o extracción de eventos en flujos de trabajo privados.
- Agentes multiagente en local: R.E.V.I.S. está orientado a IA multiagente; el drafter MTP reduce la latencia por token, lo que importa cuando varios agentes generan turnos encadenados.
- Prototipado de aplicaciones multimodales con licencia permisiva: al ser Apache 2.0, se puede integrar en productos sin las restricciones de uso de otros pesos abiertos, siempre que se acepte la dependencia del motor R.E.V.I.S.
- Investigación sobre cuantización trellis: el paquete incluye manifiestos (`q4t_manifest.json`, `q4t_sources.json`, `dense_affine_manifest.json`) que documentan la receta y permiten reproducir o auditar el proceso de cuantización.
- Evaluación comparativa de decodificación especulativa: el drafter MTP empaquetado permite medir la ganancia de throughput frente a decodificación autoregresiva estándar en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una sección de benchmarks, pero el contenido proporcionado se interrumpe antes de incluir cifras.

## Requisitos de hardware

- VRAM/espacio de pesos: 7,38 GB en decimal (6,9 GiB) para el modelo, más 0,58 GB del drafter MTP y su proposal head; en total, alrededor de 8 GB de pesos.
- KV cache en runtime a 8 bits: el consumo depende de la longitud de contexto; con 262.144 tokens de ventana máxima, la cache puede ser muy voluminosa y conviene limitar la longitud efectiva según la memoria disponible.
- Hardware objetivo: Apple silicon (Mac). El paquete está etiquetado explícitamente para esta plataforma y el motor R.E.V.I.S. proporciona los kernels de decodificación trellis.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por el momento, ya que el modelo no funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM.
- Opciones de despliegue: únicamente R.E.V.I.S. v1.3.4 o posterior. No hay soporte para llama.cpp, Ollama, TGI ni vLLM.
- Latencia y throughput: no disponibles. La decodificación especulativa con el drafter MTP debería reducir la latencia por token, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Despliegue |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-12B-Q4T | 5.592.395.824 (según safetensors) | 262.144 | Texto, imagen, vídeo (audio en el base) | Apache 2.0 | Solo R.E.V.I.S. v1.3.4+ en Apple silicon |
| google/gemma-4-12B-it (base) | 12B (nominal) | 262.144 | Texto, imagen, vídeo, audio | Licencia Gemma 4 | Ecosistema estándar (transformers, vLLM, etc.) |
| Cuantizaciones GGUF/AWQ de Gemma 4 12B | 12B (nominal) | 262.144 | Igual que el base | Según derivado | llama.cpp, Ollama, vLLM, TGI |

La comparativa con alternativas de otros fabricantes no está disponible en la información proporcionada. Frente al checkpoint oficial, esta compilación reduce el peso a 7,38 GB pero pierde portabilidad total: cualquier despliegue fuera de R.E.V.I.S. requiere implementar los kernels de decodificación trellis.

## Limitaciones y advertencias

- Compatibilidad restringida: no funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM; solo en R.E.V.I.S. v1.3.4 o posterior. Esto invalida la mayoría de pipelines de producción estándar.
- La cuantización es data-free y sin QAT: la calidad puede degradarse respecto al BF16 original, especialmente en tareas sensibles a precisión numérica. No se han publicado evaluaciones que cuantifiquen esa pérdida.
- El número de parámetros reportado por safetensors (5.592.395.824) no coincide con el "12B" del nombre comercial; conviene verificar el inventario real de tensores antes de dimensionar infraestructura.
- Idiomas soportados no documentados: no se puede asumir un rendimiento multilingüe homogéneo sin evaluación propia.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas en esta compilación.
- Sesgos conocidos del modelo base no documentados en la información disponible.
- El audio no está soportado por el motor R.E.V.I.S., aunque el modelo base lo acepte.
- La licencia Apache 2.0 se aplica a esta redistribución, pero la model card enlaza a la licencia de Gemma 4 de Google; conviene revisar ambas antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la model card indica que fue revisada después del registro de hashes en `q4t_manifest.json`; verificar la integridad con `SHA256SUMS` antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Gemma4-12B-Q4T
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X de mavis-ai: https://x.com/mavis_ai_jp
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Paper de referencia citado en los tags: arxiv:2607.02770 (no verificado en la información proporcionada)
