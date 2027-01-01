# mawbbot/mawbt-qwen05b-spam

## Resumen

`mawbbot/mawbt-qwen05b-spam` es un adaptador LoRA de PEFT entrenado sobre el modelo base `Qwen/Qwen2.5-0.5B`, publicado por el usuario `mawbbot` en Hugging Face. El nombre del repositorio sugiere un ajuste orientado a la deteccion o clasificacion de spam, aunque la model card no documenta explicitamente la tarea, el dataset ni el procedimiento de entrenamiento.

El modelo se distribuye como adaptador (no como pesos completos) con licencia Apache 2.0 y pipeline de generacion de texto. Al heredar la arquitectura de Qwen2.5-0.5B, se trata de un transformer decoder-only de aproximadamente 0,5 mil millones de parametros, con una ventana de contexto de hasta 32.768 tokens segun las especificaciones publicas del modelo base.

Su relevancia es limitada pero practica: permite desplegar un ajuste especifico de bajo coste computacional sobre un modelo pequeno, ejecutable en CPU o en GPUs de consumo, lo que facilita prototipos de filtrado de mensajes o moderacion en entornos con recursos restringidos. El repo tiene 76 descargas, 0 likes y un tamano de 0,0 GB, y la model card esta mayoritariamente sin completar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B) con adaptador LoRA (PEFT) |
| Parametros totales | Aproximadamente 0,5 mil millones en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base Qwen2.5-0.5B (no confirmado en la model card del adaptador) |
| Tipos de cuantizacion | No disponible en la model card; el modelo base soporta cuantizacion a 8 y 4 bits en formatos como GGUF y AWQ |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) gestionado con PEFT 0.21.1 y cargado mediante la libreria `transformers`. Se aplica sobre el modelo base `Qwen/Qwen2.5-0.5B`, un transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embedding de tokens por defecto del modelo Qwen2.5. El adaptador anade matrices de bajo rango en las capas de atencion y proyeccion, lo que reduce el numero de parametros entrenables sin modificar los pesos originales.

No hay informacion en la model card sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, el uso de RLHF o DPO, ni sobre hiperparametros como rango del LoRA, tasa de aprendizaje o regimen de precision. El nombre del repositorio (`spam`) sugiere un ajuste para clasificacion o deteccion de spam, pero no se documenta ni la tarea concreta ni el formato de salida esperado. La unica referencia tecnica externa en los tags es el paper `arxiv:1910.09700` de Lacoste et al. sobre impacto ambiental, que aparece por la plantilla estandar de la model card y no describe el entrenamiento del modelo.

## Capacidades

- Generacion de texto autoregresiva en el estilo del modelo base Qwen2.5-0.5B.
- Presunto ajuste para deteccion o clasificacion de spam (inferido del nombre del repositorio; no confirmado en la model card).
- Conversacion multi-turno (tag `conversational` en los metadatos).
- Capacidades multilingues del modelo base Qwen2.5-0.5B (no documentadas para el adaptador).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Filtrado de spam en foros o formularios web: el adaptador puede integrarse en un pipeline de inferencia de texto para clasificar mensajes entrantes como spam o no spam, aprovechando el bajo coste de un modelo de 0,5 mil millones de parametros.
- Moderacion de comentarios en tiempo real: al ser un modelo pequeno y cuantificable, puede ejecutarse en CPU con latencia baja para analizar cada comentario antes de publicarlo.
- Prototipado rapido de clasificadores de texto: el formato LoRA permite cargar el adaptador sobre el modelo base con `peft` y probar el comportamiento en tareas de filtrado sin reentrenar desde cero.
- Educacion y demostracion de fine-tuning eficiente: el repositorio sirve como ejemplo de adaptador LoRA sobre Qwen2.5-0.5B para cursos o talleres sobre PEFT.
- Sistemas de bajo recurso o en el borde: el modelo puede desplegarse en dispositivos con poca VRAM o en CPU para tareas de filtrado simples, ya que el base de 0,5 B cabe en menos de 2 GB en cuantizacion de 8 bits.
- Preprocesado en pipelines de datos: usar el adaptador para etiquetar o limpiar grandes volumenes de mensajes antes de entrenar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en fp16 para el modelo base de 0,5 B, mas el pequeno adaptador LoRA; en cuantizacion de 4 bits, aproximadamente 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, como RTX 3050, RTX 4060, T4 o superiores; tambien es viable en CPU con llama.cpp o transformers.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de consumo.
- Opciones de despliegue: `transformers` con `peft`, vLLM (con adaptadores LoRA), llama.cpp (tras convertir a GGUF), Ollama y TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mawbbot/mawbt-qwen05b-spam | ~0,5 B (base) + LoRA | 32.768 tokens (base) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B | ~0,5 B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B | ~1,5 B | 32.768 tokens | Apache 2.0 | Hugging Face |
| SmolLM2-135M / 360M | 135 M / 360 M | 8.192 tokens | Apache 2.0 | Hugging Face |

El adaptador hereda las caracteristicas del modelo base Qwen2.5-0.5B; la comparativa con alternativas del mismo tamano se limita a parametros, contexto y licencia, ya que no hay datos de rendimiento publicados para este adaptador.

## Limitaciones y advertencias

- La model card esta practicamente vacia: no documenta tarea, dataset, hiperparametros ni metricas, lo que impide verificar el comportamiento real del adaptador.
- Riesgo de alucinacion: al estar basado en un modelo de 0,5 B, la generacion puede ser imprecisa y poco fiable en tareas complejas.
- Sesgos conocidos: no disponibles en la informacion proporcionada, pero el modelo base Qwen2.5-0.5B puede heredar sesgos de sus datos de entrenamiento.
- Limitaciones de idioma: no se documentan idiomas soportados; el modelo base Qwen2.5 esta orientado principalmente a chino e ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador debe cargarse junto con el modelo base, cuya licencia tambien es Apache 2.0.
- Caveat para produccion: al ser un adaptador LoRA con documentacion incompleta, se recomienda evaluar su comportamiento en el dominio concreto antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/mawbbot/mawbt-qwen05b-spam
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Paper de referencia en tags: https://arxiv.org/abs/1910.09700
