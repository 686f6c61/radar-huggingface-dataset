# kddftefr/ketmi_mega_5b

## Resumen

Ketmi Mega 5B es un ajuste fino (finetune) del modelo multimodal Gemma 4 E2B de Google DeepMind, publicado por el usuario kddftefr bajo licencia Apache 2.0. El modelo base E2B pertenece a la familia Gemma 4, que combina arquitecturas densas y Mixture-of-Experts con soporte nativo para texto, imagen, vídeo y audio. El ajuste conserva la arquitectura y el pipeline any-to-any del original, por lo que hereda las capacidades multimodales de entrada y la generacion de texto como salida.

El recuento real de parametros en safetensors es de 5.123.178.051 (5,1 mil millones), coherente con la cifra de "5,1B con embeddings" que Google atribuye al E2B: 2,3B efectivos mas las tablas de Per-Layer Embeddings (PLE). El modelo base emplea atencion hibrida que intercala ventanas deslizantes locales con atencion global, ventana de contexto de 128K tokens y un vocabulario de 262K entradas, con soporte para mas de 140 idiomas.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un modelo recien publicado (9 de diciembre de 2026) sin descargas ni likes, con una model card que reproduce casi literalmente la documentacion oficial de Gemma 4 sin documentar el proceso de ajuste. Sirve como ejemplo de derivado comunitario de un modelo frontier abierto, pero no hay evidencia publicada de que el finetune aporte mejoras sobre el base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal con atencion hibrida (sliding window local + atencion global), Per-Layer Embeddings (PLE) y p-RoPE en capas globales |
| Parametros totales | 5.123.178.051 (5,1B, incluyendo embeddings) |
| Parametros activos | No aplica (variante densa; el E2B tiene 2,3B efectivos) |
| Longitud de contexto | 128K tokens (heredado del base E2B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el base admite cuantizacion estandar, pero el autor no la documenta) |
| Idiomas soportados | No disponible en la model card del finetune; el base Gemma 4 declara mas de 140 idiomas |
| Licencia | Apache 2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (libreria transformers) |
| Ventana deslizante | 512 tokens (segun tabla del base E2B) |
| Capas | 35 (segun tabla del base E2B) |
| Vocabulario | 262K tokens |
| Modalidades de entrada | Texto, imagen y audio (el base E2B incluye encoder de vision de ~150M y encoder de audio de ~300M) |
| Modalidad de salida | Texto |
| Tamano del repo | 10,3 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 E2B: un transformer decoder-only con atencion hibrida que intercala capas de atencion local de ventana deslizante (512 tokens) con capas de atencion global, garantizando que la ultima capa sea siempre global. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para reducir el coste de memoria en contextos largos. La innovacion principal del E2B son las Per-Layer Embeddings (PLE): cada capa del decoder dispone de su propia tabla de embeddings por token, lo que eleva el total a 5,1B de parametros pero mantiene solo 2,3B efectivos en computo, disenado para ejecucion en dispositivo.

El modelo base es multimodal nativo: procesa texto, imagen con soporte de relacion de aspecto y resolucion variable, video y audio (el audio es nativo en E2B, E4B y 12B). Dispone de modos de razonamiento configurables mediante etiquetas think, soporte nativo del rol system y function calling. La model card del finetune no documenta el dataset de ajuste, el numero de tokens de entrenamiento, la composicion de datos ni si hubo RLHF, DPO o cualquier otra etapa de alineacion adicional. Tampoco se especifica que se modifico respecto al base ni con que objetivo.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think), heredados del base Gemma 4.
- Procesamiento de imagen con soporte de relacion de aspecto y resolucion variable.
- Procesamiento de audio nativo (encoder de ~300M en el base E2B).
- Procesamiento de video como entrada multimodal.
- Generacion de codigo y matematicas, con mejoras declaradas por Google en benchmarks de coding para la familia Gemma 4.
- Function calling y tool calling nativo, orientado a flujos agenticos y razonamiento multi-paso.
- Soporte nativo del rol system para conversaciones estructuradas.
- Capacidades multilingues del base: mas de 140 idiomas (no verificadas en el finetune).
- Contexto largo de 128K tokens para documentos extensos o conversaciones multi-turno prolongadas.

## Casos de uso

- Asistente multimodal en dispositivo: el E2B esta disenado para ejecucion local en portatiles y moviles; este finetune puede desplegarse en entornos con recursos limitados para tareas de texto e imagen sin conexion.
- Analisis de documentos con imagenes: gracias a la entrada de imagen y a los 128K tokens de contexto, puede procesar informes escaneados, capturas o diagramas junto con texto largo en una sola pasada.
- Transcripcion y comprension de audio en pipelines locales: el encoder de audio del base permite integrar el modelo en herramientas de resumen de reuniones o notas de voz ejecutadas en el dispositivo.
- Agentes con function calling: el soporte nativo de tool calling y del rol system permite construir agentes que consulten APIs o bases de datos en flujos multi-paso.
- Generacion de codigo asistida: adecuado para autocompletado y explicacion de fragmentos en IDE, con la ventaja de ejecucion local y licencia Apache 2.0.
- Prototipado de investigación multimodal: al ser un derivado comunitario con pesos abiertos, sirve para experimentar con ajustes sobre Gemma 4 E2B y comparar comportamientos frente al base.
- Clasificacion y extraccion de informacion en lotes: con contexto largo y entrada de imagen, puede etiquetar documentos o extraer campos estructurados en procesos batch ejecutados en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del finetune no incluye metricas propias ni comparaciones con el modelo base; la documentacion de Gemma 4 citada tampoco aporta cifras numericas en el extracto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 10-11 GB solo para pesos, mas overhead de activaciones y cache KV (el repo ocupa 10,3 GB).
- VRAM estimada en cuantizacion de 8 bits: en torno a 5-6 GB; en 4 bits, en torno a 3-4 GB (estimaciones a partir del recuento de parametros, no confirmadas por el autor).
- GPU recomendadas: A100 o H100 para despliegue en produccion con contexto largo; RTX 4090 o RTX 3090 para inferencia en BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en BF16 y en tarjetas de 8 GB con cuantizacion; el diseno del base E2B apunta a ejecucion en portatiles y moviles.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servidores; llama.cpp u Ollama si se generan pesos GGUF (no disponibles en el repo actual).
- Latencia y throughput: no disponibles; no hay mediciones publicadas para este finetune.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ketmi Mega 5B (este) | 5,1B totales (2,3B efectivos) | 128K | Texto, imagen, audio, video (entrada) | Apache 2.0 | Hugging Face, 0 descargas |
| google/gemma-4-E2B (base) | 5,1B totales (2,3B efectivos) | 128K | Texto, imagen, audio, video (entrada) | Apache 2.0 | Hugging Face, oficial |
| Gemma 4 E4B | 8B totales (4,5B efectivos) | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face, oficial |
| Gemma 4 12B Unified | 11,95B | 256K | Texto, imagen, audio | Apache 2.0 | Hugging Face, oficial |

La comparacion natural es con el propio modelo base: este finetune no documenta mejoras medibles, por lo que en ausencia de benchmarks el base oficial es la opcion de referencia. Frente al E4B, el E2B sacrifica capacidad bruta a cambio de menor huella de memoria. No se dispone de datos de rendimiento del finetune para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Ausencia total de documentacion del proceso de ajuste: no se indica dataset, objetivo, hiperparametros ni evaluacion, lo que impide saber que mejora o degrada respecto al base.
- Sin descargas ni validacion de la comunidad (0 descargas, 0 likes en el momento de la consulta): no hay evidencia externa de calidad.
- Riesgo de alucinacion inherente a los modelos de lenguaje; sin benchmarks no puede acotarse su magnitud en este finetune.
- Idiomas soportados no declarados en la model card del finetune; el multilingusimo de 140 idiomas corresponde al base y puede haberse degradado con el ajuste.
- Sesgos: no documentados por el autor; se heredan los del base Gemma 4, no auditados en esta publicacion.
- Licencia Apache 2.0 declarada, pero el license_link remite a la licencia de Gemma 4 de Google; conviene verificar la compatibilidad de los terminos de uso comercial antes de desplegar en produccion.
- La model card reproduce la documentacion oficial de Gemma 4 sin aclarar que partes aplican al finetune; varios datos (ventana deslizante, capas, encoders) son del base, no verificados en los pesos publicados.
- No hay pesos cuantizados publicados (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto sin conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kddftefr/ketmi_mega_5b
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
