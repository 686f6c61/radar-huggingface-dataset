# melvincarassco/chef-flavor-qwen2.5-3b

## Resumen

Chef Flavor Qwen2.5-3B es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct de Alibaba, especializado en conocimiento culinario: notas de sabor, maridajes de ingredientes y consejos de cocina. Lo desarrolla el usuario melvincarassco y se distribuye con licencia Apache 2.0. El modelo parte de la versión cuantizada en 4 bits de Unsloth (unsloth/Qwen2.5-3B-Instruct-bnb-4bit) y se entrena mediante QLoRA de 4 bits con la librería Unsloth sobre una GPU gratuita T4 de Google Colab.

El problema que aborda es la especialización vertical: en lugar de un modelo generalista, ofrece respuestas centradas en el dominio gastronómico, entrenado sobre un dataset derivado (cookbook-flavor-dataset) extraído del libro *The CookBook of Ingredients*. El repositorio ocupa 6,2 GB y el modelo conserva la arquitectura transformer densa de Qwen2.5 con aproximadamente 3.000 millones de parámetros (el dato de parámetros no está verificado en la información disponible).

Es relevante como ejemplo de flujo de trabajo reproducible de bajo coste: fine-tuning con QLoRA en hardware consumer, publicación abierta y código fuente asociado en un repositorio de GitHub (cookbook-ocr-rag) que incluye un explorador en vivo. No obstante, se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2, decoder-only) |
| Parametros totales | no disponible (el alcance del recuento no esta verificado; el nombre del modelo indica 3B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | Entrenado con QLoRA de 4 bits; pesos publicados en safetensors; no se detallan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen2.5-3B-Instruct, un transformer decoder-only denso de la familia Qwen2. El entrenamiento se realizó con Unsloth mediante QLoRA de 4 bits, es decir, el modelo base se cargó cuantizado en 4 bits y se entrenaron adaptadores de bajo rango, lo que redujo los requisitos de memoria hasta el punto de poder ejecutarse en una GPU T4 gratuita de Google Colab.

El dataset de entrenamiento es melvincarassco/cookbook-flavor-dataset, derivado de notas de sabor, maridajes y consejos de cocina extraídos del libro *The CookBook of Ingredients*. La model card no especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO posteriores al ajuste supervisado. El código fuente y un explorador en vivo están disponibles en el repositorio cookbook-ocr-rag, que sugiere un pipeline de OCR y RAG para construir el corpus.

## Capacidades

- Generacion de texto especializada en dominio culinario: notas de sabor, descripcion de ingredientes y tecnicas de cocina.
- Sugerencia de maridajes (flavor pairing) entre ingredientes.
- Consejos de cocina derivados del corpus de entrenamiento.
- Hereda las capacidades generales del Qwen2.5-3B-Instruct, aunque el ajuste fino puede haberlas desplazado hacia el dominio culinario.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistente de recetas especializado: dado un conjunto de ingredientes disponibles, el modelo puede proponer combinaciones y explicar por qué funcionan a nivel de sabor, gracias a su entrenamiento sobre notas de maridaje.
- Recomendador de maridajes en apps de cocina: integrar el modelo como servicio de sugerencias de pares de ingredientes o de acompañamientos para un plato concreto.
- Generación de fichas de ingredientes: producir descripciones de perfil aromático y usos culinarios para catálogos o bases de datos gastronómicas.
- Chatbot de apoyo en cocina doméstica: responder preguntas sobre sustituciones de ingredientes y ajustes de sabor en conversaciones multi-turno, dentro de los límites de contexto del modelo base.
- Prototipado de asistentes verticales: servir como ejemplo reproducible de fine-tuning QLoRA de bajo coste para equipos que quieran adaptar un modelo pequeño a un dominio concreto.
- Enriquecimiento de datasets culinarios: generar anotaciones de sabor y maridaje para ampliar corpus de recetas antes de una revisión humana.
- Educación gastronómica: explicar relaciones entre ingredientes y técnicas en entornos formativos, siempre con validación por parte de un profesional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el tamaño del repositorio (6,2 GB) sugiere pesos en precisión completa o media, y una cuantización de 4 bits reduciría sustancialmente el requisito.
- GPU recomendadas: el entrenamiento se realizó en una T4 de Google Colab; para inferencia se puede usar cualquier GPU con memoria suficiente para los pesos.
- GPU consumer: probablemente viable en GPU consumer con suficiente VRAM, aunque el requisito exacto no está confirmado en la información disponible.
- Opciones de despliegue: al ser un modelo de la familia Qwen2 con pesos safetensors, es compatible con frameworks estándar como transformers, vLLM o llama.cpp (previa conversión a GGUF); no se documenta ninguna opción concreta en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chef Flavor Qwen2.5-3B | ~3B (no verificado) | no disponible | Culinario (fine-tuning) | apache-2.0 | Hugging Face, 0 descargas |
| Qwen2.5-3B-Instruct (base) | 3B | no disponible en esta ficha | Generalista | apache-2.0 | Ampliamente disponible |
| Modelos culinarios especializados | no disponible | no disponible | Culinario | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho con cero descargas y cero likes: no hay evidencia de uso en producción ni validación por parte de la comunidad.
- Sin benchmarks publicados: no se puede evaluar su calidad frente al modelo base ni frente a alternativas.
- Entrenado únicamente en inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinación en recomendaciones culinarias: podría inventar maridajes o técnicas sin base real, especialmente fuera del corpus de entrenamiento.
- El ajuste fino sobre un dataset derivado de un libro concreto puede introducir sesgos hacia ese corpus y limitar la generalización.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del dataset de entrenamiento y del material fuente original.
- El modelo base es una versión cuantizada en 4 bits (bnb-4bit), lo que puede afectar a la fidelidad de los pesos respecto al Qwen2.5-3B-Instruct original.
- No se documentan limitaciones de contexto ni comportamientos de seguridad; para producción se recomienda validación humana y filtros adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/melvincarassco/chef-flavor-qwen2.5-3b
- Dataset: https://huggingface.co/datasets/melvincarassco/cookbook-flavor-dataset
- Código fuente y explorador en vivo: https://github.com/melvincarassco/cookbook-ocr-rag
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
