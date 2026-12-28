# hletrd/Qwen3.8-27B-Uncensored-MLX-8bit

## Resumen

Qwen3.8-27B-Uncensored-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo Qwen/Qwen3.8-27B, publicada por el usuario hletrd el 26 de noviembre de 2026. Se trata de un modelo denso de 27.000 millones de parametros, multimodal nativo (lenguaje e imagen/video), al que se le ha aplicado una tecnica de proyeccion sin entrenamiento (abliteration) para eliminar los rechazos del modelo de lenguaje. El codificador de vision se mantiene sin cambios y en BF16.

La relevancia de esta ficha reside en dos factores: por un lado, ofrece una variante sin censura del Qwen3.8-27B con el mismo rendimiento que el modelo original en los benchmarks evaluados; por otro, el formato MLX en 8 bits reduce el peso a 29,5 GB en 7 archivos, lo que permite ejecutarlo en Macs con Apple Silicon y al menos 48 GB de memoria unificada mediante `mlx-vlm`.

La cuantizacion mantiene una divergencia KL media de 0,0012 frente al modelo BF16 sin censura y una tasa de coincidencia top-1 del 98,73%, metricas que indican una perdida de calidad muy baja frente a la cuantizacion 4-bit alternativa del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con encoder de vision; disposicion hibrida Gated DeltaNet (atencion lineal) + Gated Attention, 64 capas, MTP (Multi-Token Prediction) |
| Parametros totales | 27B (dato del modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | 8-bit MLX (esta ficha); existe variante 4-bit MLX de 17,74 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 archivos, 29,50 GB; vision encoder en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un modelo de lenguaje causal con encoder de vision, dimension oculta de 5120, 64 capas y disposicion interna 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)). El bloque Gated DeltaNet usa atencion lineal con 48 cabezas para V y 16 para QK, dimension de cabeza 128; el bloque Gated Attention usa 24 cabezas para Q y 4 para KV, dimension de cabeza 256 y RoPE de dimension 64. La FFN tiene dimension intermedia de 17.408 y el vocabulario esta acolchado a 248.320 tokens. Se entrena con prediccion multi-token (MTP) en varios pasos.

Sobre el modelo base, hletrd aplica una eliminacion de rechazos mediante proyeccion sin entrenamiento (abliteration) solo al modelo de lenguaje; el encoder de vision permanece inalterado en BF16. Segun la model card, este es un reconstruido de una pasada nueva de eliminacion de rechazos que se mantiene mas cerca del modelo original. La cuantizacion a 8 bits se evalua en PyTorch sobre NVIDIA H200 frente al BF16 sin censura: divergencia KL de 0,0010 en WikiText-2, 0,0017 en chat y 0,0010 en held-out, con un promedio de 0,0012 y un 98,73% de coincidencia top-1.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento controlable: `reasoning_effort` ajusta la profundidad y `preserve_thinking` retiene el contexto de razonamiento en mensajes historicos.
- Comprension nativa de imagenes y videos, desde diagramas STEM y documentos hasta videos de una hora.
- Tareas de codigo, trabajo profesional, investigacion y tareas agenticas de horizonte largo.
- Ejecucion autonoma de agentes con planificacion y manejo de retroalimentacion del entorno para completar tareas end-to-end.
- Compatibilidad con harnesses y herramientas de desarrollo populares.
- Razonamiento multi-paso habilitado por el modo thinking activado por defecto (se puede desactivar por peticion).
- Multilingue: no hay detalle de los idiomas soportados en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto nativo (extensible a 1M), el modelo puede gestionar conversaciones multi-turno y acumular historial extenso sin truncar.
- Analisis de documentos tecnicos y diagramas: la comprension de vision integrada permite procesar diagramas STEM, documentos e imagenes directamente, sin un pipeline OCR externo.
- Generacion de codigo en produccion: el modelo puede usarse con `reasoning_effort` ajustable para tareas de codigo complejas, y su compatibilidad con harnesses permite integrarlo en entornos de desarrollo existentes.
- Procesamiento de video de larga duracion: capacidades nativas de video hasta una hora encajan en tareas de resumen de reuniones o analisis de contenido grabado.
- Investigacion academica sin restricciones de rechazo: al haberse eliminado la censura del LM, resulta adecuado para analisis de textos sensibles o educativos donde otros modelos rechazan consultas legitimas.
- Despliegue local en Mac de Apple Silicon: el formato MLX 8-bit y el requisito de 48 GB de memoria unificada permiten ejecutar un modelo de 27B sin servidores GPU en un portatil o escritorio Apple Silicon.
- Agentes autonomos de horizonte largo: la arquitectura MTP y el entrenamiento para planificacion y retroalimentacion del entorno lo orientan a flujos multi-paso completados de principio a fin.

## Benchmarks y rendimiento

Evaluados en BF16 antes de la cuantizacion, con modo thinking desactivado:

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Qwen3.8-27B original | 82,63% | 96,82% | 72,78% | 76,07% | 80,41% |
| Qwen3.8-27B sin censura (BF16) | 82,92% | 96,66% | 72,44% | 78,13% | 82,62% |

Metricas de cuantizacion (PyTorch, NVIDIA H200, ventanas de 512 tokens, frente al BF16 sin censura):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 medio |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 29,50 GB | 0,0010 | 0,0017 | 0,0010 | 0,0012 | 98,73% |
| MLX 4-bit | 17,74 GB | 0,0202 | 0,0218 | 0,0350 | 0,0256 | 93,35% |

## Requisitos de hardware

- El autor recomienda un Mac con Apple Silicon y al menos 48 GB de memoria unificada para los 29,5 GB de pesos.
- VRAM estimada: al no estar disponible el dato exacto en la informacion proporcionada, el peso en disco (29,5 GB) indica que la carga en memoria ronda esa cifra mas el overhead de ejecucion.
- GPU recomendadas: Apple Silicon con 48 GB o mas de memoria unificada; la evaluacion de calidad se hizo en NVIDIA H200 en PyTorch, aunque el formato de esta ficha es MLX.
- Cabe en GPU de consumo: si, en los modelos Apple Silicon con 48 GB o mas de memoria unificada; no hay datos de ejecucion en GPUs discretas de consumo para el formato MLX.
- Opciones de despliegue: `mlx-vlm>=0.8.6` via `python -m mlx_vlm.generate`. El modelo base Qwen3.8-27B es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-MLX-8bit | 27B denso | 262.144 (hasta 1M) | Apache-2.0 | MLX 8-bit, 29,5 GB | Sin censura, multimodal |
| Qwen3.8-27B-Uncensored-MLX-4bit | 27B denso | 262.144 (hasta 1M) | Apache-2.0 | MLX 4-bit, 17,74 GB | Misma base, menor tamano y KL medio de 0,0256 |
| Qwen3.8-27B (original) | 27B denso | 262.144 (hasta 1M) | Apache-2.0 | BF16 (Transformers, vLLM, SGLang) | Modelo base sin abliteration |
| Qwen3.8-27B-Uncensored (BF16) | 27B denso | 262.144 (hasta 1M) | Apache-2.0 | BF16 | Referencia completa sin cuantizar del mismo autor |

## Limitaciones y advertencias

- La eliminacion de rechazos (abliteration) implica que el modelo puede generar contenido sensible sin filtros; debe usarse con politicas de contenido y supervision adecuadas.
- Riesgo de alucinacion presente como en cualquier LLM de 27B; los benchmarks no miden este aspecto.
- Los datos de rendimiento se midieron en BF16, no sobre la version MLX 8-bit; la equivalencia se estima por la divergencia KL (0,0012 medio), no por evaluacion directa de benchmarks de la cuantizacion.
- La cuantizacion 4-bit del mismo autor degrada significativamente las metricas (KL medio 0,0256 frente a 0,0012), por lo que el 8-bit es la opcion mas fiel.
- La lista de idiomas soportados no esta disponible en la informacion proporcionada.
- El modelo esta optimizado para MLX en Apple Silicon; no es directamente desplegable en vLLM/SGLang sin recuantizar desde el BF16.
- Los resultados de benchmarks del modelo base se midieron con thinking desactivado; el modo por defecto esta activo, lo que cambia el comportamiento y el consumo de tokens.
- El autor indica que el conteo de parametros del repositorio no esta verificado; el dato de 27B proviene del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Version BF16 sin censura: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored
- Version MLX 4-bit: https://hletrd/Qwen3.8-27B-Uncensored-MLX-4bit (enlace extraido de la model card)
- Pagina de Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
- Archivos incluidos en el repo: BENCHMARKS.md, accuracy-by-size.csv y MANIFEST (disponibles en la raiz del repositorio de Hugging Face)
