# mavis-ai/Qwen4-Small-MoE-Q4T

## Resumen

Qwen4-Small-MoE-Q4T es una cuantización de 4 bits del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen y redistribuido por mavis-ai. Se trata de una derivación cuantizada sin datos de calibración (data-free) que preserva la arquitectura mixta de expertos (MoE) del checkpoint original: 35.000 millones de parámetros totales con 3.000 millones activos por token, más una tabla de embeddings de n-gramas de 20.000 millones de parámetros y un módulo MTP (multi-token prediction) de 2.000 millones.

El modelo está empaquetado específicamente para R.E.V.I.S., un sistema operativo cognitivo local para macOS orientado a IA multiagéntica sobre Apple Silicon. No es un fine-tune ni un modelo autónomo: requiere el motor de inferencia propietario de R.E.V.I.S. (versión 1.3.5 o superior) sobre macOS 27 o posterior, y no funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM debido a que los expertos enrutados se almacenan como tensores con codificación trellis que necesitan kernels de decodificación específicos.

La relevancia de esta ficha radica en que documenta un caso poco habitual: una cuantización Q4T (trellis de 4 bits para expertos + 8 bits afín para el resto de lineales) que además depende de un repositorio externo obligatorio para la tabla de n-gramas. Su contexto nativo de 1.048.576 tokens y su entrada multimodal (texto, imágenes, vídeo) lo sitúan en la categoría de modelos MoE multimodales de contexto largo, aunque su despliegue queda restringido al ecosistema R.E.V.I.S. en Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention), 256 expertos enrutados con 8 activos por token + 1 experto compartido, tamaño oculto 2048, tamaño intermedio de experto 512 |
| Parametros totales | 35B en el modelo base (14.186.551.187 en el checkpoint safetensors de esta cuantización, sin contar la tabla de n-gramas de 20B ni el módulo MTP de 2B) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | Q4T: expertos enrutados con trellis de 4 bits por peso; resto de lineales del modelo de texto (416 matrices, embeddings y LM head incluidos) en 8 bits afín con group size 64; router, compuerta de experto compartido, compuertas residuales, `in_proj_a`/`in_proj_b` de Gated DeltaNet, proyección del indexer, normas y tensores de estado en BF16; torre de visión en BF16; caché KV en 8 bits en tiempo de ejecución |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 archivo core de 3,94 GB + 8 archivos de expertos de 2,03 GB cada uno); requiere repositorio externo de tabla n-gramas en formato propio |
| Vocabulario | 248.320 tokens |
| Tamaño de pesos | 20,20 GB (18,8 GiB) para el núcleo y los ocho archivos de expertos |
| Drafter incluido | MTP `Qwen4-35B-A3B-Draft-Q8` + `ProposalHead`, 1,14 GB en total |
| Tabla n-gramas | 160.003.584 filas × 128 valores; no incluida en este repositorio; obligatorio descargar `mavis-ai/Qwen4-Small-NGram-Q8` (23,04 GB) o `mavis-ai/Qwen4-Small-NGram` (40,96 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con una arquitectura híbrida poco convencional: 40 capas en las que 30 son Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) y 10 son Qwen Sparse Attention, cada una seguida de una capa de mezcla de expertos. Cada capa MoE contiene 256 expertos enrutados con 8 activos por token más 1 experto compartido, con tamaño intermedio de 512 y tamaño oculto de 2048. El vocabulario es de 248.320 tokens y el contexto nativo alcanza 1.048.576 tokens.

Una innovación destacable es la tabla de embeddings de n-gramas de 20.000 millones de parámetros (bigramas y trigramas) leída en la capa 2, almacenada como 160.003.584 filas de 128 valores. Esta tabla no forma parte del repositorio de la cuantización y debe descargarse por separado. El modelo incluye además un módulo MTP (multi-token prediction) de 2.000 millones de parámetros que actúa como drafter para decodificación especulativa, empaquetado junto con la cuantización. Esta cuantización concreta no aplicó entrenamiento de ningún tipo: es una derivación data-free del checkpoint BF16 original (revisión `c06f0c19d9411aba77f8d5948f69ae825c7161cb`), sin calibración.

## Capacidades

- Generación de texto multimodal: acepta entradas de texto, imágenes y vídeo, con salida de texto.
- Razonamiento multi-step y agentes: el módulo MTP y la decodificación especulativa están pensados para acelerar la generación en flujos agénticos.
- Contexto largo: ventana nativa de 1.048.576 tokens, adecuada para documentos extensos o conversaciones multi-turno prolongadas.
- Mezcla de expertos eficiente: solo 3B parámetros activos por token sobre 35B totales, lo que reduce el coste computacional por token.
- Decodificación especulativa integrada mediante el drafter MTP `Qwen4-35B-A3B-Draft-Q8` y `ProposalHead`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistencia multiagéntica local en macOS: el modelo está diseñado para R.E.V.I.S., un sistema operativo cognitivo que orquesta agentes de IA en local sobre Apple Silicon; su contexto de 1M tokens permite mantener el estado de conversaciones y tareas largas entre agentes.
- Análisis de documentos extensos con imágenes: gracias a la entrada image-text-to-text y al contexto de 1.048.576 tokens, puede procesar informes, contratos o expedientes con figuras intercaladas en una sola pasada.
- Procesamiento de vídeo para resumen o extracción de información: la pipeline image-text-to-text admite vídeo como entrada, lo que habilita tareas de descripción, indexación o Q&A sobre material audiovisual.
- Generación asistida por decodificación especulativa: el drafter MTP incluido acelera la inferencia en flujos interactivos donde la latencia por token es crítica, como chat en tiempo real o autocompletado.
- Investigación sobre cuantización trellis: este repositorio sirve como referencia para estudiar el formato Q4T (trellis de 4 bits en expertos + 8 bits afín en el resto) y su impacto en calidad frente al BF16 original.
- Despliegue privado sin conexión: al ejecutarse íntegramente en local mediante R.E.V.I.S. sobre macOS 27+, encaja en entornos con requisitos de soberanía de datos donde no se permite enviar información a la nube.
- Evaluación de modelos MoE multimodales en Apple Silicon: útil para comparar el rendimiento de una arquitectura híbrida Gated DeltaNet + Sparse Attention con cuantización agresiva en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: los pesos del núcleo y expertos ocupan 20,20 GB (18,8 GiB); la tabla n-gramas Q8 añade 23,04 GB (21,5 GiB) y la versión full-bits 40,96 GB (38,1 GiB); el drafter MTP suma 1,14 GB. En total, el despliegue estándar requiere aproximadamente 45 GB de almacenamiento.
- GPU recomendadas: el modelo está diseñado exclusivamente para Apple Silicon (Mac con chip M-series); no se soportan GPUs NVIDIA ni AMD en esta build.
- Cabe en consumer GPU: no aplica en el sentido habitual; requiere un Mac con memoria unificada suficiente para alojar pesos, tabla n-gramas y caché KV de 8 bits.
- Opciones de despliegue: únicamente R.E.V.I.S. v1.3.5 o superior sobre macOS 27 o posterior. No funciona en vLLM, llama.cpp, Ollama, TGI, `mlx-lm`, `mlx-vlm` ni `transformers`.
- Latencia y throughput: no disponibles en la información proporcionada; la model card menciona que las cifras de KLD y velocidad se midieron con la tabla Q8, pero no se incluyen valores numéricos.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-Small-MoE-Q4T (esta ficha) | 35B / 3B (+20B n-gramas +2B MTP) | 1.048.576 | Apache 2.0 | Solo R.E.V.I.S. en macOS 27+ |
| Qwen4-35B-A3B (base) | 35B / 3B (+20B n-gramas +2B MTP) | 1.048.576 | Apache 2.0 | Pesos BF16 en Hugging Face; ecosistema estándar |
| Qwen4-Small-NGram-Q8 | Tabla de n-gramas de 20B | no aplica | Apache 2.0 | Repositorio auxiliar obligatorio para esta cuantización |

No se dispone de datos de benchmarks para comparar el rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Dependencia obligatoria de un repositorio externo: sin la tabla n-gramas (`mavis-ai/Qwen4-Small-NGram-Q8` o `mavis-ai/Qwen4-Small-NGram`) colocada junto al directorio del pack, la carga se rechaza con el código `unsupportedProfile`. Una tabla colocada dentro del directorio del pack tampoco se lee.
- Compatibilidad restringida: no funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM; requiere R.E.V.I.S. v1.3.5+ sobre macOS 27+.
- Plataforma cerrada: solo Apple Silicon; no hay soporte para GPUs NVIDIA, AMD ni entornos Linux/Windows.
- Cuantización data-free: al no usar datos de calibración, la degradación de calidad frente al BF16 original no está cuantificada en la información disponible.
- Riesgo de alucinación: no documentado específicamente para esta cuantización; aplica el riesgo general de los modelos generativos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero mavis-ai no reclama propiedad sobre el modelo; todos los derechos del modelo subyacente pertenecen al equipo Qwen.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema muy incipiente, sin validación comunitaria.
- La tabla de n-gramas Q8 (23,04 GB) es la estándar y la única con cifras de KLD y velocidad medidas; la versión full-bits (40,96 GB) también carga pero no fue medida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mavis-ai/Qwen4-Small-MoE-Q4T
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla n-gramas Q8 (estándar): https://huggingface.co/mavis-ai/Qwen4-Small-NGram-Q8
- Tabla n-gramas full-bits: https://huggingface.co/mavis-ai/Qwen4-Small-NGram
- Sitio oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X (Twitter) de mavis-ai: https://x.com/mavis_ai_jp
