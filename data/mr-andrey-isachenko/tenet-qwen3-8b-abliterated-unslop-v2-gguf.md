# mr-andrey-isachenko/Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF es una cuantizacion en formato GGUF de un fine-tune del modelo base Qwen/Qwen3-8B, publicado por el usuario mr-andrey-isachenko dentro del proyecto Tenet. El modelo deriva de Tenet-8B-Qwen3-Unslop-v2, un ajuste realizado con el motor Lancet que el autor describe como de "de-refusal" y "de-slop" quirurgico, orientado a reducir rechazos innecesarios y respuestas genericas, y a mejorar el comportamiento conversacional, de codigo y agentico.

La ficha corresponde a la version cuantizada para llama.cpp, con receta de precision mixta protegida por CKA en lugar de un `llama-quantize` uniforme. El modelo tiene 8.190.735.360 parametros (8B), esta etiquetado para los idiomas ingles, chino y ruso, y se distribuye bajo licencia Apache-2.0. Su relevancia practica es que permite ejecutar un modelo de 8B afinado para instrucciones estrictas y uso agentico en hardware de consumo mediante Ollama, LM Studio, Jan o llama.cpp.

El autor reporta resultados en IFEval, MATH-500, GSM8K, GPQA Diamond y MMLU-Pro medidos sobre el checkpoint BF16 padre, no sobre la cuantizacion GGUF, y sin verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B; detalles de capas no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (receta de precision mixta protegida por CKA; variantes concretas no listadas en la informacion) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors del padre no incluido en este repo) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3-8B, un transformer denso de 8.190.735.360 parametros. El autor lo describe como un ajuste realizado con el motor "Lancet", con operaciones de "de-refusal" y "de-slop" quirurgicas, es decir, intervenciones orientadas a modificar el comportamiento de rechazo y a reducir respuestas genericas o de relleno. Los datasets declarados en la model card son mr-andrey-isachenko/Tenet-Contrast-TriAnchor, mr-andrey-isachenko/Tenet-Unslop-Arena-Bench y mr-andrey-isachenko/Tenet-Incident-SQL-RLVR.

La cuantizacion GGUF emplea una receta de precision mixta protegida por CKA (no se especifica el numero de bits ni el metodo exacto). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion completa del dataset, ni sobre el uso de RLHF o DPO. El autor publica un informe de sistemas con DOI (10.5281/zenodo.24845085) y un paper v4 con DOI (10.5281/zenodo.24945467) que no se han podido revisar en detalle a partir de la informacion disponible.

## Capacidades

- Generacion de texto conversacional con foco en instrucciones estrictas (IFEval reportado).
- Razonamiento matematico y aritmetico (GSM8K, MATH-500 reportados).
- Generacion de codigo y consultas SQL (segun tags `coding` y `agentic`).
- Tool calling / function calling (tag `tool-use`, orientado a agentes).
- Razonamiento multi-paso y flujos agenticos.
- Multilingue en ingles, chino y ruso.
- Modo de pensamiento declarado en la coleccion del autor ("thinking-safe"), aunque no se detalla su funcionamiento en la informacion disponible.
- No se declaran capacidades de vision ni de audio.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con instrucciones estrictas y sin rechazos innecesarios, gracias al ajuste de "de-refusal" y a un IFEval del 80,8 % en prompt-level strict accuracy.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling y el tag `coding` permiten integrarlo en flujos de revision de codigo, generacion de parches o creacion de tests dentro de un runner local.
- Asistentes de analisis SQL: el dataset Tenet-Incident-SQL-RLVR y el tag `agentic` lo hacen adecuado para generar consultas SQL sobre incidentes y esquemas conocidos, integrado en una herramienta de observabilidad.
- Agentes locales en hardware de consumo: al distribuirse en GGUF y ejecutarse con Ollama o llama.cpp, puede desplegarse en portatiles o estaciones sin GPU dedicada para tareas de automatizacion personal.
- Razonamiento matematico asistido: con un 90,9 % en GSM8K y un 72,2 % en MATH-500 reportados, es util para tutoria o resolucion de problemas paso a paso en entornos educativos.
- Evaluacion de instrucciones y formato: el buen resultado en IFEval lo hace apropiado para tareas que exigen cumplir restricciones de formato (JSON, listas, longitudes) en generacion de datos sinteticos.
- Procesamiento multilingue en ingles, chino y ruso: util para traduccion asistida o atencion en esos tres idiomas, aunque sin garantia de calidad fuera de ellos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el checkpoint BF16 padre (0-shot chat, Tenet OpenEvals con vLLM), sin verificacion independiente:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,807763 |
| IFEval | Instruction-level Strict Accuracy | 0,868106 |
| MATH-500 | Accuracy | 0,722 |
| GSM8K | Strict Match | 0,893101 |
| GSM8K | Accuracy | 0,909022 |
| GSM8K | Flexible Extract | 0,909022 |
| GPQA Diamond | Accuracy | 0,40404 |
| GPQA Diamond | Zero-shot Accuracy | 0,40404 |
| MMLU-Pro | Accuracy | 0,597222 |

No se han publicado resultados de benchmarks de la cuantizacion GGUF concreta en la informacion disponible; los valores corresponden al modelo padre en BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion. El repo ocupa 31,6 GB, lo que sugiere la inclusion de multiples variantes de cuantizacion; para un modelo de 8B, las cuantizaciones Q4_K_M suelen situarse en torno a 5-6 GB y las Q8 en torno a 8-9 GB, pero estos valores no estan confirmados en la ficha.
- GPU recomendadas: no disponible. Un modelo de 8B cuantizado en Q4 cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090; en Q8 requiere al menos 10-12 GB. No se proporcionan recomendaciones especificas del autor.
- Cabe en GPU de consumo: previsiblemente si en cuantizaciones Q4 y Q5, aunque no se confirma con datos del repo.
- Opciones de despliegue: llama.cpp, Ollama (comando `ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF:Q4_K_M`), LM Studio, Jan. El autor tambien menciona vLLM para las evaluaciones del padre BF16.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF | 8,19B | no disponible | Apache-2.0 | GGUF en HF | Fine-tune de Qwen3-8B con de-refusal/de-slop |
| Qwen/Qwen3-8B | 8,19B | no disponible en esta ficha | Apache-2.0 | safetensors y GGUF en HF | Modelo base oficial |
| Tenet-8B-Qwen3-Unslop-v2 | 8,19B | no disponible | Apache-2.0 (segun base) | BF16 en HF | Checkpoint padre del que deriva esta cuantizacion |

No se dispone de datos comparativos de rendimiento frente a otros modelos de 8B en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- Los resultados corresponden al checkpoint BF16 padre, no a la cuantizacion GGUF; la cuantizacion puede degradar ligeramente el rendimiento.
- El ajuste de "de-refusal" puede aumentar la probabilidad de generar contenido que el modelo base rechazaria; conviene revisar politicas de uso y moderacion en produccion.
- El autor comercializa un "AppSec Pro Pack" y servicios asociados; existe un posible conflicto de interes en las evaluaciones publicadas.
- La longitud de contexto no esta documentada en la informacion disponible; no debe asumirse la del Qwen3-8B base sin verificacion.
- El soporte multilingue se limita a ingles, chino y ruso; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo de 8B, es esperable en tareas de conocimiento factual (GPQA Diamond 40,4 %).
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-8B y los datasets del autor deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF
- Modelo padre BF16: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Qwen3-Unslop-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Web del proyecto: https://tenet-lab.org
- Coleccion HF Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Foundry: https://foundry.tenet-lab.org
