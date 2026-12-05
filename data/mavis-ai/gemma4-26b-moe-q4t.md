# mavis-ai/Gemma4-26B-MoE-Q4T

## Resumen

Gemma4-26B-MoE-Q4T es una compilación cuantizada del checkpoint oficial Gemma 4 26B A4B de Google, publicada por mavis-ai como derivado sin entrenamiento adicional (data-free). El modelo base es un transformer multimodal de tipo mezcla de expertos (MoE) con 30 capas, tamaño oculto 2816, 128 expertos enrutados de los que se activan 8 por token, y una ventana de contexto de 262.144 tokens. Acepta texto, imágenes y vídeo como entrada.

La particularidad de esta ficha es el formato de cuantización Q4T: los expertos enrutados se almacenan en tensores con codificación trellis de 4 bits (K4) y el resto de proyecciones lineales en afín de 6 bits con grupo 64 (N6), mientras que routers, normas y la torre de visión se mantienen en BF16. El paquete pesa 15,65 GB (14,6 GiB) e incluye además dos drafters de decodificación especulativa (MTP y DFlash) en 8 bits.

El modelo está diseñado específicamente para R.E.V.I.S., un sistema operativo cognitivo local para Mac con Apple Silicon, y solo se ejecuta en su motor de inferencia propietario desde la versión 1.3.0. No funciona en mlx-lm, mlx-vlm, transformers ni vLLM, ya que los expertos requieren kernels de decodificación trellis propios. Es relevante ahora por su enfoque de cuantización sin datos de calibración y por la integración de drafters especulativos en el mismo bundle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (30 capas, hidden size 2816, 128 expertos enrutados, 8 activos) |
| Parametros totales | 9.237.780.046 (según safetensors del repo cuantizado); el modelo base se denomina 26B-A4B |
| Parametros activos | 8 de 128 expertos por token (A4B en la nomenclatura del modelo base) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q4T: expertos enrutados K4 trellis (4 bits, codebook MCG, tiles 16x16, rotación Hadamard 128 puntos, vectores de signo por canal); lineales densos N6 afín 6 bits grupo 64; routers, normas y torre de visión en BF16; KV cache en 8 bits en runtime |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia específica de Gemma 4 de Google) |
| Formato de pesos | Safetensors (un fichero core de 3,11 GB y seis ficheros de expertos de 2,09 GB cada uno); librería trellis |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de 30 capas con tamaño oculto 2816, 128 expertos enrutados y 8 activos por token, capaz de procesar texto, imágenes y vídeo. Esta versión no aplica ningún tipo de entrenamiento: es una cuantización derivada del checkpoint oficial `google/gemma-4-26B-A4B-it` (revisión `462a98a12e28e2cbcfccaf78fe41e3e50235e6ae`), sin fine-tuning ni calibración.

La receta Q4T es fija y data-free: una anchura por clase de módulo, elegida por regla escrita y no por evaluación. Los expertos enrutados se codifican como trellis de 4 bits por peso con tiles de 16x16, codebook MCG, rotación Hadamard de 128 puntos y vectores de signo por canal (`suh`, `svh`); la anchura de experto 704 no es múltiplo de 128 y se almacena con padding a 768. El resto de lineales (proyecciones de atención, MLP denso y embeddings de token con LM head atado) se cuantizan a 6 bits afín con grupo 64 mediante `mx.quantize` con redondeo al más cercano. Los routers, normas, escalares de capa y la torre de visión con su proyección se mantienen en BF16 porque la selección top-k de expertos es una decisión discontinua que no admite cuantización.

La innovación destacable es el bundle de decodificación especulativa: incluye un drafter MTP `Draft-Q8` con `ProposalHead` (0,45 GB + 0,12 GB) y un drafter de bloques `DFlash-Q8` (0,50 GB), ambos en afín de 8 bits con grupo 64. El tokenizador añade 70 piezas de etiquetas HTML (ids 168-237) procedentes del SentencePiece de referencia de Google, que el fichero publicado originalmente no generaba.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno con contexto de hasta 262.144 tokens.
- Comprensión de imágenes y vídeo como entrada (pipeline image-text-to-text), con torre de visión en BF16.
- Capacidades de código y matemáticas heredadas del modelo base Gemma 4 26B A4B.
- Decodificación especulativa integrada mediante drafters MTP y DFlash, que acelera la generación en el motor R.E.V.I.S.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modelo está orientado a un sistema multi-agéntico (R.E.V.I.S.), aunque no se detallan capacidades específicas de agentes en la información disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente cognitivo local en Mac con Apple Silicon: el modelo se integra en R.E.V.I.S. como motor de un sistema multi-agéntico 100 % local, aprovechando el contexto de 262.144 tokens para mantener memoria de trabajo extensa entre sesiones.
- Análisis de documentos largos con imágenes: la combinación de contexto largo y entrada multimodal permite procesar informes, contratos o papers con figuras y tablas en una sola pasada, sin trocear el contenido.
- Procesamiento de vídeo para resumen y descripción: la entrada de vídeo del modelo base permite generar descripciones, transcripciones de escenas o extracción de eventos en pipelines locales de edición y archivística.
- Generación de código en un entorno de desarrollo local: al ejecutarse en el propio Mac, se puede integrar en asistentes de IDE sin enviar código a la nube, con la ventana de contexto amplia para proyectos medianos.
- Automatización de flujos de trabajo con agentes: el modelo puede actuar como cerebro de un orquestador multi-agente local para tareas de investigación, extracción de datos y generación de informes, con decodificación especulativa para reducir latencia interactiva.
- Prototipado de investigación en cuantización: el bundle incluye manifiestos (`q4t_manifest.json`, `dense_n6_manifest.json`, `q4t-split-lineage.json`) y checksums que permiten auditar el proceso de conversión y comparar formatos Q5T/Q4T/Q3T.
- Despliegue en hardware de consumo Apple: con 14,6 GiB de pesos y KV cache de 8 bits, cabe en Macs con 24 GB o 32 GB de memoria unificada, lo que permite inferencia multimodal local sin GPU dedicada.

## Benchmarks y rendimiento

La model card menciona una sección de benchmarks que compara cada variante con el modelo en BF16 sobre las mismas entradas, ejecutada en arneses de investigación en GPU que decodifican exactamente los códigos de pesos, no a través del motor R.E.V.I.S. Sin embargo, el contenido de esa sección está truncado en la información disponible y no se incluyen cifras concretas.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos: 15,65 GB decimales (14,6 GiB) para el modelo principal, más 1,11 GB de drafters (MTP + ProposalHead + DFlash).
- Memoria estimada para inferencia: los 14,6 GiB de pesos más la KV cache en 8 bits; con contexto largo la KV cache crece de forma proporcional, por lo que se recomienda al menos 32 GB de memoria unificada para contextos extensos y 24 GB para contextos moderados.
- Hardware objetivo: Apple Silicon (Mac). El modelo está empaquetado para R.E.V.I.S. en Mac y no se documenta soporte para GPU NVIDIA o AMD.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por el motor actual; los expertos trellis requieren los kernels de R.E.V.I.S.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.0 o posterior. No funciona en mlx-lm, mlx-vlm, transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la decodificación especulativa con MTP y DFlash está pensada para reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-26B-MoE-Q4T | 9,24 B en safetensors (base 26B-A4B) | 262.144 | Q4T (K4 trellis + N6 afín) | Apache 2.0 | Solo R.E.V.I.S. en Apple Silicon |
| google/gemma-4-26B-A4B-it (BF16) | 26B totales, A4B activos | 262.144 | BF16 | Licencia Gemma 4 | transformers, vLLM, TGI, etc. |
| Variantes Q5T / Q3T del mismo autor | Mismo modelo base | 262.144 | K5+N8 / K3+N6 | Apache 2.0 | Solo R.E.V.I.S. |

La comparación con cuantizaciones afines convencionales (por ejemplo, GGUF Q4_K_M o AWQ) no está disponible en la información proporcionada; la propia model card indica que esas comparaciones se añadirán tras una remedición con builds estándar.

## Limitaciones y advertencias

- Compatibilidad restringida: no se ejecuta en mlx-lm, mlx-vlm, transformers ni vLLM; requiere R.E.V.I.S. v1.3.0 o superior, lo que limita su uso a Mac con Apple Silicon.
- La cuantización es data-free y sin QAT: no hay conjunto de calibración, redondeo Hessiano ni matriz de importancia, por lo que la degradación respecto a BF16 puede ser desigual entre módulos.
- El flag `runtime_forward_verified: false` en `q4t_manifest.json` indica que la conversión verificó los pesos efectivos, no una pasada forward completa en el motor.
- El tokenizador ha sido modificado respecto al publicado por Google (70 piezas HTML añadidas); aunque la model card lo justifica, introduce una divergencia respecto al checkpoint original.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de fidelidad en esta versión cuantizada.
- Sesgos conocidos: no disponibles en la información proporcionada; se heredan los del modelo base Gemma 4.
- Idiomas soportados: no disponible; conviene validar el comportamiento multilingüe antes de usarlo en producción.
- La licencia declarada es Apache 2.0, pero se enlaza la licencia específica de Gemma 4 de Google; es recomendable revisar los términos del modelo base para uso comercial.
- El autor declara no tener propiedad sobre el modelo y redistribuirlo como derivado; la responsabilidad de cumplimiento recae en el usuario.
- El número de descargas (252) y de likes (0) es bajo, y el repo no tiene validación de la comunidad; trátese como artefacto de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mavis-ai/Gemma4-26B-MoE-Q4T
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X de mavis-ai: https://x.com/mavis_ai_jp
- Paper referenciado (arXiv 2602.06036): no disponible como enlace directo en la información proporcionada
- Paper referenciado (arXiv 2607.02770): no disponible como enlace directo en la información proporcionada
