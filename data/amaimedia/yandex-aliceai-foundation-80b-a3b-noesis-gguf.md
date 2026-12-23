# AMAImedia/Yandex-AliceAI-Foundation-80B-A3B-NOESIS-GGUF

## Resumen

AMAImedia/Yandex-AliceAI-Foundation-80B-A3B-NOESIS-GGUF es una cuantización en formato GGUF del modelo base yandex/AliceAI-Foundation-80B-A3B-Base, publicado por el usuario AMAImedia dentro de su plataforma NOESIS de doblaje multilingüe automatizado. El modelo original es un transformer autorregresivo con arquitectura híbrida y capas MoE (Mixture of Experts) desarrollado por Yandex, con 80.000 millones de parámetros totales de los que se activan 3.000 millones por token, y una ventana de contexto de 262.144 tokens.

El modelo fue entrenado desde cero y está orientado a razonamiento, matemáticas, programación y conocimiento factual, con especial énfasis en ruso. La versión GGUF de AMAImedia facilita el despliegue en entornos con llama.cpp y Ollama, aunque el tamaño del repositorio (239,9 GB) refleja que las cuantizaciones de un modelo de 80B siguen requiriendo hardware de gama alta o servidores con gran cantidad de VRAM.

La relevancia actual radica en la combinación de una arquitectura MoE eficiente (solo 3B activos) con un contexto extremadamente largo (256K), lo que lo posiciona como alternativa open source para tareas de razonamiento y conocimiento en ruso frente a modelos como Qwen3.5-35B-A3B o GLM-4.5-Air.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo híbrido con capas KDA (atención lineal con convolución) y Gated Attention, más MoE |
| Parametros totales | 79.635.961.472 (~80B) |
| Parametros activos | 3B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF (cuantizaciones múltiples; el repo ocupa 239,9 GB en total) |
| Idiomas soportados | No disponible en los metadatos; el modelo base está optimizado para ruso e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado desde safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo base AliceAI-Foundation-80B-A3B-Base emplea una arquitectura híbrida con 48 capas organizadas en 12 bloques de la forma `3 × (KDA → MoE) → 1 × (Gated Attention → MoE)`. Las capas KDA (atención lineal con kernel de convolución de tamaño 4) tienen 32 cabezas query y 32 cabezas KV de dimensión 128; las capas de Gated Attention tienen 16 cabezas query y 2 cabezas KV de dimensión 256. El bloque MoE cuenta con 512 expertos, top-K de 10 más 1 experto compartido, y dimensión intermedia de experto de 512. El tamaño oculto es 2048 y el vocabulario de 129.024 tokens. Incluye una capa MTP (Multi-Token Prediction) para decodificación especulativa.

El entrenamiento se realizó íntegramente desde cero, con un corpus reconstruido y decisiones de arquitectura e hiperparámetros validados mediante una serie de entrenamientos independientes de 2 billones de tokens cada uno. Se prepararon datos específicos para razonamiento complejo e interacción con herramientas. No se detalla en la información disponible si hubo fases de RLHF o DPO. Yandex publica junto con los pesos los benchmarks factuales WikiWebFacts y HardMultiQA, orientados al contexto en ruso.

## Capacidades

- Generación de texto autorregresiva con ventana de contexto de hasta 262.144 tokens.
- Razonamiento complejo, matemáticas y programación, con resultados declarados al nivel de modelos open source de mayor tamaño.
- Conocimiento factual en ruso, respaldado por benchmarks específicos (WikiWebFacts, HardMultiQA).
- Interacción con herramientas (tool calling), según los datos de entrenamiento preparados para ello.
- Capacidad multilingüe (ruso e inglés como idiomas principales; lista completa no disponible).
- Decodificación especulativa mediante capa MTP integrada.
- No se dispone de información sobre modo thinking, visión o audio en la documentación proporcionada.

## Casos de uso

- Atención al cliente en ruso: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (262K tokens), lo que permite mantener historiales extensos de cliente sin truncar información.
- Generación de código en producción: su capacidad de programación y el soporte de tool calling permiten integrarlo en pipelines de CI/CD para generación y revisión de código, aunque requiere hardware de gama alta.
- Razonamiento matemático y análisis técnico: adecuado para tareas de resolución de problemas paso a paso gracias a su entrenamiento específico en razonamiento.
- Procesamiento de documentos extensos: la ventana de 256K tokens permite analizar contratos, informes o libros completos en una sola pasada, útil para resumen y extracción de información.
- Sistemas de preguntas y respuestas factuales en ruso: los benchmarks WikiWebFacts y HardMultiQA lo respaldan para aplicaciones de conocimiento enciclopédico en ese idioma.
- Doblaje y localización automatizada: el modelo se publica dentro de la plataforma NOESIS de doblaje multilingüe, por lo que puede emplearse en tareas de traducción y adaptación de guiones.
- Asistentes con agentes multi-paso: la combinación de tool calling, contexto largo y capa MTP lo hace apto para flujos agénticos que requieren varias llamadas a herramientas.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con Qwen3.5-35B-A3B-Base, GLM-4.5-Air-Base (106B-A12B), Nemotron-3-Super-120B-A12B-Base y DeepSeek-V4-Flash-Base (284B-A13B), medida con vLLM y temperatura 0. Sin embargo, los valores numéricos de la tabla no están completos en la información proporcionada (solo se muestra el encabezado y la categoría "Факты"). No se han publicado resultados numéricos completos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo MoE de 80B con 3B activos, la inferencia requiere cargar todos los pesos. En cuantización Q4, el peso ronda los 40-45 GB; en Q8, alrededor de 80 GB; en FP16, unos 160 GB. Los valores exactos dependen de la cuantización concreta del repo GGUF.
- GPU recomendadas: H100, H200 o A100 de 80 GB para cuantizaciones altas; configuraciones multi-GPU para FP16.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en cuantizaciones estándar; requeriría cuantizaciones muy agresivas o descarga a RAM/SSD con llama.cpp, con latencia elevada.
- Opciones de despliegue: llama.cpp, Ollama (formato GGUF), vLLM (para el modelo base en safetensors), TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El autor indica que las cuantizaciones de modelos de 9B+ requieren alquilar H200/Blackwell.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AliceAI-Foundation-80B-A3B-Base | 80B | 3B | 262.144 | Apache 2.0 | Hugging Face (Yandex) |
| Qwen3.5-35B-A3B-Base | 35B | 3B | No disponible | No disponible | Hugging Face |
| GLM-4.5-Air-Base | 106B | 12B | No disponible | No disponible | Hugging Face |
| Nemotron-3-Super-120B-A12B-Base | 120B | 12B | No disponible | No disponible | Hugging Face |
| DeepSeek-V4-Flash-Base | 284B | 13B | No disponible | No disponible | Hugging Face |

La comparativa de rendimiento detallada está en la model card del modelo base, pero los valores numéricos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo en etapa de preentrenamiento (base), no ajustado con instrucciones; para uso conversacional requiere fine-tuning o adaptación.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de calibración.
- La lista de idiomas soportados no está disponible en los metadatos; el énfasis principal es ruso e inglés.
- La cuantización GGUF puede degradar ligeramente la calidad respecto al modelo base en safetensors, especialmente en cuantizaciones bajas.
- El repositorio ocupa 239,9 GB, lo que implica requisitos de almacenamiento considerables.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Yandex.
- El autor de la cuantización advierte que las cuantizaciones de modelos de 9B+ requieren hardware de alquiler (H200/Blackwell) para su generación.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AMAImedia/Yandex-AliceAI-Foundation-80B-A3B-NOESIS-GGUF
- Modelo base: https://huggingface.co/yandex/AliceAI-Foundation-80B-A3B-Base
- Dataset WikiWebFacts: https://huggingface.co/datasets/yandex/WikiWebFacts
- Dataset HardMultiQA: https://huggingface.co/datasets/yandex/HardMultiQA
- Artículo en Habr: https://habr.com/ru/companies/yandex/articles/1083300/
- Web de AMAImedia: https://www.amaimedia.com
