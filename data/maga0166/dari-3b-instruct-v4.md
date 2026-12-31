# maga0166/dari-3b-instruct-v4

## Resumen
Dari 3B Instruct v4 es un ajuste fino (LoRA) del modelo Qwen/Qwen2.5-3B-Instruct, publicado por el usuario maga0166 en Hugging Face. El modelo base es un transformer decoder-only de 3B parametros de la familia Qwen2.5, y el autor lo ha especializado mediante un adaptador LoRA de rango 16 entrenado durante 2 epocas sobre un dataset propio de 1156 pares pregunta/respuesta denominado "Dari's dataset v4". El dataset cubre FAQ limpia, lecciones de profesor, notas de investigacion, proyectos, small talk de persona y preguntas sobre fecha/hora en vivo. El autor declara el tag "dari" (lengua irani occidentales, generalmente escrita con alfabeto arabe-persa) y lenguaje ru en los metadatos, aunque el modelo base Qwen2.5-3B-Instruct es multilingue y la model card no detalla la composicion linguistica real del dataset. La relevancia practica reside en que es un ejemplo de personalizacion ligera de un 3B instruct comercialmente friendly mediante LoRA, publicando a la vez el adaptador y los pesos fusionados en fp16, lo que permite reproducir y adaptar rapidamente un asistente conversacional pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino con LoRA sobre Qwen/Qwen2.5-3B-Instruct |
| Parametros totales | 3B (heredado del modelo base; el recuento no esta verificado en la ficha del repo) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion (el modelo base Qwen2.5-3B-Instruct soporta 32 768 tokens; el fine-tune no especifica cambios) |
| Tipos de cuantizacion | no disponible (se publican pesos fp16 fusionados y adaptador LoRA; no se ofrecen GGUF/AWQ/GPTQ) |
| Idiomas soportados | ru (metadato declarado); tag "dari"; el modelo base es multilingue |
| Licencia | no disponible |
| Formato de pesos | safetensors (modelo fusionado fp16) + adaptador LoRA en la carpeta `adapter/` |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only de la familia Qwen2.5, y se ha adaptado con un LoRA de rango 16. El entrenamiento se realizo durante 2 epocas sobre un dataset propio de 1156 pares Q/A ("Dari's dataset v4") que, segun la model card, incluye: FAQ limpias del autor, lecciones de profesor, notas de investigacion, proyectos, conversacion de persona/small talk y preguntas sobre fecha y hora en vivo. El autor indica que el entrenamiento se ejecuto en Kaggle con 2x Tesla T4. No se ha publicado informacion sobre numero total de tokens de entrenamiento, composicion por idioma, uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales. Se publican tanto el adaptador LoRA (`adapter/`) como los pesos fusionados en fp16 (`model.safetensors`).

## Capacidades
- Generacion de texto conversacional en formato instruccional (chat), heredado de Qwen2.5-3B-Instruct.
- Razonamiento basico y matematica elemental, con la calidad del modelo base 3B.
- Generacion de codigo: heredada del modelo base Qwen2.5, aunque el fine-tune no la refuerza especificamente.
- Soporte de tool calling / function calling: heredado del formato Qwen2.5 si el plantilla de chat se mantiene, no verificado tras el fine-tune.
- Soporte de agentes y razonamiento multi-step: limitado por el tamano (3B) y por el dataset (infimo para tareas agenticas).
- Capacidades multilingues: el modelo base Qwen2.5-3B-Instruct es multilingue, aunque el fine-tune esta orientado a ru/dari segun los tags.
- Respuestas de persona/small talk: es uno de los bloques explicitamente cubiertos por el dataset de entrenamiento.
- Preguntas sobre fecha y hora en vivo: el dataset lo declara como bloque, aunque la actualizacion en tiempo real depende del prompt, no del modelo.

## Casos de uso
- Asistente conversacional personal con tono de "Dari": el fine-tune esta entrenado con bloques de persona/small talk, por lo que puede gestionar respuestas con la personalidad definida en el dataset en conversaciones multi-turno.
- FAQ automatizada sobre un dominio concreto: al haber recibido FAQ limpias del autor, es adecuado para responder preguntas recurrentes dentro del mismo dominio de conocimiento.
- Tutor de lecciones y notas de investigacion: el dataset incluye lecciones de profesor y notas de investigacion, por lo que puede ayudar a repasar material estructurado del autor.
- Prototipado rapido en Kaggle o entornos con 2x T4: el modelo y el adaptador se entrenaron en esa configuracion, lo que facilita reproducir y volver a ajustar con presupuesto reducido.
- Chat genérico en ruso: los metadatos declaran `ru`, y el modelo base Qwen2.5 soporta ruso, por lo que puede usarse como chat de bajo coste en ese idioma sin requisitos fuertes de calidad.
- Experimentos de personalizacion via LoRA: sirve como referencia de pipeline completo (adaptador + pesos fusionados) para replicar el proceso sobre otros datasets Q/A pequenos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni evaluaciones multilingues, y tampoco hay evaluaciones comparativas frente al modelo base.

## Requisitos de hardware
- VRAM estimada para inferencia con pesos fp16 fusionados: aproximadamente 6-7 GB, mas overhead de KV cache y activaciones (estimacion practica a partir de un modelo denso de 3B en fp16; no confirmada en la model card).
- VRAM estimada en cuantizacion 4-bit (GPTQ/AWQ/GGUF Q4, no publicados por el autor, pero compatibles con el base): aproximadamente 2-3 GB.
- GPU recomendadas: el autor entreno en 2x Tesla T4, configuracion que sigue siendo suficiente para inferencia; tambien funciona en A100, H100, L4, RTX 3090/4090 y similares.
- Cabe en GPU de consumo: si en RTX 3060/4060 con cuantizacion 4-bit o 8-bit, y en RTX 4080/4090 en fp16 con margen.
- Opciones de despliegue: transformers (libreria nativa del modelo), text-generation-inference (tag `text-generation-inference`), endpoints_compatible segun tags; no se ha publicado conversion GGUF, por lo que llama.cpp/Ollama requeririan conversion externa del modelo fusionado.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| dari-3b-instruct-v4 (este modelo) | 3B | no disponible (base 32 768) | ru, tag dari | no disponible | LoRA sobre Qwen2.5-3B-Instruct con 1156 Q/A propios |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32 768 tokens | multilingue (~29 idiomas segun la ficha oficial) | Apache 2.0 (segun la ficha oficial del base) | Modelo base; no especializado en "dari" ni en la persona del dataset |
| Llama 3.2 3B Instruct | 3B | 128 000 tokens | 8 idiomas oficiales | Llama 3.2 Community License | Alternativa generalista de 3B, no especializada en ru/dari |
| Gemma 2 2B IT | 2B | 8 192 tokens | multilingue | Gemma Terms of Use | Alternativa ligera para chat, contexto menor |

Nota: los datos de los modelos comparables provienen del conocimiento publico de sus fichas; no se dispone de evaluaciones cuantitativas del modelo de este repositorio para establecer comparaciones de rendimiento.

## Limitaciones y advertencias
- Dataset de entrenamiento muy pequeno (1156 pares Q/A): el riesgo de sobreajuste a la persona y al dominio del autor es alto.
- Sin benchmarks publicados: no es posible validar la calidad frente al modelo base Qwen2.5-3B-Instruct.
- Idiomas declarados contradictorios en los metadatos (tag `dari` vs. lenguaje `ru`): la cobertura real de dari no esta verificada.
- Licencia no disponible en la ficha del repo: no debe asumirse uso comercial hasta confirmar la licencia del modelo base Qwen2.5-3B-Instruct (Apache 2.0 en su ficha oficial) y la del autor.
- El bloque de "live date/time Q&A" del dataset no implica que el modelo consulte la hora real: cualquier respuesta temporal correcta depende de que el prompt inyecte la fecha/hora.
- Riesgo de alucinacion tipico de un 3B: alto en temas fuera del dataset de entrenamiento.
- No se publican archivos GGUF ni cuantizaciones listas para usar; el despliegue en llama.cpp/Ollama requiere conversion previa.
- Tags tool calling y agentes heredados del base no verificados tras el fine-tune: conviene validar antes de usar en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/maga0166/dari-3b-instruct-v4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
