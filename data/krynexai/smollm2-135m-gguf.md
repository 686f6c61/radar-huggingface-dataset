# KrynexAI/SmolLM2-135M-GGUF

## Resumen

KrynexAI/SmolLM2-135M-GGUF es un repositorio de cuantizaciones en formato GGUF del modelo SmolLM2-135M, publicado por KrynexLabs (KrynexAI) a partir del checkpoint base de HuggingFaceTB. No es una release original: la arquitectura, el entrenamiento y las evaluaciones corresponden a Hugging Face. El modelo es un transformer causal de 134.515.008 parámetros, pensado para ejecución en dispositivo (on-device) en entornos con recursos muy limitados.

El modelo base SmolLM2-135M forma parte de la familia SmolLM2 (135M, 360M y 1,7B), entrenada sobre 2 billones de tokens con una mezcla de FineWeb-Edu, DCLM, The Stack y conjuntos filtrados propios. La versión GGUF permite desplegar el modelo con llama.cpp, llama-server, LM Studio u Ollama en CPU o GPU, con ficheros que van desde ~84 MB (Q2_K) hasta ~258 MB (F16).

Su relevancia es práctica: es uno de los pocos modelos de este tamaño con licencia Apache 2.0, pesos abiertos y soporte de runtimes estándar, útil como bloque de pruebas para pipelines de cuantización, prototipado de generación de texto en local y validación de infraestructura de inferencia antes de escalar a modelos mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) |
| Parametros totales | 134.515.008 (~135M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el base evaluado en la model card se etiqueta como SmolLM2-135M-8k) |
| Tipos de cuantizacion | IQ4_XS, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, F16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo derivado del base en Transformers/Safetensors) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only con 134.515.008 parámetros. El checkpoint base SmolLM2-135M fue entrenado sobre 2 billones de tokens con una combinación de FineWeb-Edu, DCLM, The Stack y conjuntos filtrados adicionales. La model card cita la creación de la versión instruct mediante SFT (supervised fine-tuning) con conjuntos públicos y propios, seguida de DPO con UltraFeedback; el modelo instruct añade tareas de reescritura, resumen y function calling (este último indicado expresamente para el modelo de 1,7B).

El repositorio de KrynexAI no modifica la arquitectura ni el entrenamiento: únicamente publica 12 cuantizaciones GGUF generadas con llama.cpp. La ficha de la model card no detalla los datos de tokens exactos ni la composición del dataset de cada cuantización, y no se indica que se haya aplicado decodificación especulativa u otras optimizaciones de decodificación.

## Capacidades

- Generación de texto en inglés (pipeline: text-generation).
- Razonamiento básico y conocimiento de dominio general dentro de las limitaciones propias de un modelo de 135M.
- Generación de código limitada; el base cita The Stack en el entrenamiento, pero no se reportan resultados de HumanEval ni similares.
- Soporte de cuantización para ejecución en CPU/GPU con llama.cpp, llama-server y runtimes compatibles GGUF (LM Studio, Ollama).
- No se documenta soporte de tool calling, function calling ni modo agente en la model card disponible.
- No se documenta visión, audio ni modo thinking (etiquetas think) para este tamaño.
- Capacidades multilingües: únicamente inglés.

## Casos de uso

- Prototipado de pipelines de generación de texto en local: el tamaño (84–258 MB según cuantización) permite integrar el modelo en scripts de prueba con llama-cli o llama-server sin dependencia de API externa.
- Validación de infraestructura de inferencia: sirve como modelo de humo para verificar que una instalación de llama.cpp, LM Studio u Ollama funciona correctamente antes de desplegar modelos mayores.
- Experimentos de cuantización: el repositorio ofrece 12 variantes (IQ4_XS, Q2_K a Q8_0 y F16) para medir el compromiso entre tamaño, latencia y calidad percibida sin salir de un mismo modelo base.
- Generación de texto en entornos embebidos o con CPU: al ser pequeño y Apache 2.0, es viable en dispositivos sin GPU dedicada para tareas de continuación de texto o plantillas.
- Educación e investigación sobre transformers: la memoria reportada por el base en bfloat16 (~723,56 MB) permite ejecutarlo en entornos de laboratorio y analizar su comportamiento.
- Demostraciones de inferencia local con servidor OpenAI-compatible: llama-server permite exponer una API local para pruebas de integración de clientes.

## Benchmarks y rendimiento

Resultados publicados en la model card del modelo base (SmolLM2-135M):

| Metrica | SmolLM2-135M-8k | SmolLM-135M |
|---|---:|---:|
| HellaSwag | 42.1 | 41.2 |
| ARC (media) | 43.9 | 42.4 |
| PIQA | 68.4 | 68.4 |
| MMLU (cloze) | 31.5 | 30.2 |
| CommonsenseQA | 33.9 | 32.7 |
| TriviaQA | 4.1 | 4.3 |
| Winogrande | 51.3 | 51.3 |
| OpenBookQA | 34.6 | 34.0 |
| GSM8K (5-shot) | 1.4 | 1.0 |

| Metrica (modelo instruct) | SmolLM2-135M-Instruct | SmolLM-135M-Instruct |
|---|---:|---:|
| IFEval (media prompt/inst) | 29.9 | 17.2 |
| MT-Bench | 1.98 | 1.68 |

No se han publicado resultados de benchmarks específicos para las cuantizaciones GGUF de KrynexAI en la información disponible.

## Requisitos de hardware

- Inferencia cuantizada: ~84 MB (Q2_K, Q3_K_S), ~101 MB (Q4_K_M), ~138 MB (Q8_0) y ~258 MB (F16).
- Inferencia en el modelo base con bfloat16: ~723,56 MB de huella de memoria según la model card.
- Cabe en cualquier GPU consumer y en CPU: incluso una gráfica integrada o una RTX 4090 están sobradamente dimensionadas; una A100 o H100 no son necesarias.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server con API OpenAI-compatible), LM Studio y Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| SmolLM2-135M-GGUF (este) | 135M | No disponible (base 8k) | Benchmarks del base; sin evaluación específica GGUF | Apache 2.0 | 12 cuantizaciones GGUF |
| SmolLM-135M (predecesor) | 135M | No disponible | Inferior en HellaSwag, ARC, MMLU, CommonsenseQA, IFEval y MT-Bench | Apache 2.0 | Hugging Face |
| SmolLM2-360M | 360M | No disponible | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B | 1.7B | No disponible | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgos en la model card; al entrenarse con datos web (FineWeb-Edu, DCLM), es probable la presencia de sesgos típicos de corpus web.
- Alucinación: con 135M parámetros y MMLU de 31,5, la fiabilidad factual es baja; adecuado para pruebas técnicas, no para contenido factual de producción.
- Idioma: únicamente inglés; no hay soporte multilingüe documentado.
- Contexto: la longitud exacta del modelo GGUF no está documentada; la etiqueta de evaluación del base es SmolLM2-135M-8k.
- Licencia: Apache 2.0 permite uso comercial, pero el repositorio es una cuantización de terceros y el autor delega arquitectura, entrenamiento y evaluaciones en HuggingFaceTB.
- Producción: no se han publicado evaluaciones del efecto de las cuantizaciones sobre la calidad; además, las herramientas GGUF (llama.cpp, LM Studio, Ollama) tienen versiones cambiantes.
- El modelo base no está entrenado específicamente como servidor de herramientas; no se documenta tool calling ni comportamiento de agente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KrynexAI/SmolLM2-135M-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Paper SmolLM2: https://arxiv.org/abs/2502.02737
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Dataset UltraFeedback: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset Synth-APIGen-v0.1: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Código de fine-tuning: https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2
