# KeremTT/paladin-v3

## Resumen

Paladin v3 es un ajuste fino mediante QLoRA del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario KeremTT, orientado a la asistencia educativa en turco. El modelo parte de una base densa de 4.022 millones de parámetros y hereda la ventana de contexto y el tokenizador del Qwen3-4B original. Su entrenamiento incorpora ejemplos de respuesta con citas a fuentes numeradas y de invocación de una herramienta de cálculo, lo que lo diferencia de un simple ajuste conversacional genérico.

El modelo se distribuye en tres formatos: pesos LoRA (r=16, alpha=32, aplicados a todas las capas lineales), un GGUF cuantizado en 4 bits (Q4_K_M, aproximadamente 2,5 GB) y un Modelfile para Ollama. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las del modelo base.

Es relevante ahora principalmente como referencia histórica: el propio autor lo marca como archivado y recomienda la versión v5, que añade SFT más DPO y soporte para 13 herramientas. Paladin v3 sirve, por tanto, como caso de estudio de un pipeline de ajuste educativo de bajo coste sobre un modelo de 4B, y como punto de partida reproducible para quien quiera continuar el linaje v4/v5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B-Instruct-2507) con adaptadores LoRA |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits); pesos LoRA en precision original |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA), GGUF (Q4_K_M), Modelfile para Ollama |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-4B-Instruct-2507, un transformer denso decoder-only de 4.022 millones de parámetros. Sobre esa base se aplicó un ajuste fino con QLoRA: cuantización de la base a 4 bits durante el entrenamiento y adaptadores de bajo rango con r=16 y alpha=32 insertados en todas las capas lineales. El resultado es un adaptador ligero que se puede fusionar con la base o cargar por separado.

Los datos de entrenamiento, parcialmente publicados en el dataset `KeremTT/paladin-v3-egitim`, incluyen ejemplos de respuesta fundamentada con citas numéricas entre corchetes y ejemplos de invocación de una herramienta de cálculo. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO; el autor indica que la v5 posterior sí incorpora DPO, lo que sugiere que v3 se limita a SFT. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en turco e inglés, con especialización en contextos educativos.
- Respuestas fundamentadas con citas a fuentes numeradas (`[1]`, `[2]`), útiles para tareas de estudio con material de referencia.
- Invocación de una herramienta de cálculo, entrenada explícitamente en el dataset.
- Razonamiento multi-turno heredado del Qwen3-4B-Instruct-2507.
- Capacidad de continuación del linaje: los pesos LoRA sirven como punto de partida para las versiones v4 y v5.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Tutor educativo en turco: el modelo responde preguntas de estudio citando fuentes numeradas, lo que permite al estudiante verificar cada afirmación contra el material original.
- Asistente de resolución de problemas con calculadora: al estar entrenado en invocación de una herramienta de cálculo, encaja en flujos donde el modelo delega operaciones aritméticas en un ejecutor externo.
- Base para ajustes posteriores: los adaptadores LoRA (r=16) son un punto de partida documentado para quien quiera reproducir o continuar el linaje v4/v5 con recursos limitados.
- Despliegue local en Ollama: el repositorio incluye un Modelfile y un GGUF Q4_K_M de unos 2,5 GB, lo que permite ejecutarlo en portátiles con GPU modesta o incluso en CPU.
- Prototipado de asistentes bilingües turco-inglés: útil para validar pipelines de atención al cliente o soporte interno en empresas con operación en Turquía.
- Investigación sobre ajuste eficiente: sirve como referencia de un pipeline QLoRA completo (dataset, adaptadores, cuantización y empaquetado) para estudiar costes y resultados en modelos de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 3-4 GB, suficiente para GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti o superiores.
- En precisión bf16 completa (base fusionada con adaptadores): en torno a 8-9 GB de VRAM, viable en RTX 4070/4080, A10G o A100.
- Cabe en GPU de consumo: sí, en formato GGUF Q4_K_M y en GPUs con al menos 6 GB de VRAM para contextos moderados.
- Opciones de despliegue: Ollama (Modelfile incluido), llama.cpp con el GGUF, y vLLM o TGI si se fusionan los adaptadores LoRA con la base en safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Paladin v3 | 4.022 M | no disponible | Apache 2.0 | Ajuste QLoRA educativo en turco, archivado |
| Qwen3-4B-Instruct-2507 (base) | 4.022 M | no disponible | Apache 2.0 | Modelo generalista, sin especialización educativa ni citas |
| Paladin v5 | no disponible | no disponible | no disponible | Versión recomendada por el autor: SFT + DPO, 13 herramientas |

La comparación con la base Qwen3-4B-Instruct-2507 es directa: Paladin v3 añade comportamiento de citación y tool calling específico, a costa de un posible estrechamiento del dominio. Frente a Paladin v5, el propio autor desaconseja v3 para uso nuevo.

## Limitaciones y advertencias

- Modelo archivado: el autor recomienda explícitamente migrar a Paladin v5; no se esperan actualizaciones ni soporte.
- Especialización estrecha: el ajuste se centra en educación en turco, por lo que el rendimiento en otros dominios puede degradarse respecto a la base.
- Riesgo de alucinación: las citas `[1]`, `[2]` pueden generarse sin correspondencia real con fuentes verificables si el contexto no las aporta.
- Cobertura limitada de idiomas: solo turco e inglés documentados; el rendimiento en castellano no está evaluado.
- Longitud de contexto no documentada en la ficha del autor; conviene verificar la del modelo base antes de diseñar aplicaciones con contextos largos.
- Tool calling limitado a una única herramienta de cálculo, sin el ecosistema de 13 herramientas de la v5.
- Licencia Apache 2.0 sin restricciones comerciales adicionales, pero sujeta a las condiciones del modelo base Qwen3-4B-Instruct-2507.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a la base ni frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KeremTT/paladin-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/KeremTT/paladin-v3-egitim
- Versión recomendada (v5): https://huggingface.co/KeremTT/paladin-v5
- Versión v4: https://huggingface.co/KeremTT/paladin-v4
- Versión v4 fusionada en bf16: https://huggingface.co/KeremTT/paladin-4b-v4
- Versión v2: https://huggingface.co/KeremTT/paladin-4b-v2
- Versión v1: https://huggingface.co/KeremTT/paladin-4b-v1
- Versión v0: https://huggingface.co/KeremTT/paladin-4b-v0
