# LouieR09112/jairo-ai-1.5-flash

## Resumen

Jairo AI 1.5 Flash (8B) es un modelo conversacional de 8.190.735.360 parámetros publicado por LouieR09112, derivado de Qwen/Qwen3-8B mediante un ajuste fino supervisado (SFT) con LoRA de 4 bits. Su objetivo declarado es ofrecer respuestas concisas de asistente cotidiano; el adaptador se fusionó en los pesos BF16 oficiales de Qwen3-8B y se publicó en FP16 como pesos autónomos, sin necesidad de descargar el modelo base por separado. Arquitectura: Qwen3ForCausalLM (transformer denso). Contexto: no disponible en la información proporcionada.

El entrenamiento fue muy restringido: 250 pasos sobre 2.500 ejemplos del dataset trl-lib/Capybara, con un adaptador de 43.646.976 parámetros entrenables (aproximadamente el 0,53 % del total). El autor indica que tanto el entrenamiento como la prueba de humo se realizaron con la opción enable_thinking=False, de modo que el modelo no está ajustado para el modo de razonamiento extendido de la familia Qwen3.

Es relevante ahora porque muestra un patrón habitual en el ecosistema open source: adaptadores LoRA de bajo coste fusionados y redistribuidos bajo licencia Apache-2.0. No obstante, el repositorio no publica ninguna evaluación de benchmarks, y el propio autor advierte de que la prueba de humo no constituye evidencia de rendimiento general ni de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal denso) |
| Parametros totales | 8.190.735.360 (8,2 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No se publican pesos cuantizados; el repositorio contiene FP16. Compatible con cuantizacion posterior (GGUF, AWQ, GPTQ) mediante herramientas externas, aunque no esta verificada en la informacion disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, en cinco shards (aproximadamente 16,38 GB en total) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer causal denso de 8,2 B de parámetros. El ajuste se realizó con SFT y QLoRA de 4 bits sobre el checkpoint unsloth/Qwen3-8B-bnb-4bit, con un adaptador de 43.646.976 parámetros entrenables (0,53 % del modelo base). El entrenamiento duró 250 pasos sobre 2.500 ejemplos de trl-lib/Capybara, un dataset de conversación instruida; no se reporta número de tokens, composición detallada, ni uso de RLHF, DPO o RL.

Tras el entrenamiento, el delta LoRA se fusionó en los pesos BF16 oficiales de Qwen3-8B y se guardó en FP16 en cinco shards de safetensors, lo que permite cargar el repositorio de forma independiente. No se describe ninguna innovación técnica propia del autor: ni decodificación especulativa, ni atención lineal, ni cambios en la arquitectura. La única particularidad operativa es el uso de enable_thinking=False en las plantillas de chat, que desactiva la fase de razonamiento explícito característica de Qwen3.

## Capacidades

- Generación de texto conversacional en inglés, orientada a respuestas breves de asistente cotidiano.
- Chat multi-turno mediante la plantilla de chat de Qwen3 (apply_chat_template).
- Modo de razonamiento desactivado de forma explícita (enable_thinking=False) en entrenamiento y prueba; no se documenta comportamiento en modo thinking.
- Soporte de tool calling / function calling: no documentado en la información disponible (heredado potencialmente de Qwen3, no verificado en este fine-tune).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según el campo language de la model card.
- Capacidades de visión, audio o multimodalidad: no disponibles; el pipeline es text-generation.

## Casos de uso

- Asistente conversacional ligero en inglés: el modelo responde a peticiones cotidianas con salidas concisas gracias al ajuste SFT sobre Capybara; adecuado para prototipos de chatbot de una sola ronda o pocas rondas.
- Generación de respuestas de FAQ: con 8,2 B de parámetros y pesos FP16 de 16,38 GB, puede servirse en una única GPU para responder preguntas frecuentes de un sitio en inglés.
- Evaluación comparativa de técnicas de fine-tuning: el repositorio documenta de forma transparente el pipeline (QLoRA 4 bits, 250 pasos, 2.500 ejemplos, fusión en BF16 → FP16), lo que lo convierte en una referencia didáctica para replicar el procedimiento.
- Base para segundos ajustes: al publicarse en safetensors estándar con licencia Apache-2.0, puede usarse como punto de partida de nuevos SFT o DPO en pipelines con Transformers, TRL o Unsloth.
- Servicio de inferencia compatible con TGI/endpoints: las etiquetas incluyen text-generation-inference y endpoints_compatible, de modo que puede desplegarse en infraestructura gestionada de Hugging Face sin conversión adicional.
- Generación de texto en lote offline: para tareas de redacción breve en inglés donde la latencia no es crítica y se dispone de GPU con suficiente VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no reporta evaluación de benchmarks ni resultados comparativos, y que la prueba de humo con un único prompt no es evidencia de rendimiento general.

## Requisitos de hardware

- VRAM estimada en FP16 (pesos publicados): aproximadamente 16,4 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica, entre 20 y 24 GB para inferencia con contexto moderado.
- VRAM estimada en cuantización de 8 bits: aproximadamente 9-10 GB de pesos.
- VRAM estimada en cuantización de 4 bits (no publicada, requeriría cuantizar por cuenta propia): aproximadamente 5-6 GB de pesos.
- GPU recomendadas: A100 40 GB, H100, L40S o A10G 24 GB para FP16; RTX 4090 (24 GB) es suficiente en FP16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 (24 GB) en FP16; en GPUs de 16 GB o menos sería necesario cuantizar a 8 o 4 bits, conversión no verificada en la información disponible.
- Opciones de despliegue: Transformers (el autor incluye un ejemplo con AutoModelForCausalLM y torch.float16), text-generation-inference (etiqueta tgi y endpoints_compatible), vLLM y llama.cpp/Ollama tras conversión a GGUF (no documentada por el autor).
- Latencia y throughput: no disponibles; no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jairo AI 1.5 Flash (8B) | 8,2 B | No disponible | Sin benchmarks; solo prueba de humo de un prompt | Apache-2.0 | Hugging Face (LouieR09112/jairo-ai-1.5-flash), 0 descargas |
| Qwen/Qwen3-8B (base) | 8,2 B | No disponible en la informacion proporcionada | Modelo oficial con evaluacion propia en su model card (no reproducida aqui) | Apache-2.0 | Hugging Face, ampliamente distribuido |
| Modelos de 8 B ajustados con SFT sobre Capybara | No disponible | No disponible | No disponible | Variable | No disponible |

La comparación directa con alternativas de la misma categoría no está respaldada por datos en la información proporcionada: no se dispone de resultados de benchmarks del fine-tune ni de modelos comparables concretos con métricas verificadas.

## Limitaciones y advertencias

- Sin benchmarks: no existe ninguna evaluación publicada de MMLU, HumanEval, GSM8K ni de calidad conversacional; la única prueba es un prompt de humo.
- Riesgo de alucinación: al ser un fine-tune de 250 pasos sobre 2.500 ejemplos, la alineación es mínima y puede heredar errores y sesgos de Qwen3-8B y de Capybara.
- Idioma: la model card declara únicamente inglés; el rendimiento en castellano no está verificado y probablemente sea inferior al del modelo base.
- Modo thinking: el entrenamiento se hizo con enable_thinking=False, por lo que el comportamiento en modo de razonamiento extendido de Qwen3 no está ajustado y puede degradarse.
- Proveniencia de datos: el autor reconoce que la model card de trl-lib/Capybara no declara licencia ni relación con el dataset original; la declaración Apache-2.0 se basa en la correspondencia con LDJnr/Capybara y HuggingFaceH4/capybara, y queda pendiente de revisión por el propietario.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar la cadena de licencias del dataset de entrenamiento antes de un despliegue en producción.
- Adopción nula: 0 descargas y 0 likes en el momento de la consulta; no hay señales de uso en comunidad ni soporte mantenido.
- No hay cuantizaciones publicadas ni receta GGUF; cualquier uso en hardware de consumo requiere conversión propia.
- No se documenta soporte de tool calling, agentes ni contexto largo específico de este fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LouieR09112/jairo-ai-1.5-flash
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Checkpoint de entrenamiento (QLoRA 4 bits): https://huggingface.co/unsloth/Qwen3-8B-bnb-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/trl-lib/Capybara
- Dataset original: https://huggingface.co/datasets/LDJnr/Capybara
- Versión formateada del dataset: https://huggingface.co/datasets/HuggingFaceH4/capybara
