# fajriag/gpt-oss-20b-custom-lora

## Resumen

gpt-oss-20b-custom-lora es un adaptador LoRA (entrenado con QLoRA de 4 bits) sobre el modelo base unsloth/gpt-oss-20b-unsloth-bnb-4bit, una version cuantizada a 4 bits del modelo gpt-oss-20b de OpenAI, que es un transformer de tipo mezcla de expertos (MoE) de aproximadamente 20.000 millones de parametros. El adaptador lo publica el usuario fajriag y su objetivo es dotar al modelo base de capacidades de razonamiento multilingue e instruccion general, con especial enfasis en indonesio e ingles.

El entrenamiento se realizo con la libreria Unsloth sobre el dataset HuggingFaceH4/Multilingual-Thinking, con una configuracion LoRA muy ligera: rango r=8, lora_alpha=16 y solo un 0,44 % de parametros entrenables. El entrenamiento consistio en 30 pasos con batch_size=1 y acumulacion de gradientes de 4, sobre una unica GPU NVIDIA Tesla T4 de 15 GB de VRAM, con una perdida de entrenamiento que bajo de 5,22 a 4,84.

Es relevante ahora porque demuestra un flujo de trabajo de ajuste fino de un modelo MoE de 20B en hardware de consumo (una T4), algo impensable hace poco, y porque el adaptador es pequeno (0,4 GB) y se puede cargar sobre el modelo base cuantizado. No obstante, se trata de un experimento de muy pocos pasos de entrenamiento, sin benchmarks publicados, por lo que su utilidad practica en produccion es limitada y debe evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), adaptador LoRA sobre gpt-oss-20b |
| Parametros totales | ~20.000 millones (modelo base gpt-oss-20b); adaptador LoRA: 0,44 % de parametros entrenables |
| Parametros activos | no disponible (el modelo base gpt-oss-20b es MoE, pero no se detalla el numero de parametros activos en la informacion proporcionada) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso fija max_seq_length=1024 |
| Tipos de cuantizacion | QLoRA 4-bit (bnb-4bit) para el modelo base; adaptador LoRA en safetensors |
| Idiomas soportados | indonesio (id), ingles (en), multilingue |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en formato bnb-4bit |

## Arquitectura y entrenamiento

El modelo base gpt-oss-20b es un transformer de tipo mezcla de expertos (MoE) de aproximadamente 20.000 millones de parametros. Sobre el se aplica un adaptador LoRA de rango bajo (r=8, lora_alpha=16) entrenado con QLoRA de 4 bits, lo que permite ajustar el modelo manteniendo congelados los pesos originales y reduciendo drasticamente los requisitos de memoria. El adaptador representa solo un 0,44 % de parametros entrenables.

El entrenamiento se realizo con Unsloth sobre el dataset HuggingFaceH4/Multilingual-Thinking, orientado a razonamiento multilingue. La configuracion fue de 30 pasos, batch_size=1, gradient_accumulation_steps=4, learning rate 2e-4 y optimizador adamw_8bit, sobre una NVIDIA Tesla T4 con 15 GB de VRAM (pico de 12,79 GB). La perdida de entrenamiento paso de 5,22 a 4,84. No se menciona el uso de RLHF ni DPO, ni el numero total de tokens de entrenamiento. El ejemplo de la model card muestra el uso de un parametro reasoning_effort (valor "low") en la plantilla de chat, lo que sugiere que el modelo base soporta control del esfuerzo de razonamiento.

## Capacidades

- Generacion de texto conversacional e instrucciones generales.
- Razonamiento multilingue, con enfasis en indonesio e ingles.
- Soporte de plantilla de chat con roles system/user (apply_chat_template).
- Parametro de control del esfuerzo de razonamiento (reasoning_effort) heredado del modelo base.
- Capacidad de razonamiento por pasos (el dataset de entrenamiento es de tipo thinking).
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.
- Capacidades multilingues limitadas a los idiomas declarados (id, en, multilingue).

## Casos de uso

- Asistente conversacional en indonesio: el adaptador se entreno especificamente sobre un dataset multilingue de razonamiento, por lo que puede gestionar conversaciones de instruccion general en indonesio e ingles con la plantilla de chat del modelo base.
- Experimentacion e investigacion en ajuste fino: sirve como ejemplo reproducible de QLoRA sobre un MoE de 20B en una GPU T4, util para estudiar el impacto de pocos pasos de entrenamiento en el comportamiento del modelo.
- Prototipado de razonamiento multilingue: permite probar respuestas con razonamiento controlado mediante el parametro reasoning_effort en entornos de baja VRAM.
- Base para ajustes posteriores: al ser un adaptador LoRA pequeno (0,4 GB), se puede combinar o continuar entrenando con otros datasets sin necesidad de reentrenar el modelo completo.
- Educacion y demos: adecuado para talleres o tutoriales sobre Unsloth, PEFT y cuantizacion 4-bit, dado su bajo coste de almacenamiento y despliegue.
- Evaluacion comparativa de adaptadores: util para medir la degradacion o mejora frente al modelo base en tareas de instruccion general y multilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Solo se reporta la perdida de entrenamiento (de 5,22 a 4,84) y el pico de VRAM durante el entrenamiento (12,79 GB), que no constituyen metricas de calidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base cuantizado a 4 bits ocupa aproximadamente 12-13 GB en memoria; el adaptador anade una cantidad minima (0,4 GB en disco). El ejemplo de la model card usa load_in_4bit=True.
- GPU recomendadas: NVIDIA Tesla T4 (15 GB) es suficiente segun el autor para el entrenamiento; para inferencia comoda se recomienda una GPU con al menos 16 GB de VRAM (RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4080/4090, RTX 3090) usando cuantizacion 4-bit.
- Opciones de despliegue: Unsloth (FastLanguageModel) segun la model card; al ser un adaptador PEFT, tambien puede cargarse con las librerias estandar de PEFT/Transformers. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| fajriag/gpt-oss-20b-custom-lora | ~20B (MoE) + LoRA | no disponible | no disponible | Hugging Face (0 descargas) |
| unsloth/gpt-oss-20b-unsloth-bnb-4bit (base) | ~20B (MoE) | no disponible | no disponible | Hugging Face |
| gpt-oss-20b (original OpenAI) | ~20B (MoE) | no disponible | no disponible | no disponible en la informacion |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Entrenamiento muy corto (30 pasos), por lo que el adaptador puede tener un efecto marginal o inestable sobre el modelo base.
- No hay benchmarks publicados que validen la calidad del ajuste.
- Riesgo de alucinacion inherente al modelo base, no cuantificado.
- Sesgos desconocidos: no se documenta la composicion del dataset ni posibles sesgos.
- Idiomas limitados a indonesio, ingles y multilingue; el rendimiento en castellano no esta garantizado.
- Licencia no disponible: no se puede confirmar el uso comercial; debe verificarse la licencia del modelo base gpt-oss-20b antes de cualquier despliegue en produccion.
- El adaptador depende del modelo base unsloth/gpt-oss-20b-unsloth-bnb-4bit, por lo que no es autonomo.
- El ejemplo de la model card fija max_seq_length=1024, lo que limita el contexto practico en ese modo de uso.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fajriag/gpt-oss-20b-custom-lora
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-unsloth-bnb-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceH4/Multilingual-Thinking
- Unsloth (libreria de entrenamiento): https://github.com/unslothai/unsloth
