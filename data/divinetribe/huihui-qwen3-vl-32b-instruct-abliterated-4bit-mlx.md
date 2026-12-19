# divinetribe/Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx

## Resumen

Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx es una cuantizacion en 4 bits con formato MLX del modelo multimodal Qwen3-VL-32B-Instruct, previamente sometido a abliteracion por huihui-ai y convertido por divinetribe para su ejecucion local en Apple Silicon. El modelo acepta texto e imagenes como entrada y produce texto, con una ventana de contexto de 262 K tokens (256 K nativos segun el modelo Qwen3-VL original).

La relevancia de esta variante reside en tres factores: es una cuantizacion MLX de un modelo vision-lenguaje de 32 B parametros que cabe en un Mac de 32 GB, incorpora abliteracion (proyeccion de la direccion de rechazo) para reducir negativas ante consultas benignas pero sensibles, y se distribuye bajo licencia Apache 2.0. Segun la model card, es la primera cuantizacion en formato MLX de un modelo Qwen3-VL abliterado.

El repo ocupa 19.6 GB y el autor indica un peso en disco de aproximadamente 17 GB. La cuantizacion es afin de 4 bits con tamano de grupo 64, en safetensors MLX. El modelo esta orientado a inferencia on-device en macOS con `mlx-vlm` y `mlx-lm`, sin dependencia de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer denso multimodal, image-text-to-text) |
| Parametros totales | 32 B (segun nombre del modelo y model card; recuento no verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262 K tokens (256 K nativos) |
| Tipos de cuantizacion | 4-bit affine, group size 64 (MLX) |
| Idiomas soportados | en (segun metadatos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors MLX (mlx-4bit) |
| Modalidades | texto + imagen -> texto |
| Libreria | mlx (mlx-vlm 0.4.4 para la conversion) |
| Modelo base | huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated |
| Tamano del repo | 19.6 GB (~17 GB en disco segun el autor) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL en su variante Instruct de 32 B parametros, una arquitectura transformer densa multimodal que procesa entradas de texto e imagen. La model card indica que Qwen3-VL sustituyo T-RoPE por marcas de tiempo textuales explicitas, lo que permite el procesamiento de video mediante ingestion fotograma a fotograma. La ventana de contexto es de 256 K tokens nativos, extendida a 262 K en esta ficha.

Sobre el modelo base, huihui-ai aplico abliteracion, una tecnica de proyeccion de la direccion de rechazo basada en Arditi et al. (2024, arXiv:2406.11717). La abliteracion suprime la direccion interna que provoca que el modelo rechace consultas, sin que ello constituya una mejora general de capacidades. Posteriormente, divinetribe realizo la conversion a MLX 4-bit con `mlx-vlm` 0.4.4. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto e inferencia multimodal imagen-texto: preguntas y respuestas visuales sobre una o varias imagenes.
- Razonamiento multi-imagen: comparacion de diagramas, resumen de capturas de pantalla multiples.
- Comprension de video mediante ingestion por fotogramas con marcas de tiempo textuales.
- OCR y extraccion de texto de documentos e imagenes.
- Conversacion multiturno con contexto de hasta 262 K tokens.
- Ejecucion local sin API ni telemetria, con servidor compatible con la API de OpenAI (`mlx_vlm.server`).
- Modo "uncensored": la abliteracion reduce los rechazos ante consultas benignas pero sensibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: los metadatos solo declaran ingles (`en`); no se confirma soporte de otros idiomas.
- Capacidades de audio: no disponible.

## Casos de uso

- Preguntas y respuestas visuales on-device: el modelo procesa una imagen y responde en local en un Mac de 32 GB o superior, evitando el envio de imagenes a servicios en la nube.
- Revision de documentos sensibles (NDA, historiales medicos, deposiciones selladas): el procesamiento local y la ausencia de telemetria permiten analizar documentos confidenciales sin exponer su contenido a terceros.
- OCR de documentos no convencionales: la abliteracion reduce los rechazos ante documentos con contenido atipico, util en flujos de digitalizacion y moderacion de contenido.
- Analisis multi-imagen: comparacion de dos diagramas o resumen de un conjunto de capturas de pantalla, aprovechando la ventana de 262 K tokens.
- Comprension de video por fotogramas: ingestion de fotogramas con marcas de tiempo textuales para describir o resumir secuencias.
- Investigacion de seguridad y pruebas de moderacion: el modelo puede usarse para generar y evaluar contenido que los modelos con filtros estandar rechazarian, dentro de un entorno controlado.
- Integracion en pipelines locales con API compatible con OpenAI: el servidor `mlx_vlm.server` expone `/v1/chat/completions` en `localhost:8080`, lo que permite conectar herramientas existentes sin cambios de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 17 GB en disco segun el autor; el modelo "quiere un Mac de 32 GB" y funciona con fluidez en 64 GB o mas.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o superior (Mac de 32 GB como minimo, 64 GB+ para mayor comodidad).
- Compatibilidad con GPU consumer NVIDIA: no disponible; el formato es MLX, especifico de Apple Silicon.
- Opciones de despliegue: `mlx-vlm` (Python), CLI `python -m mlx_vlm.generate`, servidor local `python -m mlx_vlm.server` con API compatible con OpenAI. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Modalidad | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx (este) | texto + imagen | 32 B | 262 K | MLX 4-bit | Apache 2.0 | Abliterado, on-device Apple Silicon |
| huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated | texto + imagen | 32 B | 256 K (nativo) | BF16 | Apache 2.0 | Modelo base abliterado, sin cuantizar |
| Cuantizaciones MLX de Qwen3-VL no abliteradas (lmstudio-community, mlx-community) | texto + imagen | 32 B | 256 K | MLX 3-8 bit | Apache 2.0 | Sin abliteracion |
| Llama-3.3-70B-Instruct-abliterated-8bit-mlx (divinetribe) | texto | 70 B | no disponible | MLX 8-bit | no disponible | Solo texto, ~75 GB, 96 GB+ Macs |
| gemma-4-31b-it-abliterated-4bit-mlx (divinetribe) | texto | 31 B | no disponible | MLX 4-bit | no disponible | Solo texto, ~17 GB, 32 GB+ Macs |

## Limitaciones y advertencias

- La abliteracion suprime la direccion de rechazo; no es una mejora de capacidades y puede aumentar la probabilidad de generar contenido inapropiado o danino. El uso responsable recae en el usuario.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas para esta cuantizacion; la cuantizacion a 4 bits puede degradar ligeramente la precision respecto al modelo BF16.
- Idiomas: los metadatos solo declaran ingles; no se confirma el rendimiento en castellano u otros idiomas.
- Licencia Apache 2.0 heredada del Qwen3-VL-32B-Instruct original; el uso comercial esta permitido con las obligaciones de la licencia.
- Formato MLX exclusivo de Apple Silicon: no es ejecutable en GPUs NVIDIA ni en entornos Linux/x86 sin conversion.
- El recuento de parametros de 32 B no esta verificado por Hugging Face; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La model card incluye enlaces y afirmaciones promocionales del autor (estadisticas de descargas, repositorios de GitHub) que no constituyen documentacion tecnica verificable.
- Contexto de 262 K tokens: el consumo de memoria crece con el contexto; en Macs de 32 GB el margen disponible sera limitado con contextos muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated
- Organizacion Qwen: https://huggingface.co/Qwen
- Organizacion huihui-ai: https://huggingface.co/huihui-ai
- Organizacion divinetribe: https://huggingface.co/divinetribe
- Paper de abliteracion (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Repositorio del autor (claude-code-local): https://github.com/nicedreamzapp/claude-code-local
- Perfil de GitHub del autor: https://github.com/nicedreamzapp
- AirGap AI: https://nicedreamzwholesale.com/airgap/
