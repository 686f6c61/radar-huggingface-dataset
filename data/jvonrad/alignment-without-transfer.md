# jvonrad/alignment-without-transfer

## Resumen

`jvonrad/alignment-without-transfer` es un repositorio de checkpoints de investigación, no un modelo único listo para producción. Contiene 229 checkpoints de decodificadores estilo Llama de aproximadamente 1.000 millones de parámetros (16 capas, dimensión 2.048, SwiGLU, RoPE, embeddings no atados, vocabulario de 65.536 piezas) entrenados desde cero en uno o dos idiomas entre inglés, alemán, francés, árabe y chino, sobre datos FineWeb-HQ y FineWeb2-HQ.

El objetivo del proyecto es estudiar cómo la tokenización afecta a las representaciones multilingües durante el preentrenamiento. Los pares de modelos difieren únicamente en el tokenizador, es decir, en cuántos idiomas comparten el vocabulario de 65.536 piezas: 419, 20, 5 o 2 idiomas. El repositorio acompaña al preprint "Alignment without Transfer: Tokenization Impacts Cross-lingual Representations during Multilingual Language Model Pretraining", todavía no publicado en arXiv.

Es relevante para investigadores en multilingüismo y tokenización, no como modelo de uso general: los checkpoints son estados intermedios de entrenamiento (presupuestos de 2.000 a 23.000 millones de tokens) y un estado final enfriado a 30.000 millones de tokens, con un formato de carga propio que requiere el código del repositorio de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama: 16 capas, d=2048, SwiGLU, RoPE, embeddings no atados |
| Parametros totales | ~1.000 millones (aproximadamente 1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en punto flotante, formato PyTorch) |
| Idiomas soportados | en, de, fr, ar, zh (estudio); tokenizadores de 20 y 419 idiomas para los experimentos de tokenización |
| Licencia | no disponible |
| Formato de pesos | PyTorch `torch.save` dividido en 5 partes (`final.pt.part000` a `part004`); tokenizadores SentencePiece Unigram (`sp.model`) |

## Arquitectura y entrenamiento

Decodificador transformer denso de tipo Llama con 16 capas, dimensión de modelo 2.048, activación SwiGLU, codificación posicional rotatoria (RoPE) y embeddings de entrada y salida no atados. El vocabulario es de 65.536 piezas en todos los casos, con SentencePiece Unigram y byte fallback; los identificadores 0 a 3 corresponden a los tokens especiales de desconocido, inicio, fin y relleno.

El entrenamiento se realiza desde cero sobre FineWeb-HQ y FineWeb2-HQ, con un único esquema de warmup, fase estable y decaimiento: warmup hasta 1.000 millones de tokens, tasa de aprendizaje máxima de 3,0e-3 hasta 24.000 millones de tokens y decaimiento hasta 3,0e-4 a los 30.000 millones. Los checkpoints con presupuestos de 2b a 23b son instantáneas de la fase estable; solo los `30b-final` han pasado por el decaimiento. Los tokenizadores varían en cuántos idiomas comparten el vocabulario: 2 (inglés más el idioma asociado), 5 (los cinco idiomas del estudio, con ajuste de prima de bytes), 20 (los cinco más ces, fas, hun, ind, ita, jpn, kor, nld, pol, por, ron, rus, swe, ukr y vie) y 419 (aproximadamente 419 idiomas de FineWeb y FineWeb2, con T=100). No se menciona RLHF, DPO ni ajuste por instrucciones: son modelos base de preentrenamiento.

## Capacidades

- Generación de texto y modelado de lenguaje en los idiomas del estudio (inglés, alemán, francés, árabe y chino), en función del checkpoint y del tokenizador elegidos.
- Representaciones multilingües y transferencia entre idiomas, objeto central del estudio: los pares de modelos permiten comparar el efecto del tokenizador con todo lo demás constante.
- Análisis de alineación entre representaciones mediante los embeddings de alineación cacheados publicados en el dataset asociado.
- Capacidad de preentrenamiento desde cero reproducible: código, registro de experimentos y procedencia de datos publicados.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento, visión ni audio.
- No se documenta una ventana de contexto ni capacidades de instrucción; son checkpoints base.

## Casos de uso

- Investigación sobre tokenización multilingüe: comparar checkpoints que difieren solo en el tokenizador (2, 5, 20 o 419 idiomas) para aislar el efecto de compartir vocabulario sobre las representaciones, que es exactamente el diseño experimental del repositorio.
- Estudios de transferencia entre idiomas: entrenar o evaluar sondas de alineación sobre los embeddings cacheados (`jvonrad/alignment-without-transfer-embeddings`) para medir cuánto se alinean las representaciones de inglés y del idioma asociado según el presupuesto de tokens.
- Análisis de la fase de entrenamiento: usar las instantáneas de 2b a 23b (fase estable) y el `30b-final` (enfriado) para trazar la evolución de métricas a lo largo del preentrenamiento, teniendo en cuenta que solo el final ha pasado por el decaimiento.
- Reproducción de experimentos: cargar los checkpoints con el código de `github.com/jvonrad/XScript-Pretraining` y los scripts de evaluación (`scripts/external_bench/hf_layout.py`) para replicar los resultados del preprint.
- Auditoría de procedencia de datos: el dataset `jvonrad/alignment-without-transfer-data` incluye listas de ficheros del pool y texto de holdout, útil para verificar la composición del entrenamiento.
- Estudio de tokenizadores SentencePiece Unigram: los tokenizadores publicados (2, 5, 20 y 419 idiomas) permiten analizar el reparto de piezas entre idiomas y el byte fallback en un escenario controlado.
- No es adecuado para despliegue en producción como asistente o generador de código: son modelos base de ~1B entrenados con presupuestos de hasta 30.000 millones de tokens, sin ajuste por instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo denso de ~1.000 millones de parámetros, la inferencia en punto flotante de 16 bits requeriría del orden de 2 GB de pesos más la memoria de activaciones y caché KV, pero el repositorio no publica cifras.
- GPU recomendadas: no disponible. El repositorio no especifica hardware de entrenamiento ni de inferencia.
- Cabe en GPU de consumo: previsiblemente sí por tamaño (modelo de ~1B), pero no hay confirmación en la información disponible; además, los checkpoints están en formato PyTorch propio y no en GGUF.
- Opciones de despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI. La carga documentada es mediante `torch.load` y el código `Transformer` de `github.com/jvonrad/XScript-Pretraining`, descargando las 5 partes del checkpoint y el tokenizador `sp.model` con `huggingface_hub`.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio ocupa 3.263,4 GB, por lo que la descarga completa de los 229 checkpoints es inviable en equipos convencionales; conviene descargar solo los ficheros concretos de un checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jvonrad/alignment-without-transfer | ~1B | no disponible | Checkpoints de investigación sobre tokenización multilingüe (229 checkpoints) | no disponible | Hugging Face (repo de 3,26 TB) |
| Llama 3.2 1B | ~1,2B | 128k tokens (según documentación pública del modelo) | Modelo base/instruido de uso general | Licencia comunitaria Llama | Hugging Face, amplio ecosistema |
| Qwen2.5 1.5B | ~1,5B | 32k tokens (según documentación pública del modelo) | Modelo base/instruido multilingüe de uso general | Apache 2.0 (según documentación pública) | Hugging Face, GGUF, vLLM, Ollama |
| Gemma 2 2B | ~2,6B | 8k tokens (según documentación pública del modelo) | Modelo base/instruido de uso general | Términos de uso de Gemma | Hugging Face, GGUF, vLLM |

La comparación con modelos de uso general es solo orientativa: este repositorio no compite en rendimiento de tareas, sino que ofrece un conjunto controlado de checkpoints para estudiar el efecto del tokenizador. Los datos de los modelos alternativos provienen de documentación pública y no de la información proporcionada en esta búsqueda.

## Limitaciones y advertencias

- No es un modelo de producción: son checkpoints base de preentrenamiento sin ajuste por instrucciones, sin documentación de contexto y sin benchmarks publicados.
- Licencia no disponible: no se puede asumir uso comercial; hay que consultar al autor antes de cualquier uso fuera de investigación.
- Comparaciones inválidas si se mezclan presupuestos: los checkpoints de 2b a 23b están en fase estable y solo los `30b-final` han pasado por el decaimiento; comparar un `30b-final` con otro presupuesto entrega gratis toda la fase de decaimiento al modelo enfriado.
- Cobertura desigual: los monolingües de 20 y 2 idiomas solo llegan a 12b (sin `30b-final`); los monolingües en chino solo llegan a 15b; el mayor modelo alemán de 419 idiomas es `monolingual/de/419-languages/16b`, un reentrenamiento con nueva semilla que no pasó por enfriamiento.
- Riesgo de alucinación: no evaluado en la información disponible; al ser modelos base, la generación libre no está alineada.
- Formato propietario: los pesos están en `torch.save` dividido en 5 partes y requieren el código del repositorio de GitHub; no hay GGUF ni safetensors publicados, lo que limita el uso con herramientas estándar.
- Tamaño del repositorio: 3.263,4 GB en total; descargar todo el repositorio es impracticable para la mayoría de usuarios.
- Sesgos: no documentados; los datos provienen de FineWeb y FineWeb2, con los sesgos habituales de corpus web a gran escala.
- Preprint no disponible en arXiv: los resultados del estudio aún no están publicados formalmente.

## Enlaces

- Hugging Face: https://huggingface.co/jvonrad/alignment-without-transfer
- Colección del proyecto: https://huggingface.co/collections/jvonrad/alignment-without-transfer-6afdbe0f532d2dd94353ca31
- Código y registro de experimentos: https://github.com/jvonrad/XScript-Pretraining
- Embeddings de alineación: https://huggingface.co/datasets/jvonrad/alignment-without-transfer-embeddings
- Procedencia de datos: https://huggingface.co/datasets/jvonrad/alignment-without-transfer-data
