# Arvind2113/my-chatbot-lora

## Resumen

`Arvind2113/my-chatbot-lora` es un ajuste fino (fine-tuning) de tipo LoRA del modelo `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`, publicado por el usuario Arvind2113 en Hugging Face. Se trata de un modelo de generacion de texto de 1.500 millones de parametros basado en la arquitectura Qwen2, entrenado con la libreria Unsloth y TRL sobre la version cuantizada en 4 bits del instructivo Qwen2.5-1.5B.

El proposito declarado es servir como chatbot conversacional, segun indica el propio nombre del repositorio. El modelo hereda la licencia Apache 2.0 del modelo base y esta etiquetado unicamente para ingles (`en`). El repositorio ocupa aproximadamente 0,1 GB, lo que es coherente con un adaptador LoRA o con pesos derivados de un modelo cuantizado en 4 bits, y no con un checkpoint completo en precision nativa.

Su relevancia practica es limitada: se trata de un experimento personal sin descargas ni likes en el momento de la consulta, sin model card detallada ni resultados de evaluacion publicados. Resulta util como ejemplo de flujo de trabajo de fine-tuning ligero con Unsloth sobre un modelo pequeno, pero no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Qwen2 (base: Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones (heredados del modelo base; no se especifica el numero de parametros entrenables del adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | El modelo base de partida esta en 4 bits (bnb-4bit); no se detallan las cuantizaciones disponibles del modelo publicado |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`, un checkpoint de Qwen2.5-1.5B-Instruct cuantizado en 4 bits mediante bitsandbytes y optimizado por Unsloth. Sobre esa base se ha aplicado un ajuste fino supervisado (SFT) con TRL, segun las etiquetas del repositorio (`unsloth`, `qwen2`, `trl`). La model card indica que el entrenamiento se realizo "2x faster with Unsloth", lo que hace referencia a las optimizaciones de memoria y velocidad de Unsloth para fine-tuning con LoRA/QLoRA.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni hiperparametros del ajuste (rango LoRA, alpha, learning rate, epocas). Tampoco se especifica si el repositorio contiene unicamente el adaptador LoRA o los pesos fusionados (merged). El tamano del repositorio (0,1 GB) sugiere un adaptador o un checkpoint en baja precision, pero no permite confirmarlo.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a un caso de uso de chatbot.
- Hereda las capacidades del modelo base Qwen2.5-1.5B-Instruct: generacion de texto, razonamiento basico, generacion de codigo y matematicas elementales, aunque el ajuste fino puede haber degradado o desplazado estas capacidades hacia el dominio del dataset de entrenamiento.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada; el modelo base Qwen2.5-Instruct lo soporta, pero no se verifica en este ajuste.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Capacidades especiales: no se documentan modos de razonamiento, vision ni audio. No se mencionan etiquetas think en la model card.

## Casos de uso

- Prototipo de chatbot conversacional en ingles: el modelo puede usarse para responder en un dominio concreto si el dataset de fine-tuning se ajusto a ese dominio, aunque no se documenta cual es.
- Experimentacion academica con QLoRA: sirve como ejemplo reproducible de fine-tuning de bajo coste con Unsloth y TRL sobre un modelo de 1.5B en 4 bits, ejecutable en una GPU de consumo.
- Evaluacion comparativa de tecnicas de fine-tuning ligero: util como punto de partida para medir el efecto de LoRA frente al modelo base Qwen2.5-1.5B-Instruct en tareas de dialogo.
- Generacion de respuestas en entornos de baja latencia: con 1.5B de parametros y cuantizacion 4 bits, puede desplegarse en CPU o GPU modestas para pruebas de concepto.
- Base para fine-tuning posterior: al ser un adaptador ligero sobre Qwen2.5, puede combinarse o continuar entrenandose con datasets adicionales en flujos de investigacion.
- Docencia y demostraciones: ejemplo de publicacion de un modelo ajustado en Hugging Face con el flujo estandar de Unsloth.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1-2 GB con cuantizacion 4 bits (el modelo base ocupa aproximadamente 1 GB en bnb-4bit); en fp16 serian unos 3 GB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en 4 bits; para fine-tuning con QLoRA, se recomienda al menos 8 GB.
- Compatibilidad con GPU de consumo: si, cabe en RTX 3060, RTX 4060, RTX 4070 y superiores, asi como en GPUs integradas con suficiente memoria compartida para inferencia lenta en CPU.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta `text-generation-inference`), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no se proporcionan pesos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Arvind2113/my-chatbot-lora | 1.5B (base) | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Ajuste LoRA personal sin evaluacion |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens (segun documentacion del modelo base) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados |
| Llama-3.2-1B-Instruct | 1.2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Alternativa de Meta, licencia con restricciones |
| SmolLM2-1.7B-Instruct | 1.7B | 8.192 tokens | Apache 2.0 | Hugging Face | Alternativa pequena de Hugging Face |

La comparativa se basa en caracteristicas conocidas de los modelos alternativos; no se dispone de datos de rendimiento del modelo ajustado para comparar numericamente.

## Limitaciones y advertencias

- Modelo experimental sin evaluacion publicada: no hay benchmarks ni analisis de calidad, por lo que no se recomienda su uso en produccion.
- Sesgos conocidos: no documentados; al derivar de Qwen2.5, hereda los sesgos del modelo base y de los datos de entrenamiento del ajuste, que no se detallan.
- Riesgo de alucinacion: presente, como en cualquier modelo de 1.5B; el ajuste fino sobre un dataset no especificado puede incrementarlo.
- Limitaciones de idioma: solo ingles segun la etiqueta del repositorio; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del dataset de fine-tuning, no documentada.
- Caveat de produccion: no se especifica si el repositorio contiene adaptador LoRA o pesos fusionados, lo que afecta al proceso de carga; el tamano de 0,1 GB sugiere que podria requerir cargar primero el modelo base y aplicar el adaptador.
- Sin soporte documentado de tool calling ni agentes en este ajuste concreto.
- Repositorio sin descargas ni likes: no hay evidencia de uso o validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arvind2113/my-chatbot-lora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (repositorio): https://github.com/huggingface/trl
