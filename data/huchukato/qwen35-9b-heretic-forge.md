# huchukato/qwen35-9b-heretic-forge

## Resumen

Qwen3.5-9B Heretic Forge es un ajuste fino mediante QLoRA del modelo DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-MAX-MTP, publicado por el usuario huchukato. Su proposito es servir como backend de IA para las funciones de generacion de prompts del ecosistema ForgeHub: reescritura de ideas en prompts detallados de imagen y video, analisis de referencias y generacion de planes de plano para el flujo MiniMax H3 Director, y comprension nativa de la sintaxis de comodines `{option|list}` de ForgeHub.

El modelo se distribuye como pesos bf16 fusionados (clase `Qwen3_5ForConditionalGeneration`) listos para cargar con `transformers` o cargadores de estilo QwenVL-Mod, con una version GGUF cuantizada publicada en un repositorio separado. El ajuste se hizo con QLoRA de rango 32 y alpha 64 sobre todas las proyecciones lineales, durante 282 pasos y 3 epocas en una unica GPU L40.

Su relevancia es acotada pero concreta: no es un modelo generalista de proposito amplio, sino un especialista en tareas de generacion de prompts y salida JSON estricta, construido sobre una base "uncensored" y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (clase `Qwen3_5ForConditionalGeneration`, familia Qwen3.5) |
| Parametros totales | No disponible (el nombre indica 9B, pero el recuento no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (pesos fusionados); GGUF en repositorio separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 fusionado); GGUF disponible aparte |

## Arquitectura y entrenamiento

El modelo parte de la familia Qwen3.5, con una clase de modelo multimodal (`Qwen3_5ForConditionalGeneration`, cargable con `AutoModelForImageTextToText`), lo que sugiere soporte de entrada de imagen y texto. No se detalla en la informacion disponible el numero de capas, dimensiones de atencion ni mecanismos de atencion especificos.

El entrenamiento consistio en un ajuste QLoRA con rango 32 y alpha 64 aplicado a todas las proyecciones lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). Se ejecutaron 282 pasos durante 3 epocas sobre una unica GPU NVIDIA L40, con un dia completo de entrenamiento. El conjunto de datos consta de aproximadamente 4.200 ejemplos de entrenamiento y 220 de evaluacion: unos 3.900 destilados de un profesor de 27B y 412 muestras "gold" escritas a mano que cubren las tareas de prompts de ForgeHub. Los pesos se publican fusionados en bf16, de modo que se cargan como un modelo normal sin necesidad de aplicar adaptadores LoRA.

## Capacidades

- Generacion de texto y reescritura de prompts: convierte ideas breves en prompts detallados para imagen y video.
- Analisis de referencias y generacion de planes de plano para el flujo MiniMax H3 Director (`/ng/analyze` y `/ng/build_plan`).
- Comprension nativa de la sintaxis de comodines de ForgeHub en formato `{option|list}`.
- Salida en JSON estricto cuando se solicita `response_format`: sin bloques de codigo Markdown ni preambulos.
- Capacidad multimodal potencial (carga mediante `AutoModelForImageTextToText` y `AutoProcessor`), aunque no se detalla el alcance exacto en la informacion disponible.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de prompts de imagen y video: el modelo reescribe ideas rudimentarias en prompts detallados y estructurados, que es exactamente la tarea para la que fue ajustado con 412 muestras gold y 3.900 ejemplos destilados.
- Integracion en ForgeHub como backend de IA: sirve directamente las funciones de mejora de prompts y el flujo MiniMax H3 Director, con endpoints `/ng/analyze` y `/ng/build_plan`.
- Produccion de JSON estricto para pipelines automatizados: al entrenarse para responder sin bloques de codigo ni preambulo cuando se pide `response_format`, encaja en pipelines que parsean la respuesta directamente.
- Gestion de comodines en plantillas de prompts: su comprension nativa de `{option|list}` permite generar y manipular plantillas de comodines sin post-procesado.
- Herramientas de creacion de contenido asistida: util como motor de reescritura de descripciones en aplicaciones de generacion visual o audiovisual.
- Prototipado de flujos de direccion de planos: la generacion de planes de plano para el flujo Next Gen Director permite automatizar la descomposicion de una idea en tomas.
- Experimentacion con modelos "uncensored": al estar construido sobre una base sin censura y con licencia Apache 2.0, es adecuado para investigacion sobre comportamiento de modelos sin filtros de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El recuento de parametros no esta confirmado y no se debe inferir el tamano de pesos ni la VRAM a partir de el. Como referencia orientativa, el repositorio ocupa 18,8 GB en bf16.
- GPU recomendadas: no disponible en la informacion proporcionada. El entrenamiento se realizo en una unica NVIDIA L40.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `AutoProcessor` (con `torch_dtype="bfloat16"` y `device_map="auto"`); version GGUF en `huchukato/qwen35-9b-heretic-forge-GGUF` para llama.cpp u otros motores compatibles con GGUF. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- El modelo esta ajustado especificamente para tareas de generacion de prompts de ForgeHub; su rendimiento fuera de ese dominio no esta documentado.
- La base es un modelo "uncensored", por lo que puede producir contenido que otros modelos filtrarian; conviene aplicar controles de contenido propios en produccion.
- La longitud de contexto no esta documentada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Los idiomas soportados no estan documentados; no se puede asumir un rendimiento multilingue solido.
- El recuento de parametros no esta verificado y no debe usarse para estimar requisitos de memoria.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de destilacion de un profesor de 27B pueden tener condiciones adicionales no detalladas en la informacion disponible.
- Riesgo de alucinacion: no documentado; como cualquier modelo de lenguaje, puede generar contenido incorrecto, especialmente fuera de su dominio de ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huchukato/qwen35-9b-heretic-forge
- Version GGUF: https://huggingface.co/huchukato/qwen35-9b-heretic-forge-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-MAX-MTP-GGUF
- Repositorio ForgeHub: https://github.com/huchukato/ForgeHub
- Releases de ForgeHub: https://github.com/huchukato/ForgeHub/releases/latest
