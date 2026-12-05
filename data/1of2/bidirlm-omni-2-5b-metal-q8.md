# 1of2/bidirlm-omni-2.5b-metal-q8

## Resumen

BidirLM-Omni-2.5B-Metal-Q8 es un artefacto de inferencia cuantizado del modelo de embeddings omnimodal BidirLM-Omni-2.5B-Embedding, empaquetado por el usuario 1of2 para su ejecución nativa en Macs con Apple Silicon mediante Swift, Metal 4 y MetalPerformancePrimitives (MPP). No se trata de un modelo nuevo ni de un lanzamiento oficial de BidirLM, Qwen ni Apple: es una conversión del checkpoint original a un contenedor binario propio (`BIDIRM01`) con cuantización INT8 por grupos de 32 y un diseño de memoria pensado para `mmap` de copia cero.

El modelo codifica conjuntamente texto, imágenes fijas, vídeo multifotograma, audio y prompts multimodales intercalados en un espacio vectorial compartido de 2.048 dimensiones, con normalización L2. Usa atención bidireccional y pooling de media enmascarado, lo que lo sitúa en la categoría de modelos de embeddings (feature-extraction) y no de generación de texto. El backbone tiene 2.500 millones de parámetros.

Su relevancia actual radica en que permite ejecutar búsqueda semántica y recuperación multimodal sobre hardware de consumo Apple sin GPU dedicada, con una paridad de coseno frente al oráculo PyTorch BF16/FP32 superior a 0,998 en todas las pruebas publicadas. El repositorio ocupa 2,6 GB y requiere macOS 26.2 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional multimodal (backbone de texto + torres de visión y audio) con pooling de media enmascarado |
| Parametros totales | 2,5 mil millones (backbone); pesos activos del backbone 1,40 GiB tras cuantización |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la variante CoreML hermana se documenta con 8K) |
| Tipos de cuantizacion | INT8 simétrico por grupo de 32 (`int8_g32`) en 341 tensores lineales; INT8 por fila (`int8_row`) en embeddings de tokens; FP16 en patch-embedding de visión y stems CNN de audio; FP32 en RMSNorm, LayerNorm, biases y tablas posicionales |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor binario propietario `BIDIRM01` (`.bidirmetal`), 2,39 GiB, alineado a páginas de 16.384 B para `mmap` |

## Arquitectura y entrenamiento

El modelo base es un transformer omnimodal con atención bidireccional (sin máscara causal) sobre todas las capas, diseñado para producir un único embedding de 2.048 dimensiones mediante pooling de media enmascarado sobre todos los tokens y normalización L2. Integra un backbone de texto, una torre de visión con patch-embedding y una torre de audio con stems convolucionales, de modo que texto, imagen, vídeo y audio comparten el mismo espacio vectorial. El artefacto cuantizado comprende 864 descriptores de tensores en su manifiesto, de los cuales 341 son lineales cuantizados y 518 corresponden a normas, sesgos y tablas posicionales en FP32; se omite el tensor inalcanzable `visual.deepstack_merger_list.2`.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO, ya que la información proporcionada se centra en el proceso de cuantización y empaquetado, no en el entrenamiento del modelo original. La innovación técnica destacable del artefacto es el contenedor `BIDIRM01`: un archivo único con cabecera JSON y payload de tensores alineados a 256 bytes, pensado para `MTLDevice.makeBuffer(bytesNoCopy:)`, con paginación bajo demanda de las torres de visión y audio (0 MiB paginados para cargas solo de texto) y una receta de cuantización `affine_q8_g32` con escalas FP16 por grupo.

## Capacidades

- Generación de embeddings de texto en un espacio de 2.048 dimensiones con normalización L2.
- Embeddings de imagen fija, incluidas imágenes de resolución dinámica (validado de 100×100 a 1280×736).
- Embeddings de vídeo multifotograma (clips de 4, 5 y 6 fotogramas) y recuperación texto↔vídeo.
- Embeddings de audio en clips de 0,5 s a 9,5 s, con muestreo a 16 kHz y 44,1 kHz.
- Codificación conjunta de prompts multimodales intercalados (texto, imagen, audio y vídeo en una misma entrada).
- Recuperación cruzada entre modalidades (texto↔imagen, texto↔audio, texto↔vídeo) con top-1 del 100 % en las pruebas publicadas.
- Ejecución determinista con igualdad bit a bit en repeticiones (`repeat_bit_equal = true`).
- Procesamiento por lotes empaquetado con paridad mínima de 0,999999 frente al oráculo.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de extracción de características, no un modelo generativo.

## Casos de uso

- Búsqueda semántica local en aplicaciones macOS: indexar documentos de texto y consultar por similitud coseno usando el backbone de 1,40 GiB, con paginación cero de las torres de visión y audio cuando solo se trabaja con texto.
- Búsqueda visual en fototecas: generar embeddings de imágenes de resolución variable y recuperarlas por descripción textual, aprovechando la paridad de coseno de 0,998 frente al modelo PyTorch.
- Recuperación de vídeo por consulta textual: codificar clips de pocos fotogramas y construir un índice de recuperación texto↔vídeo, adecuado para catálogos de clips cortos o resúmenes de reuniones.
- Búsqueda en archivos de audio: indexar grabaciones de entre 0,5 s y 9,5 s (notas de voz, fragmentos musicales, avisos) y recuperarlas por texto, con soporte de 16 kHz y 44,1 kHz.
- Deduplicación y clustering multimodal: calcular embeddings de un corpus mixto de imágenes, audio y texto para agrupar contenido similar y detectar duplicados en un pipeline de curación de datos.
- Sistemas RAG locales en Mac: integrar el modelo como recuperador en una aplicación de escritorio que combine texto e imágenes sin enviar datos a la nube, aprovechando la licencia Apache 2.0 y la ejecución en el dispositivo.
- Filtrado de contenido y moderación: comparar embeddings de entradas multimodales contra un conjunto de referencia de contenido permitido o prohibido mediante similitud coseno.

## Benchmarks y rendimiento

Los datos publicados comparan el artefacto cuantizado contra el oráculo PyTorch BF16/FP32 del modelo original, midiendo similitud coseno y tasas de aprobación, no métricas de tarea estándar como MMLU o HumanEval (no aplicables a un modelo de embeddings).

| Prueba | Resultado | Coseno frente al oraculo PyTorch |
|---|---|---|
| Torre de visión (M-G1, 7 imágenes dinámicas 100×100–1280×736) | 7 / 7 aprobadas | peor imagen 0,998457; DS0 0,999933; DS1 0,999102 |
| Torre de audio (M-G2, 6 clips 0,5 s–9,5 s, 16 kHz y 44,1 kHz) | 6 / 6 aprobadas | peor 16 kHz 0,999453; 44,1 kHz 0,999911 |
| Split `dev` (M-G3, 18 elementos de texto, imagen, audio y mixtos) | 18 / 18 aprobadas | media 0,999536 (mínimo 0,998869) |
| Split `heldout` no tocado (M-G3, 11 elementos con multi-imagen y trimodal) | 11 / 11 aprobadas | media 0,999543 (mínimo 0,999141) |
| Vídeo (M-G3V, clips de 4/5/6 fotogramas, [imagen, vídeo, texto], texto↔vídeo) | 7 / 7 aprobadas | media 0,999572 (mínimo 0,999447); top-1 texto↔vídeo 100 % |
| Recuperación cruzada, determinismo y lote empaquetado (M-G4) | PASS | top-1 texto↔imagen y texto↔audio 100 %; igualdad bit a bit en repeticiones; mínimo de lote 0,999999 |

## Requisitos de hardware

- Mac con Apple Silicon (M1–M6+) y macOS 26.2 o superior, con Metal 4 y el ABI `matmul2d` de MPP.
- Tamaño en disco del artefacto: 2,39 GiB; pesos activos del backbone: 1,40 GiB. Cabe en Macs con 8 GB de memoria unificada o más.
- Validación física realizada únicamente en un Apple M4 Max con macOS 27.2.1; el codegen de GPU para M1–M6 sin MPP se verificó en modo offline y con pruebas de paridad simuladas por perfil de chip, sin mediciones físicas en chips distintos del M4.
- No requiere GPU dedicada NVIDIA ni AMD; no está pensado para CUDA.
- Opciones de despliegue: runtime propio que implemente el contenedor `BIDIRM01` y el contrato de plantilla de chat de BidirLM, como `1of2-ai/BidirLM-Omni-2.5B-Embedding` (Swift + Metal). El repositorio contiene solo el artefacto del modelo, no un runtime.
- Alternativas del mismo autor para otros entornos: variante `q4-compact` (2,14 GiB, 1,15 GiB activos) para presupuestos ajustados de 8 GB, y bundle Core ML W8A16 (2,8 GB) para macOS 15+ o ejecución en Neural Engine.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BidirLM-Omni-2.5B-Metal-Q8 (este) | 2,5 B | no disponible | `BIDIRM01` INT8 g32, solo Apple Silicon | Apache 2.0 | Hugging Face |
| BidirLM-Omni-2.5B-Metal-Q4-Compact | 2,5 B | no disponible | `BIDIRM01` q4/q8 mixto, 2,14 GiB | Apache 2.0 | Hugging Face |
| BidirLM-Omni-2.5B-CoreML-W8 | 2,5 B | 8K | Core ML W8A16 (ANE + GPU) | Apache 2.0 | Hugging Face |
| BidirLM-Omni-2.5B-Embedding (original) | 2,5 B | no disponible | PyTorch BF16/FP32 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de tarea que permitan comparar este modelo con alternativas de otros autores (por ejemplo, embeddings multimodales de CLIP o ImageBind); la comparación disponible se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Modelo de extracción de características: no genera texto, no razona y no soporta tool calling ni agentes; no debe evaluarse con benchmarks generativos.
- Dependencia estricta de plataforma: requiere Apple Silicon y macOS 26.2 o superior; no es ejecutable en Linux, Windows ni GPUs NVIDIA.
- El repositorio contiene solo el artefacto; sin un runtime que implemente `BIDIRM01` y el contrato de plantilla de chat, el modelo no es utilizable.
- Validación física limitada a un Apple M4 Max; el rendimiento en M1, M2, M3, M5 y M6 no está cualificado con mediciones reales.
- Riesgo de alucinación no aplicable en el sentido generativo, pero la similitud coseno puede producir falsos positivos en recuperación con contenido semánticamente próximo; el mínimo observado de paridad es 0,998, no 1,0.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe más allá de lo que herede el modelo base.
- Longitud de contexto no documentada en esta variante; la variante Core ML hermana se limita a 8K, lo que sugiere un contexto moderado.
- Licencia Apache 2.0 permite uso comercial, pero el artefacto no es un lanzamiento oficial de BidirLM, Qwen ni Apple; conviene fijar una revisión concreta en producción y verificar el SHA256 antes de cargar.
- El tensor `visual.deepstack_merger_list.2` se omite por ser inalcanzable en el grafo de ejecución; cualquier uso que dependa de esa ruta no funcionará.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1of2/bidirlm-omni-2.5b-metal-q8
- Modelo base: https://huggingface.co/BidirLM/BidirLM-Omni-2.5B-Embedding
- Variante Q4 compacta: https://huggingface.co/1of2/bidirlm-omni-2.5b-metal-q4-compact
- Variante Core ML W8: https://huggingface.co/1of2/bidirlm-omni-2.5b-coreml-w8-bundle
- Runtime de referencia: https://github.com/1of2-ai/BidirLM-Omni-2.5B-Embedding
