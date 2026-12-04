# deryana/ruriru-qwen2.5-3b-lora

## Resumen

Ruriru Companion es un adaptador LoRA de tipo PEFT entrenado sobre Qwen/Qwen2.5-3B-Instruct, desarrollado por Deryana (usuario deryana en Hugging Face, deriana en GitHub) como componente oficial del proyecto de código abierto Ruriru Companion, una mascota virtual de escritorio basada en Live2D. El adaptador ajusta el modelo base para que sus respuestas suenen naturales y coloquiales en indonesio, inglés y japonés (con registro tameguchi o informal japonés), en lugar del tono formal y encorsetado típico de un asistente de atención al cliente.

El modelo resuelve un problema muy concreto: dotar de una voz consistente y desenfadada a un compañero de escritorio conversacional, manteniendo el conocimiento y las capacidades del Qwen2.5-3B-Instruct subyacente. Se trata de un adaptador experimental de primera versión (v1) con un conjunto de entrenamiento muy reducido (58 muestras), por lo que su función es modular el estilo, no ampliar conocimiento ni habilidades.

Es relevante para desarrolladores interesados en personajes conversacionales ligeros, despliegue en hardware modesto y ejemplos de ajuste fino con LoRA sobre modelos de 3B parámetros. La arquitectura del modelo base es un transformer decoder-only de 3.000 millones de parámetros con 32.768 tokens de contexto; el adaptador añade únicamente matrices de bajo rango sobre las proyecciones q_proj y v_proj.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-3B-Instruct |
| Parametros totales | 3.000 millones (modelo base); adaptador LoRA de rango 8 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible en la model card; el modelo base admite cuantizaciones estándar (GGUF, AWQ, GPTQ) vía herramientas externas |
| Idiomas soportados | indonesio (id), inglés (en), japonés (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | r=8, lora_alpha=16, lora_dropout=0.05 |
| Modulos objetivo | q_proj, v_proj |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen2.5-3B-Instruct, un transformer decoder-only denso de 3.000 millones de parámetros con atención causal estándar y ventana de contexto de 32.768 tokens. La intervención LoRA congela los pesos del modelo base e inserta matrices de bajo rango (r=8, alpha=16, dropout=0.05) únicamente en las proyecciones de query y value de la atención, lo que resulta en un adaptador muy ligero y barato de entrenar e inferir.

El entrenamiento empleó un dataset propio compuesto por un léxico multilingüe de registro coloquial y argot (casual_slang_multilingual_v2.json) más ejemplos conversacionales de ajuste supervisado (casual_slang_sft_starter.jsonl), con un total de 58 muestras. Se realizaron 2 épocas (58 pasos) con longitud máxima de secuencia de 256 tokens y tasa de aprendizaje de 2e-4. La pérdida descendió de 4,98 al inicio a 2,23 al final de la primera época y a 1,83 al final de la segunda. No se documenta uso de RLHF ni DPO; el ajuste es puramente SFT sobre el dataset citado.

## Capacidades

- Generación de texto conversacional con registro coloquial y natural en indonesio, inglés y japonés.
- Estilo tameguchi (japonés informal) para diálogos de compañero de escritorio.
- Conversación multi-turno gracias a la plantilla de chat del modelo base y a su ventana de contexto de 32.768 tokens.
- Capacidades heredadas del modelo base Qwen2.5-3B-Instruct: razonamiento básico, matemáticas elementales y generación de código.
- Soporte de tool calling y function calling heredado del modelo base (no verificado específicamente tras el ajuste LoRA).
- Capacidad de seguir un system prompt o configuración de persona para mantener el tono deseado.
- Capacidades multilingües limitadas a los tres idiomas indicados; el resto de idiomas dependen del modelo base.
- No dispone de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Compañero de escritorio conversacional: integración en la aplicación Live2D Ruriru Companion para mantener diálogos cotidianos y desenfadados con el usuario, aprovechando el tono coloquial del adaptador y el contexto largo del modelo base.
- Prototipado de personajes virtuales: servir como punto de partida para experimentar con personalidades y registros informales sin necesidad de reentrenar un modelo completo, gracias a la naturaleza ligera del adaptador LoRA.
- Asistente personal informal en indonesio: respuestas naturales en registro coloquial para tareas de chat, recomendaciones o acompañamiento, con un system prompt que fije la persona.
- Prácticas de conversación en japonés informal: útil para quienes quieren exponerse a tameguchi en un entorno controlado, aunque con las limitaciones de un dataset de entrenamiento muy pequeño.
- Base para fine-tuning incremental: el adaptador puede servir de plantilla para experimentar con LoRA sobre Qwen2.5-3B en proyectos de investigación de diálogo coloquial.
- Despliegue en hardware de consumo: al combinarse con el modelo base de 3B, puede ejecutarse en GPU de gama media o incluso en CPU con cuantización, lo que lo hace adecuado para aplicaciones de escritorio.
- Demostraciones educativas de PEFT: ejemplo práctico de cómo adaptar un modelo instruct para modificar el estilo sin tocar los pesos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, el modelo base de 3B requiere aproximadamente 6-7 GB de VRAM; el adaptador LoRA añade unos pocos MB adicionales.
- En cuantización de 8 bits, la VRAM se reduce a aproximadamente 3,5-4 GB; en 4 bits, a unos 2-2,5 GB (estimaciones estándar para un modelo de 3B, no publicadas en la model card).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para mayor throughput. Cabe en GPU de consumo con 8 GB o más en FP16, y en GPU de 4-6 GB con cuantización.
- Opciones de despliegue: transformers + peft (según el ejemplo de la model card), llama.cpp u Ollama fusionando previamente el adaptador con el modelo base, vLLM o TGI para servir el modelo fusionado.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Ruriru Qwen2.5-3B LoRA | 3B (base) + LoRA | 32.768 | MIT | Adaptador de estilo coloquial sobre Qwen2.5-3B-Instruct |
| Qwen2.5-3B-Instruct | 3B | 32.768 | Apache 2.0 (modelo base) | Modelo instruct generalista |
| Llama 3.2 3B Instruct | 3B | 128.000 | Llama 3.2 Community License | Modelo instruct generalista |
| Phi-3.5-mini-instruct | 3,8B | 128.000 | MIT | Modelo instruct generalista |

No se dispone de datos de rendimiento comparativo del adaptador frente a estas alternativas; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Dataset de entrenamiento muy reducido (58 muestras): el adaptador funciona mejor con un system prompt claro que fije la persona; sin él, el estilo coloquial puede ser inconsistente.
- Riesgo de alucinación heredado del modelo base de 3B, agravado por la falta de datos de entrenamiento específicos de dominio.
- Sesgos conocidos: no documentados en la model card; el modelo base puede arrastrar sesgos de sus datos de preentrenamiento.
- Cobertura idiomática limitada a indonesio, inglés y japonés; otros idiomas dependen del modelo base y pueden degradarse.
- Longitud máxima de secuencia durante el entrenamiento de 256 tokens, muy inferior al contexto del modelo base; el comportamiento en contextos largos no está validado.
- Licencia MIT para el adaptador, pero conviene verificar la licencia del modelo base (Apache 2.0 para Qwen2.5-3B-Instruct) antes de uso comercial.
- Proyecto experimental v1 sin descargas ni validación comunitaria en el momento de la ficha; no se recomienda para producción sin evaluación propia.
- No se documentan evaluaciones de seguridad ni filtros de contenido.

## Enlaces

- Hugging Face: https://huggingface.co/deryana/ruriru-qwen2.5-3b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio GitHub del proyecto: https://github.com/deriana/dekstop-pet-ai
- Perfil del autor en Hugging Face: https://huggingface.co/deryana
- Perfil del autor en GitHub: https://github.com/deriana
