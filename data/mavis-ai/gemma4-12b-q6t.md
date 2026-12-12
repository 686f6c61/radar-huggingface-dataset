# mavis-ai/Gemma4-12B-Q6T

## Resumen

Gemma4-12B-Q6T es una compilación cuantizada del modelo multimodal Gemma 4 12B de Google DeepMind, publicada por mavis-ai para su ejecución en el sistema cognitivo local R.E.V.I.S. sobre Apple Silicon. No se trata de un fine-tune ni de un modelo entrenado desde cero: es un derivado cuantizado sin datos (data-free) del checkpoint oficial `google/gemma-4-12B-it`, con los pesos del MLP codificados en trellis de 6 bits (K6) y las proyecciones de atención en 8 bits afines.

El modelo base es un transformer denso multimodal de 48 capas (40 de atención de ventana deslizante de 1.024 tokens y 8 de atención completa), tamaño oculto 3840, tamaño intermedio del MLP 15360, vocabulario de 262.144 tokens y una longitud de contexto de 262.144 tokens. Acepta texto, imágenes, vídeo y audio como entrada. La compilación incluye además un drafter de decodificación especulativa MTP (`Draft-Q8` más `ProposalHead`) empaquetado junto al modelo principal.

Su relevancia es doble: por un lado, demuestra una receta de cuantización novedosa (trellis coding estilo EXL3 con rotación Hadamard) aplicada a un modelo multimodal grande; por otro, su compatibilidad está restringida al motor de inferencia propietario de R.E.V.I.S. v1.3.4 o superior, por lo que no funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM. Esto lo convierte en una pieza de interés técnico pero de adopción muy limitada fuera de ese ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (40 capas de atención de ventana deslizante de 1.024 tokens + 8 de atención completa), tamaño oculto 3840, MLP intermedio 15360 |
| Parametros totales | 6.654.079.024 (según safetensors); el nombre comercial indica 12B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q6T: MLP en trellis K6 (6 bits por peso, códec MCG estilo EXL3, receta `v3-gss100`, rotación Hadamard de 128 puntos); proyecciones de atención, embeddings y LM head en 8 bits afines con grupo 64; normas y escalares en BF16; embedders de visión y audio en BF16; caché KV en 8 bits en tiempo de ejecución |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | Safetensors con tensores trellis (`.trellis`, `.suh`, `.svh`); repo de 10,7 GB (10,11 GB decimales / 9,4 GiB de pesos) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso con un patrón híbrido de atención: 40 de sus 48 capas usan atención de ventana deslizante de 1.024 tokens y las 8 restantes atención completa, lo que reduce el coste computacional en contextos largos manteniendo acceso global periódico. El vocabulario es de 262.144 tokens y el contexto alcanza los 262.144 tokens. El modelo es multimodal nativo: procesa texto, imágenes, vídeo y audio, con embedders específicos para visión y audio.

Esta compilación concreta no aplica ningún entrenamiento: es una cuantización data-free. Los 144 tensores del MLP (gate, up y down de las 48 capas) se almacenan como códigos trellis de 6 bits por peso con un códec MCG estilo EXL3, rotación Hadamard de 128 puntos y vectores de signo por canal (`suh`, `svh`); la codificación minimiza el MSE sobre pesos rotados, sin conjunto de calibración, redondeo Hessiano, matriz de importancia ni quantization-aware training. Las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`), los embeddings y el LM head se cuantizan a 8 bits afines con grupo 64 mediante `mx.quantize` con redondeo al más cercano. La regla R1 del conversor (8 bits si el error relativo MSE de un tensor supera 1,5 veces la mediana de su clase) marcó un tensor, `gate_proj` de la capa 10, que finalmente se almacena igualmente en K6. Se incluye un drafter MTP de decodificación especulativa (`Draft-Q8` de 0,46 GB más `ProposalHead` de 0,12 GB).

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno con contexto de hasta 262.144 tokens.
- Comprensión de imágenes y vídeo como entrada (pipeline `image-text-to-text`); el modelo base también acepta audio, aunque el motor R.E.V.I.S. todavía no lo admite.
- Decodificación especulativa integrada mediante el drafter MTP empaquetado, orientada a reducir latencia en Apple Silicon.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modelo está diseñado para R.E.V.I.S., descrito como un sistema operativo cognitivo para IA multiagente local en Mac, aunque no se detallan capacidades específicas de agente.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo está pensado para ejecutarse íntegramente en local dentro de R.E.V.I.S., lo que permite desplegar un asistente multimodal sin enviar datos a la nube, con contexto de 262.144 tokens para conversaciones largas.
- Análisis de documentos e imágenes en escritorio: al aceptar entrada de imagen y texto, puede emplearse para extraer información de capturas, diagramas o documentos escaneados dentro de un flujo de trabajo local en Apple Silicon.
- Procesamiento de vídeo con descripción textual: la entrada de vídeo permite generar resúmenes o descripciones de clips en pipelines locales, aunque el rendimiento dependerá del motor R.E.V.I.S.
- Orquestación multiagente local: al formar parte de un sistema cognitivo multiagente, puede actuar como modelo de razonamiento de uno o varios agentes que coordinen tareas sobre el escritorio del usuario.
- Inferencia con latencia reducida en hardware de consumo: el drafter MTP incluido y la cuantización K6/8 bits buscan hacer viable la decodificación especulativa en equipos Mac, útil para aplicaciones interactivas.
- Prototipado de investigación sobre cuantización trellis: el paquete incluye manifiestos (`quantization_policy.json`, `q4t_manifest.json`, `dense_affine_manifest.json`) que documentan la receta, lo que lo hace útil para estudiar el impacto del códec trellis en un modelo multimodal.
- Distribución de modelos cuantizados con verificación de integridad: los ficheros `SHA256SUMS` y los manifiestos permiten validar los bytes almacenados, un caso práctico para pipelines de despliegue que exigen trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una sección de benchmarks, pero el contenido proporcionado se interrumpe antes de incluir cifras, por lo que no se reproducen datos numéricos.

## Requisitos de hardware

- VRAM/espacio en disco: los pesos ocupan 10,11 GB (9,4 GiB) más 0,58 GB del drafter MTP, con un repositorio total de 10,7 GB. La caché KV en tiempo de ejecución es de 8 bits, lo que reduce el consumo en contextos largos.
- Plataforma objetivo: Apple Silicon; el modelo está empaquetado específicamente para R.E.V.I.S. en Mac.
- GPU recomendadas: no disponible en la información proporcionada; no se especifican modelos de GPU NVIDIA ni AMD.
- Compatibilidad con GPU de consumo: no disponible; el único entorno soportado declarado es R.E.V.I.S. v1.3.4 o superior.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4 y posteriores. No funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM, ya que los tensores trellis requieren kernels de decodificación específicos del motor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-12B-Q6T | 6.654.079.024 (según safetensors) | 262.144 | Texto, imagen, vídeo (audio en el base) | Apache 2.0 | Solo R.E.V.I.S. v1.3.4+ |
| google/gemma-4-12B-it (base) | No disponible en la información | 262.144 | Texto, imagen, vídeo, audio | Apache 2.0 | Ecosistema estándar de transformers |
| Otras cuantizaciones de Gemma 4 12B (GGUF, MLX, AWQ) | No disponible | 262.144 | Según el base | Apache 2.0 | llama.cpp, mlx-lm, vLLM, etc. |

La comparativa detallada con alternativas de terceros no está disponible en la información proporcionada. La diferencia clave frente a otras cuantizaciones del mismo modelo base es el formato trellis, que exige un motor propietario y limita la portabilidad.

## Limitaciones y advertencias

- Compatibilidad restringida: no se ejecuta en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM; solo funciona en R.E.V.I.S. v1.3.4 o superior. Esto limita gravemente su uso fuera de ese ecosistema.
- Cuantización data-free: la receta trellis no usa calibración ni quantization-aware training, por lo que la degradación de calidad respecto al BF16 no está caracterizada con benchmarks en la información disponible.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones específicas para esta compilación.
- Sesgos conocidos: no disponibles en la información proporcionada; se heredan los del modelo base, no documentados aquí.
- Idiomas soportados: no disponibles; no se puede confirmar la cobertura multilingüe de esta compilación.
- Audio no soportado en el motor: aunque el modelo base acepta audio, R.E.V.I.S. no lo admite todavía.
- Licencia: Apache 2.0 con enlace a la licencia de Gemma 4 de Google; conviene revisar los términos de uso de Gemma antes de un despliegue comercial, ya que pueden imponer restricciones adicionales.
- Verificación de integridad: los flags de los manifiestos describen la conversión y la verificación de bytes, no una pasada forward del motor; la validación en inferencia llegó después con R.E.V.I.S. v1.3.4.
- Autoría: mavis-ai declara no tener derechos sobre el modelo; es un derivado redistribuido, no un fine-tune.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Gemma4-12B-Q6T
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X de mavis-ai: https://x.com/mavis_ai_jp
- Paper referenciado en los tags: arXiv:2607.02770 (no se dispone de URL directa en la información proporcionada)
