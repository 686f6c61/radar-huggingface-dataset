# aliRafik/gpt_oss_finetuned_hermes_function_calling_16bit

## Resumen

`aliRafik/gpt_oss_finetuned_hermes_function_calling_16bit` es un ajuste fino (fine-tuning) del modelo GPT-OSS-20B, desarrollado originalmente por OpenAI y distribuido por Unsloth en su variante cuantizada a 4 bits (`unsloth/gpt-oss-20b-unsloth-bnb-4bit`). El autor, aliRafik, ha entrenado este modelo con el objetivo declarado en su nombre de especializarlo en *function calling* siguiendo el formato Hermes. Se publica bajo licencia Apache 2.0 y está pensado para tareas de generación de texto conversacional en inglés.

El modelo parte de la arquitectura GPT-OSS de OpenAI, un transformer denso de aproximadamente 20 mil millones de parámetros con una ventana de contexto de 128 000 tokens y capacidades de razonamiento (modo *thinking*). Este ajuste fino se realizó con Unsloth y la librería TRL de Hugging Face, lo que según el autor permite un entrenamiento "2x más rápido", aunque no se especifican detalles sobre el dataset, el número de pasos ni la configuración exacta del entrenamiento.

La relevancia de esta ficha es limitada: se trata de un modelo con cero descargas y cero *likes* en el momento de la consulta, sin benchmarks publicados y con un repositorio de 0.0 GB (lo que sugiere que los pesos pueden no estar subidos o estar en proceso). Es útil como referencia de un fine-tuning comunitario sobre GPT-OSS para *function calling*, pero no debe considerarse un modelo validado para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (GPT-OSS de OpenAI), ajustado con Unsloth + TRL |
| Parámetros totales | ~20 mil millones (heredados del modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada del modelo base GPT-OSS-20B) |
| Tipos de cuantización | El modelo base es bnb-4bit; este ajuste se publica en 16 bits (según el nombre) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (librería `transformers`), compatible con TGI y endpoints |

## Arquitectura y entrenamiento

El modelo se basa en GPT-OSS-20B, un transformer denso de OpenAI con aproximadamente 20 000 millones de parámetros y una ventana de contexto de 128 000 tokens. GPT-OSS incorpora un modo de razonamiento explícito (etiquetas think) que permite al modelo generar cadenas de pensamiento antes de la respuesta final. El ajuste fino se realizó partiendo de la versión cuantizada a 4 bits de Unsloth (`unsloth/gpt-oss-20b-unsloth-bnb-4bit`) y se publica en 16 bits.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados, la composición de los datos, ni si se aplicaron técnicas de RLHF o DPO. El autor solo indica que el entrenamiento se realizó con Unsloth y TRL de Hugging Face, y que fue "2x más rápido" gracias a Unsloth. El nombre del modelo sugiere un enfoque en *function calling* con el formato Hermes, pero no se documenta el formato exacto de las plantillas de chat ni los esquemas de herramientas utilizados.

## Capacidades

- Generación de texto conversacional en inglés.
- *Function calling* / *tool calling*: el nombre del modelo indica especialización en el formato Hermes para llamadas a funciones, aunque no se detalla el esquema exacto.
- Razonamiento multi-paso: heredado de GPT-OSS, con modo *thinking* (etiquetas think) disponible en el modelo base.
- Capacidades de código y matemáticas: heredadas del modelo base GPT-OSS-20B, aunque no se han validado en este ajuste fino.
- Soporte multilingüe: limitado al inglés según la model card.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- **Integración de herramientas en asistentes conversacionales**: el modelo está ajustado para *function calling* en formato Hermes, por lo que puede usarse para que un agente decida qué herramienta invocar (APIs, bases de datos, calculadoras) en un pipeline de atención al cliente o automatización.
- **Prototipado de agentes con contexto largo**: gracias a los 128 000 tokens de contexto heredados, puede mantener conversaciones multi-turno con historiales extensos o documentos largos inyectados en el prompt.
- **Generación de código asistida con llamadas a funciones**: en entornos de desarrollo, puede integrarse en asistentes que necesiten invocar linters, compiladores o APIs de CI/CD mediante *tool calling*.
- **Extracción de datos estructurados**: el formato Hermes permite solicitar al modelo que devuelva JSON con campos concretos, útil para tareas de parsing de documentos o formularios.
- **Razonamiento con cadena de pensamiento**: para problemas de lógica o matemáticas donde se requiera un modo *thinking* explícito antes de la respuesta.
- **Evaluación comparativa de fine-tunings comunitarios**: como referencia para investigadores que quieran estudiar el efecto de un ajuste fino sobre GPT-OSS-20B en tareas de *function calling*.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: al ser un modelo de ~20 000 millones de parámetros, en 16 bits requiere aproximadamente 40 GB de VRAM; en 8 bits, ~20 GB; en 4 bits, ~10-12 GB (el modelo base se distribuye en bnb-4bit).
- **GPU recomendadas**: A100 40GB/80GB, H100, o GPUs consumer con suficiente VRAM (RTX 4090 24GB para cuantización 8 bits o 4 bits; RTX 3090 24GB similar).
- **¿Cabe en GPU consumer?**: sí, en cuantización 4 bits cabe en GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090); en 8 bits requiere 24 GB (RTX 3090/4090).
- **Opciones de despliegue**: `transformers`, Text Generation Inference (TGI, etiqueta `text-generation-inference`), vLLM, llama.cpp (si se convierte a GGUF), Ollama (mediante GGUF).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| aliRafik/gpt_oss_finetuned_hermes_function_calling_16bit | ~20B | 128k | Apache 2.0 | Hugging Face (0 descargas) |
| openai/gpt-oss-20b (modelo base) | ~20B | 128k | Apache 2.0 | Hugging Face / OpenAI |
| unsloth/gpt-oss-20b-unsloth-bnb-4bit (base del fine-tuning) | ~20B | 128k | Apache 2.0 | Hugging Face |
| Modelos de *function calling* comparables (p. ej. Hermes-2-Pro de NousResearch) | 7B-34B | 4k-128k | Apache 2.0 / otros | Hugging Face |

No se dispone de datos de rendimiento comparativo para este ajuste fino concreto.

## Limitaciones y advertencias

- **Sin benchmarks ni validación**: no hay resultados publicados que confirmen que el ajuste fino mejora el *function calling* respecto al modelo base.
- **Repositorio vacío o incompleto**: el tamaño del repo es 0.0 GB y las descargas son 0, lo que sugiere que los pesos pueden no estar disponibles o el modelo no ha sido probado por la comunidad.
- **Solo inglés**: la model card declara únicamente `en` como idioma soportado.
- **Riesgo de alucinación**: inherente a los modelos de lenguaje; el ajuste fino no lo elimina y no se documenta mitigación.
- **Sesgos**: no se documentan sesgos conocidos, pero al heredar de GPT-OSS-20B puede reproducir sesgos del modelo base.
- **Licencia Apache 2.0**: permite uso comercial, pero el autor no ofrece garantías ni soporte; el uso en producción requiere validación propia.
- **Formato de *tool calling* no documentado**: no se especifica la plantilla exacta de Hermes ni los esquemas de herramientas, lo que dificulta su integración directa.
- **Fecha de creación futura**: el modelo figura creado el 2026-12-03, lo que puede indicar metadatos inconsistentes o un artefacto de la plataforma.

## Enlaces

- Hugging Face: https://huggingface.co/aliRafik/gpt_oss_finetuned_hermes_function_calling_16bit
- Modelo base (Unsloth): https://huggingface.co/unsloth/gpt-oss-20b-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
- GPT-OSS de OpenAI: no disponible en la información proporcionada.
