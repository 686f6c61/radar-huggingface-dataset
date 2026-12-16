# Fernanda24/DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE es un paquete de inferencia precompilado y firmado por el usuario Fernanda24 (namespace `Fernanda24`, identidad de publicador `neolithic_5452_v2`) para el checkpoint base `deepseek-ai/DeepSeek-V4.1-Flash-1214`. No es un modelo entrenado desde cero, sino un artefacto de despliegue "Hyperflare" (`flare`) que incluye pesos cuantizados en MXFP4/CSF, kernels CUDA compilados para SM120 (`gb202`), grafos de ejecución capturados y activos de tokenizador, todo ello empaquetado para servir el modelo en un nodo con 4 GPUs NVIDIA RTX PRO 6000 Blackwell de 96 GB.

El paquete está orientado a un modo de servicio concreto: dual-catalog DP4-EP4 con `C1024` (1.024 slots de petición en flota, 256 por rango), decodificación especulativa dividida `W6/D5` con MTP y máscaras de gramática empaquetadas, y soporte multimodal texto+visión con hasta 1.024 tokens de imagen. La longitud de contexto declarada es de 1.048.576 tokens por petición, lo que lo sitúa en la categoría de modelos de contexto ultra-largo.

Su relevancia es acotada pero técnica: documenta un pipeline reproducible de exportación y servicio para un modelo de la familia DeepSeek V4.1 en hardware Blackwell, con digests firmados y presupuestos de memoria KV explícitos. Sin embargo, el repositorio tiene 0 descargas y 1 like, depende de una rama no upstream de `flare` y sus ficheros no son cargables por runtimes estándar, lo que limita seriamente su adopción fuera del entorno previsto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el modelo base pertenece a la familia DeepSeek V4.1 y el paquete declara soporte de MTP (multi-token prediction) para decodificación especulativa |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens por petición |
| Tipos de cuantizacion | MXFP4 / CSF (pesos preparados y convertidos desde el checkpoint base) |
| Idiomas soportados | No disponible |
| Licencia | `other` (denominada `mixed-mit-apache-bsd-nvidia-cuda`, con enlace a NOTICE); el checkpoint base se declara MIT |
| Formato de pesos | Safetensors (48 shards en el base; en este paquete, ficheros firmados con `weights/engram-{0,1}-weights.safetensors` de ~98,31 GB cada uno) |
| Tamano del repositorio | 538,67 GB (501,68 GiB), 185 ficheros firmados |
| Modelo base | `deepseek-ai/DeepSeek-V4.1-Flash-1214` @ revisión `1589ebaad349c28fa53ee02584ff0b48c1728522` |
| Hardware objetivo | 4× NVIDIA RTX PRO 6000 Blackwell 96 GB (SM120 / `gb202`), Linux x86-64, un solo host |
| Pipeline | `image-text-to-text` |
| Runtime requerido | Hyperflare (`flare`), rama `dp4-ep4-c1024-1214-20261214` (commit `a34304676cb6fe35fc73ed80abbf1309ca85bb0c`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del checkpoint base (número de capas, dimensiones, tipo de atención o composición del dataset de entrenamiento) más allá de lo que declara el paquete de despliegue. El artefacto sí documenta los componentes de inferencia: pesos MXFP4/CSF convertidos desde el checkpoint, tablas Engram deduplicadas en host (~188,8 GiB), 38.660 kernels CUDA compilados para SM120 repartidos en 4 rangos (9.665 funciones en 6.012 módulos por rango) y 212 grafos de ejecución capturados por rango (147 Wide + 65 Narrow, con visión habilitada).

Las innovaciones técnicas destacadas por el autor son de carácter de sistema más que de modelado: servicio dual-catalog DP4-EP4 con 1.024 slots de flota, especulación dividida `W6/D5` con `--mtp-draft-tokens 5`, capacidad especulativa de 1.536 tokens y presupuesto de grafo de 64, máscaras de gramática empaquetadas (`packed_grammar_width = 6`), páginas KV intercaladas de 128 tokens (slab contiguo de 113.920 B), prefill empaquetado ancho (`b8-w256`, `b4-w512`, `b2-w1024`) y filas dedicadas de transferencia de snapshot de host (32 por GPU, 16.384 slots de flota). También se menciona paridad de tokens de control de grounding del asistente (`1214`, IDs 129271..=129278) y un presupuesto de RAM de snapshot de host posterior a Engram elevado al 50 % con suelo de 16 GiB de margen.

## Capacidades

- Generación de texto multimodal: pipeline `image-text-to-text`, con visión habilitada en los grafos capturados.
- Procesamiento de imágenes con un rango declarado `vision576..9216` y hasta 1.024 tokens de imagen por imagen.
- Contexto ultra-largo de 1.048.576 tokens por petición, adecuado para documentos extensos y conversaciones multi-turno largas.
- Decodificación especulativa con MTP (multi-token prediction) y presupuesto de 1.536 tokens especulativos.
- Enmascarado gramatical empaquetado, útil para salidas estructuradas y restricciones de formato.
- Tokens de control de grounding del asistente (paridad `1214`, IDs 129271..=129278) para referencias y anotaciones.
- No se declara soporte explícito de tool calling, function calling ni de modo de razonamiento en la información disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Análisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede ingerir contratos, expedientes o bases de conocimiento completas en una sola petición sin troceado, siempre que se despliegue en el hardware Blackwell previsto.
- Procesamiento de documentos escaneados con visión: el pipeline `image-text-to-text` y el rango `vision576..9216` permiten extraer información de páginas e imágenes junto con texto en la misma petición.
- Salidas estructuradas con gramáticas: el enmascarado gramatical empaquetado (`packed_grammar_width = 6`) facilita generar JSON u otros formatos restringidos sin post-procesado agresivo.
- Servicio de alta concurrencia en un nodo: el modo dual-catalog DP4-EP4 con 1.024 slots de flota (256 por rango) está pensado para servir muchas peticiones simultáneas en 4 GPUs, con 56.344.576 tokens de capacidad KV en flota.
- Evaluación de infraestructura de inferencia: el paquete sirve como referencia reproducible (digests firmados, runbook, rama de `flare` fijada) para validar despliegues SM120 en entornos de investigación.
- Investigación sobre decodificación especulativa: la configuración `W6/D5` con MTP y presupuestos explícitos permite estudiar el equilibrio entre aceptación de borradores y latencia en modelos de contexto largo.
- Prototipado multimodal interno: al incluir visión y contexto largo, es apto para pruebas de concepto de asistentes sobre documentación técnica con figuras, aunque sujeto a las restricciones de licencia y runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: el paquete está dimensionado para 4× NVIDIA RTX PRO 6000 Blackwell de 96 GB (GDDR7, SM120 / `gb202`). Se declaran 81,95 GiB cargados por GPU y un presupuesto KV de 12,50 GiB por GPU (50,0 GiB en flota).
- Capacidad KV: 110.048 páginas KV por GPU (14.086.144 tokens por GPU; 440.192 páginas y 56.344.576 tokens en flota), con 128 tokens por página y slabs contiguos de 113.920 B.
- Memoria de host: tablas Engram deduplicadas de ~188,8 GiB, más presupuesto de snapshot de host elevado al 50 % con suelo de 16 GiB de margen.
- GPU recomendadas: exclusivamente el hardware objetivo declarado (RTX PRO 6000 Blackwell 96 GB, SM120). No se documenta compatibilidad con A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPUs de consumo; el tamaño del repositorio (538,67 GB) y los requisitos de 4× 96 GB lo descartan.
- Despliegue: requiere Hyperflare (`flare`) compilado desde la rama `fernandaspets/hyperflare-inference@dp4-ep4-c1024-1214-20261214` (commit `a34304676cb6fe35fc73ed80abbf1309ca85bb0c`). No es cargable por vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE (este) | No disponible | 1.048.576 | `other` (mixed-mit-apache-bsd-nvidia-cuda) | 0 descargas, 1 like; runtime propietario `flare` | Paquete de despliegue SM120 para 4× RTX PRO 6000 |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | MIT | Checkpoint oficial en Hugging Face (48 shards, 510,31 GB) | Modelo base sin cuantizar ni empaquetar |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Dependencia crítica de runtime: los ficheros solo se cargan con Hyperflare (`flare`) y con una rama concreta no upstream; cualquier otra herramienta fallará.
- Hardware cerrado: solo está validado para 4× RTX PRO 6000 Blackwell 96 GB en un único host Linux x86-64; no hay soporte documentado para otras GPUs.
- Licencia mixta (`mixed-mit-apache-bsd-nvidia-cuda`) con fichero NOTICE: es necesario revisar los términos antes de cualquier uso comercial, ya que la etiqueta `other` no garantiza permisos claros.
- Repositorio sin tracción: 0 descargas y 1 like, creado y actualizado en diciembre de 2026, sin evidencia de uso en producción ni de revisión comunitaria.
- Ausencia de benchmarks: no hay datos publicados de MMLU, HumanEval, GSM8K ni similares, por lo que el rendimiento real no está verificado.
- Idiomas no declarados: no se especifica qué lenguas soporta el modelo, lo que impide garantizar calidad multilingüe.
- Riesgo de alucinación: no evaluado; al tratarse de un modelo de contexto muy largo, la recuperación precisa en ventanas de un millón de tokens requiere validación propia.
- Tamaño y coste: 538,67 GB de artefactos más ~188,8 GiB de tablas Engram en host implican requisitos de almacenamiento y RAM considerables.
- Trazabilidad: los resultados dependen de digests firmados y de una cadena de commits concreta; cualquier desviación invalida la reproducibilidad declarada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Fernanda24/DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Fichero NOTICE de licencia: https://huggingface.co/Fernanda24/DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE/blob/main/NOTICE
- Rama de inferencia Hyperflare: https://github.com/fernandaspets/hyperflare-inference/tree/dp4-ep4-c1024-1214-20261214
- Runbook de exportación y benchmark: https://github.com/fernandaspets/hyperflare-recipes/blob/dp4-ep4-c1024-1214-20261214/docs/dp4-ep4-c1024-1214-runbook-20261214.md
