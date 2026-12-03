# CodeImageGen/Pictor-9B-SFT

## Resumen

Pictor-9B-SFT es un modelo de generación de imágenes por código desarrollado por CodeImageGen. En lugar de producir píxeles directamente, el modelo recibe un prompt de texto y escribe un programa JavaScript que, al renderizarse en un navegador Chrome headless, genera la imagen final. Se trata de un ajuste fino mediante SFT (supervised fine-tuning) sobre Qwen3.5-9B, con 8.953.803.264 parámetros totales y pesos en fp16 fusionados.

El modelo es relevante porque aborda la generación de imágenes desde un paradigma programático: la imagen es el resultado de ejecutar código, lo que permite composiciones deterministas y editables. Según la model card, es un modelo de comparación del artículo «Code-based Image Generation: Benchmarking, Baselines, and Improved Rewards» (arXiv:2612.02434); el modelo publicado por los autores es Pictor-27B, no este.

La arquitectura subyacente es la del transformer Qwen3.5-9B, sobre el que se aplica SFT con el dataset Pictor-SFT-35k. La licencia es Apache-2.0, la del modelo base. El repositorio ocupa 18,4 GB e incluye un cabezal MTP opcional para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B), ajuste fino SFT |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp16, pesos fusionados; incluye `model-mtp.safetensors` opcional) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso de aproximadamente 9.000 millones de parámetros. Sobre esta base se aplica un ajuste fino supervisado (SFT) sin etapa de reward model ni RL, según la tabla de configuración de la model card. Los pesos se publican fusionados en fp16.

La innovación principal no está en la arquitectura del modelo de lenguaje, sino en la modalidad de salida: el modelo genera un programa JavaScript a partir de un prompt textual, y la imagen se obtiene renderizando ese programa en Chrome headless. El entrenamiento emplea el dataset Pictor-SFT-35k. El repositorio incluye además `model-mtp.safetensors`, un cabezal MTP (multi-token prediction) opcional para decodificación especulativa. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de preferencia (DPO/RLHF).

## Capacidades

- Generación de código JavaScript a partir de prompts de texto, orientado a la creación de imágenes renderizables en navegador.
- Generación de imágenes por renderizado de código en Chrome headless (paradigma code-based image generation).
- Conversacional: el tag `conversational` sugiere soporte de interacción multi-turno, aunque no se detallan formatos de prompt.
- Decodificación especulativa opcional mediante el cabezal MTP incluido en el repositorio.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni multilingüismo explícito.

## Casos de uso

- Generación de ilustraciones deterministas en pipelines automatizados: el modelo escribe JavaScript que se renderiza de forma reproducible, lo que facilita la integración en sistemas de build y pruebas.
- Prototipado rápido de gráficos vectoriales o composiciones web: al producir código, el resultado es editable y versionable en un repositorio.
- Generación de assets para interfaces: el código JavaScript generado puede adaptarse para producir elementos gráficos reutilizables en aplicaciones web.
- Investigación en generación de imágenes basada en código: sirve como baseline de comparación frente a Pictor-27B y las ablaciones publicadas por los autores.
- Evaluación de modelos de lenguaje en tareas de síntesis de código gráfico: útil para medir la capacidad del modelo base en la generación de programas con salida visual.
- Experimentación con decodificación especulativa: el cabezal MTP permite probar técnicas de aceleración de inferencia sobre el modelo.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son de GenEval2:

| Benchmark | Métrica | Pictor-9B-SFT |
|---|---|---|
| GenEval2 | GM | 26.4 |
| GenEval2 | AM | 57.5 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 18 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16 ajustado; para cuantizaciones de 8 bits o 4 bits serían necesarias GPUs con 12-16 GB, aunque no se documentan cuantizaciones oficiales.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en fp16 con margen limitado; en GPUs de 16 GB requeriría cuantización no documentada.
- Opciones de despliegue: transformers (librería indicada en la model card); el uso documentado es `python -m grpo.t2i.eval.generate_one`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El renderizado en Chrome headless añade latencia adicional al tiempo de generación de tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Pictor-9B-SFT | 8.953.803.264 | no disponible | Apache-2.0 | Modelo de comparación, SFT sobre Qwen3.5-9B |
| Pictor-27B | no disponible | no disponible | no disponible | Modelo publicado por los autores |
| Pictor-27B-SFT | no disponible | no disponible | no disponible | Variante SFT del modelo de 27B |
| Qwen3.5-9B | ~9B | no disponible | no disponible | Modelo base sin ajuste para generación de imágenes por código |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de comparación, no el modelo publicado por los autores; para uso principal se indica Pictor-27B.
- La generación depende del renderizado en Chrome headless: requiere un entorno con navegador y el repositorio de renderizado, que aún no está publicado («coming soon»).
- No se documentan los idiomas soportados, por lo que el comportamiento multilingüe es incierto.
- No se documenta la longitud de contexto ni el formato de prompt conversacional.
- Riesgo de alucinación en el código generado: programas JavaScript inválidos o con errores de renderizado pueden producir imágenes vacías o incorrectas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3.5-9B.
- El rendimiento en GenEval2 (GM 26.4, AM 57.5) es limitado y debe interpretarse en el contexto del artículo, no como calidad de imagen fotorrealista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CodeImageGen/Pictor-9B-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo principal: https://huggingface.co/CodeImageGen/Pictor-27B
- Variante SFT del 27B: https://huggingface.co/CodeImageGen/Pictor-27B-SFT
- Ablación IR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-IR
- Ablación PR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-PR
- Ablación avgR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-avgR
- Pictor-9B: https://huggingface.co/CodeImageGen/Pictor-9B
- Dataset: https://huggingface.co/datasets/CodeImageGen/Pictor-SFT-35k
- Paper: https://arxiv.org/abs/2612.02434
- Página del proyecto: https://codeimagegen.github.io
