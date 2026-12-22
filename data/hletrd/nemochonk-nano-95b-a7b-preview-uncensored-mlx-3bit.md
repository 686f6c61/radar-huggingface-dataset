# hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit es una cuantizacion en 3 bits para MLX (Apple Silicon) del modelo Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored, a su vez una version "abliterated" (sin mecanismos de rechazo) de mistralai/NemoChonk-Nano-95B-A7B-Preview, el modelo Mistral 5 Nano Preview desarrollado conjuntamente por Mistral AI y NVIDIA en el marco de la Nemotron Coalition. Se trata de un modelo de mezcla de expertos (MoE) con 95.2B parametros totales y 6.7B activos, con ventana de contexto de 1M tokens y soporte multimodal de entrada (texto e imagen) con salida de texto.

La relevancia de esta ficha concreta radica en que ofrece una ruta de ejecucion en hardware Apple Silicon mediante MLX con pesos cuantizados a 3 bits (3.85 bits por peso de media, con los pesos de vision mantenidos en BF16), reduciendo el repositorio a 48.16 GB. El autor incluye un cargador Metal independiente (`mlx_mistral_large5.py`) porque el soporte upstream de `mlx-lm` para la arquitectura `mistral_large5` aun no esta disponible. El modelo conserva el tokenizador Tekken (n4-v6, ~262k de vocabulario) y la licencia Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, familia `mistral_large5` |
| Parametros totales | 95.2B (modelo base); recuento sin verificar en el repo |
| Parametros activos | 6.7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 3-bit MLX (3.85 bpw medio, 3-bit + 8-bit; pesos de vision en BF16) |
| Idiomas soportados | Aproximadamente 50 (segun model card del base); lista concreta no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | safetensors (MLX), tokenizador `tekken.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 95.2B parametros totales y 6.7B activos por token, lo que reduce el coste de inferencia a alta concurrencia. Emplea el tokenizador n4-v6 de Mistral (~262k tokens de vocabulario) y una ventana de contexto de 1M tokens. La version original de Mistral 5 Nano Preview fue preentrenada conjuntamente por Mistral AI y NVIDIA a traves de la Nemotron Coalition; no se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Sobre esa base, Xylolabs aplico un proceso de "abliteration" en dos pasadas para eliminar los mecanismos de rechazo (refusal), y posteriormente hletrd genero esta cuantizacion MLX de 3 bits. La cuantizacion preserva los pesos de vision en BF16 para no degradar la parte multimodal. El autor reporta una divergencia KL media de 0.07734 frente al modelo nativo sin modificar (WikiText-2, chat Mistral v15 y texto held-out, 160x512 tokens), con una tasa de acuerdo top-1 del 89.11% y 7/7 en comprobaciones de respuesta.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (low, high, max; por defecto high).
- Entrada multimodal: texto e imagen, con salida de texto.
- Generacion de codigo y matematicas (evaluado en GSM8K y MMLU).
- Seguimiento de instrucciones (IFEval).
- Ventana de contexto de 1M tokens para documentos largos y sesiones agenticas extendidas.
- Modo de razonamiento con etiquetas think, controlable mediante `reasoning_effort`.
- Capacidades multilingues en torno a 50 idiomas.
- Variante "uncensored/abliterated": sin rechazos por politica de contenido.
- Soporte de tool calling y flujos multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Copilotos de chat de alto volumen: con solo 6.7B parametros activos por token, el coste de inferencia por peticion es bajo, adecuado para servicios con muchas consultas concurrentes.
- Procesamiento de documentos largos: la ventana de 1M tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o bases de codigo completas sin trocear el contexto.
- Sesiones agenticas extendidas: el contexto de 1M tokens mantiene el historial de herramientas y observaciones en tareas multi-paso largas.
- Analisis de imagenes en produccion: la entrada de imagen (pesos de vision en BF16) permite clasificar, describir o extraer datos de capturas, documentos escaneados o fotografias.
- Generacion de codigo asistida: el modelo obtiene 92.65% en GSM8K y 81.61% en MMLU en la variante uncensored, util para autocompletado, revision y generacion de tests en pipelines de CI/CD.
- Traduccion y localizacion multilingue: con ~50 idiomas soportados, sirve para traducir documentacion tecnica o contenido de producto.
- Ejecucion local en Apple Silicon: la cuantizacion MLX 3-bit (48.16 GB) permite correr el modelo en Macs con memoria unificada amplia para investigacion y prototipado sin GPU dedicada.
- Investigacion sobre seguridad y alineacion: la variante abliterated permite estudiar el comportamiento del modelo sin filtros de rechazo en entornos controlados.

## Benchmarks y rendimiento

Calidad de la cuantizacion MLX-3bit frente al modelo nativo sin modificar (incluye el desplazamiento por abliteration):

| Variante | Tamano | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-3bit (3-bit + 8-bit) | 48.16 GB | 3.85 | 0.07734 | 0.07160 | 0.06119 | 0.09922 | 89.11% | 7/7 |

Comparativa de capacidad base frente a uncensored (GGUF MXFP4_MOE con llama.cpp, decodificacion greedy, `reasoning_effort="low"`, etiquetas think cerradas, `max_length=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83.43% | 81.61% | -1.82 pp |
| GSM8K (5-shot) | Strict / Flex | 93.86% / 91.51% | 92.65% / 81.73% | -1.21 / -9.78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72.78% | 72.10% | -0.68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83.92% | 83.78% | -0.14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72.64% / 79.26% | 71.72% / 79.38% | -0.92 / +0.12 pp |

## Requisitos de hardware

- VRAM/memoria: el repositorio MLX-3bit ocupa 48.16 GB, por lo que se necesita memoria unificada de al menos ~56-64 GB en Apple Silicon para cargar los pesos con margen para KV cache y activaciones.
- Hardware objetivo de esta cuantizacion: Macs con Apple Silicon (Metal), mediante el cargador `mlx_mistral_large5.py` incluido en el repo.
- Hardware del modelo base (segun model card): 1x H100 o 1x H200 en FP8; precision nativa MXFP4.
- Despliegue en GPU: el base esta pensado para una sola H100/H200; esta variante concreta es MLX y no esta orientada a CUDA.
- Opciones de despliegue: MLX (`mlx`, `mistral-common`, `huggingface-hub`) para Apple Silicon; para el base existen variantes GGUF MXFP4_MOE ejecutables con llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Hardware |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit | 95.2B | 6.7B | 1M | Mistral 5 Ecosystem Open-Weight | Apple Silicon (48.16 GB) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95.2B | 6.7B | 1M | Mistral 5 Ecosystem Open-Weight | 1x H100/H200 (FP8) |
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored | 95.2B | 6.7B | 1M | Mistral 5 Ecosystem Open-Weight | GPU (GGUF MXFP4_MOE) |

No se dispone de datos de rendimiento de modelos alternativos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos de politica, lo que implica que el modelo puede generar contenido sensible o inapropiado; no es apto para productos orientados al publico sin filtros adicionales.
- La cuantizacion a 3 bits introduce degradacion medible: KL medio de 0.07734 y 89.11% de acuerdo top-1 frente al nativo.
- El proceso de abliteration degrada capacidades: -1.82 pp en MMLU, -9.78 pp en GSM8K flex y -0.92 pp en IFEval prompt strict.
- El soporte de `mlx-lm` para `mistral_large5` no esta disponible; se depende del cargador incluido en el repo, lo que anade mantenimiento y riesgo de incompatibilidad.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones de uso comercial que deben revisarse antes de produccion.
- No esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana (segun model card del base).
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La lista concreta de idiomas soportados no esta disponible; solo se indica "aproximadamente 50".
- El recuento de parametros del repo figura como no verificado.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit
- Modelo base (Xylolabs): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo original (Mistral AI): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit/blob/main/BENCHMARKS.md
- Perfil de Mistral AI en Hugging Face: https://huggingface.co/mistralai
