# mavis-ai/Gemma4-E4B-Q6T

## Resumen

mavis-ai/Gemma4-E4B-Q6T es una cuantizacion derivada del checkpoint oficial google/gemma-4-E4B-it, publicada por mavis-ai para su motor de inferencia R.E.V.I.S. sobre Apple silicon. No es un fine-tune: se trata de una conversion sin datos de calibracion (data-free) del checkpoint BF16, con los pesos del MLP codificados en trellis de 6 bits (K6) y el resto de proyecciones en affine de 8 bits, lo que reduce el peso total a 7,86 GB (7,3 GiB). El paquete incluye ademas un drafter MTP de decodificacion especulativa en 8 bits (0,09 GB).

El modelo base es un transformer denso multimodal de 42 capas (35 de atencion de ventana deslizante de 512 tokens y 7 de atencion completa, con las ultimas 18 reutilizando K/V de capas anteriores), tamano oculto 2560, MLP intermedio de 10240, vocabulario de 262144 tokens y contexto de 131072 tokens. Acepta texto, imagenes y video (y audio, aunque el motor R.E.V.I.S. aun no lo admite). Los parametros totales reales registrados en safetensors son 5.878.329.674.

La relevancia de esta ficha es doble: por un lado documenta una receta de cuantizacion poco habitual (trellis K6 con rotacion Hadamard, estilo EXL3) aplicada a un modelo multimodal grande; por otro, advierte de una restriccion critica de portabilidad: los tensores `.trellis`, `.suh` y `.svh` requieren kernels especificos y el modelo **no** funciona en mlx-lm, mlx-vlm, transformers ni vLLM, solo en R.E.V.I.S. v1.3.4 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (42 capas: 35 sliding-window attention de 512 tokens + 7 full attention; las ultimas 18 reutilizan K/V) |
| Parametros totales | 5.878.329.674 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131072 tokens |
| Tipos de cuantizacion | Q6T: MLP en trellis 6 bits (K6, codebook MCG estilo EXL3, receta v3-gss100) + proyecciones de atencion, embeddings y gates en affine 8 bits (group size 64); normas y layer_scalar en BF16; torres de vision y audio en BF16; KV cache en 8 bits en runtime |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (core + 6 shards trellis + drafter MTP separado) |
| Tamano de pesos | 7,86 GB decimales (7,3 GiB) + 0,09 GB del drafter |
| Tamano oculto / MLP intermedio | 2560 / 10240 |
| Vocabulario | 262144 tokens |
| Modalidades de entrada | texto, imagen, video (audio soportado por el modelo, no por el motor) |
| Motor compatible | R.E.V.I.S. v1.3.4+ exclusivamente |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E4B es un transformer denso multimodal con embeddings de entrada por capa (per-layer input embeddings). La pila combina 35 capas de atencion con ventana deslizante de 512 tokens y 7 capas de atencion completa; las ultimas 18 capas reutilizan las claves y valores calculados en capas anteriores, lo que reduce el coste de atencion en contexto largo. El tamano oculto es 2560, el MLP intermedio 10240 y el vocabulario 262144. El contexto maximo es de 131072 tokens.

Esta publicacion no entrena nada: es una conversion data-free del checkpoint BF16 (via una copia MLX cuyo revision upstream no queda registrada). La receta Q6T aplica una unica anchura por clase de modulo segun una regla escrita, no segun datos de evaluacion. Los 126 tensores del MLP (gate, up y down de las 42 capas) se codifican en trellis de 6 bits con rotacion Hadamard de 128 puntos y vectores de signo por canal (`suh`, `svh`), minimizando el MSE sobre pesos rotados; no hay conjunto de calibracion, redondeo Hessiano, importance matrix ni QAT. Las proyecciones de atencion, las proyecciones y gates de entrada por capa, la tabla de embeddings por capa y el embedding de tokens (tied LM head) se cuantizan en affine de 8 bits con `mx.quantize`. La regla R1 degrada a 8 bits cualquier tensor MLP cuyo error relativo MSE supere 1,5x la mediana de su clase, aunque ningun tensor de este paquete la activa. Se conservan en BF16 normas, `layer_scalar` y las torres de vision y audio. El paquete incluye un drafter MTP de decodificacion especulativa en 8 bits (g64).

## Capacidades

- Generacion de texto y conversacion multi-turno con hasta 131072 tokens de contexto.
- Comprension de imagenes y video (pipeline image-text-to-text); el audio esta soportado por el modelo pero no por el motor R.E.V.I.S.
- Razonamiento y codigo heredados del modelo base Gemma 4 E4B-it (instruido).
- Decodificacion especulativa mediante el drafter MTP incluido, que acelera la generacion en Apple silicon.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Tool calling y function calling: no documentado en esta ficha; depende del modelo base y del motor.
- Modo thinking: no documentado en la informacion disponible.

## Casos de uso

- Asistente local en Mac: el modelo esta disenado para R.E.V.I.S., un "Cognitive OS" local multi-agente para macOS, donde el peso de 7,3 GiB y la decodificacion especulativa permiten conversaciones multimodales sin salir del equipo.
- Analisis de imagenes y video en local: al aceptar image-text-to-text y video con contexto de 131k tokens, sirve para describir, resumir o extraer informacion de capturas, fotogramas o documentos escaneados en flujos privados.
- Procesamiento de documentos largos: la ventana de 131072 tokens y la atencion con reutilizacion de K/V permiten resumir o consultar manuales, contratos o transcripciones extensas en una sola pasada.
- Agentes multi-paso en escritorio: el motor R.E.V.I.S. esta orientado a multi-agentic AI; el modelo puede actuar como razonador central de un pipeline de agentes locales con acceso a herramientas del sistema.
- Prototipado de IA generativa en Apple silicon: util para desarrolladores que quieran experimentar con cuantizacion trellis K6 y decodificacion especulativa MTP sin depender de GPUs dedicadas.
- Inferencia privada y offline: escenarios con requisitos de soberania del dato (salud, legal, defensa) donde no se puede enviar contenido a APIs en la nube y se necesita un modelo multimodal con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos ocupan 7,3 GiB mas 0,09 GB del drafter; con KV cache en 8 bits y contexto largo, el consumo crece con la longitud de secuencia.
- Plataforma objetivo: Apple silicon (el tag `apple-silicon` y el motor R.E.V.I.S. lo confirman); no hay soporte documentado para CUDA.
- GPU recomendadas: no disponible; el modelo no funciona en vLLM, transformers, mlx-lm ni mlx-vlm, por lo que las GPUs NVIDIA/AMD no son una via de despliegue valida actualmente.
- Cabe en consumer hardware: si, en equipos Apple silicon con memoria unificada suficiente (orientativamente 16 GB o mas para contexto moderado), aunque el fabricante no publica minimos oficiales.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4 o superior, que aporta los kernels de decodificacion trellis.
- Latencia y throughput: no disponibles; la decodificacion especulativa con el drafter MTP deberia reducir la latencia frente a decodificacion autoregresiva pura, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Despliegue |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-E4B-Q6T | 5,88 B | 131072 | texto, imagen, video | apache-2.0 | solo R.E.V.I.S. v1.3.4+ |
| google/gemma-4-E4B-it (BF16) | no disponible en la informacion | 131072 | texto, imagen, video, audio | Gemma 4 license (segun model card) | ecosistema estandar (transformers, etc.) |
| Otras cuantizaciones del mismo base (GGUF, MLX, etc.) | 5,88 B | 131072 | segun base | segun receta | llama.cpp, mlx-lm, etc. |

La comparativa se limita al modelo base y a otras cuantizaciones del mismo checkpoint, ya que no se dispone de datos de rendimiento ni de especificaciones de alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Portabilidad muy restringida: los tensores trellis requieren kernels propios y el modelo no funciona en mlx-lm, mlx-vlm, transformers ni vLLM; solo en R.E.V.I.S. v1.3.4 o superior.
- El audio, aunque soportado por el modelo base, no esta admitido por el motor R.E.V.I.S. actual.
- Cuantizacion data-free sin calibracion: la receta no usa datos de evaluacion, por lo que la perdida de calidad respecto al BF16 no esta medida ni documentada.
- La revision upstream de la copia MLX de origen no queda registrada, lo que dificulta la trazabilidad exacta del checkpoint convertido.
- No hay benchmarks publicados; no se puede afirmar el rendimiento real frente al modelo original.
- Riesgo de alucinacion y sesgos: no documentados en esta ficha; heredados del modelo base Gemma 4 E4B-it.
- Idiomas soportados: no disponibles; conviene validar el comportamiento multilingue antes de usarlo en produccion.
- Licencia: el paquete se redistribuye como apache-2.0, pero la model card enlaza la Gemma 4 license de Google; conviene revisar los terminos del modelo base para uso comercial.
- El autor declara no tener derechos sobre el modelo subyacente; los derechos permanecen en los autores originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mavis-ai/Gemma4-E4B-Q6T
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Cuenta de X de mavis-ai: https://x.com/mavis_ai_jp
- Paper de referencia (arxiv:2607.02770): https://arxiv.org/abs/2607.02770
