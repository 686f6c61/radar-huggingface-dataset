# faur-ai/LLMic

## Resumen

LLMic es un modelo de lenguaje fundacional bilingüe rumano-inglés de 3.000 millones de parámetros, entrenado desde cero por el equipo faur-ai (investigadores vinculados a la Universidad Politécnica de Bucarest y al proyecto RoNLP). Se trata de un transformer decoder-only denso basado en la arquitectura Llama 2, con 24 capas, dimensión de embedding de 2.560 y ventana de contexto de 2.048 tokens. Su relevancia radica en ser el primer modelo fundacional rumano-inglés entrenado íntegramente desde cero con datos propios (300.000 millones de tokens en rumano y 700.000 millones en inglés), lo que lo convierte en una alternativa soberana frente a modelos multilingües genéricos para tareas en rumano.

El modelo se distribuye en formato safetensors bajo licencia Apache 2.0, con pesos de ~2,94 mil millones de parámetros (11,7 GB en el repositorio). Está pensado como base para investigación y aplicaciones generativas en rumano, y sus resultados en traducción automática inglés-rumano (WMT16) superan a modelos mucho mayores como Llama-3.1-8B-Instruct o Mistral-7B-Instruct-v0.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (estilo Llama 2) |
| Parametros totales | 2.936.138.240 (~2,94B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/INT8 no documentadas en la model card) |
| Idiomas soportados | Rumano (ro) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Especificaciones arquitectónicas adicionales declaradas por el autor:

| Parametro | Valor |
|---|---|
| Numero de capas | 24 |
| Dimension de embedding | 2.560 |
| Tamano oculto FFN | 10.240 |
| Numero de cabezas de atencion | 20 |
| Numero de cabezas KV | 5 (GQA) |
| Funcion de activacion | SiLU |
| Codificacion posicional | RoPE (Θ = 500.000) |
| Normalizacion | RMSNorm (ε = 10⁻⁵) |
| Embeddings atados | No |

## Arquitectura y entrenamiento

LLMic sigue la arquitectura Llama 2: transformer decoder-only denso con atención de grupo de consultas (GQA, 20 cabezas de consulta y 5 cabezas KV), RoPE con theta elevado (500.000, lo que facilita la extensión de contexto), RMSNorm y activación SiLU. Con 24 capas y dimensión de embedding de 2.560, el modelo tiene ~2,94B de parámetros no atados. No emplea mezcla de expertos ni mecanismos híbridos SSM.

El entrenamiento se realizó desde cero sobre un corpus bilingüe: aproximadamente 300.000 millones de tokens en rumano (621 GB de fuentes web más 10 GB de discusiones, datos curados y corpus paralelos) y 700.000 millones de tokens en inglés (FineWebEdu y un subconjunto de Dolma de 109 GB). El dataset asociado se publica como `faur-ai/fulg`. La model card no documenta explícitamente si hubo fases de RLHF, DPO o ajuste por instrucciones; el modelo se presenta como base preentrenada, no como modelo instruct.

## Capacidades

- Generación de texto en rumano e inglés con calidad de modelo base.
- Modelado de lenguaje y continuación de texto (no está ajustado para seguir instrucciones de forma nativa).
- Traducción automática inglés-rumano, con resultados destacados en WMT16 (ver sección de benchmarks).
- Razonamiento básico y conocimiento del mundo derivado del preentrenamiento, limitado por su tamaño de 3B.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado; al ser un modelo base sin ajuste instruct, no se recomienda su uso directo en flujos agénticos sin fine-tuning.
- Capacidades multilingües limitadas a rumano e inglés.
- No dispone de visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Traducción automática inglés-rumano: el modelo obtiene 41,01 en WMT16, superando a mBART y a modelos de 7-8B ajustados por instrucciones; puede desplegarse como motor de traducción para contenidos corporativos o administración pública rumana.
- Generación de texto en rumano: continuación y redacción de textos con 2.048 tokens de contexto, útil para elaboración de borradores, resúmenes de documentos cortos y generación de contenido editorial.
- Base para fine-tuning específico del dominio: al ser un modelo base Apache 2.0 entrenado desde cero en rumano, es adecuado como punto de partida para ajustar modelos de atención al cliente, clasificación o extracción de información en rumano.
- Investigación en PLN rumano: referencia reproducible para estudios de escalado, tokenización y evaluación de modelos fundacionales en lenguas de recursos medios.
- Completado de código y documentación técnica bilingüe: con 700B tokens de inglés en el preentrenamiento (FineWebEdu, Dolma), puede asistir en autocompletado y generación de documentación técnica en inglés y rumano.
- Sistemas de preguntas y respuestas sobre corpus cerrados: combinado con recuperación (RAG) y una ventana de 2.048 tokens, puede responder preguntas sobre documentación interna en rumano.
- Preprocesamiento y normalización de texto rumano: generación de variantes, corrección de estilo o reformulación en pipelines de datos.

## Benchmarks y rendimiento

El único benchmark publicado en la model card es la traducción inglés-rumano en WMT16:

| Modelo | WMT16 EN-RO (score) |
|---|---|
| LLMic | 41,01 |
| mBART | 38,50 |
| Llama-3.1-8B-Instruct | 29,02 |
| RoMistral-7b-Instruct | 27,70 |
| RoLlama3-8b-Instruct | 27,31 |
| Mistral-7B-Instruct-v0.2 | 26,19 |
| RoGemma-7b-Instruct | 25,96 |
| Gemma-1.1-7b-it | 25,48 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de razonamiento o código en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: ~6 GB de pesos más overhead de KV cache (GQA con 5 cabezas KV y contexto de 2.048 tokens reduce el coste de caché frente a MHA).
- VRAM estimada en cuantización INT8: ~3 GB; en INT4 (si se generan cuantizaciones GGUF con llama.cpp): ~2 GB.
- GPU recomendadas para producción: A100 40GB, H100, L40S o A10G para servir en FP16 con lotes moderados.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en FP16 con margen amplio; en RTX 3060/4060 (8-12 GB) en INT8 o INT4.
- Opciones de despliegue: transformers (código de ejemplo en la model card), vLLM y TGI para serving en FP16; llama.cpp u Ollama si se generan conversiones GGUF (no publicadas oficialmente).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento WMT16 EN-RO |
|---|---|---|---|---|---|
| LLMic | ~2,94B | 2.048 | ro, en | Apache 2.0 | 41,01 |
| Llama-3.1-8B-Instruct | 8B | 128K | multilingüe | Llama 3.1 Community | 29,02 |
| RoMistral-7b-Instruct | 7B | 32K | ro, en | Apache 2.0 (derivada de Mistral) | 27,70 |
| RoLlama3-8b-Instruct | 8B | 8K | ro, en | Llama 3 Community | 27,31 |
| mBART | ~610M | 1.024 | multilingüe | MIT | 38,50 |

LLMic es el único de la comparativa entrenado desde cero con corpus rumano propio; los modelos Ro* son ajustes sobre bases multilingües. Su ventaja en traducción EN-RO contrasta con su menor tamaño de contexto (2.048 frente a 8K-128K) y la ausencia de ajuste instruct.

## Limitaciones y advertencias

- Es un modelo base preentrenado: no sigue instrucciones de forma fiable sin fine-tuning o prompting cuidadoso.
- Ventana de contexto corta (2.048 tokens) para estándares actuales; no apto para tareas que requieran documentos largos sin técnicas de chunking.
- Cobertura lingüística restringida a rumano e inglés; el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación inherente a un modelo de 3B sin alineación por RLHF/DPO.
- Sesgos potenciales derivados de los corpus web (621 GB de fuentes web rumanas y FineWebEdu/Dolma en inglés); no se documenta análisis de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero la model card exige citar el paper SYNASC 2025 en cualquier trabajo que use o derive del modelo.
- No se han publicado cuantizaciones oficiales (GGUF, AWQ, GPTQ); el despliegue en hardware limitado requiere conversión propia.
- No se documentan evaluaciones en tareas de código, matemáticas o razonamiento, por lo que su uso en esos dominios es incierto.

## Enlaces

- Hugging Face: https://huggingface.co/faur-ai/LLMic
- Dataset de entrenamiento: https://huggingface.co/datasets/faur-ai/fulg
- Paper (DOI): https://doi.org/10.1109/SYNASC69064.2025.00031
- Referencia del paper: Bădoiu, V.-A., Gherghescu, A. M., Agache, A., Dumitru, M.-V., Raiciu, C. "LLMic: Building a Romanian Foundation Language Model", SYNASC 2025, pp. 168-175.
