# mavis-ai/Gemma4-26B-MoE-Q4T

## Resumen

mavis-ai/Gemma4-26B-MoE-Q4T es una derivada cuantizada en formato Q4T del modelo multimodal Gemma 4 26B A4B de Google DeepMind, publicada por mavis-ai para su sistema R.E.V.I.S. (un "Cognitive OS" local para IA multiagente en Mac con Apple Silicon). No es un fine-tune: la cuantizacion es data-free, sin calibracion, sin Hessian rounding ni QAT, aplicada directamente sobre el checkpoint oficial BF16.

El modelo conserva la arquitectura MoE del original (30 capas, hidden size 2816, 128 expertos enrutados con 8 activos, contexto de 262144 tokens) y admite entrada de texto, imagenes y video. La particularidad tecnica es que los expertos enrutados se almacenan como tensores con codificacion trellis de 4 bits (K4), mientras que atencion, MLP denso y embeddings se cuantizan a 6 bits afines (N6); routers, normas y torre de vision se mantienen en BF16.

Su relevancia actual es de nicho pero marcada: reduce el peso a 15,65 GB decimales (14,6 GiB) e incluye drafters de decodificacion especulativa (MTP y DFlash), pero exige los kernels propietarios de Q.E.L.V.A.R.I. y no funciona en mlx-lm, mlx-vlm, transformers ni vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Gemma 4 26B A4B): 30 capas, hidden size 2816, 128 expertos enrutados con 8 activos |
| Parametros totales | 26B (segun nombre del modelo base; recuento no verificado en la model card) |
| Parametros activos | 4B (segun nombre del modelo base; no verificado) |
| Longitud de contexto | 262144 tokens |
| Tipos de cuantizacion | Q4T: expertos enrutados K4 (trellis 4 bits, codebook MCG, rotacion Hadamard 128 puntos), denso N6 (6 bits afines, group size 64), routers/normas/vision en BF16; KV cache en 8 bits en tiempo de ejecucion |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (redistribucion; derechos del modelo base en Google, enlace a la licencia de Gemma 4) |
| Formato de pesos | safetensors con tensores trellis (.trellis, .suh, .svh); libreria trellis; repo de 16,8 GB, pesos de 15,65 GB (14,6 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de Google DeepMind con 30 capas, dimension oculta 2816 y 128 expertos enrutados de los que se activan 8 por token. La cuantizacion aplicada por mavis-ai es una receta fija y data-free de la familia T: cada clase de modulo recibe un ancho fijo elegido por regla escrita, sin mirar datos de evaluacion. Los expertos enrutados se codifican como trellis 16x16 (4 bits por peso, codebook MCG) con rotacion Hadamard de 128 puntos y vectores de signo por canal; el ancho de experto 704 se almacena con padding a 768. Todo lo demas lineal (proyecciones de atencion, MLP denso, embeddings con LM head atado) pasa a 6 bits afines con grupo 64 mediante `mx.quantize`. Los routers y las normas quedan en BF16 porque la seleccion top-k es una decision discontinua.

No hubo entrenamiento de ningun tipo. El bundle incluye dos drafters de decodificacion especulativa: un drafter MTP Q8 con su ProposalHead (0,45 GB + 0,12 GB) y un drafter de bloques DFlash Q8 (0,50 GB), que suman 1,11 GB. El tokenizer publicado por Google se amplia con 70 piezas de etiquetas HTML (ids 168-237) tomadas del SentencePiece de referencia, anadidas como tokens especiales falsos para que `</div>` se codifique como pieza unica.

## Capacidades

- Generacion de texto conversacional con plantilla de chat incluida (`chat_template.jinja`).
- Entrada multimodal: texto, imagenes y video (pipeline `image-text-to-text`), con torre de vision y proyeccion en BF16.
- Razonamiento y resolucion de problemas multi-paso heredados del modelo base.
- Generacion de codigo y matematicas (capacidades del base, no verificadas en esta ficha).
- Decodificacion especulativa integrada: drafters MTP y DFlash para acelerar la generacion.
- Contexto largo de 262144 tokens, adecuado para documentos extensos y conversaciones multi-turno largas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (campo de idiomas vacio).

## Casos de uso

- Asistente local en Mac con Apple Silicon: el modelo esta disenado para R.E.V.I.S. v1.3.0+, un sistema de IA multiagente 100% local; encaja en flujos donde no se quiere enviar datos a la nube y se dispone de un Mac con memoria unificada suficiente para 14,6 GiB de pesos mas KV cache de 8 bits.
- Analisis de documentos e imagenes en contexto largo: con 262144 tokens de ventana y entrada de imagen, permite cargar informes extensos con figuras y hacer preguntas sobre ellos en una sola pasada.
- Procesamiento de video para resumen o extraccion de informacion: la entrada de video del modelo base habilita pipelines de descripcion de clips o busqueda semantica sobre material audiovisual.
- Generacion asistida con decodificacion especulativa: los drafters MTP y DFlash incluidos permiten reducir la latencia en tareas de generacion larga (redaccion, resumen) dentro de Q.E.L.V.A.R.I.
- Prototipado de agentes multi-paso: el contexto de 262144 tokens permite mantener historiales largos de herramientas y observaciones en bucles agenticos.
- Evaluacion de recetas de cuantizacion: al ser una receta fija y reproducible (K4+N6, data-free) con manifiestos y checksums, sirve como referencia para comparar Q5T, Q4T y Q3T en el mismo modelo base.
- Uso como modelo de investigacion en entornos Apple Silicon: interesante para estudiar el impacto de la codificacion trellis en expertos MoE frente a cuantizacion afin estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una seccion de benchmarks, pero el contenido extraido se corta antes de mostrar cifras, por lo que no se reproducen numeros.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 14,6 GiB de pesos (15,65 GB decimales) mas 1,11 GB de drafters, mas KV cache en 8 bits; el total depende de la longitud de contexto utilizada.
- GPU recomendadas: no disponible; el modelo esta orientado a Apple Silicon (Mac con memoria unificada), no a GPU NVIDIA.
- Cabe en GPU consumer: no hay datos para GPU consumer NVIDIA; en Apple Silicon requiere un Mac con memoria unificada holgada por encima de los ~16 GB de pesos.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.0 o posterior con el motor Q.E.L.V.A.R.I.; no funciona en mlx-lm, mlx-vlm, transformers ni vLLM.
- Latencia y throughput: no disponibles; la decodificacion especulativa con MTP y DFlash esta pensada para reducirlos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-26B-MoE-Q4T | 26B totales / 4B activos (no verificado) | 262144 | Q4T trellis (safetensors) | apache-2.0 (redistribucion) | Solo R.E.V.I.S. / Q.E.L.V.A.R.I. |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | 262144 | BF16 safetensors | Licencia Gemma 4 | Ecosistema amplio (transformers, vLLM, etc.) |
| Otras variantes Q5T / Q3T de la misma familia | 26B totales / 4B activos | 262144 | Q5T (K5+N8) / Q3T (K3+N6) | apache-2.0 | Solo R.E.V.I.S. / Q.E.L.V.A.R.I. |

Frente al checkpoint oficial BF16, esta version reduce el peso a 15,65 GB y anade drafters especulativos, a cambio de perder portabilidad: el original corre en el ecosistema estandar y esta variante solo en Q.E.L.V.A.R.I. Dentro de la familia T, Q5T ofrece mas precision (expertos K5, denso 8 bits) y Q3T menos peso (expertos K3), con el mismo requisito de motor.

## Limitaciones y advertencias

- Compatibilidad muy restringida: los expertos en trellis (.trellis, .suh, .svh) requieren los kernels de Q.E.L.V.A.R.I.; no funciona en mlx-lm, mlx-vlm, transformers ni vLLM.
- La cuantizacion es data-free y sin verificacion de forward pass en Q.E.L.V.A.R.I.: el manifiesto del conversor registra `runtime_forward_verified: false`.
- El recuento de parametros no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir de el.
- Riesgo de alucinacion y sesgos: no hay datos especificos de esta cuantizacion; hereda los del modelo base Gemma 4, no documentados aqui.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingue.
- Licencia: se redistribuye como apache-2.0, pero el modelo base tiene su propia licencia de Gemma 4 enlazada; conviene revisar ambas antes de uso comercial.
- El tokenizer difiere del publicado por Google (70 piezas HTML anadidas); puede afectar a comparaciones exactas de perplexidad o evaluaciones con el tokenizer original.
- El ancho de experto 704 se almacena con padding a 768, lo que introduce un pequeno sobrecoste de memoria.
- Los drafters incluidos son especificos de este bundle y su uso requiere el motor R.E.V.I.S.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mavis-ai/Gemma4-26B-MoE-Q4T
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X de mavis-ai: https://x.com/mavis_ai_jp
- Papers referenciados en tags: arxiv:2602.06036, arxiv:2607.02770
