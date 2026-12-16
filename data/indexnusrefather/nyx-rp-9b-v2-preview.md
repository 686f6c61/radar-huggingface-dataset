# Indexnusrefather/Nyx-RP-9B-V2-Preview

## Resumen

Nyx-RP-9B-V2-Preview es un ajuste fino (LoRA) orientado a roleplay y escritura creativa sobre el modelo base Qwen 3.5 de 9.000 millones de parámetros, publicado por el usuario Indexnusrefather. El adaptador se entrenó con el optimizador Muon sobre el dataset propio DSV-4.1-1017-RP-COT, que incorpora tokens de razonamiento (chain-of-thought) generados por un modelo maestro denominado Deepseek V4.1 1017, con más de 100 millones de tokens procesados en una sola época y un total declarado de 170 millones de tokens.

La propuesta diferencial del autor es el entrenamiento directo sobre cuantizaciones GGUF dinámicas de Unsloth (UD-Q3_K_XL), de modo que el modelo pueda ejecutarse en equipos con 6-8 GB de VRAM manteniendo un comportamiento de roleplay de formato largo. El adaptador hereda un estilo de razonamiento conciso "en personaje" antes de la prosa, pensado para conversaciones multi-turno con consistencia de persona y voz de personaje.

Se trata de una versión preview: el autor la describe como un lanzamiento temprano que requiere experimentación y feedback, especialmente en el escalado de potencia del LoRA. La licencia declarada es Apache 2.0 y el idioma soportado es inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen 3.5 9B como base) con adaptador PEFT LoRA |
| Parámetros totales | 9B (modelo base Qwen 3.5 9B); rango del adaptador LoRA no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (UD-Q3_K_XL recomendada, equivalente aproximado a Q4_K_M; quants fusionados con imatrix); safetensors (adaptador LoRA) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA PEFT) y GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) sobre Qwen 3.5 9B, entrenado con el optimizador Muon. El autor indica que el entrenamiento se realizó sobre la cuantización dinámica UD-Q3_K_XL de Unsloth, aprovechando la capacidad de entrenamiento sobre GGUF de Unsloth, con el objetivo de que el adaptador funcione de forma nativa sobre cuantizaciones de baja precisión. El dataset DSV-4.1-1017-RP-COT se construyó priorizando la longitud de cada fila (contexto largo) en lugar del volumen de filas o del coste del modelo maestro. Los datos incluyen tokens de razonamiento generados por un modelo maestro Deepseek V4.1 1017, con más de 100 millones de tokens procesados en una época y 170 millones de tokens declarados en total.

La innovación principal es el enfoque de "reasoning before prose": el adaptador reproduce un chain-of-thought conciso integrado en el personaje antes de generar la respuesta en prosa, lo que según el autor mejora la consistencia de persona y la calidad en roleplay de formato largo. El hardware de entrenamiento fue una única GPU RTX 5070 Ti. El autor publica además quants fusionados con imatrix (con el LoRA aplicado a escala 1.0) y recomienda, si se detecta degradación, cargar el LoRA sobre la cuantización dinámica UD-Q3_K_XL y ajustar la escala.

## Capacidades

- Generación de texto en inglés orientada a roleplay de formato largo y escritura creativa.
- Razonamiento previo a la prosa mediante etiquetas think, con un estilo de chain-of-thought conciso heredado del modelo maestro.
- Consistencia de personaje y voz narrativa en conversaciones multi-turno.
- Soporte de conversaciones (pipeline conversational) y generación de texto estándar vía transformers.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidad de ajuste de intensidad del adaptador mediante el escalado de potencia del LoRA (1.0, 0.9-0.85, 0.8-0.7, 0.6 o menos).
- No se declaran capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Roleplay conversacional local en equipos modestos: con la cuantización UD-Q3_K_XL el modelo está pensado para ejecutarse en GPUs de 6-8 GB de VRAM, permitiendo sesiones de roleplay multi-turno sin depender de la nube.
- Escritura creativa de formato largo: el entrenamiento prioriza la longitud de contexto por fila, lo que lo hace adecuado para generar capítulos, escenas o narrativas extensas con continuidad de personaje.
- Personajes con voz consistente en proyectos de ficción interactiva: el chain-of-thought en personaje ayuda a mantener registro y motivaciones del personaje a lo largo de la conversación.
- Prototipado de asistentes narrativos para juegos de texto: el modelo puede gestionar el diálogo de PNJ y la narración de escenas dentro de un motor de juego que consuma una API compatible con endpoints.
- Evaluación de ajustes LoRA en producción: al publicarse quants fusionados y el adaptador por separado, sirve como caso de estudio para comparar calidad entre cargar el LoRA sobre GGUF dinámico y usar quants fusionados con imatrix.
- Generación de diálogo para guiones y borradores de novela: el estilo de razonamiento previo a la prosa facilita borradores con estructura interna antes de la escritura final.
- Experimentación con escalado de LoRA: el autor documenta escalas de 0.6 a 1.0 para modular la intensidad del ajuste, útil para calibrar el equilibrio entre el comportamiento base de Qwen y el estilo del fine-tune.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a una clasificación en Caliper Bench (https://caliperbench.com/m/nyx-rp-9b-v2-preview-thinking/), pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el autor indica que la cuantización UD-Q3_K_XL (equivalente aproximada a Q4_K_M) está pensada para hardware de 6-8 GB de VRAM.
- GPU recomendadas: no se especifican modelos concretos; el entrenamiento se realizó en una RTX 5070 Ti.
- Compatibilidad con GPU de consumo: sí, el objetivo declarado es ejecución local en GPUs de 6-8 GB de VRAM.
- Opciones de despliegue: transformers (adaptador PEFT), GGUF (quants fusionados con imatrix y carga de LoRA sobre UD-Q3_K_XL), endpoints compatibles; no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nyx-RP-9B-V2-Preview | 9B (base Qwen 3.5 9B) + LoRA | No disponible | Roleplay y escritura creativa con chain-of-thought | Apache 2.0 | Hugging Face, Beavernet |
| Qwen 3.5 9B (base) | 9B | No disponible | Modelo generalista | No disponible en la información | Hugging Face (unsloth/Qwen3.5-9B-GGUF) |
| Alternativas de roleplay de 9B | No disponible | No disponible | Roleplay | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base y a la categoría general.

## Limitaciones y advertencias

- Es una versión preview: el autor advierte de que requiere feedback y experimentación, y que la calidad puede variar según la cuantización y la escala del LoRA.
- Idioma: solo se declara inglés; el rendimiento en castellano no está documentado.
- Longitud de contexto: no se especifica, aunque el entrenamiento prioriza filas largas; no hay garantía documentada de contexto máximo.
- Riesgo de alucinación: no se documenta; al ser un fine-tune de roleplay, la fidelidad factual no es un objetivo declarado.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen 3.5 y el dataset tienen sus propias condiciones que deben verificarse.
- Los quants fusionados aplican el LoRA a escala 1.0; si se percibe degradación, el autor recomienda cargar el LoRA sobre la cuantización dinámica y ajustar la escala.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Indexnusrefather/Nyx-RP-9B-V2-Preview
- Dataset: https://huggingface.co/datasets/Indexnusrefather/DSV-4.1-1017-RP-COT
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Beavernet: https://net.beaverai.org/models?model=Indexnusrefather%2FNyx-RP-9B-CoT-Preview-Flash
- Caliper Bench: https://caliperbench.com/m/nyx-rp-9b-v2-preview-thinking/
