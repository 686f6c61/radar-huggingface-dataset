# Indexnusrefather/Nyx-RP-Small-4B-V1

## Resumen

Nyx-RP-Small-4B-V1 es un ajuste fino (fine-tune) de tipo LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario Indexnusrefather. Está orientado específicamente a roleplay (RP), escritura creativa y conversaciones de formato largo, con un enfoque particular en la consistencia de personaje y la voz narrativa. El modelo se distribuye tanto como adaptador PEFT LoRA como en formato GGUF fusionado, lo que permite usarlo con cuantizaciones del modelo base.

La propuesta diferencial del autor no es el tamaño del modelo de profesor ni el volumen bruto de filas del dataset, sino la longitud de cada ejemplo de entrenamiento: el dataset DSV-4.1-1017-RP-COT contiene más de 100 millones de tokens procesados en una sola época, generados con un modelo profesor denominado Deepseek V4.1 1017 e incluyendo tokens de razonamiento (chain-of-thought) dentro del personaje. El entrenamiento se realizó con el optimizador Muon en una única GPU RTX 5070 Ti.

Es relevante ahora porque ejemplifica una tendencia creciente en la comunidad open source: adaptadores LoRA de bajo coste, entrenados en hardware de consumo, que especializan modelos base pequeños (4B) en nichos concretos como el roleplay con razonamiento previo a la prosa. El modelo se publica bajo licencia Apache 2.0 y está etiquetado como un lanzamiento temprano que requiere experimentación y retroalimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B) con adaptador PEFT LoRA |
| Parametros totales | No disponible (el modelo base es de 4B; el adaptador LoRA no declara su número de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B, no especificada en la ficha) |
| Tipos de cuantizacion | GGUF fusionado (el autor recomienda Q8_0/BF16 como mejor valor); adaptador LoRA compatible con cuantizaciones del base |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) y GGUF (modelo fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parámetros, y se especializa mediante un adaptador LoRA entrenado con el optimizador Muon. El autor indica que el entrenamiento se realizó en una única GPU RTX 5070 Ti, con más de 100 millones de tokens procesados en una sola época sobre el dataset Indexnusrefather/DSV-4.1-1017-RP-COT.

El dataset se generó con un modelo profesor denominado Deepseek V4.1 1017 e incluye tokens de razonamiento (chain-of-thought) integrados dentro del personaje. La filosofía del dataset, según el autor, fue priorizar la longitud de cada fila (ejemplos de conversación largos) frente a aumentar el número de filas o usar un profesor más caro. El resultado es un modelo que hereda un estilo de razonamiento conciso "en personaje" antes de producir la prosa, tratando el roleplay como una tarea de razonamiento estructurado. No se mencionan técnicas de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto conversacional orientada a roleplay de formato largo.
- Consistencia de personaje y voz narrativa a lo largo de conversaciones extensas.
- Razonamiento previo a la prosa mediante etiquetas think (chain-of-thought dentro del personaje).
- Escritura creativa y narrativa (creative writing).
- Conversaciones multi-turno con contexto largo (el autor enfatiza la longitud de los ejemplos de entrenamiento).
- Ajuste de intensidad del LoRA mediante escalado de potencia (1.0, 0.9-0.85, 0.8-0.7, 0.6 o menos) cuando se usa el adaptador sobre cuantizaciones del base.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Roleplay conversacional de formato largo: el modelo está entrenado específicamente para mantener personajes coherentes en conversaciones extensas, gracias a ejemplos de entrenamiento de fila larga y a su razonamiento en personaje antes de responder.
- Escritura creativa asistida: generación de narrativa y diálogo con voz de personaje consistente, adecuado para autores que necesitan borradores de ficción con tono estable.
- Simulación de personajes para videojuegos o experiencias interactivas: el modelo puede encarnar NPC con personalidad definida y razonamiento interno, útil en prototipos de juegos narrativos.
- Generación de diálogos para guiones o novelas: el enfoque en consistencia de voz y razonamiento previo permite producir diálogos con subtexto coherente.
- Chatbots de entretenimiento y acompañamiento conversacional: su especialización en RP lo hace adecuado para aplicaciones de ocio conversacional en inglés.
- Experimentación con adaptadores LoRA y escalado de potencia: los archivos LoRA incluidos permiten a investigadores estudiar el efecto del escalado (1.0 frente a 0.6) sobre el estilo y la intensidad del personaje, útil para calibrar fine-tunes especializados.
- Evaluación de destilación de razonamiento en personaje: el dataset con tokens CoT permite estudiar cómo un modelo pequeño de 4B hereda patrones de razonamiento de un profesor mayor en tareas de roleplay.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El modelo base es de 4B parámetros; el autor recomienda Q8_0/BF16 como mejor valor, lo que sugiere que la inferencia en cuantización Q8_0 o BF16 es viable en GPUs de consumo, pero no se aportan cifras concretas de VRAM.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una RTX 5070 Ti, lo que indica que el flujo de trabajo cabe en hardware de consumo, pero no se especifican GPUs de inferencia recomendadas.
- Cabe en GPU de consumo: previsiblemente sí, al tratarse de un modelo de 4B con cuantizaciones GGUF, aunque no se confirma con datos de VRAM.
- Opciones de despliegue: transformers (librería declarada), GGUF (compatible con llama.cpp y Ollama), adaptador PEFT LoRA sobre cuantizaciones del base Qwen3.5-4B. El autor enlaza builds GGUF de Unsloth para el base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nyx-RP-Small-4B-V1 | 4B (base Qwen3.5-4B) + LoRA | No disponible | Roleplay con CoT en personaje | Apache 2.0 | HF (LoRA + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Modelo generalista | No disponible en la ficha | HF |
| Otros RP fine-tunes de 4B | No disponible | No disponible | Roleplay | Variable | No disponible |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Es un lanzamiento temprano ("recent advancement, requires feedback and experimentation"): el autor no garantiza estabilidad ni calidad en producción.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación no evaluado; no se han publicado benchmarks ni evaluaciones de seguridad.
- Sesgos conocidos: no documentados, pero al ser un fine-tune de roleplay sobre datos generados por un profesor, puede heredar sesgos del dataset y del modelo base.
- La longitud de contexto efectiva no está especificada; aunque el entrenamiento prioriza ejemplos largos, no se confirma el contexto máximo soportado.
- El ajuste de potencia del LoRA implica que el comportamiento varía según el escalado elegido (1.0 frente a 0.6), lo que exige calibración por caso de uso.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B, cuya licencia no se detalla en la ficha.
- El recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.
- El tamaño del repositorio (26,9 GB) incluye múltiples artefactos (LoRA y GGUF), no un único conjunto de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Indexnusrefather/Nyx-RP-Small-4B-V1
- Dataset de entrenamiento: https://huggingface.co/datasets/Indexnusrefather/DSV-4.1-1017-RP-COT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Builds GGUF del base (Unsloth): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
