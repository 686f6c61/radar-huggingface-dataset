# mavis-ai/Gemma4-31B-Q5T

## Resumen

Gemma4-31B-Q5T es una cuantización data-free del checkpoint multimodal Gemma 4 31B-it de Google, publicada por mavis-ai para su motor de inferencia local R.E.V.I.S. sobre Apple silicon. El modelo base es un transformer denso de 60 capas (50 de atención de ventana deslizante de 1.024 tokens y 10 de atención completa), tamaño oculto 5376, MLP intermedio 21504 y vocabulario de 262.144 tokens, con una ventana de contexto declarada de 262.144 tokens. Acepta texto, imágenes y vídeo como entrada.

La particularidad de esta build es el formato Q5T: las proyecciones MLP de las 60 capas se almacenan como tensores con codificación trellis de 5 bits (estilo EXL3, codebook MCG, receta `v3-gss1075`) con rotación Hadamard de 128 puntos y vectores de signo por canal, mientras que las proyecciones de atención y los embeddings quedan en 8 bits afines con grupo de 64. El resultado son 24,67 GB decimales (23,0 GiB) de pesos, frente a los ~62 GB que ocuparía el checkpoint BF16, y un total de 16.971.746.156 parámetros según safetensors.

La relevancia de esta ficha es doble. Por un lado, documenta una técnica de cuantización poco habitual (trellis frente a affine o GGUF k-quants) aplicada a un modelo multimodal grande. Por otro, advierte de una restricción crítica: los tensores trellis necesitan kernels de decodificación específicos y el modelo no funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM; solo corre en R.E.V.I.S. v1.3.4 o superior. Incluye además un drafter de decodificación especulativa MTP (Draft-Q8 más ProposalHead, 0,63 GB en total) empaquetado junto al modelo principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4), 60 capas: 50 de sliding-window attention (ventana 1.024) + 10 de atención completa |
| Parametros totales | 16.971.746.156 (según safetensors); el nombre comercial indica 31B |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (según model card del base) |
| Tipos de cuantizacion | Q5T: MLP en trellis K5 (5 bits/peso) + proyecciones de atención y embeddings en 8-bit affine (grupo 64); normas, layer_scalar, vision tower y proyección multimodal en BF16; KV cache en 8 bits en runtime |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (un core de 11,66 GB + 8 shards trellis de 1,74 GB, el último de 0,87 GB), más drafts/ con el drafter MTP en safetensors |
| Tamano del repo | 25,3 GB |
| Tamano de pesos | 24,67 GB decimales (23,0 GiB) |
| Libreria / runtime | trellis; requiere R.E.V.I.S. v1.3.4+ |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer denso multimodal de Google: 60 capas con un esquema híbrido de atención (50 capas de ventana deslizante de 1.024 tokens y 10 de atención completa), hidden size 5376, MLP intermedio de 21504 y vocabulario de 262.144 tokens. Incorpora una torre de visión y una proyección multimodal que en esta build se mantienen íntegras en BF16, de ahí que el pipeline sea image-text-to-text y acepte texto, imágenes y vídeo.

Esta publicación no es un fine-tune: es una cuantización derivada del checkpoint oficial `google/gemma-4-31B-it` (revisión fuente `ba74f5b6`), sin ningún entrenamiento adicional. La receta Q5T es fija y data-free: no usa conjunto de calibración, ni redondeo Hessiano, ni importance matrix, ni QAT. La codificación trellis minimiza el MSE de los pesos rotados; se aplica una rotación Hadamard de 128 puntos y vectores de signo por canal (`suh`, `svh`). Las proyecciones de atención se cuantizan con `mx.quantize` (round to nearest) a 8 bits afines con grupo 64. Existe una regla R1 que degradaría a 8-bit affine cualquier tensor MLP cuyo error relativo MSE superase 1,5 veces la mediana de su clase; según la model card, ningún tensor de este pack cae bajo esa regla. El bundle incluye un drafter de decodificación especulativa MTP (Draft-Q8 de 0,51 GB más ProposalHead de 0,12 GB) para acelerar la generación.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia (`chat_template.jinja`).
- Entrada multimodal: texto, imágenes y vídeo (pipeline image-text-to-text, torre de visión en BF16).
- Razonamiento y matemáticas heredados del modelo base Gemma 4 31B-it.
- Generación de código y tareas de instrucción (variante `-it`).
- Decodificación especulativa con drafter MTP empaquetado, orientada a reducir latencia en Apple silicon.
- Contexto largo de hasta 262.144 tokens según especificación del base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: el modelo está diseñado para R.E.V.I.S., un "Cognitive OS" local para IA multi-agente en Mac, pero no se detallan primitivas de agente en la model card.

## Casos de uso

- Asistente conversacional local en Mac: el modelo corre íntegramente en local dentro de R.E.V.I.S. sobre Apple silicon, lo que permite desplegar un chatbot multimodal sin enviar datos a la nube; encaja en escenarios con requisitos de privacidad estrictos.
- Análisis de documentos con imágenes: al aceptar image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto a preguntas en texto dentro de la misma conversación.
- Procesamiento de vídeo y descripción de contenido: la entrada de vídeo del base permite tareas de resumen o extracción de información de clips, útil en flujos de catalogación de medios.
- Contexto largo para análisis de repositorios o expedientes: con hasta 262.144 tokens de ventana, puede ingerir documentos extensos o múltiples archivos en una sola pasada sin trocear en exceso.
- Generación de código asistida en estación de trabajo: la variante instruct permite autocompletado y explicación de código en un IDE local, con la ventaja de no depender de APIs externas.
- Prototipado de agentes multi-paso: al estar integrado en R.E.V.I.S. (un sistema multi-agente), sirve como motor de razonamiento para pipelines de agentes que orquestan herramientas locales.
- Evaluación de técnicas de cuantización: investigadores pueden usar este pack para comparar trellis K5 frente a affine o GGUF en un modelo multimodal grande, siempre que dispongan del runtime adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la información disponible. La model card menciona una sección de benchmarks orientada a medir la degradación de cada cuantización (Q5T, Q4T, Q3T) frente al modelo en BF16, pero el contenido numérico no está incluido en los datos proporcionados.

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos ocupan 23,0 GiB; con KV cache en 8 bits y contexto largo, se recomienda al menos 32 GB de memoria unificada, y 48-64 GB para contextos de cientos de miles de tokens.
- Plataforma objetivo: Apple silicon (el tag `apple-silicon` y el motor R.E.V.I.S. lo confirman); no hay soporte documentado para GPU NVIDIA.
- GPU consumer: no aplica en el sentido habitual; el requisito es un Mac con memoria unificada suficiente, no una RTX.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4 o superior. No funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM según la propia model card.
- Latencia y throughput: no disponibles; la presencia del drafter MTP sugiere que el autor prioriza reducir latencia mediante decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Runtime | Licencia |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-31B-Q5T | 16,97B (safetensors) | 262.144 | Trellis K5 + 8-bit affine | Solo R.E.V.I.S. | Apache 2.0 |
| google/gemma-4-31B-it (BF16) | ~31B (nominal) | 262.144 | BF16 safetensors | transformers, vLLM, etc. | Gemma 4 license |
| mavis-ai/Gemma4-31B-Q4T | no disponible | 262.144 | Trellis K4 + 6-bit affine | Solo R.E.V.I.S. | Apache 2.0 |
| mavis-ai/Gemma4-31B-Q3T | no disponible | 262.144 | Trellis K3 + 6-bit affine | Solo R.E.V.I.S. | Apache 2.0 |

La comparación con alternativas de otros autores (por ejemplo, cuantizaciones GGUF o MLX del mismo base) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los tensores trellis requieren kernels propios; el modelo no arranca en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM. Sin R.E.V.I.S. v1.3.4+ el pack es inutilizable.
- Cuantización data-free: sin calibración ni QAT, la degradación en tareas específicas no está cuantificada en la información disponible; conviene validar en el dominio propio antes de producción.
- Discrepancia de tamaño: el nombre comercial indica 31B pero safetensors reporta 16.971.746.156 parámetros; conviene verificar el conteo real antes de planificar memoria.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan mitigaciones específicas en esta build.
- Sesgos: no se documentan evaluaciones de sesgo en la información proporcionada.
- Idiomas: no se especifica la cobertura lingüística; no asumir soporte multilingüe sin verificación.
- Licencia: se redistribuye como Apache 2.0, pero enlaza a la licencia de Gemma 4 de Google; revisar los términos del modelo base para uso comercial, ya que pueden imponer restricciones adicionales.
- Autoría: mavis-ai declara no reclamar propiedad sobre el modelo; los derechos del base permanecen en Google.
- Madurez: 57 descargas y 0 likes en el momento de la consulta; ecosistema muy incipiente y sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mavis-ai/Gemma4-31B-Q5T
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Actualizaciones del autor en X: https://x.com/mavis_ai_jp
- Paper de referencia citado en tags: arxiv:2607.02770
