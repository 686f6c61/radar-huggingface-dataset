# mavis-ai/Gemma4-E2B-Q6T

## Resumen

Gemma4-E2B-Q6T es una cuantización del checkpoint oficial google/gemma-4-E2B-it, publicada por mavis-ai. No es un fine-tune: se trata de una conversión data-free (sin calibración) del modelo base en BF16, orientada específicamente a ejecutarse en Apple silicon dentro de R.E.V.I.S., un entorno cognitivo local multiagente para Mac. El paquete incluye además un drafter de decodificación especulativa MTP en 8 bits (0,09 GB), lo que lo convierte en un artefacto completo de inferencia más que en un simple conjunto de pesos.

El modelo base Gemma 4 E2B es un transformer denso multimodal (texto, imagen, vídeo y audio) con embeddings de entrada por capa, 35 capas (28 de atención de ventana deslizante de 512 tokens y 7 de atención completa, las últimas 20 reutilizando las K/V de capas anteriores), tamaño oculto 1536, MLP de 6144 en las capas 0-14 y 12288 en las 15-34, vocabulario de 262144 y contexto de 131072 tokens. El checkpoint cuantizado conserva 4.132.262.979 parámetros según los safetensors del repositorio.

Su relevancia es doble: por un lado, demuestra una receta de cuantización híbrida (trellis K6 en las proyecciones MLP y affine de 8 bits en atención, embeddings y cabezal) que reduce el peso a 5,39 GB decimales; por otro, es un caso claro de artefacto con dependencia de runtime propietario, ya que los tensores trellis requieren kernels específicos del motor de R.E.V.I.S. y no funcionan en mlx-lm, mlx-vlm, transformers ni vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal con embeddings de entrada por capa (28 capas de atención de ventana deslizante de 512 tokens + 7 de atención completa) |
| Parámetros totales | 4.132.262.979 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | Q6T: MLP en trellis K6 (6 bits, codebook MCG estilo EXL3, receta v3-gss100, rotación Hadamard de 128 puntos y vectores de signo por canal); atención, embeddings por capa, proyecciones y gates en affine de 8 bits con group size 64; embeddings de token y LM head en affine de 8 bits; normas, layer_scalar y torres de visión y audio en BF16; caché KV en 8 bits en runtime |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (core + 5 ficheros trellis), con drafter MTP Draft-Q8 aparte |

## Arquitectura y entrenamiento

El modelo base es un transformer denso con una particularidad estructural: embeddings de entrada por capa, 35 capas en total, de las cuales 28 usan atención de ventana deslizante de 512 tokens y 7 usan atención completa; las últimas 20 capas reutilizan las claves y valores de capas anteriores para reducir el coste de caché KV. El tamaño oculto es 1536, el intermedio del MLP es 6144 en las capas 0-14 y 12288 en las 15-34, y el vocabulario alcanza 262144 entradas. El checkpoint incluye torres de visión y audio con sus embedders y proyecciones, por lo que el pipeline es image-text-to-text con capacidad adicional de vídeo y audio.

La conversión a Q6T es data-free: no se aplicó calibración, redondeo Hessiano, matriz de importancia ni entrenamiento con conciencia de cuantización. Las 105 proyecciones MLP (gate, up y down de las 35 capas) se codificaron como códigos trellis de 6 bits minimizando el MSE sobre los pesos rotados; el resto de tensores lineales se cuantizó con mx.quantize (redondeo al más cercano) a affine de 8 bits con grupo 64. La regla R1 del conversor prevé almacenar en 8 bits cualquier tensor MLP cuyo error relativo MSE supere 1,5 veces la mediana de su clase, pero ningún tensor de este paquete quedó acogido a ella. El drafter MTP incluido es un modelo de decodificación especulativa en 8 bits que acelera la generación en el motor de R.E.V.I.S.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, con contexto de hasta 131.072 tokens.
- Procesamiento de imagen y vídeo como entrada (pipeline image-text-to-text), con torres de visión en BF16.
- Entrada de audio soportada por el modelo base, aunque el motor R.E.V.I.S. todavía no la acepta.
- Decodificación especulativa mediante el drafter MTP incluido (Draft-Q8), que acelera la inferencia en el runtime compatible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistencia conversacional local en Mac: el modelo puede mantener diálogos multi-turno con contexto largo (131.072 tokens) ejecutándose íntegramente en el dispositivo dentro de R.E.V.I.S., sin enviar datos a la nube, lo que encaja en escenarios con requisitos de privacidad.
- Análisis de documentos e imágenes en local: al aceptar entradas de imagen y texto, sirve para extraer información de capturas, diagramas o documentos escaneados en flujos de trabajo de escritorio.
- Orquestación multiagente en el puesto de trabajo: R.E.V.I.S. está diseñado como sistema cognitivo multiagente, y este checkpoint actúa como modelo de razonamiento de los agentes que coordinan tareas locales.
- Procesamiento de vídeo en local: la torre de visión en BF16 permite tareas de descripción o pregunta-respuesta sobre vídeo sin infraestructura de servidor.
- Prototipado de decodificación especulativa: el paquete incluye el drafter MTP y los manifiestos de cuantización, lo que lo hace útil para estudiar el impacto de la decodificación especulativa sobre un modelo denso multimodal.
- Investigación en cuantización trellis: los ficheros q4t_manifest.json, q4t_sources.json y quantization_policy.json documentan la receta K6 + affine 8 bits, lo que permite reproducir o auditar el proceso de cuantización data-free.
- Evaluación de modelos multimodales en Apple silicon: sirve como banco de pruebas para medir latencia y consumo de memoria de un modelo de 4.100 millones de parámetros con caché KV de 8 bits en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos ocupan 5,39 GB decimales (5,0 GiB) más 0,09 GB del drafter; con caché KV de 8 bits en runtime, el consumo total depende de la longitud de contexto utilizada.
- GPU recomendadas: el paquete está pensado para Apple silicon; no se documentan requisitos para GPU NVIDIA.
- Compatibilidad con GPU de consumo: no confirmada; el formato trellis requiere los kernels del motor de R.E.V.I.S. y no funciona en mlx-lm, mlx-vlm, transformers ni vLLM.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4 o posterior en Mac. No hay soporte para llama.cpp, Ollama, TGI ni vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-E2B-Q6T | 4.132.262.979 | 131.072 | Q6T (trellis K6 + affine 8 bits) | Apache 2.0 | Solo R.E.V.I.S. v1.3.4+ |
| google/gemma-4-E2B-it | No disponible en la información | 131.072 | BF16 original | Apache 2.0 (según license_link) | Pesos oficiales en Hugging Face |
| Alternativas de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Dependencia de runtime propietario: los tensores MLP están codificados en trellis y necesitan los kernels de R.E.V.I.S.; el modelo no se ejecuta en mlx-lm, mlx-vlm, transformers ni vLLM.
- Cuantización data-free: no se usó calibración ni conjunto de evaluación, por lo que el impacto en calidad frente al BF16 original no está medido en esta ficha.
- La revisión upstream del checkpoint MLX del que se convirtió no está registrada en el repositorio, lo que dificulta la trazabilidad exacta del origen.
- El motor R.E.V.I.S. no acepta todavía entradas de audio, aunque el modelo base las soporte.
- Idiomas soportados no documentados; no se puede garantizar un comportamiento multilingüe concreto.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada, pero aplican los del modelo base Gemma 4 E2B.
- Licencia Apache 2.0 para este derivado, con enlace a la licencia de Gemma 4 de Google; conviene revisar los términos del modelo base antes de un uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mavis-ai/Gemma4-E2B-Q6T
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Cuenta de X de mavis-ai: https://x.com/mavis_ai_jp
- Paper de referencia citado en los tags: arxiv:2607.02770
