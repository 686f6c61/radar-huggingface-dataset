# Lucasgitguy-co/Ultimate-OCR-6

## Resumen

Ultimate-OCR-6 es un modelo experimental de reconocimiento óptico de caracteres (OCR) publicado por el usuario Lucasgitguy-co. Se trata de un adaptador LoRA fusionado sobre el modelo base xiaomi-research/Xiaomi-OCR-0, un modelo multimodal de tipo image-text-to-text orientado a la extracción de texto a partir de imágenes de documentos. El resultado es un checkpoint de aproximadamente 873 millones de parámetros, distribuido tanto en formato safetensors (BF16) como en GGUF cuantizado para su uso con llama.cpp.

El modelo se centra en preservar la ortografía visible, la puntuación y el diseño de la página. Una característica distintiva es la marca `[doorgehaald]` (tachado en neerlandés), que señala palabras fuertemente tachadas en el documento original, aunque el autor advierte que se trata de una predicción y puede ser errónea. El entrenamiento se realizó con 96 páginas sintéticas renderizadas localmente y el adaptador modifica 14 proyecciones de lenguaje del modelo base con rango 16 y 901.120 parámetros entrenables.

Es relevante ahora por su enfoque en la fidelidad tipográfica y de diseño en lugar de la mera transcripción, y por su distribución dual (Transformers y llama.cpp) que facilita el despliegue local. No obstante, se trata de una versión experimental con métricas de error relativamente altas en documentos históricos y manuscritos, y con validación independiente aún pendiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base: Xiaomi-OCR-0, tag qwen3_5) |
| Parámetros totales | 873.438.784 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (los ejemplos de uso emplean `-c 8192`) |
| Tipos de cuantización | BF16 (safetensors) y GGUF (Q8 preferido; Q5 en la versión v5) |
| Idiomas soportados | neerlandés (nl), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Xiaomi-OCR-0, un modelo multimodal de tipo image-text-to-text (etiquetado con `qwen3_5` en los tags) que combina un codificador visual con un decodificador de lenguaje. Sobre esta base, el autor ha aplicado un adaptador LoRA que modifica directamente 14 proyecciones de lenguaje, con rango 16 y 901.120 parámetros entrenables. El resultado se ha publicado tanto como checkpoint BF16 para Transformers como en formato GGUF con un proyector multimodal (`mmproj.gguf`) para llama.cpp, incluyendo un fichero `SHA256SUMS` para verificar la integridad de la copia.

El entrenamiento utilizó 96 páginas sintéticas renderizadas localmente, sin documentos personales, páginas de test públicas ni checkpoints previos de Ultimate-OCR. La pérdida de validación descendió de 1,3222 a 0,2481. No se mencionan datos sobre número total de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO. La innovación principal es la preservación de la ortografía visible, la puntuación y el diseño, junto con la marca `[doorgehaald]` para palabras tachadas.

## Capacidades

- Extracción de texto a partir de imágenes de documentos (OCR) en neerlandés e inglés.
- Preservación de la ortografía visible, la puntuación y el diseño de la página.
- Detección de palabras fuertemente tachadas mediante la marca `[doorgehaald]` (predicción, puede fallar).
- Modelo conversacional (tag `conversational`) con soporte de instrucciones en lenguaje natural, por ejemplo "Extract the text in the image.".
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Despliegue local mediante Transformers (BF16) o llama.cpp (GGUF con `llama-mtmd-cli`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Digitalización de cartas y documentos históricos en neerlandés: el modelo puede transcribir escaneos preservando puntuación y diseño, útil para archivos y proyectos de humanidades digitales, aunque con una tasa de error de caracteres del 15,05% en las pruebas del autor que exige revisión manual.
- Transcripción de páginas manuscritas en inglés: adecuado para borradores y notas, con una tasa de error de caracteres del 8,37% en las pruebas, siempre con verificación posterior de nombres, fechas y números.
- Procesamiento por lotes en local con llama.cpp: gracias al checkpoint GGUF Q8 y al proyector `mmproj.gguf`, se puede integrar en pipelines locales sin depender de servicios en la nube, usando `llama-mtmd-cli` con temperatura 0 para lecturas deterministas.
- Preprocesado de documentos para pipelines de NLP: la salida de texto con diseño preservado puede alimentar etapas posteriores de indexación o búsqueda, revisando previamente las líneas y los saltos de línea.
- Detección de tachados en documentos legales o administrativos: la marca `[doorgehaald]` permite señalar visualmente palabras tachadas, aunque debe contrastarse siempre con la página original.
- Investigación sobre OCR de bajo coste computacional: con 873 millones de parámetros y cuantización Q8, es viable en hardware modesto para experimentación académica y comparación de técnicas de adaptación LoRA.
- Verificación de copias locales: el repositorio incluye `SHA256SUMS`, lo que permite validar la integridad del modelo antes de usarlo en entornos controlados.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son tasas de error de caracteres (CER) en Q8 comparadas con la versión v5 en Q5:

| Conjunto de evaluación | Ultimate-OCR-6 Q8 (CER) | v5 Q5 (CER) |
|---|---|---|
| Seis escaneos de cartas históricas en neerlandés | 15,05% | 14,42% |
| Doce páginas manuscritas en inglés | 8,37% | 7,81% |

El autor indica que Q8 produjo menos errores de palabra pero más errores de carácter que la línea base v5 Q5. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La validación independiente sobre fotografías de notas modernas en neerlandés sigue pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 873 millones de parámetros, el checkpoint BF16 ocupa aproximadamente 1,7 GB y el GGUF Q8 alrededor de 0,9 GB, a lo que hay que sumar el proyector multimodal y la memoria del contexto (los ejemplos usan 8192 tokens).
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU consumer con 4-8 GB de VRAM debería ser suficiente para Q8, y una GPU de 8-16 GB para BF16 con contexto amplio.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas tipo RTX 3060, RTX 4060 o superiores, dado el reducido tamaño del modelo.
- Opciones de despliegue: Transformers (checkpoint BF16) y llama.cpp mediante `llama-mtmd-cli` con `-m Ultimate-OCR-6-Q8_0.gguf --mmproj mmproj.gguf`. No se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Ultimate-OCR-6 | 873 M | no disponible | nl, en | Apache 2.0 | safetensors, GGUF |
| Xiaomi-OCR-0 (base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Ultimate-OCR-6 v5 (Q5) | no disponible | no disponible | nl, en | no disponible | GGUF |
| Ultimate-OCR-6-Autocorrect | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible no permite comparar con modelos OCR de terceros (por ejemplo, variantes de PaddleOCR, TrOCR o Donut) porque no se aportan datos de rendimiento de esos sistemas en la documentación del autor. La comparación más directa es con el modelo base Xiaomi-OCR-0 y con la versión anterior v5, cuyos datos se recogen en la tabla de benchmarks.

## Limitaciones y advertencias

- Versión experimental: el propio autor la etiqueta como "Experimental release" y recomienda verificar manualmente líneas, nombres, fechas, números y palabras tachadas contra la página original.
- La marca `[doorgehaald]` es una predicción y puede ser incorrecta; no debe usarse como prueba de que una palabra está tachada.
- Tasas de error elevadas en documentos históricos (15,05% CER en neerlandés) y manuscritos (8,37% CER en inglés), superiores a la línea base v5 Q5 en errores de carácter.
- Validación independiente pendiente sobre fotografías de notas modernas en neerlandés.
- Solo soporta neerlandés e inglés; no se documentan otros idiomas.
- Entrenado con solo 96 páginas sintéticas, lo que limita la diversidad de dominios y estilos tipográficos cubiertos.
- Riesgo de alucinación en la transcripción: el modelo puede generar texto plausible no presente en la imagen, por lo que se debe conservar el original y no confiar en una puntuación de confianza o sugerencia ortográfica como verificación.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Xiaomi-OCR-0 conviene revisar las condiciones del modelo base.
- No se documentan sesgos específicos, pero al estar entrenado con datos sintéticos locales puede reflejar los estilos de renderizado empleados.
- Longitud de contexto no documentada; los ejemplos usan 8192 tokens, y páginas muy densas podrían superar ese límite.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-6
- Modelo base Xiaomi-OCR-0: https://huggingface.co/xiaomi-research/Xiaomi-OCR-0
- Repositorio del estudio e instalación: https://github.com/Gitguy268/Ultimate-OCR-6
- Modelo complementario (Autocorrect): https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-6-Autocorrect
- Evaluación completa: https://github.com/Gitguy268/Ultimate-OCR-6/blob/main/benchmarks/notes/README.md
- Ejemplos sintéticos (dataset): https://huggingface.co/datasets/Lucasgitguy-co/Ultimate-OCR-6-Synthetic
