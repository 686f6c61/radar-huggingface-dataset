# jjteoh01/pix2text-mfr-kv

## Resumen

`jjteoh01/pix2text-mfr-kv` es una reexportación en ONNX del decodificador del modelo Pix2Text MFR v1 (`breezedeus/pix2text-mfr`), un modelo de reconocimiento de fórmulas matemáticas (math-OCR) que convierte imágenes de expresiones matemáticas en código LaTeX. El autor de este repositorio no entrena ni modifica los pesos: únicamente reempaqueta el decodificador original en dos grafos ONNX con caché de clave/valor (KV-cache) para acelerar la inferencia autoregresiva.

El problema que resuelve es de eficiencia: el `decoder_model.onnx` publicado por el autor original carece de caché, de modo que cada token nuevo vuelve a procesar toda la secuencia acumulada. Esta versión divide el decodificador en un grafo de atención cruzada (`p2t-cross.onnx`, 4,7 MB) que se ejecuta una vez por fórmula y un grafo de paso (`p2t-step.onnx`, 25,1 MB) que reutiliza los tensores `past_*`/`present_*`. Según el autor, en un móvil con Snapdragon 6 Gen 4 el tiempo de decodificación de un benchmark de 12 páginas baja de 93,4 s a 12,8 s con resultados idénticos.

Es relevante para desarrolladores que despliegan OCR matemático en dispositivos con recursos limitados (móvil, edge, CPU sin GPU), porque permite integrar Pix2Text MFR en aplicaciones offline con ONNX Runtime manteniendo la licencia MIT y la compatibilidad exacta con el encoder y el tokenizador originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo TrOCR (decodificador de 6 capas, d_model 256, 8 cabezas, feed-forward ReLU 1024, post-layer-norm, embeddings escalados, posiciones aprendidas con offset 2) |
| Parametros totales | no disponible (el repo pesa 0,0 GB según la API de Hugging Face; los grafos publicados suman 29,8 MB en float32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible explícitamente; el decodificador admite hasta 512 tokens de salida antes de detener por longitud |
| Tipos de cuantizacion | no disponible (los pesos publicados están en float32) |
| Idiomas soportados | no disponible (el modelo trabaja con LaTeX, independiente del idioma natural) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17), grafos `p2t-cross.onnx` y `p2t-step.onnx`; requiere el `encoder_model.onnx` y `tokenizer.json` del repositorio upstream |

## Arquitectura y entrenamiento

El decodificador reexportado corresponde a la matemática del decodificador TrOCR: 6 capas, dimensión de modelo 256, 8 cabezas de atención, feed-forward ReLU de 1024 unidades, normalización posterior a cada capa (post-layer-norm), embeddings escalados y posiciones aprendidas con un desplazamiento de 2. La entrada al decodificador son los `encoder_hidden_states` de forma [1, S, 384] producidos por el encoder upstream sobre imágenes de 384×384 normalizadas a −1..1 por canal.

No hubo entrenamiento ni ajuste: los pesos se leyeron directamente del `decoder_model.onnx` original (SHA-256 `fd0f92d7a012f3dae41e1ac79421aea0ea888b5a66cb3f9a004e424f82f3daed`) y se reorganizaron en dos grafos. El grafo `p2t-cross.onnx` calcula una vez los tensores de clave y valor de atención cruzada (`cross_k_i`, `cross_v_i`, forma [1, 8, S, 32]) para las 6 capas. El grafo `p2t-step.onnx` ejecuta un paso de decodificación con `input_id` [1, 1], los `past_k_i`/`past_v_i` [1, 8, P, 32] y los tensores cruzados, devolviendo `logits` [1, 1200], `token` (argmax), `prob` (máximo del softmax) y los `present_k_i`/`present_v_i` [1, 8, P+1, 32]. La caché se inicializa con una ranura de ceros por capa (máscara de atención la descarta) y la posición se deduce de la longitud de la caché. La verificación del autor sobre 69 recortes de fórmulas reales dio tokens idénticos al decodificador upstream en todos los casos, con una diferencia máxima de logits de 7,6e-5.

## Capacidades

- Reconocimiento de fórmulas matemáticas en imágenes y conversión a LaTeX (math-OCR).
- Decodificación autoregresiva con caché KV explícita, con parada en token EOS (id 2) o tras 512 tokens.
- Salida por paso con token argmax, probabilidad asociada y logits completos de vocabulario (1200 entradas).
- Ejecución en CPU mediante ONNX Runtime (opset 17), sin dependencia de PyTorch en inferencia.
- Integración con el encoder y el tokenizador originales de Pix2Text MFR v1 sin cambios.
- No dispone de tool calling, modo de razonamiento, visión general ni capacidades de audio: su alcance es exclusivamente la transcripción de fórmulas.

## Casos de uso

- Digitalización de apuntes y libros de matemáticas en móvil: el modelo convierte recortes de ecuaciones en LaTeX ejecutándose en CPU con ONNX Runtime; el autor reporta 12,8 s para un benchmark de 12 páginas en un Snapdragon 6 Gen 4, lo que lo hace viable en aplicaciones offline.
- Aplicaciones de escaneo de documentos con soporte de fórmulas: integrar el encoder upstream más los dos grafos de este repo en un pipeline de OCR que detecte regiones de ecuación y las transcriba a LaTeX para exportar a Markdown, Word o PDF.
- Asistentes de estudio para estudiantes: capturar una fórmula manuscrita o impresa con la cámara y devolver la expresión LaTeX editable para pegar en editores como Overleaf o MathJax.
- Indexación y búsqueda de contenido científico: procesar PDFs escaneados para extraer fórmulas como texto LaTeX y habilitar búsqueda semántica o renderizado en un visor web.
- Generación automática de bancos de ejercicios: transcribir libros de texto a LaTeX estructurado para construir datasets de problemas matemáticos reutilizables.
- Herramientas de accesibilidad: convertir fórmulas impresas en imágenes a texto LaTeX que un lector de pantalla o un sistema de síntesis pueda verbalizar.
- Integración en aplicaciones de edición de notas (por ejemplo, apps tipo Photo to Docs, del mismo autor): el pipeline de exportación descrito (`tools/ocr_bench/formula_export`) permite sustituir el decodificador sin caché por esta versión con ganancia de rendimiento sin cambiar el encoder ni el tokenizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento aportados por el autor son de tipo operativo, no de precisión frente a otros modelos:

| Medición | Valor reportado |
|---|---|
| Equivalencia con el decodificador upstream (69 recortes de fórmulas reales) | Tokens idénticos en todos los casos; diferencia máxima de logits 7,6e-5 |
| Tiempo de decodificación de un benchmark de 12 páginas en Snapdragon 6 Gen 4 (ONNX Runtime 1.32, CPU) | 12,8 s frente a 93,4 s del decodificador sin caché |
| Tamaño de `p2t-cross.onnx` | 4,7 MB |
| Tamaño de `p2t-step.onnx` | 25,1 MB |

## Requisitos de hardware

- VRAM estimada: los grafos en float32 suman unos 30 MB, por lo que la inferencia cabe en cualquier GPU consumer; el consumo real vendrá dominado por el encoder upstream, no por este decodificador.
- GPU recomendadas: no se requieren GPU; el diseño está orientado a CPU y dispositivos móviles. En GPU, cualquier tarjeta moderna (RTX 3060 o superior, A100, H100) ejecutaría el paso de decodificación sin esfuerzo.
- Cabe en GPU consumer: sí, en cualquier GPU consumer, e incluso en dispositivos móviles sin GPU dedicada (validado en Snapdragon 6 Gen 4).
- Opciones de despliegue: ONNX Runtime (versión 1.32 en la prueba del autor), con ejecución en CPU o en proveedores de ejecución ONNX (CUDA, CoreML, NNAPI). No hay formatos GGUF ni integración directa con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: 12,8 s para decodificar las ecuaciones de un benchmark de 12 páginas en un Snapdragon 6 Gen 4 con ONNX Runtime 1.32 en CPU; no se reportan latencias por fórmula ni throughput en GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño / arquitectura | Contexto de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jjteoh01/pix2text-mfr-kv` | Decodificador ONNX con KV-cache para math-OCR | 29,8 MB en float32; 6 capas, d_model 256 | Hasta 512 tokens | MIT | Hugging Face (repositorio ONNX) |
| `breezedeus/pix2text-mfr` (upstream) | Modelo completo math-OCR (encoder + decodificador) | no disponible en la información proporcionada | no disponible | MIT | Hugging Face |
| Otros modelos de math-OCR (por ejemplo, LaTeX-OCR / pix2tex) | Reconocimiento de fórmulas a LaTeX | no disponible en la información proporcionada | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el propio modelo upstream: esta versión no cambia la precisión (tokens idénticos en la verificación del autor) pero reduce el tiempo de decodificación en torno a 7× en el dispositivo probado. Frente a otras alternativas de math-OCR no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene únicamente el decodificador reempaquetado; sin el `encoder_model.onnx` y el `tokenizer.json` del upstream (revisión `bea257edb2653f2ae413b084f2ac0e8299d08df0`) el modelo no es funcional.
- No se ha entrenado ni ajustado nada: la precisión depende por completo del modelo original `breezedeus/pix2text-mfr` y de sus limitaciones (dominio de fórmulas matemáticas, no texto general).
- Los pesos están en float32; no se ofrecen versiones cuantizadas (int8, fp16) en este repositorio, lo que puede limitar el despliegue en dispositivos muy restringidos en memoria.
- La longitud máxima de decodificación está fijada en 512 tokens; fórmulas o páginas con estructuras muy largas pueden truncarse.
- No se declaran idiomas soportados; el modelo opera sobre notación LaTeX y no sobre lenguaje natural.
- La licencia MIT permite uso comercial, pero la atribución a los autores originales (BreezeDeus / Pix2Text) debe mantenerse, tal como indica la model card.
- El repositorio no tiene descargas ni likes registrados y fue creado en diciembre de 2026; no hay evidencia de mantenimiento a largo plazo ni de soporte de la comunidad.
- El autor no publica benchmarks de precisión frente a otros modelos de math-OCR, por lo que no se puede verificar su calidad relativa más allá de la equivalencia con el upstream.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/jjteoh01/pix2text-mfr-kv
- Modelo base upstream: https://huggingface.co/breezedeus/pix2text-mfr
- Repositorio GitHub de Pix2Text: https://github.com/breezedeus/Pix2Text
- Repositorio de referencia del build: scripts `p2t_kv.py`, `p2t_check.py` y `p2t_pack.py` en la carpeta `tools/ocr_bench/formula_export` de la app Photo to Docs (no se proporciona URL directa en la información disponible)
