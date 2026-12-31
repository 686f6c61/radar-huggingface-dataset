# Malte-Code/ai-stack-recipes

## Resumen

`Malte-Code/ai-stack-recipes` no es un modelo de lenguaje, sino un catalogo de recetas de configuracion (`catalog.json`) para desplegar modelos ajustados en una NVIDIA DGX Spark (SoC GB10) mediante la herramienta ai-stack. El repositorio no contiene pesos ni codigo: cada entrada del catalogo apunta a un repositorio de receta fijado a un commit concreto e incluye el SHA-256 de sus ficheros, de modo que la instalacion es reproducible y verificable.

El catalogo cubre tres recetas de modelo conversacional (Swift Qwen4 35B-A3B con motor Basalt, NemoChonk 95B-A7B basado en Mistral 5 Nano Preview con Basalt, y Swift 1.5 / Qwen3.8 Flash-Next con vLLM) y cuatro helpers: Qwen3 Embedding 0.6B, Qwen3 Reranker 0.6B, Phonon 40M en aleman (TTS, no comercial) y Parakeet TDT 0.6B v3 (STT). Los pesos siempre se descargan desde los publicadores originales.

Su relevancia es operativa: ofrece numeros medidos de rendimiento (tokens/s con 1 y 8 peticiones, prompts sinteticos de 8k tokens) sobre un unico DGX Spark, lo que permite comparar velocidad de despliegue entre motores y modelos en hardware de escritorio con GB10. La licencia del repositorio es Apache 2.0, si bien la licencia aplicable a cada modelo depende de su publicador original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de catalogo, no de modelo) |
| Parametros totales | No disponible (los modelos referenciados van de 40M a 95B) |
| Parametros activos | No disponible (NemoChonk 95B-A7B indica 7B activos en su nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (repositorio); los modelos referenciados conservan la licencia de su publicador |
| Formato de pesos | No aplica: el repositorio solo contiene `catalog.json` con commits y hashes SHA-256 |

## Arquitectura y entrenamiento

El repositorio no define arquitectura de red neuronal alguna: es un indice de configuraciones. Cada entrada de `catalog.json` referencia un repositorio de receta (por ejemplo, `Malte-Code/Swift-Qwen4-35B-A3B-DGX-Spark-Basalt-recipe`) fijado a un commit y acompanado del SHA-256 de sus ficheros, lo que garantiza que la configuracion instalada es exactamente la auditada. Los pesos se obtienen de los publicadores originales, no de este repositorio.

Las recetas estan ajustadas para el SoC GB10 de la DGX Spark y para motores concretos: Basalt (recetas Swift Qwen4 35B-A3B y NemoChonk) y vLLM (receta Swift 1.5 / Qwen3.8 Flash-Next). Los helpers requieren ai-stack 0.2.0 o superior y se ejecutan en GPU (embeddings y reranker con vLLM) o en CPU (TTS y STT). No se proporciona informacion sobre datos de entrenamiento, tokens vistos ni tecnicas de alineacion (RLHF/DPO), ya que el repositorio no entrena modelos.

## Capacidades

- Catalogo versionado de recetas de despliegue para NVIDIA DGX Spark (GB10), con fijado a commit y verificacion por SHA-256.
- Recetas de modelo conversacional: Swift Qwen4 35B-A3B (Basalt), NemoChonk 95B-A7B basado en Mistral 5 Nano Preview (Basalt) y Swift 1.5 / Qwen3.8 Flash-Next (vLLM).
- Helpers de recuperacion: Qwen3 Embedding 0.6B para embeddings de texto y Qwen3 Reranker 0.6B para reordenar resultados de busqueda, ambos en GPU con vLLM.
- Helpers de voz: Phonon 40M en aleman para texto a voz (CPU, no comercial, requiere login) y Parakeet TDT 0.6B v3 para voz a texto (CPU).
- Metricas de rendimiento publicadas por receta: tokens/s con 1 peticion y total con 8 peticiones sobre prompts sinteticos de 8k tokens.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Despliegue reproducible en DGX Spark: usar `catalog.json` para instalar una receta concreta fijada a commit y verificar los SHA-256 de los ficheros antes de arrancar el servicio, evitando derivas de configuracion entre entornos.
- Seleccion de motor por rendimiento: comparar las cifras publicadas (Swift Qwen4 35B-A3B con Basalt a 86,5 tokens/s en 1 peticion y 295 en 8; NemoChonk a 61,3 / 168; Swift 1.5 con vLLM a 35,9 / 104) para elegir el motor y el modelo segun el presupuesto de latencia y concurrencia.
- Busqueda semantica y RAG local: combinar la receta de Qwen3 Embedding 0.6B para indexar documentos y Qwen3 Reranker 0.6B para reordenar los resultados antes de pasarlos al modelo conversacional, todo en una unica DGX Spark.
- Asistente de voz en aleman: encadenar Parakeet TDT 0.6B v3 (STT en CPU) con un modelo conversacional y Phonon 40M (TTS en CPU) para prototipos de atencion o dictado, teniendo en cuenta la restriccion no comercial del TTS.
- Referencia de ajuste fino de parametros: aunque ai-stack no se publica, los repositorios de receta sirven como documentacion de los ajustes recomendados para GB10 (por ejemplo, configuracion de vLLM o Basalt), reutilizables en despliegues propios.
- Evaluacion comparativa de motores de inferencia: reproducir las condiciones declaradas (un unico DGX Spark, prompts de 8k tokens) para contrastar Basalt frente a vLLM con cargas de 1 y 8 peticiones concurrentes.
- Gestion de dependencias en equipos pequenos: los helpers se separan por recurso (GPU con vLLM para embeddings/reranker, CPU para TTS/STT), lo que permite planificar el reparto de carga en un nodo con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El repositorio solo publica mediciones de velocidad en una DGX Spark con prompts sinteticos de 8k tokens:

| Receta | Modelo | Motor | Tokens/s, 1 peticion | Tokens/s, 8 peticiones (total) |
|---|---|---|---:|---:|
| swift-qwen4-basalt | Swift Qwen4 35B-A3B | Basalt | 86,5 | 295 |
| nemochonk-basalt | Mistral 5 Nano Preview (NemoChonk 95B-A7B) | Basalt | 61,3 | 168 |
| swift-1.5-vllm | Swift 1.5 (Qwen3.8 Flash-Next) | vLLM | 35,9 | 104 |

El autor advierte de que los modelos son distintos, por lo que la tabla compara velocidad y no calidad; las condiciones completas figuran en cada receta.

## Requisitos de hardware

- Hardware de referencia: una NVIDIA DGX Spark con SoC GB10; todas las cifras de tokens/s se midieron en ese equipo.
- Memoria: no se indica VRAM ni memoria unificada necesaria por receta en la informacion disponible.
- Modelos conversacionales: se ejecutan en la GPU del GB10 con los motores Basalt o vLLM segun la receta.
- Helpers: Qwen3 Embedding 0.6B y Qwen3 Reranker 0.6B en GPU con vLLM; Phonon 40M y Parakeet TDT 0.6B v3 en CPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ai-stack 0.2.0 o superior (herramienta privada, no publicada); las recetas emplean Basalt y vLLM. No se mencionan llama.cpp, Ollama ni TGI.
- Rendimiento: entre 35,9 y 86,5 tokens/s con una peticion y entre 104 y 295 tokens/s agregados con ocho peticiones, segun la receta.

## Comparativa con modelos similares

No disponible. El objeto comparado es un catalogo de recetas, no un modelo; la unica comparativa interna es la tabla de velocidad entre las tres recetas conversacionales recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni codigo: sin ai-stack (herramienta privada y no publicada) las recetas solo sirven como referencia de ajustes.
- Las recetas estan fijadas a commits concretos; actualizar exige revisar manualmente los cambios y los hashes SHA-256.
- Las cifras de tokens/s corresponden a prompts sinteticos de 8k tokens en una unica DGX Spark y a modelos distintos, por lo que no son comparables en calidad ni extrapolables a otras cargas.
- La receta Phonon 40M (TTS en aleman) es no comercial y requiere inicio de sesion: no apta para uso comercial.
- La licencia Apache 2.0 cubre el repositorio de catalogo; cada modelo referenciado mantiene la licencia de su publicador original, que debe verificarse por separado.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limites de contexto de los modelos referenciados en la informacion disponible.
- ai-stack 0.2.0 o superior es requisito para los helpers; versiones anteriores no los soportan.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Malte-Code/ai-stack-recipes
- Receta Swift Qwen4 35B-A3B (Basalt): https://huggingface.co/Malte-Code/Swift-Qwen4-35B-A3B-DGX-Spark-Basalt-recipe
- Receta NemoChonk (Basalt): https://huggingface.co/Malte-Code/nemochonk-basalt-recipe
- Receta Swift 1.5 / Qwen3.8 Flash-Next (vLLM): https://huggingface.co/Malte-Code/Swift-1.5-Qwen3.8-Flash-Next-DGX-Spark-vLLM-recipe
- Receta Qwen3 Embedding 0.6B: https://huggingface.co/Malte-Code/qwen3-embedding-recipe
- Receta Qwen3 Reranker 0.6B: https://huggingface.co/Malte-Code/qwen3-reranker-recipe
- Receta Phonon 40M (TTS en aleman): https://huggingface.co/Malte-Code/phonon-tts-de-recipe
- Receta Parakeet TDT 0.6B v3 (STT): https://huggingface.co/Malte-Code/parakeet-stt-recipe
