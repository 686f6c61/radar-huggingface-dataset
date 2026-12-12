# mavis-ai/Gemma4-31B-Q5T

## Resumen

Gemma4-31B-Q5T es una compilación cuantizada del modelo multimodal Gemma 4 31B de Google DeepMind, publicada por mavis-ai para su uso exclusivo dentro de R.E.V.I.S., un sistema operativo cognitivo local para Mac con Apple Silicon. No se trata de un ajuste fino ni de un modelo entrenado: es una derivada puramente de cuantización, sin datos de calibración, que conserva las capacidades del checkpoint original y redistribuye los pesos bajo licencia Apache 2.0.

La relevancia de esta ficha es doble. Por un lado, documenta el primer empaquetado público de Gemma 4 31B en formato Q5T, una receta de cuantización de la familia T (trellis-coded) que codifica las proyecciones MLP con 5 bits por peso mediante un codebook estilo EXL3 y mantiene las proyecciones de atención y los embeddings en 8 bits afines. Por otro, introduce una dependencia de motor muy estricta: los tensores MLP se almacenan en formato trellis propietario que no puede ejecutar `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM, sino únicamente el motor de inferencia integrado en R.E.V.I.S. v1.3.4 o superior.

El modelo base es un transformer denso multimodal de 60 capas (50 de atención de ventana deslizante de 1.024 tokens y 10 de atención completa), con tamaño oculto 5376, MLP intermedio de 21504, vocabulario de 262.144 tokens y contexto de 262.144 tokens. El pack incluye además un drafter de decodificación especulativa MTP (multi-token prediction) en 8 bits, lo que permite acelerar la generación en hardware Apple sin necesidad de un modelo auxiliar externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (50 capas de atención de ventana deslizante de 1.024 tokens + 10 de atención completa) |
| Parametros totales | 16.971.746.156 (según safetensors; el nombre comercial indica 31B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q5T: MLP en trellis K5 (5 bits/peso, codebook EXL3, receta v3-gss1075, rotación Hadamard de 128 puntos); proyecciones de atención q/k/v/o en 8 bits afines g64; embeddings y LM head en 8 bits afines g64; normas y layer_scalar en BF16; torre de visión y proyección multimodal en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia específica de Gemma 4) |
| Formato de pesos | Safetensors (core + 8 shards trellis) + drafter MTP en 8 bits; requiere motor trellis propietario |

## Arquitectura y entrenamiento

El modelo base Gemma 4 31B es un transformer denso multimodal que acepta texto, imágenes y vídeo como entrada. Su arquitectura alterna 50 capas con atención de ventana deslizante de 1.024 tokens (para eficiencia en contexto largo) con 10 capas de atención completa, sobre un tamaño oculto de 5376 y un MLP intermedio de 21504. El vocabulario es de 262.144 tokens y la ventana de contexto alcanza los 262.144 tokens. La torre de visión y la proyección multimodal se mantienen en BF16 en esta compilación, de modo que las capacidades image-text-to-text del original se preservan sin cuantizar.

Esta compilación concreta no aplica entrenamiento alguno: es una cuantización data-free. Las 180 matrices MLP (gate, up y down de las 60 capas) se codifican con trellis K5, un esquema de 5 bits por peso basado en un codebook MCG estilo EXL3 con rotación Hadamard de 128 puntos y vectores de signo por canal (`suh`, `svh`). El codificador minimiza el error cuadrático medio sobre los pesos rotados, sin conjunto de calibración, sin redondeo Hessian, sin matriz de importancia y sin quantización-aware training. Las proyecciones de atención y los embeddings se cuantizan a 8 bits afines con grupo 64 partiendo del BF16 original mediante `mx.quantize` con redondeo al más cercano. La regla R1 del conversor permite almacenar en 8 bits cualquier tensor MLP cuyo error relativo MSE supere 1,5 veces la mediana de su clase, pero ningún tensor de este pack la activa.

El pack incluye un drafter de decodificación especulativa MTP (`Draft-Q8` más `ProposalHead`, 0,63 GB en total) que permite al motor de R.E.V.I.S. proponer varios tokens por paso y verificarlos en paralelo, reduciendo la latencia de generación en Apple Silicon. El KV cache en tiempo de ejecución se almacena en 8 bits.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entradas de texto, imagen y vídeo, y produce respuestas conversacionales multi-turno.
- Comprensión de imágenes y vídeo: la torre de visión se conserva en BF16, por lo que las capacidades image-text-to-text del modelo base se mantienen intactas.
- Razonamiento de contexto largo: ventana de 262.144 tokens, adecuada para documentos extensos, bases de código completas o transcripciones largas.
- Decodificación especulativa integrada: el drafter MTP incluido acelera la generación sin necesidad de un modelo auxiliar externo.
- Conversación multi-turno: pipeline `image-text-to-text` con plantilla de chat (`chat_template.jinja`) y processor configurados.
- Capacidades multilingües: no disponibles en la información proporcionada; el modelo base Gemma 4 es multilingüe, pero esta ficha no documenta la lista concreta de idiomas.
- Tool calling y function calling: no disponible en la información proporcionada.
- Modo thinking o etiquetas de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en Mac con Apple Silicon: el pack está diseñado específicamente para R.E.V.I.S., un sistema operativo cognitivo local; se usaría como motor de razonamiento y visión de agentes que operan sin conexión a la nube, aprovechando el drafter MTP para reducir latencia.
- Análisis de documentos extensos con imágenes: con 262.144 tokens de contexto y entrada multimodal, el modelo puede procesar informes anuales, contratos o expedientes completos que combinan texto y figuras en una sola pasada.
- Descripción y razonamiento sobre vídeo: la conservación de la torre de visión en BF16 permite tareas de subtitulado, resumen de escenas o respuesta a preguntas sobre clips, integradas en flujos locales de edición o archivística.
- Investigación en cuantización: el pack documenta con detalle la receta Q5T (manifiestos `q4t_manifest.json`, `quantization_policy.json`, `dense_affine_manifest.json`), lo que lo convierte en material de referencia para estudiar codificación trellis frente a cuantización afín clásica.
- Despliegue de agentes multi-paso en local: R.E.V.I.S. está orientado a IA multi-agéntica; el modelo puede sostener cadenas de razonamiento y llamadas a herramientas dentro de ese entorno, siempre que el motor las exponga.
- Evaluación comparativa de formatos de cuantización: al existir variantes Q5T, Q4T y Q3T del mismo modelo base, permite medir el impacto de la tasa trellis K y del ancho de las proyecciones de atención sobre calidad y tamaño.
- Prototipado de asistentes con contexto largo en hardware de consumo: 23,0 GiB de pesos más el drafter de 0,63 GB caben en configuraciones de memoria unificada de 32 GB o más en Apple Silicon, lo que habilita prototipos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 24,67 GB (decimal) o 23,0 GiB de pesos, más 0,63 GB del drafter MTP y el KV cache en 8 bits. En la práctica, se recomienda un mínimo de 32 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: el pack está diseñado para Apple Silicon (memoria unificada); no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no hay datos de soporte en GPUs de consumo tipo RTX 4090; el motor trellis solo está implementado en R.E.V.I.S. v1.3.4 o superior.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4 o superior. No es compatible con `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM, porque las proyecciones MLP se almacenan como tensores trellis (`.trellis`, `.suh`, `.svh`) que requieren kernels específicos.
- Latencia y throughput: no disponibles. El drafter MTP incluido está pensado para reducir la latencia mediante decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-31B-Q5T | 16,97B (safetensors) | 262.144 | Trellis K5 + 8-bit afín | Apache 2.0 | Solo R.E.V.I.S. v1.3.4+ |
| google/gemma-4-31B-it | 31B (nominal) | 262.144 | BF16 | Gemma 4 License | `transformers`, vLLM, TGI, MLX |
| Variantes Q4T y Q3T del mismo autor | Mismo base | 262.144 | Trellis K4 / K3 + 6-bit afín | Apache 2.0 | Solo R.E.V.I.S. v1.3.4+ |

La comparativa directa con otros modelos de la misma categoría (por ejemplo, alternativas densas multimodales de 30B) no está disponible en la información proporcionada. La diferencia clave frente al checkpoint original es el tamaño (23,0 GiB frente a los aproximadamente 62 GB en BF16) y la dependencia de motor propietario.

## Limitaciones y advertencias

- Compatibilidad restringida: no funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM; solo en R.E.V.I.S. v1.3.4 o superior. Esto limita gravemente su portabilidad y su uso en pipelines estándar.
- Cuantización data-free: al no usar calibración, Hessian ni importance matrix, la calidad puede degradarse en tareas sensibles respecto al BF16 original; no se publican evaluaciones que lo cuantifiquen.
- Riesgo de alucinación: inherente al modelo base; la cuantización puede amplificarlo en contextos largos o tareas de razonamiento fino.
- Idiomas: la lista concreta de idiomas soportados no está disponible en esta ficha; el modelo base es multilingüe, pero no se documenta el alcance.
- Licencia: Apache 2.0 con enlace a la licencia específica de Gemma 4; conviene revisar los términos de uso comercial de Gemma 4 antes de desplegar en producción, ya que la licencia del modelo base puede imponer restricciones adicionales.
- Sesgos: no documentados en la información proporcionada; se heredan los del checkpoint original de Google DeepMind.
- Integridad de los pesos: el repositorio incluye `SHA256SUMS` y manifiestos de conversión; conviene verificar los hashes antes de desplegar, ya que la model card indica que algunos archivos se han revisado desde la conversión original.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la dependencia de R.E.V.I.S. puede condicionar el despliegue en producción.
- Contexto: aunque la ventana es de 262.144 tokens, el KV cache en 8 bits y la memoria unificada disponible en Apple Silicon limitan el contexto efectivo en la práctica.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Gemma4-31B-Q5T
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X (Twitter) de mavis-ai: https://x.com/mavis_ai_jp
- Paper de referencia (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
