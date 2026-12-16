# KrynexLabs/SmolLM2-135M-GGUF

## Resumen

SmolLM2-135M-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo base SmolLM2-135M, publicado por KrynexLabs (KrynexAI) a partir del checkpoint original de HuggingFaceTB. El modelo subyacente es un transformer autoregresivo de 135 millones de parametros disenado por Hugging Face para ejecucion en dispositivo (on-device), con una ventana de contexto de 8.000 tokens y licencia Apache 2.0.

Su relevancia practica radica en que los ficheros GGUF permiten ejecutar el modelo con llama.cpp, LM Studio, Ollama y otros runtimes compatibles en CPU o GPU de gama muy baja, con tamanos que van de ~84 MB (Q2_K) a ~258 MB (F16). Es un modelo de texto en ingles, orientado a tareas ligeras de generacion y a experimentacion con modelos compactos, no a cargas de produccion exigentes.

Esta ficha describe tanto la cuantizacion GGUF publicada por KrynexLabs como las caracteristicas del modelo base SmolLM2-135M, ya que la model card incluye la documentacion completa del modelo original de HuggingFaceTB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (decoder-only), familia SmolLM2 |
| Parametros totales | 135 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.000 tokens (segun la evaluacion del modelo base, "SmolLM2-135M-8k") |
| Tipos de cuantizacion | IQ4_XS, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, F16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base original se distribuye en safetensors via transformers |

## Arquitectura y entrenamiento

El modelo base SmolLM2-135M es un transformer decoder-only de 135 millones de parametros. Segun la model card del modelo original, fue entrenado sobre 2 billones (2T) de tokens con una combinacion de datasets que incluye FineWeb-Edu, DCLM y The Stack, junto con datasets filtrados propios de Hugging Face. La familia SmolLM2 se publica en tres tamanos: 135M, 360M y 1.7B.

La version instruct del modelo se obtuvo mediante supervised fine-tuning (SFT) sobre datasets publicos y propios (smol-smoltalk), seguido de Direct Preference Optimization (DPO) con UltraFeedback. La model card indica que la version instruct soporta reescritura de texto, resumen y function calling, aunque especifica que el function calling esta disponible para el modelo de 1.7B. El repositorio de KrynexLabs contiene unicamente las cuantizaciones GGUF del checkpoint base SmolLM2-135M; no se indica que se haya realizado ningun fine-tuning adicional sobre el modelo.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento basico y conocimiento general, con rendimiento limitado por el tamano del modelo (ver benchmarks).
- Capacidad muy limitada de matematicas y resolucion de problemas aritmeticos (GSM8K 5-shot de 1,4 en el modelo base).
- No se documenta soporte de tool calling ni function calling para el tamano 135M; la model card lo menciona solo para el modelo de 1.7B.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think).
- Compatible con endpoints OpenAI mediante `llama-server`.

## Casos de uso

- Prototipado rapido de pipelines de generacion de texto en local: al ocupar menos de 150 MB en cuantizacion Q8_0, permite iterar sobre prompts y plantillas sin depender de GPU ni de servicios externos.
- Educacion y aprendizaje sobre LLM: el modelo es lo bastante pequeno para inspeccionar su comportamiento, medir latencia y entender el impacto de la cuantizacion (comparar Q2_K frente a Q8_0) en un entorno controlado.
- Generacion de texto en dispositivos con recursos muy limitados: puede ejecutarse en Raspberry Pi, moviles o CPUs sin aceleracion, gracias a los ficheros GGUF de 84-138 MB.
- Autocompletado y continuacion de texto en herramientas de desarrollo: con `llama-server` exponiendo una API compatible con OpenAI, se puede integrar como backend de continuacion en editores o scripts.
- Clasificacion y etiquetado ligero de texto en ingles: tareas de extraccion simple o generacion de resumenes cortos donde no se requiere alta precision.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes del mismo modelo, lo que permite medir la degradacion de calidad y el ahorro de memoria entre IQ4_XS, Q4_K_M, Q8_0 y F16 en un caso reproducible.
- Filtrado y preprocesado de datos en pipelines offline: generacion de descripciones o etiquetas para lotes de documentos en ingles sin coste de API.

## Benchmarks y rendimiento

Resultados publicados en la model card para el modelo base SmolLM2-135M (evaluacion zero-shot salvo indicacion):

| Metrica | SmolLM2-135M-8k | SmolLM-135M |
|---|---|---|
| HellaSwag | 42,1 | 41,2 |
| ARC (Average) | 43,9 | 42,4 |
| PIQA | 68,4 | 68,4 |
| MMLU (cloze) | 31,5 | 30,2 |
| CommonsenseQA | 33,9 | 32,7 |
| TriviaQA | 4,1 | 4,3 |
| Winogrande | 51,3 | 51,3 |
| OpenBookQA | 34,6 | 34,0 |
| GSM8K (5-shot) | 1,4 | 1,0 |

Resultados de la version instruct:

| Metrica | SmolLM2-135M-Instruct | SmolLM-135M-Instruct |
|---|---|---|
| IFEval (Average prompt/inst) | 29,9 | 17,2 |
| MT-Bench | 1,98 | 1,68 |

No se han publicado resultados de benchmarks especificos para las cuantizaciones GGUF de KrynexLabs en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~84 MB (Q2_K) y ~258 MB (F16) solo para los pesos; el consumo total en runtime es algo mayor por el contexto KV y el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer es suficiente; el modelo cabe holgadamente en tarjetas como RTX 3060, RTX 4090 o incluso iGPU. Tambien funciona en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna, y tambien en CPU y dispositivos embebidos.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio, Ollama y otros runtimes compatibles con GGUF. El modelo base original puede cargarse con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SmolLM2-135M (GGUF, KrynexLabs) | 135M | 8.000 tokens | Apache 2.0 | GGUF | Cuantizaciones del base; solo ingles |
| SmolLM-135M | 135M | No disponible | Apache 2.0 | Safetensors | Generacion anterior; peor rendimiento en MMLU e IFEval |
| SmolLM2-360M | 360M | 8.000 tokens (segun familia) | Apache 2.0 | Safetensors | Mismo linaje, mayor capacidad |
| SmolLM2-1.7B | 1.7B | 8.000 tokens (segun familia) | Apache 2.0 | Safetensors | Soporta function calling segun la model card |

No se dispone de datos de benchmarks de otros modelos comparables de 135M en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse sobre datos web en ingles, es esperable heredar sesgos de esos corpus.
- Riesgo de alucinacion: alto en relacion con modelos de mayor tamano; el rendimiento en MMLU (31,5) y GSM8K (1,4) indica conocimiento factual y capacidad matematica muy limitadas.
- Limitaciones de contexto o idioma: solo ingles; contexto de 8.000 tokens; no se documenta soporte multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; el repositorio de KrynexLabs indica que la arquitectura, el entrenamiento y las evaluaciones pertenecen a HuggingFaceTB.
- Caveats para produccion: la model card indica explicitamente que este repositorio no es la release original en Transformers/Safetensors; las cuantizaciones GGUF pueden degradar la calidad respecto al modelo base, especialmente en Q2_K y Q3_K_S. No se documenta soporte de tool calling en el tamano 135M. El modelo no es adecuado para tareas que requieran razonamiento complejo, matemáticas o conocimiento factual fiable.

## Enlaces

- Repositorio GGUF: https://huggingface.co/KrynexLabs/SmolLM2-135M-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Paper SmolLM2: https://arxiv.org/abs/2502.02737
- Dataset SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset function calling: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Dataset DPO: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Codigo de fine-tuning: https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2
- Herramienta de evaluacion: https://github.com/huggingface/lighteval
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
