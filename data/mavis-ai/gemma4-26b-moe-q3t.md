# mavis-ai/Gemma4-26B-MoE-Q3T

## Resumen

Gemma4-26B-MoE-Q3T es una cuantización del modelo multimodal Gemma 4 26B A4B de Google, publicada por mavis-ai. Se trata de una derivación sin datos de calibración (data-free) que reduce el checkpoint original BF16 a un formato propietario denominado Q3T, con expertos enrutados codificados a 3 bits mediante trellis y el resto de pesos lineales a 6 bits afines. El objetivo es ejecutar un modelo MoE de 26B parámetros en Apple Silicon dentro de R.E.V.I.S., el sistema operativo cognitivo local para IA multiagente que desarrolla el mismo autor.

El modelo base es un transformer MoE multimodal con 30 capas, tamaño oculto 2816, 128 expertos enrutados con 8 activos y una ventana de contexto de 262144 tokens. Acepta texto, imágenes y vídeo como entrada. Esta versión cuantizada ocupa 12,53 GB en pesos (11,7 GiB) e incluye además dos drafters de decodificación especulativa (MTP y DFlash) en 8 bits, que suman 1,11 GB.

La relevancia de esta ficha es doble: por un lado muestra hasta dónde llega la compresión de un MoE multimodal grande para hardware de consumo; por otro, ilustra un caso de formato de pesos no estándar que rompe la portabilidad, ya que el modelo no funciona en mlx-lm, transformers ni vLLM, y solo es utilizable dentro de R.E.V.I.S. v1.3.4 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Gemma 4), 30 capas, hidden size 2816, 128 expertos enrutados con 8 activos |
| Parametros totales | 7.680.644.686 (según safetensors del repo cuantizado); el modelo base se denomina 26B A4B |
| Parametros activos | 4B (según nomenclatura A4B del modelo base) |
| Longitud de contexto | 262144 tokens |
| Tipos de cuantizacion | Q3T: expertos enrutados K3 (trellis 3 bits, codebook MCG, tiles 16x16, rotación Hadamard 128 puntos, vectores de signo por canal); denso N6 (afín 6 bits, group size 64); routers, normas y torre de visión en BF16; KV cache en 8 bits en runtime |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors con tensores trellis (`.trellis`, `.suh`, `.svh`) para expertos; requiere decodificación trellis específica |

## Arquitectura y entrenamiento

El modelo base Gemma 4 26B A4B es un transformer de mezcla de expertos con 30 capas, dimensión oculta 2816 y 128 expertos enrutados de los que se activan 8 por token (top-8). Incorpora una torre de visión y proyección multimodal para entradas de imagen y vídeo, y una cabeza LM atada a los embeddings de tokens. La ventana de contexto alcanza 262144 tokens.

Esta publicación no entrena nada: es una cuantización data-free del checkpoint oficial (revisión `462a98a12e28e2cbcfccaf78fe41e3e50235e6ae`). La receta Q3T asigna un ancho fijo por clase de módulo según una regla escrita, sin conjunto de calibración, sin redondeo Hessiano, sin importance matrix y sin quantización-aware training. Los expertos se codifican con trellis de 3 bits sobre tiles 16x16 y un codebook MCG, minimizando el error cuadrático medio sobre pesos rotados; la anchura de experto 704 se almacena con padding a 768. El resto de proyecciones lineales, el MLP denso y los embeddings se cuantizan a 6 bits afines con group size 64 mediante `mx.quantize`. Los routers se mantienen en BF16 porque la selección top-k es una decisión discontinua sensible a la cuantización. La innovación técnica destacable es el empaquetado de drafters de decodificación especulativa: un drafter MTP de 8 bits con cabeza de propuesta y un drafter DFlash por bloques, ambos incluidos en el bundle.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo de hasta 262144 tokens.
- Razonamiento multimodal: procesa texto, imágenes y vídeo como entrada (pipeline image-text-to-text).
- Comprensión de imágenes y vídeo mediante torre de visión mantenida en BF16.
- Decodificación especulativa integrada mediante drafters MTP y DFlash, orientada a reducir latencia en Apple Silicon.
- Soporte de agentes y razonamiento multi-paso a través del entorno R.E.V.I.S. (orquestación multiagente local).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente local multiagente en Mac: el modelo se integra en R.E.V.I.S. como motor cognitivo para orquestar agentes que comparten contexto largo; su ventana de 262144 tokens permite mantener historiales extensos sin truncar.
- Análisis de documentos largos con imágenes: informes, papers o contratos con figuras se procesan en una sola pasada gracias a la entrada multimodal y al contexto extendido.
- Procesamiento de vídeo para resumen o extracción de eventos: la entrada de vídeo junto con la torre de visión BF16 permite describir secuencias y responder preguntas sobre ellas localmente.
- Automatización de oficina en entorno Apple: clasificación y redacción de correos, resúmenes de reuniones y generación de borradores sin enviar datos a la nube, aprovechando la ejecución 100% local.
- Investigación en cuantización extrema: el bundle sirve como referencia reproducible de la familia Q3T/Q4T/Q5T para estudiar el impacto de la codificación trellis en expertos MoE.
- Desarrollo de pipelines de decodificación especulativa: los drafters MTP y DFlash incluidos permiten experimentar con aceleración de inferencia en hardware de consumo.
- Prototipado de agentes con entrada visual: tareas de inspección de capturas de pantalla o diagramas dentro de flujos agénticos locales.

## Benchmarks y rendimiento

La model card menciona una sección de benchmarks, pero el texto proporcionado se corta antes de incluir cifras. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: pesos de 12,53 GB (11,7 GiB) más drafters de 1,11 GB; con KV cache de 8 bits el consumo crece con la longitud de contexto.
- Hardware objetivo: Apple Silicon (Mac), según la model card; no se especifican modelos de chip concretos.
- GPU NVIDIA: no soportado en la información disponible; el modelo no funciona en vLLM, transformers ni mlx-lm/mlx-vlm por el formato trellis.
- Cabe en GPU de consumo: no confirmado; el diseño apunta a memoria unificada de Mac, no a VRAM discreta.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4 o superior, cuyo motor de inferencia incluye los kernels de decodificación trellis.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-26B-MoE-Q3T | 7,68B en safetensors (base 26B A4B) | 262144 | Trellis Q3T, solo R.E.V.I.S. | Apache 2.0 | Hugging Face, 192 descargas |
| google/gemma-4-26B-A4B-it (base) | 26B totales, 4B activos | 262144 | BF16, ecosistema estándar | Licencia Gemma 4 | Hugging Face |
| Otras variantes Q4T/Q5T de la misma familia | Mismo base | 262144 | Trellis K4/K5 + N6/N8 | Apache 2.0 | Según autor |

No se dispone de datos de rendimiento comparado para establecer diferencias de calidad frente al modelo base u otras cuantizaciones.

## Limitaciones y advertencias

- Portabilidad muy restringida: los expertos en trellis requieren kernels propietarios; no funciona en mlx-lm, mlx-vlm, transformers ni vLLM.
- Dependencia de un único runtime (R.E.V.I.S. v1.3.4+), lo que limita la integración en producción fuera del ecosistema del autor.
- Cuantización data-free sin calibración: no hay garantía medida de la degradación respecto a BF16 en esta ficha.
- El flag `runtime_forward_verified: false` del manifiesto indica que la conversión verificó los pesos efectivos, no una pasada forward del motor.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; conviene validar el comportamiento multilingüe antes de usarlo en producción.
- La licencia declarada es Apache 2.0, pero enlaza a la licencia de Gemma 4 de Google; conviene revisar los términos de uso comercial del modelo base.
- El tokenizer incluye 70 piezas HTML añadidas manualmente (ids 168-237); puede haber diferencias de tokenización frente al tokenizer de referencia en textos con etiquetas HTML.
- El modelo se distribuye sin fine-tuning; no se ha entrenado ni ajustado para tareas concretas.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Gemma4-26B-MoE-Q3T
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X del autor: https://x.com/mavis_ai_jp
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Paper referenciado (arXiv:2602.06036): no disponible como URL directa en la información proporcionada
- Paper referenciado (arXiv:2607.02770): no disponible como URL directa en la información proporcionada
