# BuboAI/qwen3.5-4b-vision-coreml

## Resumen

BuboAI/qwen3.5-4b-vision-coreml es una conversion a CoreML del modelo multimodal Qwen/Qwen3.5-4B, optimizada especificamente para ejecutarse en la Apple Neural Engine (ANE) de dispositivos iOS (iPhone con 8 GB o mas de RAM) y macOS. La desarrolla BuboAI y su proposito es permitir inferencia de un modelo vision-lenguaje de 4.000 millones de parametros completamente en local, sin conexion a servidores, aprovechando el acelerador neuronal de Apple. Es relevante porque demuestra que un VLM de este tamano puede desplegarse en hardware de consumo con un bundle de solo 3,86 GB y soporte de contexto de hasta 8192 tokens.

La arquitectura subyacente es hibrida: combina 24 capas de atencion lineal Gated DeltaNet con 8 capas de atencion completa GQA, mas un codificador visual ViT perezoso de 384x384 que produce 144 tokens visuales. La conversion emplea cuantizacion mixta calibrada INT4/INT6 con paletizacion kmeans1d y embeddings INT8, y esta disenada como un bundle multifuncion con pesos compartidos entre tres tamanos de contexto (2048, 4096 y 8192), con solo 7 MB de sobrecoste frente a una version de contexto unico de 2K.

El modelo es "stateless": no usa operaciones MLState, sino tensores explicitos de KV cache y de estado de convolucion/SSM, lo que permite ejecucion fiable en segundo plano y con la pantalla bloqueada en la ANE. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas Gated DeltaNet (atencion lineal) + 8 capas Full GQA + codificador visual ViT 384x384 |
| Parametros totales | 4B (modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2048, 4096 (por defecto) y 8192 tokens, con pesos compartidos entre los tres |
| Tipos de cuantizacion | Mixta INT4/INT6 con paletizacion kmeans1d (group_size=32), lm_head INT6 en 4 slices, embeddings INT8, vision encoder INT6 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML `.mlmodelc` (bundles multifuncion precompilados), embeddings en `.bin` INT8, tokenizer y chat template en `hf_model/` |
| Tamano total | 3,86 GB (3.858.100.000 bytes) |
| Vocabulario | 248.320 tokens |
| Tokens visuales | 144 (por imagen) |
| Estado | Stateless (0 operaciones MLState) |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido que intercala 24 capas de atencion lineal Gated DeltaNet con 8 capas de atencion completa con GQA (Grouped Query Attention). Esta combinacion reduce el coste computacional y de memoria del contexto largo manteniendo la capacidad de atencion global en puntos clave. El codificador visual es un ViT de 384x384 que se ejecuta de forma perezosa y genera 144 embeddings visuales suaves que se inyectan en el flujo de texto.

La conversion a CoreML fragmenta el modelo en 8 chunks balanceados de 4 capas cada uno (3 Gated DeltaNet + 1 Full GQA, entre 224 y 337 MB por chunk) para minimizar el pico de memoria del compilador ANE y acelerar la primera compilacion en iOS. El bundle es multifuncion: cada chunk incluye variantes `decode_<ctx>` con T=1 y `prefill_<ctx>` con T=8 para cada uno de los tres contextos. El LM head se divide en 4 slices INT6 sobre el vocabulario de 248.320 tokens. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO en el modelo base; esos datos corresponden a Qwen/Qwen3.5-4B y no se detallan en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa imagenes y texto conjuntamente mediante el pipeline image-text-to-text.
- Comprension de imagenes: el codificador ViT de 384x384 extrae 144 tokens visuales por imagen.
- Contexto largo: soporta ventanas de 2048, 4096 y 8192 tokens con pesos compartidos.
- Inferencia local en dispositivo: disenado para ejecucion en ANE de iPhone (8 GB+) y macOS, sin conexion de red.
- Ejecucion en segundo plano: al ser stateless (sin MLState), permite inferencia fiable con la pantalla bloqueada o en background.
- Multilingue: no se especifican los idiomas soportados; hereda los del modelo base Qwen3.5-4B, pero no se detallan.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente visual offline en iPhone: el modelo puede describir, analizar y responder preguntas sobre fotos capturadas por el usuario sin enviar imagenes a la nube, gracias al codificador ViT integrado y a la ejecucion en ANE.
- Accesibilidad en dispositivo: lectura de documentos, etiquetas o senales en tiempo real para personas con discapacidad visual, usando la ventana de 4096 tokens para mantener contexto de la conversacion.
- Analisis de capturas de pantalla en apps iOS: integracion en una app que procese screenshots y responda preguntas sobre su contenido, con inferencia local que preserva la privacidad.
- Procesamiento de documentos largos en macOS: con contexto de 8192 tokens, el modelo puede resumir o extraer informacion de documentos escaneados y texto asociado en un Mac con Apple Silicon.
- Transcripcion visual de diagramas y graficos: extraccion de informacion estructurada de figuras tecnicas o tablas en imagenes, util en apps de productividad.
- Modo background y lockscreen: tareas de vision por lotes (por ejemplo, indexar fotos de la galeria) que se ejecutan con la pantalla apagada gracias a la ausencia de MLState.
- Prototipado de agentes multimodales en local: base para experimentar con pipelines vision-lenguaje en hardware Apple sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el bundle ocupa 3,86 GB en disco; se requiere un dispositivo con al menos 8 GB de RAM unificada (iPhone 8 GB+ o Mac con Apple Silicon).
- GPU/accelerador: Apple Neural Engine (ANE) obligatorio para el rendimiento previsto; tambien puede ejecutarse en CPU/GPU de Apple Silicon como fallback, aunque no se detalla.
- Cabe en consumer hardware: si, en iPhone con 8 GB o mas y en Mac con chip M-series.
- Despliegue: CoreML con bundles `.mlmodelc` precompilados; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables al formato CoreML).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Memoria de compilacion: los 8 chunks de 224-337 MB reducen el pico de memoria del compilador ANE y aceleran la primera compilacion en iOS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BuboAI/qwen3.5-4b-vision-coreml | 4B | 2048/4096/8192 | CoreML (ANE) | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | safetensors (presumible) | Apache 2.0 | Hugging Face |
| Otros VLM CoreML para ANE | no disponible | no disponible | CoreML | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo recien publicado: 0 descargas y 0 likes en el momento de la ficha; no hay validacion comunitaria ni reportes de calidad.
- Idiomas no declarados: se desconoce que lenguas cubre con garantias; hereda las del modelo base pero no se documenta.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad visual.
- Contexto limitado a 8192 tokens como maximo; no admite ventanas mayores.
- Dependencia de hardware Apple: el formato CoreML/ANE no es portable a GPU NVIDIA ni a otros aceleradores.
- Requiere 8 GB+ de RAM; en iPhones con menos memoria no es viable.
- Sin datos de benchmarks, tool calling ni modo thinking documentados; no recomendable para produccion sin evaluacion previa.
- Licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia y condiciones del modelo base Qwen3.5-4B.
- El repo ocupa 8,8 GB, mientras que el bundle compilado son 3,86 GB; conviene revisar que artefactos se descargan.

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/qwen3.5-4b-vision-coreml
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
