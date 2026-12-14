# JasonKrijgsman/ministral-3-8b-halo-docproof

## Resumen

Ministral-3-8B Halo DocProof es un ajuste fino mediante LoRA del modelo Mistral Ministral-3-8B-Instruct-2512-BF16, desarrollado por JasonKrijgsman para la competición White Circle Halo (pista `ft-mistral`, con las pistas asociadas `firecrawl` y `nebius`). El objetivo concreto del modelo es la respuesta técnica a preguntas sobre documentación de librerías de Python, con citación verificable del fragmento exacto de la documentación y con capacidad de abstenerse cuando la respuesta no está respaldada por el corpus.

El ajuste se realizó con un LoRA de rango 16 aplicado únicamente a la torre de lenguaje (patrón `.*language_model.*`, con 0 claves LoRA en visión o proyector sobre 476 tensores verificados), sobre datos extraídos con Firecrawl de la documentación oficial de librerías de Python y pares de QA verificados y de abstención generados en Nebius Token Factory mediante un generador (`Qwen/Qwen3-30B-A3B-Instruct-2507`) y un auditor (`openai/gpt-oss-120b`).

El modelo es relevante como ejemplo de ajuste orientado a fiabilidad y abstención en dominios documentales: según la model card, mejora la precisión conjunta con fundamento documental del 72,17% al 83,34% en 218 ítems de librerías no vistas y reduce a la mitad la tasa de alucinación en abstención (del 5,80% al 2,90%). El repositorio ocupa 0,1 GB, lo que sugiere que contiene solo los pesos del adaptador LoRA y no el modelo completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Ministral-3-8B-Instruct) con adaptador LoRA de rango 16 en la torre de lenguaje |
| Parámetros totales | 8 000 millones (modelo base); tamaño del adaptador no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA; repo de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Instruct-2512-BF16, un transformer de 8 000 millones de parámetros con torre de visión y proyector multimodal, y aplica sobre él un ajuste fino supervisado (SFT) mediante LoRA de rango 16 restringido a las capas de la torre de lenguaje. Según la model card, la verificación sobre 476 claves de tensor confirma 0 claves LoRA en visión o proyector, de modo que las capacidades visuales del modelo base quedan intactas. El entrenamiento se ejecutó con la versión 1.3.0 sin modificar del framework Halo (`scripts/training/sft.py`).

Los datos de entrenamiento combinan dos fuentes. Por un lado, documentación oficial de librerías de Python extraída con Firecrawl, donde la ablación causal sobre 200 URL indica que la extracción estructurada preserva 1,243 veces más spans de identificadores de código y 38,0 veces más delimitadores de código en línea que el scraping de HTML en bruto. Por otro lado, pares de QA verificados y pares de abstención generados en Nebius Token Factory con un generador (`Qwen/Qwen3-30B-A3B-Instruct-2507`) y un auditor (`openai/gpt-oss-120b`). La ablación causal de Nebius frente a un control de plantilla determinista sobre el mismo corpus de Firecrawl arroja una ventaja de +20,19 puntos porcentuales (83,34% frente a 63,15%, p < 0,0001). No se detalla el número total de tokens de entrenamiento ni la composición porcentual del dataset.

## Capacidades

- Respuesta técnica a preguntas sobre documentación de librerías de Python, con extracción de spans exactos de la documentación fuente.
- Citación con fundamento documental (citation-grounded QA): el modelo asocia cada respuesta a fragmentos verificables del corpus.
- Abstención calibrada: cuando la documentación no respalda una respuesta, el modelo declina responder en lugar de alucinar.
- Razonamiento multi-turno sobre documentación técnica, heredado del modelo base Instruct.
- Capacidades multimodales del modelo base (torre de visión y proyector) preservadas al no haberse ajustado esas capas, aunque el ajuste no las entrena específicamente.
- Soporte de tool calling y function calling: no confirmado en la información proporcionada para este ajuste.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de documentación para desarrolladores: el modelo responde preguntas sobre APIs de librerías de Python citando el fragmento exacto de la documentación, lo que permite al usuario verificar la respuesta en la fuente original.
- Generación de ejemplos de código verificados: al preservar identificadores y delimitadores de código en el corpus de entrenamiento, puede producir fragmentos de código alineados con la API documentada y señalar la referencia correspondiente.
- Sistemas de QA con abstención en soporte técnico: en entornos donde una respuesta incorrecta es costosa, la tasa de alucinación en abstención del 2,90% permite desplegarlo como primera línea con escalado a humanos cuando el modelo declina.
- Auditoría de documentación interna: puede usarse para comprobar si una pregunta frecuente está cubierta por la documentación existente, detectando huecos documentales a partir de las abstenciones.
- Evaluación de pipelines de extracción web: el modelo sirve como referencia para medir la calidad de un corpus extraído con Firecrawl frente a scraping en bruto, dado el efecto medido sobre la preservación de spans de código.
- Investigación sobre calibración y abstención: como artefacto reproducible de un ajuste LoRA con ablaciones causales publicadas, es útil para estudiar técnicas de reducción de alucinación en dominios documentales.
- Base para ajustes posteriores en dominios específicos: al ser un adaptador LoRA de rango 16 sobre un modelo Apache 2.0, puede componerse o reentrenarse para otras librerías o lenguajes con coste reducido.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 218 ítems de librerías no vistas (`pandas`, `aiohttp`, `rich`, `alembic`), media de 3 semillas:

| Métrica | Modelo base | Ministral-3-8B Halo DocProof | Diferencia |
|---|---|---|---|
| Precisión conjunta con fundamento documental | 72,17% | 83,34% | +11,17 pp (bootstrap emparejado +11,09 pp, p < 0,0001) |
| Tasa de alucinación en abstención | 5,80% | 2,90% | −2,90 pp |
| Extracción exacta de span sin abstención | 86,58% | 91,50% | +4,92 pp |

Ablaciones causales:

| Ablación | Resultado |
|---|---|
| Nebius Token Factory frente a control de plantilla determinista (mismo corpus Firecrawl) | 83,34% frente a 63,15% (+20,19 pp, p < 0,0001) |
| Firecrawl (200 URL) frente a scraping de HTML en bruto | 1,243× spans de identificadores de código; 38,0× preservación de delimitadores de código en línea |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El repositorio contiene únicamente el adaptador LoRA (0,1 GB); para inferencia es necesario cargar el modelo base Ministral-3-8B-Instruct-2512-BF16.
- VRAM estimada para el modelo base en BF16: aproximadamente 16 GB de pesos, más overhead de activaciones y KV cache; el total exacto no está disponible.
- En cuantización de 8 bits, el modelo base requeriría del orden de 8-9 GB; en 4 bits, del orden de 5-6 GB (estimaciones para 8 000 millones de parámetros, no confirmadas para este modelo).
- GPU recomendadas: A100 40/80 GB o H100 para BF16 con contexto largo; RTX 4090 (24 GB) para BF16 justo o cuantizado; RTX 3090/4080 para cuantizaciones de 8 y 4 bits.
- Opciones de despliegue: al ser un adaptador LoRA sobre un modelo Mistral, es compatible con stacks que soportan adaptadores PEFT, como vLLM con LoRA, TGI o transformers + PEFT; llama.cpp/Ollama requerirían fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-8B Halo DocProof | 8 000 M (LoRA rango 16) | No disponible | QA documental con citación y abstención | Apache 2.0 | Hugging Face (adaptador) |
| Ministral-3-8B-Instruct-2512 (base) | 8 000 M | No disponible | Instrucción general multimodal | Apache 2.0 (según model card del ajuste) | Hugging Face (Mistral) |
| Qwen3-30B-A3B-Instruct-2507 | 30 000 M totales (MoE) | No disponible | Instrucción general; usado como generador de datos | No disponible en esta ficha | Hugging Face |
| gpt-oss-120b | 120 000 M | No disponible | Instrucción general; usado como auditor de datos | No disponible en esta ficha | Hugging Face (OpenAI) |

La comparación de rendimiento entre estos modelos en la tarea de QA documental no está disponible más allá de los datos de ablación de la propia model card.

## Limitaciones y advertencias

- El ajuste está especializado en documentación de librerías de Python extraída con Firecrawl; su comportamiento fuera de ese dominio no está evaluado.
- Los resultados publicados proceden de la propia model card del autor y no han sido replicados de forma independiente.
- El repositorio contiene solo el adaptador LoRA; no es un modelo autónomo y requiere el modelo base Ministral-3-8B-Instruct-2512-BF16.
- El modelo conserva los sesgos del modelo base Mistral, no documentados en la información disponible.
- Aunque la tasa de alucinación en abstención se reduce al 2,90%, sigue existiendo riesgo de respuestas incorrectas o citas mal atribuidas en producción.
- La longitud de contexto soportada y los idiomas cubiertos no están especificados; el corpus de entrenamiento parece centrado en documentación en inglés.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y de los datos de entrenamiento derivados de documentación de terceros.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- No se documentan evaluaciones de seguridad, robustez ante prompt injection ni comportamiento en tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JasonKrijgsman/ministral-3-8b-halo-docproof
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Generador de datos de QA: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Auditor de datos de QA: https://huggingface.co/openai/gpt-oss-120b
- Firecrawl: https://firecrawl.dev
- Nebius Token Factory: https://nebius.com/token-factory
