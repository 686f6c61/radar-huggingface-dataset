# davanstrien/ocr-decision-0.8b

## Resumen

`ocr-decision-0.8b` es un modelo multimodal de decisión de 0,8 mil millones de parámetros (852.985.920 exactos según los pesos en safetensors) desarrollado por davanstrien y publicado bajo licencia Apache 2.0. No es un modelo generativo de OCR: es un clasificador de preguntas sí/no y de elección múltiple sobre una imagen de página (y opcionalmente una transcripción asociada) que resuelve en un único forward pass sin generar texto. Está afinado a partir de `OmniJev/OneJev1.6-0.8B`, que a su vez deriva de la arquitectura `Qwen3.5-0.8B`.

El problema que aborda es el coste de ejecutar un VLM OCR generativo en cada página de un PDF o de una colección archivística. Las heurísticas baratas de recuento de caracteres fallan con capas de texto incrustadas corruptas (mojibake), y los OCR generativos fallan en silencio con bucles de repetición, alucinaciones o bloques omitidos. Este modelo actúa como triaje previo, auditoría de capas de texto y verificación posterior, con latencias declaradas de 20-27 ms por página en una RTX PRO 6000.

La relevancia actual está en que permite enrutar pipelines documentales antes de gastar GPU en OCR generativo, y además puede etiquetar miles de páginas en 90 segundos para destilar un router puro de CPU. Su contexto y arquitectura interna no están detallados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3_5`; derivado de `Qwen3.5-0.8B` vía `OmniJev/OneJev1.6-0.8B`) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card cita ejecución en BF16; no se listan GGUF ni otras) |
| Idiomas soportados | en, de, fr, es, it, nl, pt, la, uk, ru, zh, ja, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `OmniJev/OneJev1.6-0.8B` (`Qwen3.5-0.8B`) y se afina como modelo de decisión multimodal de tipo «system-one»: en lugar de generar una respuesta token a token, puntúa preguntas sí/no y de elección múltiple sobre una imagen de página en un solo forward pass. La model card indica explícitamente que no hay cabeza personalizada («no custom head») y que los pesos cargan directamente en `flide` o en `transformers`. La codificación de la imagen se realiza una sola vez por petición y se reutiliza para todas las preguntas incluidas en esa petición.

Los datos de entrenamiento citados en las etiquetas son `allenai/olmOCR-mix-1025`, `docling-project/DocLayNet-v1.2` y `JustQuiteMadMax/ukrainian-handwritten-text-full-pages`. No se especifica el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO. La model card menciona un fichero `calibration.json` con temperaturas de calibración (`T = 2.5` para preguntas sí/no y `T = 1.0` para elección múltiple) y un `decision_config.json` que `flide serve` carga automáticamente. La resolución de entrenamiento y evaluación es `max_side=1024`.

## Capacidades

- Triaje previo al OCR: detección de páginas en blanco, rotación, tablas, figuras, ecuaciones, escritura manuscrita, gótica/Fraktur, tipo de escritura y tipo de documento.
- Auditoría de capa de texto PDF: comprobar si la capa incrustada (por ejemplo, extraída con `pypdfium2`) es utilizable, está ausente, corrupta (mojibake) o parcial.
- Verificación posterior al OCR: detectar texto alucinado o de otra página (`extra`), bloques de texto omitidos (`omission`) y bucles de repetición (`loop`).
- Detección de bucles solo con texto, sin cargar imagen.
- Puntuación de preguntas de elección múltiple además de sí/no.
- Multilingüe en 13 idiomas declarados (incluido latín, ucraniano y árabe), con evaluación reportada en inglés y chino moderno sobre OmniDocBench.
- No es un modelo generativo: no produce transcripciones, solo puntuaciones de decisión.

## Casos de uso

- Triaje previo de grandes lotes PDF: ejecutar el modelo sobre cada página para detectar blancos, rotaciones y presencia de tablas, figuras o ecuaciones antes de decidir qué pipeline de OCR o extracción aplicar, evitando enviar páginas innecesarias a un VLM generativo.
- Auditoría de capas de texto incrustadas: comprobar con `pypdfium2` si el texto embebido de un PDF es fiable; si el modelo marca capa ausente o corrupta, se deriva a OCR por GPU, y si es limpia se evita ese coste.
- Verificación de salidas OCR en producción: pasar la transcripción generada junto con la imagen de la página para detectar alucinaciones (`extra`), omisiones de bloques (`omission`) y bucles (`loop`) antes de publicar el texto.
- Detección de bucles en pipelines de solo texto: marcar salidas OCR degeneradas sin cargar la imagen, útil en etapas de control de calidad donde solo se dispone de la transcripción.
- Enrutamiento de colecciones archivísticas históricas: identificar escritura gótica/Fraktur o manuscrita para dirigir esas páginas a modelos especializados, con evaluación reportada sobre libros del siglo XIX de la BHL.
- Destilación de un router de CPU: etiquetar unos miles de páginas en aproximadamente 90 segundos según la model card para entrenar un clasificador puro de CPU que replique las decisiones en producción a bajo coste.
- Procesamiento de documentos multilingües: aplicar el mismo triaje a páginas en inglés, alemán, francés, español, italiano, neerlandés, portugués, latín, ucraniano, ruso, chino, japonés y árabe.

## Benchmarks y rendimiento

Resultados fuera de distribución (sin solapamiento de fuente ni de volumen con el entrenamiento), evaluados con `flide serve` a `max_side=1024`, según la model card:

| Tarea (out-of-distribution) | Base `OneJev1.6-0.8B` | `ocr-decision-0.8b` |
|---|---:|---:|
| Blanco vs. texto impreso (libros BHL s. XIX, AUROC) | 0,967 | 1,000 |
| OCR alucinado / de página equivocada (`extra`, BHL / PDFs 2026 / OmniDocBench, AUROC) | 0,29–0,56 | 0,985–1,000 |
| Bucles de repetición atascados (`loop`, BHL / OmniDocBench / periódicos, AUROC) | 0,92–0,98 | 0,998–1,000 |
| Capa de texto PDF ausente vs. limpia (PDFs Common Crawl 2026, AUROC) | 0,679 | 0,998 |
| Capa de texto PDF parcial vs. limpia (PDFs Common Crawl 2026, AUROC) | 0,472 | 0,658 |
| Triaje de maquetación moderno pre-OCR (OmniDocBench EN+ZH: tablas, figuras, ecuaciones, escritura, AUROC) | 0,75–0,99 | 0,85–0,996 |
| Throughput (`flide serve`, BF16, 1024 px, RTX PRO 6000 / L4) | igual (0,8B) | ~73–107 / ~13–21 páginas/s |

La model card advierte que la omisión es la comprobación más débil: detecta bien capas de texto ausentes (0,998 AUROC) y bloques grandes descartados (0,82–0,84 AUROC en libros BHL y OmniDocBench EN/ZH), pero falla cuando solo faltan 1-2 líneas en una página densa (0,658 AUROC en capas PDF parciales). El umbral por defecto de 0,50 está mal calibrado en prosa densa (0,585 de exactitud en BHL frente a 0,708 con ajuste), por lo que recomienda calibrar sobre una muestra de validación propia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 852.985.920 parámetros en BF16 el peso ocupa aproximadamente 1,7 GB (tamaño del repo), más activaciones de imagen a 1024 px.
- GPU recomendadas según la model card: RTX PRO 6000 y L4 para las cifras de throughput publicadas.
- Cabe en GPU de consumo: el tamaño del repo (1,7 GB) sugiere que sí en GPUs consumer con suficiente VRAM, aunque no se han publicado cifras concretas para RTX 4090 u otras.
- Despliegue: `flide serve` (`pip install flide torchvision`), que carga `decision_config.json` y `calibration.json` y expone `/v1/systemone`; también carga directa en `transformers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 20-27 ms por página en RTX PRO 6000; ~73-107 páginas/s en RTX PRO 6000 y ~13-21 páginas/s en L4 (BF16, 1024 px, `flide serve`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `davanstrien/ocr-decision-0.8b` | 852.985.920 | no disponible | Decisión sí/no y elección múltiple sobre página | Apache 2.0 | Hugging Face |
| `OmniJev/OneJev1.6-0.8B` (base) | 0,8B | no disponible | Modelo base multimodal | no disponible en la información | Hugging Face |
| VLM OCR generativo (p. ej. familia olmOCR) | no disponible | no disponible | Transcripción generativa de página | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas específicas más allá de la comparación con el modelo base incluida en la tabla de rendimiento.

## Limitaciones y advertencias

- No genera texto: no sirve como OCR, solo como verificador y triaje; requiere un pipeline OCR aparte.
- La comprobación de omisión es débil con omisiones pequeñas (1-2 líneas en páginas densas, 0,658 AUROC) y el umbral por defecto de 0,50 está mal calibrado en prosa densa; hay que calibrar con páginas propias.
- Riesgo de falsos negativos y positivos en las decisiones; la model card no documenta sesgos por idioma o tipo de documento más allá de las evaluaciones citadas.
- El rendimiento está evaluado principalmente en inglés y chino (OmniDocBench) y en libros históricos BHL; el resto de los 13 idiomas declarados no tiene métricas publicadas en la información disponible.
- La resolución de entrenamiento y evaluación es `max_side=1024`; desviarse de ella puede degradar las puntuaciones.
- Licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datasets de entrenamiento.
- No se han publicado datos sobre longitud de contexto, cuantizaciones soportadas ni comportamiento en GPUs de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davanstrien/ocr-decision-0.8b
- Modelo base: https://huggingface.co/OmniJev/OneJev1.6-0.8B
- Repositorio flide: https://github.com/OmniJev/Flide
- Blog sobre modelos de decisión: https://huggingface.co/blog/decision
- Dataset olmOCR-mix-1025: https://huggingface.co/datasets/allenai/olmOCR-mix-1025
- Dataset DocLayNet-v1.2: https://huggingface.co/datasets/docling-project/DocLayNet-v1.2
- Dataset ukrainian-handwritten-text-full-pages: https://huggingface.co/datasets/JustQuiteMadMax/ukrainian-handwritten-text-full-pages
