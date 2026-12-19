# BH-Language-AI/README

## Resumen

BH-Language-AI es una organización dedicada al desarrollo de modelos de lenguaje, datasets y evaluaciones abiertas para el idioma bosnio. El repositorio analizado es la página índice (`BH-Language-AI/README`), que actúa como punto de entrada a un ecosistema de modelos de distintos tamaños y propósitos, no un modelo individual. La organización publica bajo licencia Apache 2.0 y se define como una iniciativa de código abierto para construir infraestructura de IA en bosnio desde cero.

El ecosistema incluye modelos de ajuste supervisado (`bs-sft-1.2b-v5`, `bs-sft-375m-v4`), modelos orientados a agentes con soporte de tool calling (`bh-agentmujo-1-9b`, `bh-agentmujo-4b`, `bh-agentmujo-2b`), un modelo de visión y grounding para documentos y pantallas (`bh-vision-2-27b-cua`) y un modelo de traducción bosnio-inglés (`bh-translate-1-9b`). Se distribuyen versiones en GGUF para ejecución local en portátiles vía Ollama, y se acompañan de benchmarks propios (`BosnianBench v3.1`, `AgentMujo-Bench v0.5`) con resultados por ítem.

La relevancia de esta iniciativa radica en la escasez de modelos fundacionales y recursos de evaluación específicos para bosnio, un idioma de bajos recursos. La disponibilidad de pesos en GGUF, licencia permisiva y benchmarks abiertos facilita que desarrolladores e investigadores puedan reproducir y evaluar modelos en un idioma poco cubierto por los grandes proveedores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el repositorio índice lista modelos de 375M, 1.2B, 2B, 4B, 9B y 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (disponible para `bs-sft-1.2b-v5` y `bs-sft-375m-v4`) |
| Idiomas soportados | bosnio (código `bs`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (mencionado en la model card); otros formatos no disponibles |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura de los modelos individuales en la información proporcionada. La model card del repositorio índice no detalla si se trata de transformers densos, MoE u otras variantes, ni el número de tokens de entrenamiento, la composición del dataset o si se emplearon técnicas de RLHF o DPO.

La organización menciona que los modelos se construyen "desde cero" para bosnio ("Bosanski od nule"), lo que sugiere entrenamiento específico en este idioma en lugar de un simple ajuste de modelos multilingües. También se indica que los repositorios marcados como "Duplicate / Experimental" son alias o instantáneas y que deben usarse los enlaces canónicos de las colecciones. No hay más detalle técnico disponible.

## Capacidades

- Generación de texto en bosnio mediante los modelos `bs-sft-1.2b-v5` y `bs-sft-375m-v4`.
- Tool calling y function calling en bosnio con la familia `bh-agentmujo` (1-9B, 4B, 2B).
- Capacidades de agente y razonamiento multi-paso, según la descripción de la familia `bh-agentmujo`.
- Visión y grounding para documentos y pantallas con `bh-vision-2-27b-cua` (computer use / GUI grounding).
- Traducción bosnio-inglés con `bh-translate-1-9b`.
- Ejecución local en portátiles mediante GGUF y Ollama.
- Evaluación reproducible con `BosnianBench v3.1` y `AgentMujo-Bench v0.5`, con archivos de resultados por ítem.

## Casos de uso

- Atención al cliente en bosnio: los modelos `bs-sft-1.2b-v5` y `bs-sft-375m-v4` permiten desplegar asistentes conversacionales en bosnio con pesos ligeros, ejecutables en local mediante GGUF y Ollama, lo que reduce costes de inferencia y facilita el cumplimiento de requisitos de privacidad.
- Automatización de agentes con tool calling: la familia `bh-agentmujo` (2B, 4B, 9B) está diseñada para invocar funciones y herramientas en bosnio, adecuada para integrar APIs internas, consultas a bases de datos o flujos de automatización empresarial en idioma local.
- Procesamiento de documentos y pantallas: `bh-vision-2-27b-cua` permite extraer información estructurada de documentos escaneados y realizar grounding sobre interfaces gráficas, útil para digitalización de archivos administrativos o automatización de tareas GUI.
- Traducción bosnio-inglés: `bh-translate-1-9b` sirve para pipelines de localización de contenido, atención multilingüe o generación de datasets paralelos.
- Evaluación académica de modelos en bosnio: `BosnianBench v3.1` y `AgentMujo-Bench v0.5` permiten a investigadores comparar modelos en tareas específicas del idioma con resultados por ítem reproducibles.
- Despliegue en entornos con recursos limitados: las versiones GGUF de 375M y 1.2B permiten ejecutar modelos en portátiles sin GPU dedicada, adecuado para prototipado, educación o despliegue en campo.
- Investigación en lenguas de bajos recursos: la combinación de modelos, datasets y benchmarks abiertos bajo Apache 2.0 facilita estudios comparativos sobre entrenamiento y evaluación en bosnio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la existencia de `BosnianBench v3.1` y `AgentMujo-Bench v0.5` con resultados por ítem, pero no se incluyen cifras concretas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa por tamaño (no confirmada por el autor): los modelos de 375M y 1.2B en GGUF cuantizado pueden ejecutarse en CPU o en GPUs consumer con 4-8 GB de VRAM; los modelos de 2B-4B requieren aproximadamente 4-8 GB en cuantización de 4 bits; los de 9B en torno a 6-8 GB en 4 bits; y el de 27B de visión requeriría del orden de 16-24 GB en cuantizaciones bajas.
- GPU recomendadas: no disponible. Para los modelos pequeños, cualquier GPU consumer reciente (RTX 3060, 4060, 4090) sería suficiente según el tamaño; para el modelo de 27B se necesitarían GPUs de gama alta o profesionales (A100, H100, RTX 4090 en cuantización).
- Cabe en GPU consumer: sí para los modelos de 375M, 1.2B, 2B y probablemente 4B en cuantización; no confirmado para 9B y 27B.
- Opciones de despliegue: Ollama (confirmado en la model card con `ollama run hf.co/BH-Language-AI/bs-sft-1.2b-v5-GGUF`), llama.cpp (compatible con GGUF). vLLM y TGI no están mencionados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas concretas. La categoría (modelos fundacionales para una lengua de bajos recursos como el bosnio) tiene pocos referentes públicos comparables directamente. Como referencia general, existen modelos multilingües de gran tamaño (por ejemplo, familias como Llama, Mistral o Qwen) que cubren bosnio de forma parcial, pero no se dispone de datos de rendimiento del ecosistema BH-Language-AI para comparar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BH-Language-AI (familia) | 375M a 27B | no disponible | Apache 2.0 | Hugging Face, GGUF vía Ollama |
| Alternativas multilingües generales | no disponible | no disponible | variable | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse específicamente en bosnio, es esperable un sesgo hacia variedades y registros presentes en los datos de entrenamiento, pero no se documenta.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos pequeños (375M, 1.2B) tienen mayor propensión a errores factuales que modelos de mayor tamaño.
- Limitaciones de contexto o idioma: el soporte se limita al bosnio (`bs`) según los metadatos; la longitud de contexto no está documentada, lo que impide garantizar ventanas largas en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: el repositorio analizado es un índice, no un modelo; los repositorios marcados como "Duplicate / Experimental" son alias o instantáneas y deben evitarse en favor de los enlaces canónicos de las colecciones. No hay documentación técnica detallada (arquitectura, datos de entrenamiento, contexto) en el material proporcionado, por lo que se recomienda consultar las model cards individuales antes de desplegar.

## Enlaces

- Repositorio índice en Hugging Face: https://huggingface.co/BH-Language-AI/README
- Modelos de la organización: https://huggingface.co/BH-Language-AI/models
- Datasets de la organización: https://huggingface.co/BH-Language-AI/datasets
- Colecciones de la organización: https://huggingface.co/BH-Language-AI/collections
- Contacto indicado en la model card: xnetba@gmail.com
