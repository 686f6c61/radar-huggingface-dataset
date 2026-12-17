# abdullahhrashid/qwen2.5-0.5b-urdu-english

## Resumen

`abdullahhrashid/qwen2.5-0.5b-urdu-english` es un adaptador LoRA de rango 16 entrenado sobre el modelo base Qwen2.5-0.5B, orientado a generacion de texto conversacional bilingue en urdu e ingles. Lo desarrolla el usuario de Hugging Face abdullahhrashid como proyecto de un semestre academico, con el objetivo de mejorar el rendimiento del modelo base en urdu mediante preentrenamiento continuado y ajuste de instrucciones.

El adaptador actualiza 8.798.208 parametros y se carga directamente sobre el checkpoint original de Qwen2.5-0.5B mediante la libreria PEFT. El entrenamiento combino un corpus de preentrenamiento continuado con una mezcla del 80% en urdu y 20% en ingles (con textos de replay en ingles procedentes de WikiText 2), seguido de un ajuste fino sobre 2.432 pares de instrucciones. Segun la model card, el adaptador reduce la perplejidad en urdu de 17,41 a 12,09 y en ingles de 24,62 a 19,94 sobre un conjunto de evaluacion de 48.960 objetivos de siguiente token por idioma.

Su relevancia es limitada pero concreta: cubre un nicho poco atendido (urdu) con un modelo muy pequeno (0,5B de parametros) que puede ejecutarse en hardware de consumo, y publica scripts de entrenamiento, fuentes de datos y un benchmark bilingue junto con una demo en Spaces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B) con adaptador LoRA de rango 16 |
| Parametros totales | Modelo base Qwen2.5-0.5B; adaptador con 8.798.208 parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Urdu (ur) e ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 sobre Qwen2.5-0.5B, un transformer decoder-only de 0,5B de parametros. El adaptador modifica 8.798.208 parametros y se carga sobre el checkpoint base sin necesidad de fusionar pesos. La libreria declarada es PEFT y el pipeline es text-generation.

El entrenamiento tuvo dos fases. Primero, preentrenamiento continuado con una mezcla del 80% en urdu y 20% en ingles: el corpus en urdu proviene de Wikipedia, noticias de Leipzig y FineWeb 2, mientras que el texto de replay en ingles procede de WikiText 2. Despues, ajuste fino sobre 2.432 pares de instrucciones, con datasets que incluyen Almanships/Urdu-Training-for-NLP, saillab/alpaca-urdu-cleaned y databricks/databricks-dolly-15k. La model card no detalla hiperparametros de entrenamiento, numero total de tokens vistos ni si se aplico RLHF o DPO.

La evaluacion publicada mide perplejidad de siguiente token sobre un conjunto reservado de 48.960 objetivos por idioma: el adaptador final obtiene 12,09 en urdu y 19,94 en ingles, frente a 17,41 y 24,62 del modelo base sin tocar. El autor indica que los scripts de entrenamiento, las fuentes de datos y el benchmark bilingue estan en el directorio `project` del repositorio.

## Capacidades

- Generacion de texto conversacional en urdu e ingles mediante plantilla de chat (`apply_chat_template`).
- Comprension y generacion en urdu, con mejora medida en perplejidad respecto al modelo base.
- Traduccion y respuesta a preguntas basicas entre urdu e ingles (la model card muestra un ejemplo de traduccion).
- Ajuste a instrucciones en formato conversacional de un solo turno o multi-turno, segun el ejemplo de la model card.
- Capacidad de razonamiento, codigo y matematicas: no documentada especificamente para este adaptador; heredada del modelo base Qwen2.5-0.5B, sin evaluacion publicada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistente conversacional en urdu para atencion al cliente: el adaptador responde en urdu con una perplejidad de 12,09, lo que permite desplegar un chatbot ligero en un modelo de 0,5B que cabe en hardware modesto.
- Traduccion basica urdu-ingles en aplicaciones de mensajeria: el modelo acepta instrucciones en urdu y genera respuestas o traducciones, util para prototipos de herramientas de traduccion de bajo coste.
- Generacion de respuestas a instrucciones en entornos educativos o de investigacion: el ajuste sobre 2.432 pares de instrucciones (alpaca-urdu-cleaned, dolly-15k) lo hace adecuado para experimentos de ajuste de instrucciones en un idioma de bajos recursos.
- Clasificacion y etiquetado de texto en urdu: al mejorar la modelizacion del idioma, puede usarse como base para tareas downstream de NLP en urdu (analisis de sentimiento, extraccion de informacion) con fine-tuning adicional.
- Prototipado rapido en Spaces o entornos de demo: el autor publica una demo en Hugging Face Spaces, y el adaptador se carga con `AutoPeftModelForCausalLM` en pocas lineas, lo que facilita demos interactivas.
- Investigacion sobre preentrenamiento continuado bilingue: los scripts y el benchmark bilingue del directorio `project` permiten reproducir y comparar estrategias de mezcla de idiomas (80/20 urdu/ingles) en modelos pequenos.
- Despliegue en dispositivos con recursos limitados: al ser un adaptador sobre un modelo de 0,5B, puede ejecutarse en GPU de consumo o incluso en CPU con cuantizacion del modelo base.

## Benchmarks y rendimiento

La unica metrica publicada es la perplejidad de siguiente token sobre un conjunto reservado de 48.960 objetivos por idioma:

| Metrica | Modelo base Qwen2.5-0.5B | Adaptador final |
|---|---|---|
| Perplejidad en urdu | 17,41 | 12,09 |
| Perplejidad en ingles | 24,62 | 19,94 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 0,5B de parametros; en bfloat16 ocupa aproximadamente 1 GB de pesos, mas el adaptador LoRA (8,8M de parametros, decenas de MB). Con cuantizacion de 4 bits del modelo base, la huella puede bajar por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el ejemplo de la model card usa `torch_dtype=torch.bfloat16` en CUDA.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores, y previsiblemente en GPUs integradas con suficiente memoria.
- Opciones de despliegue: PEFT + Transformers (metodo documentado en la model card); el modelo base puede servirse con vLLM, llama.cpp, Ollama o TGI tras fusionar el adaptador o convertirlo a GGUF, aunque estas rutas no estan documentadas por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en urdu | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abdullahhrashid/qwen2.5-0.5b-urdu-english | 0,5B base + 8,8M adaptador | No disponible | Perplejidad 12,09 (conjunto propio) | No disponible | Hugging Face (adaptador PEFT) |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | No disponible en esta ficha | Perplejidad 17,41 (mismo conjunto) | No disponible en esta ficha | Hugging Face |
| Otros modelos urdu de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos con otras alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo se entreno como proyecto de un semestre y que sus respuestas pueden contener errores factuales y de traduccion.
- Riesgo de alucinacion: al tratarse de un modelo de 0,5B ajustado con un volumen reducido de instrucciones (2.432 pares), la fiabilidad factual es baja.
- Limitaciones de idioma: solo cubre urdu e ingles; no hay evaluacion de otros idiomas.
- Licencia no disponible: no se especifica la licencia del adaptador, lo que impide confirmar si se permite uso comercial. Ademas, los datasets de origen tienen sus propios terminos de atribucion y uso, segun la model card.
- El contexto maximo no se documenta en la informacion disponible; depende del modelo base Qwen2.5-0.5B.
- No hay soporte documentado de tool calling, agentes ni modo thinking; no conviene asumir estas capacidades en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de repo de 0,0 GB, lo que sugiere que los pesos del adaptador podrian no estar subidos o ser minimos; conviene verificar la disponibilidad real de los archivos antes de usarlo.
- Las metricas publicadas son solo de perplejidad sobre un conjunto propio; no hay evaluaciones independientes de calidad conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/abdullahhrashid/qwen2.5-0.5b-urdu-english
- Demo en Spaces: https://huggingface.co/spaces/abdullahhrashid/urdu-english-chat
- Codigo de entrenamiento y evaluacion: https://huggingface.co/abdullahhrashid/qwen2.5-0.5b-urdu-english/tree/main/project
- Fuentes de datos: https://huggingface.co/abdullahhrashid/qwen2.5-0.5b-urdu-english/blob/main/project/README.md
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
