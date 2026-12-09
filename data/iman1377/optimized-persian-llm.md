# iman1377/Optimized-Persian-LLM

## Resumen

Optimized-Persian-LLM es una adaptación del modelo Gemma 3 1B de Google, publicada por el desarrollador independiente iman1377, orientada a generación de texto conversacional en persa (farsi) e inglés. Se construye sobre el checkpoint oficial `google/gemma-3-1b-it-qat-q4_0-unquantized`, es decir, sobre la variante de Gemma 3 1B entrenada con quantization-aware training (QAT) para que la cuantización a 4 bits degrade lo mínimo posible la calidad. El resultado se distribuye como un único archivo GGUF Q4_0 de 687 MiB, ejecutable con llama.cpp sin código personalizado.

El modelo resuelve un problema concreto: desplegar un LLM ligero con calidad aceptable en persa sobre hardware modesto (CPU, una GPU consumer o una Tesla T4), manteniendo el inglés como idioma secundario. Frente a builds previos del mismo autor basados en IQ4_XS con vocabulario podado, que empeoraban la perplejidad un 24,51 % respecto a F16, esta versión QAT reduce la perplejidad un 18,57 % respecto a F16 en texto persa reservado, según los datos declarados en la model card.

La relevancia actual está en el nicho: modelos de 1B parámetros cuantizados a 4 bits con licencia Gemma, listos para llama.cpp y con foco explícito en un idioma de bajos recursos como el persa. No es un modelo frontier ni compite en benchmarks generales; su valor es la eficiencia de despliegue y la preservación de calidad tras la compresión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, variante text; tag `gemma3_text`) |
| Parametros totales | 999.885.952 (~1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo de llama.cpp de la model card; el máximo nativo de Gemma 3 1B no se detalla en la información disponible |
| Tipos de cuantizacion | Q4_0 (GGUF principal); el checkpoint base es QAT Q4_0; builds previos IQ4_XS |
| Idiomas soportados | Persa (fa), inglés (en) |
| Licencia | Gemma (términos de uso de Google) |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp) |
| Tamano del repositorio | 11,1 GB |
| Tamano del archivo GGUF Q4_0 | 687 MiB |
| Modelo base | google/gemma-3-1b-it-qat-q4_0-unquantized |
| Libreria | transformers, llama.cpp |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 1B en su variante de texto: un transformer decoder-only con atención multi-cabeza y las innovaciones propias de la familia Gemma 3 (normalización RMSNorm, activaciones GeGLU y atención con RoPE). El checkpoint de partida es la versión instruction-tuned de Google sometida a quantization-aware training con cuantización Q4_0, de modo que los pesos ya incorporan el ruido de cuantización durante el ajuste fino y la pérdida de calidad al comprimir es menor que en una cuantización post-hoc.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas adicionales de RLHF o DPO por parte del autor de esta adaptación. Tampoco se especifica si iman1377 realizó ajuste fino adicional sobre el checkpoint QAT o si únicamente lo convirtió a GGUF; la model card presenta el modelo como "versión lista para ejecutar" del checkpoint de Google, lo que sugiere una labor de empaquetado y cuantización más que de reentrenamiento. La innovación declarada es el uso del checkpoint QAT para preservar calidad en 4 bits.

## Capacidades

- Generación de texto conversacional multi-turno en persa e inglés.
- Razonamiento básico y respuesta a preguntas factuales (el ejemplo de la model card incluye "¿dónde está la capital de Irán?").
- Generación de código sencillo (el script de prueba pide una función Python que sume dos números y verifica que la salida contenga `def`).
- Listados y resúmenes breves (tercer probe: enumerar tres usos de machine learning).
- Formato de chat mediante plantilla de conversación (modo `-cnv` en llama.cpp); si no se aplica la plantilla, la calidad cae según advierte el autor.
- Capacidades multilingües limitadas a fa y en; no se declaran otros idiomas.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Asistente conversacional en persa para atención al cliente: el modelo gestiona diálogos multi-turno con una ventana de 4096 tokens y un archivo de 687 MiB, lo que permite desplegarlo en servidores modestos o incluso en CPU para responder consultas frecuentes en farsi sin coste de GPU dedicada.
- Generación de texto y resúmenes en persa para medios o blogs: con 162 tok/s en una T4 en modo single-stream, puede producir párrafos completos en segundos, adecuado para borradores de artículos o descripciones de producto.
- Traducción asistida fa-en y en-fa de frases cortas: el modelo está entrenado en ambos idiomas y puede usarse como primer paso de un pipeline de traducción con revisión humana, especialmente en dominios acotados.
- Prototipado rápido de aplicaciones de IA en local: al ser un GGUF Q4_0 compatible con llama.cpp y llama-cpp-python, un desarrollador puede integrarlo en un script Python en minutos y validar una idea sin infraestructura cloud.
- Educación y tutoría básica en persa: responder preguntas de cultura general, explicar conceptos simples o generar ejercicios, con la ventaja de que el modelo cabe en un portátil y no requiere conexión.
- Generación de código de apoyo en entornos con recursos limitados: el modelo produce funciones Python sencillas, útil para autocompletar snippets en herramientas internas o como base de un asistente de código ligero en farsi/inglés.
- Procesamiento por lotes de bajo coste: con ~2.200 tok/s en una T4 con 256 peticiones concurrentes (según la model card), sirve para tareas de clasificación, etiquetado o generación masiva de textos cortos en persa.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la model card, medidos en una Tesla T4 con llama.cpp y flash attention activada. No hay resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información proporcionada.

| Metrica | Valor | Condiciones |
|---|---|---|
| Generación de texto (tg128) | 162,37 tok/s | 1x T4, single stream |
| Procesamiento de prompt (pp512) | 7.035 tok/s | 1x T4, single stream |
| Throughput por lotes | ~2.200 tok/s | 1x T4, 256 peticiones concurrentes |
| Throughput por lotes | ~4.300 tok/s | 2x T4 independientes, 256 peticiones cada una |
| Perplejidad vs F16 (persa reservado) | -18,57 % | Esta versión QAT Q4_0 |
| Perplejidad vs F16 (persa reservado) | +24,51 % | Build previo IQ4_XS con vocabulario podado |
| Tamano de archivo | 687 MiB | Q4_0 |

Además, el autor reporta que el script de prueba incluido en la model card pasa 4 de 4 probes de calidad (respuesta factual, respuesta en una frase, generación de código y listado con ratio de caracteres persas ≥ 0,5).

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_0 ocupa 687 MiB; con contexto de 4096 tokens y overhead de llama.cpp, el consumo real ronda 1-1,5 GB, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: Tesla T4 (referencia de los benchmarks), RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput; también funciona en CPU pura con `n_gpu_layers=0`.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB de VRAM o más, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp (CLI y servidor), llama-cpp-python, Ollama (importando el GGUF), y transformers para los pesos safetensors; la model card menciona compatibilidad con text-generation-inference y endpoints_compatible.
- Latencia y throughput: 162,37 tok/s en single-stream y ~2.200 tok/s agregados en una T4 con 256 peticiones concurrentes; 7.035 tok/s de procesamiento de prompt. En CPU el rendimiento será sustancialmente menor y no se publica una cifra concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Optimized-Persian-LLM | ~1B | 4096 (ejemplo) | Gemma | GGUF Q4_0, safetensors | Persa + inglés, QAT |
| google/gemma-3-1b-it | ~1B | no disponible en la información | Gemma | safetensors, GGUF | Multilingüe general |
| Qwen2.5-1.5B-Instruct | ~1,5B | no disponible en la información | Apache 2.0 | safetensors, GGUF | Multilingüe, incluye persa parcial |
| Llama-3.2-1B-Instruct | ~1,2B | no disponible en la información | Llama 3.2 | safetensors, GGUF | Multilingüe, foco inglés |

La comparación cuantitativa de rendimiento entre estos modelos no está disponible en la información proporcionada; los datos de benchmarks publicados solo cubren velocidad de inferencia y perplejidad relativa frente a F16 para esta variante concreta.

## Limitaciones y advertencias

- Modelo de 1B parámetros: capacidad de razonamiento y conocimiento factual limitados; no es adecuado para tareas complejas de matemáticas, código avanzado o razonamiento multi-paso.
- Riesgo de alucinación elevado en preguntas factuales poco frecuentes o fuera del dominio de entrenamiento, típico de modelos pequeños.
- Idiomas limitados a persa e inglés; el rendimiento en otros idiomas no está garantizado y probablemente sea deficiente.
- La ventana de contexto utilizada en los ejemplos es de 4096 tokens; no se especifica el máximo nativo, por lo que no se debe asumir un contexto mayor sin verificación.
- Licencia Gemma: el uso comercial está sujeto a los términos de uso de Google, que incluyen restricciones y obligaciones de atribución; revisar antes de desplegar en producción.
- La calidad depende de aplicar correctamente la plantilla de conversación; el propio autor advierte que si un probe falla, lo primero es comprobar el formato de chat.
- No se declara soporte de tool calling, agentes ni visión, por lo que no debe usarse en pipelines que requieran estas capacidades.
- Los benchmarks de velocidad proceden de una única configuración (T4, llama.cpp, flash attention); el rendimiento en otro hardware puede diferir significativamente.
- El repositorio es de 11,1 GB, aunque el archivo GGUF Q4_0 es de 687 MiB; conviene descargar solo el archivo necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iman1377/Optimized-Persian-LLM
- Modelo base: https://huggingface.co/google/gemma-3-1b-it-qat-q4_0-unquantized
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
- Gemma 3 (Google): https://ai.google.dev/gemma
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
