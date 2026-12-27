# guicybercode/Guara2B

## Resumen

Guará 2B es un modelo de chat en portugués de Brasil creado por la comunidad cybercodebr (usuario `guicybercode`) a partir de `unsloth/Qwen3.5-2B`, un Qwen3.5 de 2.431.476.544 parámetros. El autor aplica un ajuste supervisado (SFT) con LoRA para que el modelo responda de forma clara, simpática y directa en portugués brasileño, con atención a la cultura brasileña y a São Paulo. El nombre proviene de la Represa de Guarapiranga y del guará, el ave roja de los manglares.

El repositorio publica el modelo fusionado en formato GGUF con cuantización Q4_K_M (unos 1,31 GB) y los adaptadores LoRA de dos rondas de entrenamiento (v1, r = 96; v3, r = 320). La versión recomendada para inferencia es el GGUF de la v3, compatible con llama.cpp y expuesto mediante una API compatible con OpenAI. El modelo base declara una ventana de contexto de 262.144 tokens, lo que permite conversaciones muy largas o el procesado de documentos extensos en un modelo de 2,43 B.

Es relevante ahora por dos motivos: primero, demuestra un flujo de publicación completo y reproducible (SFT con LoRA sobre base Qwen3.5, exportación a GGUF) con licencia Apache 2.0; segundo, cubre un nicho poco servido, como es un asistente conversacional en portugués brasileño que cabe en GPU de consumo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (`Qwen3_5ForConditionalGeneration`), ajuste SFT con LoRA |
| Parametros totales | 2.431.476.544 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (1,31 GB) |
| Idiomas soportados | portugués de Brasil (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (inferencia) y adaptadores LoRA/PEFT (v1 y v3) |

Datos adicionales del entrenamiento: LoRA v3 con r = 320, alpha = 320, dropout 0, y 218.234.880 parámetros entrenables (8,98 %); LoRA v1 con r = 96, alpha = 96, dropout 0. Stack de entrenamiento v3: Unsloth 2026.11.3, Transformers 5.17.0, PEFT 0.21.2 y TRL 1.15.0. Tamaño del repositorio: 6,6 GB.

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-2B`, una variante del transformer Qwen3.5 de 2,43 B de parámetros, y se ajusta mediante SFT con LoRA. El autor no documenta el número de tokens de entrenamiento ni la composición del dataset más allá de la descripción del comportamiento deseado: respuestas claras, simpáticas y directas, en portugués de Brasil, con conocimiento de la cultura brasileña y atención especial a São Paulo. El prompt de sistema empleado en el entrenamiento fija esa identidad (asistente brasileño creado en la Zona Sur de São Paulo, nombre tomado de la Represa de Guarapiranga).

La innovación técnica destacable es operativa más que arquitectónica: el repositorio incluye dos rondas de LoRA y advierte explícitamente de una dependencia de encadenamiento. El adapter de `v3/lora` se entrenó sobre el Guará ya fusionado de la ronda anterior (`BASE_GUARA_V2_MESCLADA`), por lo que cargarlo directamente sobre el Qwen3.5 crudo omite esos pesos. El adapter de `lora/` (r = 96) sí se carga directamente sobre `unsloth/Qwen3.5-2B`. Para inferencia, la ruta indicada es el GGUF `v3/guara2b-q4_k_m.gguf`. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en portugués de Brasil, con tono claro, simpático y directo según el prompt de sistema del entrenamiento.
- Ventana de contexto declarada de hasta 262.144 tokens, útil para conversaciones multi-turno extensas y documentos largos.
- Formato de chat con etiquetas `im_start`/`im_end` y token de fin `im_end` (id 248046); la respuesta del asistente abre con un bloque think vacío (etiquetas think).
- Servible como servidor compatible con OpenAI mediante llama-server (`http://localhost:8080/v1`), lo que habilita `curl` y el cliente oficial de Python.
- Soporte de cuantización GGUF Q4_K_M para ejecución en llama.cpp con offload completo a GPU (`-ngl 99`).
- Capacidades de tool calling, agentes, visión, audio o razonamiento multi-paso: no disponible en la información proporcionada.
- Multilingüismo: solo portugués de Brasil declarado como idioma de destino.

## Casos de uso

- Asistente conversacional en portugués brasileño para atención al cliente: el modelo responde en pt-BR y mantiene conversaciones multi-turno con una ventana de hasta 262.144 tokens, lo que permite arrastrar el historial de la sesión y la documentación del producto sin truncar.
- Procesado de documentos extensos en portugués: con 262.144 tokens de contexto se pueden analizar contratos, actas o informes completos y pedir resúmenes o preguntas sobre el contenido, con la advertencia de que la ventana util a Q4_K_M en hardware de consumo obliga a reducir `-c`.
- Chatbot cultural o educativo centrado en Brasil y São Paulo: el entrenamiento refuerza la identidad brasileña, lo que encaja en aplicaciones de contenido local, turismo o divulgación cultural.
- Prototipado rápido de aplicaciones de chat: el GGUF de 1,31 GB arranca en llama-server con un solo comando y expone una API compatible con OpenAI, suficiente para validar interfaces y flujos antes de invertir en modelos mayores.
- Inferencia en local o en el borde (edge): al ser un modelo de 2,43 B cuantizado en Q4_K_M, se puede desplegar en una máquina de desarrollo o en un portátil con GPU modesta, sin depender de servicios en la nube.
- Generación de respuestas en asistentes internos con prompt de sistema fijo: el modelo viene entrenado con un prompt de identidad concreto y responde bien a ese contrato, lo que simplifica su integración en herramientas corporativas en portugués.
- Base para fine-tuning posterior de la comunidad: al publicar adaptadores LoRA con licencia Apache 2.0, otros desarrolladores pueden partir del adapter v1 (que sí carga sobre Qwen3.5-2B crudo) o del GGUF v3 para ajustes adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M pesa 1,31 GB, por lo que la inferencia del modelo cabe con holgura en tarjetas de 6-8 GB de VRAM; el consumo real dependerá de la longitud de contexto elegida con `-c`.
- Contexto y memoria: el propio autor advierte que `-c` fija el contexto hasta 262.144 tokens y que un valor menor, como 8192, cabe en menos memoria; no se publican cifras exactas de VRAM por tamaño de ventana.
- GPU recomendadas: no se indican modelos concretos. Por el tamaño de los pesos, cualquier GPU de consumo reciente con al menos 6 GB de VRAM es candidata; en RTX 4090, A100 o H100 el modelo queda sobradamente holgado.
- Cabe en GPU de consumo: sí, es el caso de uso previsto; el repositorio destaca que el GGUF Q4_K_M abre en llama.cpp.
- Opciones de despliegue: llama.cpp mediante `llama-server` (ruta recomendada en la model card) con API compatible con OpenAI. Para el adapter v1 (r = 96), la model card muestra código con Transformers, PEFT (`PeftModel`) y `AutoModelForImageTextToText` sobre `unsloth/Qwen3.5-2B`. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Rendimiento (latencia y throughput): no disponible.
- Ajuste de generación sugerido en los ejemplos: `temperature=0.7`, `top_p=0.9`, `max_tokens=256`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Guará 2B | 2.431.476.544 | 262.144 tokens | Apache 2.0 | GGUF Q4_K_M y adaptadores LoRA en Hugging Face |
| Qwen3.5-2B (`Qwen/Qwen3.5-2B`) | 2,43 B (según la model card de Guará) | no disponible | Apache 2.0 (indicada como la misma) | Hugging Face |
| `unsloth/Qwen3.5-2B` (base usada) | 2,43 B (según la model card de Guará) | no disponible | no disponible | Hugging Face |
| Guará 2B v1 (ronda anterior) | 2,43 B | 262.144 tokens | Apache 2.0 | GGUF Q4_K_M en la raíz del repositorio |

## Limitaciones y advertencias

- Entrenado únicamente para portugués de Brasil: el idioma declarado es `pt`; no hay datos que garanticen el comportamiento en otros idiomas.
- Riesgo de alucinación: al no publicarse benchmarks ni evaluación de fidelidad, no existe evidencia objetiva sobre la tasa de errores factuales; un modelo de 2,43 B es más propenso a alucinaciones que modelos mayores.
- Trampa de carga de adaptadores: el adapter `v3/lora` se entrenó sobre el Guará ya fusionado de la ronda anterior (`BASE_GUARA_V2_MESCLADA`) y cargarlo sobre Qwen3.5 crudo omite esos pesos. Para inferencia hay que usar `v3/guara2b-q4_k_m.gguf`; el adapter que sí carga sobre `unsloth/Qwen3.5-2B` es el de `lora/` (v1).
- Comportamiento de chat peculiar: la respuesta del asistente abre con un bloque think vacío (etiquetas think), lo que hay que tener en cuenta al parsear salidas o al construir plantillas propias.
- Tamaño del contexto frente a la memoria: aunque el modelo declara 262.144 tokens, el propio autor advierte que reducir `-c` es necesario para caber en menos memoria; no se han publicado cifras de consumo para contextos largos.
- Descargas y validación: el repositorio acumula 459 descargas y 1 like en el momento de la consulta, por lo que se trata de un modelo de comunidad con poca validación externa.
- Licencia: Apache 2.0, la misma que la base Qwen3.5-2B, lo que permite uso comercial según la model card; conviene revisar los términos del modelo base.
- Sin datos públicos de benchmarks ni de sesgos: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guicybercode/Guara2B
- Base usada: https://huggingface.co/unsloth/Qwen3.5-2B
- Modelo base de referencia: https://huggingface.co/Qwen/Qwen3.5-2B
- Descarga del GGUF v3: https://huggingface.co/guicybercode/Guara2B/resolve/main/v3/guara2b-q4_k_m.gguf
- Descarga del GGUF v1: https://huggingface.co/guicybercode/Guara2B/resolve/main/guara2b-q4_k_m.gguf
- Adaptador LoRA v1: https://huggingface.co/guicybercode/Guara2B/tree/main/lora
- Adaptador LoRA v3: https://huggingface.co/guicybercode/Guara2B/tree/main/v3/lora
- Log de entrenamiento v3: https://huggingface.co/guicybercode/Guara2B/blob/main/v3/train.log
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
