# beamster/NemoChonk-Flash-422B-A24B-Preview-Sushi

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Sushi es una cuantizacion empaquetada del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario beamster el 18 de diciembre de 2026. No es un modelo nuevo, sino una conversion de pesos disenada especificamente para el motor de inferencia nativo de Apple Silicon llamado sushi, desarrollado por beamivalice. El objetivo es permitir que un modelo MoE de 422.000 millones de parametros totales y 24.000 millones activos se ejecute de forma totalmente residente en un Mac de 256 GB de memoria unificada, o con streaming de expertos desde SSD en Macs de 128 GB.

El repositorio ocupa 179,77 GiB (193,02 GB) en disco y combina distintos formatos de cuantizacion segun la parte del modelo: los expertos enrutados de las 36 capas MoE (512 expertos, top-10) se almacenan en MXFP4, el trunk (40 capas GDP, 12 capas DSA y proyecciones compartidas/latentes) en FAST6-G1 a 6,125 bits por peso, y el lm_head, los embeddings y la torre de vision Pixtral de 30 capas en FAST8 a 8,125 bits por peso. Los routers, indexadores DSA, normalizaciones y convoluciones se mantienen en BF16 o F32 sin tocar.

Su relevancia practica radica en que demuestra una via de despliegue local de un modelo de razonamiento y vision de escala frontier en hardware de consumo de gama alta (Apple Silicon), con una perdida de calidad medida muy baja frente al modelo original (KLD medio de 0,004864 en posiciones hasta el primer EOS, con 97,98% de coincidencia top-1). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas GDP y DSA, mas torre de vision Pixtral de 30 capas |
| Parametros totales | 422B (segun el nombre del modelo; dato no confirmado en la model card) |
| Parametros activos | 24B (segun el nombre del modelo; dato no confirmado en la model card) |
| Longitud de contexto | Hasta 1.048.576 tokens (KV cache DSA en FP8 e indexador FP8) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), FAST6-G1 a 6,125 bpw (trunk), FAST8 a 8,125 bpw (lm_head, embeddings, torre de vision), BF16/F32 (routers, indexadores, normas, convoluciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de sushi (no safetensors ni GGUF); tamano del repo 201,5 GB, 179,77 GiB en disco |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 36 capas MoE, cada una con 512 expertos enrutados y seleccion top-10. La model card menciona ademas 40 capas GDP (probablemente un tipo de capa de atencion o proyeccion propia de la arquitectura) y 12 capas DSA (DeepSeek Sparse Attention o similar, con indexadores propios). Incluye una cabeza especulativa MTP (multi-token prediction) para decodificacion especulativa, y una torre de vision Pixtral de 30 capas con 213 capas lineales, lo que confirma que el modelo es multimodal image-text-to-text.

No se dispone de informacion sobre el entrenamiento del modelo base: numero de tokens, composicion del dataset, uso de RLHF o DPO, ni innovaciones de entrenamiento. La model card de esta cuantizacion solo documenta el proceso de conversion de pesos, no el entrenamiento. La innovacion tecnica destacable de esta ficha es el propio esquema de cuantizacion mixta: MXFP4 para los expertos (que dominan el volumen de parametros pero se activan de forma dispersa) y formatos de mayor precision (FAST6/FAST8) para las partes densas y criticas para la calidad, con el objetivo de preservar la fidelidad de la salida.

## Capacidades

- Generacion de texto y razonamiento multi-paso, segun los tags y la evaluacion por categorias (code, math, reasoning, stem, wikitext, multilingual, story, design).
- Capacidades multimodales image-text-to-text gracias a la torre de vision Pixtral de 30 capas incluida en el paquete.
- Generacion de codigo y matematicas, con KLD especialmente bajo en estas categorias (0,00220 y 0,00066 respectivamente).
- Capacidades multilingues (categoria evaluada, aunque el listado de idiomas no esta disponible).
- Decodificacion especulativa mediante cabeza MTP incluida en el paquete.
- Contexto largo de hasta 1.048.576 tokens con KV cache en FP8.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac de 256 GB: el modelo cabe completamente en memoria unificada (179,77 GiB), permitiendo ejecutar un MoE de 422B sin servidor remoto ni GPU dedicada. Adecuado para desarrolladores que necesitan privacidad total de datos y quieren evitar costes de API.
- Mac de 128 GB con streaming de expertos: mediante la funcion Cooler SSD expert streaming del motor sushi, los expertos enrutados se cargan bajo demanda desde SSD, permitiendo ejecutar el modelo en equipos con menos memoria a cambio de mayor latencia.
- Analisis de documentos largos y codigo: con 1.048.576 tokens de contexto, el modelo puede procesar repositorios completos, libros tecnicos o expedientes extensos en una sola pasada, util para auditoria de codigo o resumen de documentacion corporativa.
- Asistencia de programacion multimodal: al aceptar imagen y texto, puede recibir capturas de pantalla de errores, diagramas de arquitectura o mockups de UI y generar codigo o explicaciones correspondientes.
- Razonamiento matematico y STEM: la evaluacion muestra KLD de 0,00066 en math y 0,00314 en stem, lo que indica que la cuantizacion preserva practicamente intacta la capacidad de resolucion de problemas tecnicos; util para tutoria o generacion de ejercicios.
- Prototipado de agentes con contexto largo: la ventana de 1M tokens y la cabeza MTP especulativa permiten mantener historiales extensos de conversacion o trazas de herramientas en memoria, adecuado para experimentos de agentes multi-paso en local.
- Investigacion sobre cuantizacion de MoE: el paquete sirve como referencia reproducible de un esquema mixto MXFP4/FAST6/FAST8 con metricas KLD detalladas por categoria, util para estudiar el impacto de la cuantizacion en modelos de gran escala.

## Benchmarks y rendimiento

La model card no publica benchmarks clasicos (MMLU, HumanEval, GSM8K), sino metricas de fidelidad de la cuantizacion frente al modelo base sin cuantizar, evaluadas en 16 prompts y 4.096 posiciones con el motor sushi:

| Metrica | Valor |
|---|---|
| KLD medio hasta primer EOS (3.517 posiciones) | 0,004864 |
| Coincidencia top-1 (hasta primer EOS) | 97,98% |
| NLL (hasta primer EOS) | 0,218268 |
| Similitud coseno (hasta primer EOS) | 0,997149 |
| KLD en posiciones confiadas (3.903/4.096) | 0,004291 (top-1 98,18%) |
| KLD medio ventana completa (4.096 posiciones) | 0,005602 (top-1 97,88%) |

Desglose por categoria (KLD hasta primer EOS / coincidencia top-1 / similitud coseno):

| Categoria | KLD | Top-1 | Coseno |
|---|---:|---:|---:|
| code | 0,00220 | 99,02% | 0,99820 |
| math | 0,00066 | 99,22% | 0,99939 |
| reasoning | 0,00350 | 97,66% | 0,99715 |
| design | 0,00490 | 97,27% | 0,99762 |
| wikitext | 0,01226 | 95,31% | 0,99890 |
| multilingual | 0,00428 | 97,07% | 0,99676 |
| story | 0,00653 | 98,44% | 0,99055 |
| stem | 0,00314 | 99,02% | 0,99805 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 179,77 GiB (193,02 GB) para residencia completa en un Mac de 256 GB. En Macs de 128 GB se requiere el modo Cooler SSD expert streaming del motor sushi, con mayor latencia por carga de expertos desde disco.
- GPU recomendadas: exclusivamente Apple Silicon (M-series). No hay soporte para GPU NVIDIA, AMD ni otras plataformas en esta cuantizacion.
- Cabe en consumer GPU: no en GPUs de consumo tradicionales (ni RTX 4090 de 24 GB ni similares); solo en Apple Silicon de gama alta con 256 GB de memoria unificada.
- Opciones de despliegue: motor sushi 1.11 o superior, con macOS 26.2 o posterior. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos es propietario de sushi.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Software adicional mencionado en creditos: mlx-serve de ddalcu.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Sushi | 422B totales / 24B activos (segun nombre) | 1.048.576 tokens | Formato sushi, motor sushi en Apple Silicon | Apache 2.0 | Hugging Face, repo de 201,5 GB |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422B totales / 24B activos (segun nombre) | no disponible | Pesos originales (formato no especificado) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base | 422B totales / 24B activos | no disponible | no disponible | Apache 2.0 (heredada) | no disponible |

La unica alternativa directamente comparable es el modelo base sin cuantizar, que ofrece mayor fidelidad pero requiere hardware mucho mas exigente y no esta optimizado para Apple Silicon. No se dispone de informacion sobre otras cuantizaciones del mismo modelo ni sobre modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion es "practicamente sin perdida", pero no bit-exact: hay divergencias measurables frente al modelo base (KLD medio de 0,004864, coincidencia top-1 de 97,98%). En tareas sensibles a la fidelidad exacta, como wikitext (KLD 0,01226, top-1 95,31%), la degradacion es mayor.
- Dependencia exclusiva de Apple Silicon con macOS 26.2 o posterior y motor sushi 1.11+. No es desplegable en infraestructura Linux/NVIDIA ni en pipelines de produccion convencionales.
- En Macs de 128 GB el streaming de expertos desde SSD introduce latencia adicional y desgaste de disco; no es adecuado para cargas de alta concurrencia.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; se hereda el del modelo base.
- Idiomas soportados: no disponible; la evaluacion incluye una categoria multilingual pero sin listado de idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de las dependencias (sushi, mlx-serve) antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 18 de diciembre de 2026, por lo que no hay validacion comunitaria extensa.
- El formato de pesos es propietario de sushi; no hay conversion documentada a GGUF ni safetensors en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/beamster/NemoChonk-Flash-422B-A24B-Preview-Sushi
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Motor sushi: https://github.com/beamivalice/sushi
- Documentacion de uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
- mlx-serve: https://github.com/ddalcu/mlx-serve
