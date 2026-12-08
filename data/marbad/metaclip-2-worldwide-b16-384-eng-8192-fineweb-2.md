# MarBad/metaclip-2-worldwide-b16-384-eng-8192-fineweb-2

## Resumen

MarBad/metaclip-2-worldwide-b16-384-eng-8192-fineweb-2 es un derivado de facebook/metaclip-2-worldwide-b16-384, el modelo de vision-lenguaje contrastivo de Meta (MetaCLIP 2). El autor, MarBad, ha aplicado una tecnica de recorte de vocabulario (vocabulary trimming) sobre el tokenizador de texto, reduciendo el vocabulario a 8.192 tokens seleccionados como los mas frecuentes en el corpus fineweb-2 para el idioma ingles. El resto de los pesos del modelo permanece identico a la base.

El modelo conserva la arquitectura original de MetaCLIP 2: un codificador de imagen tipo ViT-B/16 con resolucion de 384 pixeles y un codificador de texto transformer, entrenados de forma contrastiva para alinear representaciones imagen-texto. El recorte de vocabulario tiene como objetivo reducir el tamano del embedding de texto y acelerar la tokenizacion en dominios donde el vocabulario completo resulta innecesario, manteniendo la fidelidad de los vectores para textos cubiertos por el vocabulario reducido.

Es relevante para desarrolladores que necesitan un modelo de embeddings multimodales ligero (aproximadamente 129 millones de parametros) con un tokenizador simplificado, orientado a tareas de recuperacion y clasificacion imagen-texto en ingles. No obstante, el repositorio no incluye informacion sobre licencia, idiomas ni pipeline, y no cuenta con descargas ni validacion de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 (vision) + transformer de texto, entrenamiento contrastivo (MetaCLIP 2) |
| Parametros totales | 128.809.984 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (el recorte de vocabulario se orienta a ingles, segun el nombre y la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base, facebook/metaclip-2-worldwide-b16-384, es un modelo contrastivo imagen-texto de tipo CLIP con un codificador visual ViT-B/16 a 384x384 pixeles y un codificador de texto transformer. El entrenamiento es contrastivo sobre pares imagen-texto, siguiendo la metodologia MetaCLIP 2, que amplia el entrenamiento a datos multilingues y worldwide. El derivado de MarBad no modifica los pesos: solo sustituye el vocabulario del tokenizador de texto por un subconjunto de 8.192 tokens seleccionados como los mas frecuentes en fineweb-2 para ingles.

La innovacion principal es el vocabulary trimming: al reducir el vocabulario, se recorta la matriz de embeddings de texto y se acelera la tokenizacion. La model card afirma que los textos enteramente cubiertos por el vocabulario reducido producen exactamente los mismos vectores que la base, lo que implica que la fidelidad se mantiene para ese subconjunto. No se documentan datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO (no aplicable en un modelo contrastivo).

## Capacidades

- Generacion de embeddings multimodales imagen-texto para tareas de recuperacion y similitud.
- Clasificacion zero-shot de imagenes mediante prompts de texto.
- Busqueda semantica imagen-texto y texto-imagen.
- Tokenizacion con vocabulario reducido a 8.192 tokens (ingles, fineweb-2).
- Capacidades multilingues: no disponibles de forma documentada; el recorte se orienta a ingles.
- Tool calling / function calling: no aplica (modelo contrastivo, no generativo).
- Agentes y razonamiento multi-paso: no aplica.
- Modo thinking, vision generativa, audio: no disponible.

## Casos de uso

- Recuperacion imagen-texto en ingles: el modelo puede indexar un catalogo de imagenes y recuperarlas mediante consultas textuales, usando el vocabulario reducido para acelerar la tokenizacion de las consultas.
- Clasificacion zero-shot de imagenes: se pueden definir categorias mediante prompts de texto y asignar etiquetas a imagenes sin entrenamiento adicional, aprovechando la alineacion contrastiva del modelo base.
- Moderacion de contenido visual: comparar embeddings de imagenes contra descripciones textuales de contenido no permitido para filtrar de forma semantica.
- Busqueda en bases de datos de productos: generar embeddings de imagenes de producto y de sus descripciones para busqueda multimodal en comercio electronico.
- Deduplicacion y agrupamiento de imagenes: calcular similitud entre embeddings visuales para agrupar imagenes similares en pipelines de datos.
- Filtrado de datasets de entrenamiento: usar la similitud imagen-texto para puntuar pares y descartar los de baja calidad en la construccion de datasets multimodales.
- Prototipado rapido en entornos con recursos limitados: al tener aproximadamente 129 millones de parametros y un vocabulario reducido, es adecuado para experimentos en GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en precision completa (fp32) para los 129 millones de parametros; menos de 0,3 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100, RTX 4090, RTX 3090, RTX 3060 y superiores son suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch/Hugging Face Transformers, ONNX Runtime, TorchScript; no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI (orientados a modelos generativos).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-b16-384-eng-8192-fineweb-2 | 128.809.984 | no disponible | no disponible | Hugging Face (0 descargas) |
| facebook/metaclip-2-worldwide-b16-384 | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| CLIP ViT-B/32 (OpenAI) | ~151 millones | 77 tokens de texto | MIT (segun publicacion original) | Hugging Face / OpenAI |
| SigLIP base (Google) | ~203 millones | no disponible | Apache 2.0 (segun variante) | Hugging Face |

Los datos de los modelos comparables son aproximados y pueden variar segun la variante; no se dispone de resultados de benchmarks para establecer una comparacion de rendimiento fiable.

## Limitaciones y advertencias

- El recorte de vocabulario a 8.192 tokens puede degradar el rendimiento en textos que contengan tokens fuera del vocabulario reducido; la model card solo garantiza equivalencia para textos completamente cubiertos.
- Orientado al idioma ingles segun el nombre y la seleccion sobre fineweb-2; el rendimiento en otros idiomas no esta documentado.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar la licencia del modelo base y del derivado.
- Riesgo de sesgos heredados del entrenamiento contrastivo del modelo base (sesgos de genero, raza y cultura en los pares imagen-texto).
- No es un modelo generativo: no produce texto ni imagenes, solo embeddings; no soporta tool calling ni razonamiento multi-paso.
- Sin descargas ni validacion de la comunidad: la calidad del recorte no ha sido verificada de forma independiente.
- Fecha de creacion inusual (2026-12-08) en los metadatos: conviene verificar la procedencia del repositorio antes de usarlo en produccion.
- No se documentan la longitud de contexto del codificador de texto ni los tipos de cuantizacion soportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-b16-384-eng-8192-fineweb-2
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-b16-384
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
