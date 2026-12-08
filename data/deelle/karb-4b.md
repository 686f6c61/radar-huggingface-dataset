# Deelle/Karb-4B

## Resumen

Karb-4B es un modelo multimodal de tipo image-text-to-text desarrollado por Deelle, un fine-tune especializado de Qwen3.5-4B orientado al reconocimiento de texto manuscrito (HTR) y OCR sobre documentos en ucraniano y cirílico. Con 4.029.410.816 parámetros, realiza detección de layout, clasificación de regiones en siete clases y transcripción a nivel de carácter en una única pasada autorregresiva, evitando pipelines separados de detección y reconocimiento.

El modelo parte del checkpoint Qwen3.5-4B y aplica una receta de entrenamiento específica sobre el dataset RUKOPYS de la Ukrainian Catholic University, con modificaciones notables: poda de vocabulario de 248.320 a 24.576 tokens, desvinculación de `embed_tokens` y `lm_head`, y un formato de salida compacto que codifica cada región como tupla plana en lugar de JSON, reduciendo la longitud de secuencia en aproximadamente 3,6 veces.

Es relevante ahora porque aborda una tarea tradicionalmente resuelta con cadenas de modelos especializados (detector de layout, clasificador, motor OCR) mediante un único modelo generativo de 4B parámetros que cabe en GPU de consumo y ofrece cuantizaciones precalculadas en FP8 y AWQ. La licencia Apache 2.0 facilita su adopción en producción, aunque el autor lo describe explícitamente como experimental y sujeto a errores de transcripción y layout.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) derivado de Qwen3.5-4B; encoder de vision + LLM decoder autorregresivo |
| Parametros totales | 4.029.410.816 (4,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP8 W8A8 (FP8_DYNAMIC), AWQ W4A16 (INT4 simetrico, group_size=128) |
| Idiomas soportados | ucraniano (uk), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Karb-4B es un fine-tune completo de Qwen3.5-4B, un modelo vision-language con encoder de imagen y decoder de lenguaje. La innovación principal reside en la reformulación de la tarea: en lugar de generar JSON estructurado, el modelo emite una línea compacta por región con coordenadas normalizadas a 0..1000 codificadas como tokens especiales `<loc_0>`–`<loc_1000>`, un token de tipo de región (`handwritten`, `printed`, `formula`, `table`, `annotation`, `image`, `graph`) y el texto transcrito, terminando con `<|next_region|>`. El vocabulario se podó de 248.320 a 24.576 tokens base (24.579 filas de embedding contando los 1.001 tokens de coordenadas, los 7 de tipo de región, etiquetas de markup y tokens especiales multimodales), con pesos de `embed_tokens` y `lm_head` desvinculados, lo que reduce el checkpoint en 1,70 GiB.

La receta de entrenamiento incluye Gaussian KL Loss sobre el vocabulario completo con annealing dinámico de σ de 2,0 a 1,0, Vision-Forcing Token Dropout (VFTD), Confusable Grapheme Margin Loss con γ = 2,0 para separar grafemas visualmente similares, Interline CutMix y un optimizador Selective C-AdamW. El entrenamiento siguió un currículum de 7 fases con 1.850 pasos totales sobre una única RTX 5090. El dataset base es RUKOPYS (UkrainianCatholicUniversity/rukopys), orientado a documentos manuscritos ucranianos. No se especifican en la información disponible el número de tokens de entrenamiento ni detalles sobre RLHF o DPO.

## Capacidades

- Detección de layout y bounding boxes de regiones en documentos, con coordenadas normalizadas y parseables a píxeles absolutos.
- Clasificación de regiones en siete tipos: manuscrito, impreso, fórmula (LaTeX), tabla, anotación, imagen y gráfico.
- Transcripción de texto manuscrito e impreso a nivel de carácter en ucraniano y cirílico.
- Reconocimiento de fórmulas matemáticas en formato LaTeX.
- Manejo de markup inline para texto ilegible (`<illegible>`), tachado (`<strike>`) y correcciones (`<corr>`), convertible a formato RUKOPYS.
- Procesamiento en una sola pasada autorregresiva, sin pipeline multi-etapa.
- Salida directa en modo no-thinking (chat template preconfigurado con `enable_thinking=False`).
- Soporte conversacional con plantilla de chat (chat_template.jinja).
- No se documentan en la información disponible capacidades de tool calling, function calling ni razonamiento multi-paso orientado a agentes.

## Casos de uso

- Digitalización de archivos históricos ucranianos: el modelo transcribe manuscritos cirílicos con un CER de página del 6,62% a resolución completa, adecuado para proyectos de preservación documental donde se requiere texto buscable a partir de escaneos.
- Extracción de datos de formularios manuscritos: la clasificación en siete tipos de región permite separar campos de formulario, anotaciones y tablas en una sola pasada, útil en administración pública y seguros.
- Procesamiento de documentos mixtos con tablas y fórmulas: al detectar regiones `table` y `formula` (LaTeX) junto con texto impreso, sirve para digitalizar apuntes científicos o material académico con notación matemática.
- Automatización de entrada de datos en entornos con hardware limitado: la cuantización AWQ ocupa 2,57 GiB de pesos y requiere un mínimo de 4,36 GiB de VRAM, por lo que puede desplegarse en GPU de consumo para digitalización por lotes.
- Enriquecimiento de corpus para entrenamiento de OCR: la salida estructurada con bounding boxes y markup permite generar datasets etiquetados de documentos manuscritos a partir de escaneos sin anotación manual.
- Moderación y control de calidad en pipelines documentales: la detección de regiones `image` y `graph` sin texto permite identificar y separar contenido no textual antes de pasarlo a otros sistemas.
- Búsqueda semántica sobre archivos escaneados: la transcripción con coordenadas permite indexar fragmentos textuales y enlazarlos a su posición exacta en la imagen original.

## Benchmarks y rendimiento

Evaluación sobre el split de test oficial de RUKOPYS v3 (382 imágenes, 8.616 regiones), decodificación greedy (`temperature=0.0`) y presupuesto de píxeles de 4.194.304:

| Modelo | Resolución | Composite ↑ | Page CER ↓ | Region CER ↓ | Det F1 ↑ | Class Acc ↑ |
|---|---|---|---|---|---|---|
| Karb-4B (BF16) | 4,19 MP | 94,44% | 6,62% | 4,75% | 94,94% | 98,71% |
| Karb-4B | 4032 px | 94,28% | 6,88% | 4,76% | 94,72% | 98,70% |
| Karb-4B | 2560 px | 94,31% | 6,77% | 4,91% | 94,87% | 98,66% |
| Karb-4B | 2048 px | 94,23% | 6,81% | 5,13% | 94,96% | 98,64% |
| Karb-4B | 1568 px | 93,35% | 7,86% | 6,29% | 94,89% | 98,71% |

Rendimiento por cuantización (RTX 5090, vLLM):

| Precisión | Tamaño de pesos | VRAM mínima | Latencia | Composite ↑ | Page CER ↓ |
|---|---|---|---|---|---|
| BF16 (16-bit) | 7,51 GiB | 9,29 GiB | 1034 ms/página | 94,47% | 6,61% |
| FP8 (W8A8) | 4,19 GiB | 6,01 GiB | 761 ms/página | 94,45% | 6,64% |
| AWQ (W4A16) | 2,57 GiB | 4,36 GiB | 788 ms/página | 94,36% | 6,68% |

No se han publicado comparaciones con otros modelos de OCR/HTR en la información disponible.

## Requisitos de hardware

- VRAM mínima para inferencia: 9,29 GiB en BF16, 6,01 GiB en FP8 W8A8 y 4,36 GiB en AWQ W4A16 (datos del autor sobre RTX 5090 con vLLM).
- GPU recomendadas: RTX 5090 para las mediciones publicadas; cualquier GPU con al menos 10 GiB en BF16 o 5 GiB en AWQ debería ser suficiente, aunque no se documentan pruebas en otras tarjetas.
- Cabe en GPU de consumo: sí, en BF16 desde una RTX 4090 (24 GiB) o RTX 5080, y en AWQ desde tarjetas con 6-8 GiB de VRAM.
- Opciones de despliegue: transformers ≥ 5.8.1, vLLM con soporte de Qwen3.5, y checkpoints pre-cuantizados en FP8 y AWQ listos para vLLM. No se documenta soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia medida: 1034 ms/página en BF16, 761 ms/página en FP8 y 788 ms/página en AWQ sobre RTX 5090 con vLLM.
- Requisitos de configuración: `skip_special_tokens=False` obligatorio para preservar `<loc_*>` y `<t_*>`; presupuesto de 4.194.304 píxeles (`min_pixels = max_pixels = 4194304`) recomendado para mantener precisión; `generation_config.json` y `chat_template.jinja` ya preconfigurados con `eos_token_id` y modo no-thinking.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de benchmarks de modelos alternativos de OCR/HTR sobre el mismo conjunto de evaluación. Las alternativas plausibles de la misma categoría serían otros fine-tunes de VLMs para OCR (por ejemplo, derivados de Qwen2.5-VL o Qwen3-VL) y pipelines especializados como PaddleOCR o TrOCR, pero no se han publicado comparaciones directas en la documentación disponible.

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Karb-4B | 4,03B | no disponible | uk, en | Apache 2.0 | Hugging Face (BF16, FP8, AWQ) |
| Qwen3.5-4B (base) | 4B aprox. | no disponible | multilingüe | no disponible en esta ficha | Hugging Face |
| Alternativas OCR/HTR especializadas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo experimental: el autor advierte explícitamente de que puede cometer errores de transcripción y de layout; recomienda verificar salidas en tareas críticas.
- Sesgos: al estar entrenado sobre RUKOPYS (documentos ucranianos de la Ukrainian Catholic University), el rendimiento puede degradarse fuera de ese dominio, estilo caligráfico o tipo de documento.
- Riesgo de alucinación: al ser un modelo generativo, puede producir texto plausible no presente en la imagen, especialmente en regiones de baja calidad o manuscritos difíciles.
- Limitación de idioma: solo se declaran ucraniano e inglés; no hay evidencia de soporte para otros idiomas cirílicos o latinos.
- Dependencia de resolución: presupuestos de píxeles inferiores a 4,19 MP degradan la precisión (composite cae de 94,44% a 93,35% a 1568 px).
- Configuración frágil: requiere `skip_special_tokens=False` y el `SYSTEM_PROMPT` exacto sin modificar; alterarlos rompe el formato de salida.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3.5-4B conviene revisar las condiciones del modelo base.
- Madurez: 51 descargas y 0 likes en el momento de la consulta; comunidad y soporte muy limitados, sin paper ni repositorio GitHub publicados todavía.
- No se documentan capacidades de tool calling ni de agente, por lo que no es adecuado como orquestador en pipelines autónomos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Deelle/Karb-4B
- Cuantización FP8: https://huggingface.co/Deelle/Karb-4B-FP8
- Cuantización AWQ: https://huggingface.co/Deelle/Karb-4B-AWQ
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset RUKOPYS: https://huggingface.co/datasets/UkrainianCatholicUniversity/rukopys
- Notebook de Colab: https://colab.research.google.com/drive/1pOsoGDG6PIRxgTfYPGI5GkqjJcbQKP9y
- Paper: próximamente (no disponible)
- Repositorio GitHub: próximamente (no disponible)
