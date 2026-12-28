# Indexnusrefather/Nyx-RP-V2.5-9B

## Resumen
Nyx-RP-V2.5-9B es un ajuste fino (finetune) por LoRA del modelo Qwen/Qwen3.5-9B, desarrollado por el usuario Indexnusrefather y publicado en Hugging Face el 25 de diciembre de 2026. Está orientado a roleplay (RP) y escritura creativa de formato largo, con un enfoque explícito en la coherencia de personaje y la voz narrativa: según la model card, busca "reasoning before prose", es decir, razonamiento previo a la generación de la prosa. El problema que resuelve es el de adaptar un modelo generalista de 9B a conversaciones de rol multi-turno con personajes consistentes, sin necesidad de reentrenar la base.

La relevancia actual del modelo es limitada pero concreta: se publica como una iteración (V2.5) sobre una versión anterior (V2), entrenada con una metodología "ligeramente más agresiva" y con el optimizador Muon, sobre un dataset propio de roleplay y cadena de pensamiento (Indexnusrefather/DSV-4.1-1017-RP-COT, del que la model card indica 170M tokens). Se distribuye tanto como adaptador PEFT LoRA como en ficheros de modelo fusionados en safetensors y en cuantizaciones GGUF. A fecha de la consulta acumula 199 descargas y 2 likes, por lo que se trata de un modelo de nicho, de autor individual y con validación comunitaria escasa.

Los datos disponibles sobre arquitectura, contexto y parámetros provienen únicamente de los metadatos de Hugging Face y de la model card; el modelo base (Qwen3.5-9B) no detalla aquí su arquitectura interna ni su ventana de contexto, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ajuste fino por LoRA (PEFT) sobre Qwen/Qwen3.5-9B; arquitectura interna del modelo base no disponible |
| Parametros totales | Segun la model card, 9B (heredados del modelo base Qwen3.5-9B); recuento de parametros sin verificar por Hugging Face |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (incluye recomendacion UD-Q5-K-XL y referencia a builds UD-Q8_K_XL de Unsloth); adaptadores LoRA en bf16 y fp32; safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado y adaptadores LoRA), GGUF |

## Arquitectura y entrenamiento
El modelo es un ajuste fino por LoRA sobre Qwen/Qwen3.5-9B, con relación de finetune respecto al modelo base. La model card indica que se entrenó con el optimizador Muon y que el dataset utilizado es Indexnusrefather/DSV-4.1-1017-RP-COT, descrito en la propia card como un conjunto de roleplay con cadena de pensamiento (RP-CoT) de aproximadamente 170M tokens. No se detallan en la información disponible la composición del dataset, el número exacto de pasos de entrenamiento, la tasa de aprendizaje, el rango del LoRA ni si hubo fases de RLHF o DPO.

La innovación técnica destacable, según el autor, es el enfoque de "reasoning before prose": el modelo genera razonamiento antes de la prosa narrativa, lo que la model card asocia a una mejor coherencia de personaje y a la gestión de roleplay de formato largo. Como artefacto de despliegue, se ofrecen adaptadores LoRA (recomendados en bf16, con fp32 como opción) y ficheros fusionados. El autor recomienda cargar el adaptador LoRA en GGUF junto con las cuantizaciones de Unsloth, y ajustar la escala del LoRA mediante el argumento `--lora-scaled`: 1.0 como potencia base, 0.9-0.85 para "anclar" el modelo si 1.0 resulta demasiado intenso, 0.8-0.7 para reducir la prominencia del LoRA y 0.6 o menos para efectos apenas perceptibles.

## Capacidades
- Generación de texto orientada a roleplay de formato largo (long-form RP).
- Coherencia de personaje y consistencia de persona a lo largo de la conversación.
- Voz narrativa controlada, con foco en la escritura creativa en inglés.
- Razonamiento previo a la prosa (modo RP-CoT), según la model card.
- Ajuste de intensidad del comportamiento del LoRA mediante escalado (`--lora-scaled`).
- Compatible con endpoints de inferencia de Hugging Face (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking explícito; no disponible.
- Capacidades multilingües: solo inglés según los metadatos; no disponible para otros idiomas.

## Casos de uso
- Roleplay conversacional multi-turno: el modelo está entrenado específicamente para mantener personas y voces de personaje en inglés, con el foco en RP de formato largo declarado en la model card; es adecuado para aplicaciones de chat de rol o narrativa interactiva.
- Escritura creativa asistida: dado su enfoque en "writer" y prosa narrativa, sirve para generar escenas, diálogos y continuaciones de ficción en inglés con consistencia de personaje.
- Prototipado de personajes para videojuegos o novelas interactivas: el LoRA puede cargarse sobre cuantizaciones GGUF de Qwen3.5-9B y ajustarse con escalas de 0.6 a 1.0 para moderar la intensidad del estilo, lo que facilita iterar sobre el tono del personaje.
- Generación de borradores narrativos con razonamiento intermedio: el formato RP-CoT permite que el modelo razone antes de escribir la prosa, útil para guiones o tramas que requieren planificación previa de la escena.
- Evaluación de datos sintéticos de roleplay: el dataset DSV-4.1-1017-RP-COT y el propio modelo pueden emplearse como referencia para generar o filtrar conversaciones de rol en inglés en pipelines de investigación sobre calidad de personajes.
- Experimentación educativa con LoRA y Muon: el artefacto incluye adaptadores y ficheros fusionados, lo que lo convierte en un caso práctico para estudiar carga de adaptadores PEFT, merge con safetensors y despliegue con llama.cpp/Ollama en GGUF.
- Pruebas anónimas en entornos de terceros: la model card menciona disponibilidad puntual en beaver net con cuantización UD-Q8_K_XL, útil para evaluar el modelo sin infraestructura propia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como cifra oficial; el tamaño del repositorio es de 23,4 GB, y el modelo base se anuncia como de 9B parámetros. La cifra de VRAM real depende de la cuantización elegida (el autor recomienda UD-Q5-K-XL y referencia UD-Q8_K_XL), pero no se proporcionan mediciones.
- GPU recomendadas: no disponible en la información proporcionada; no se indican modelos de GPU concretos (A100, H100, RTX 4090, etc.).
- Encaje en GPU de consumo: no disponible; no se confirma ni descarta.
- Opciones de despliegue: adaptadores PEFT con transformers; ficheros GGUF compatibles con llama.cpp/Ollama (la model card recomienda las cuantizaciones GGUF de Unsloth para Qwen3.5-9B); compatible con endpoints de Hugging Face; el autor menciona el argumento `--lora-scaled`, propio de llama.cpp.
- Latencia y throughput estimados: no disponible.
- Advertencia del autor: no espera margen apreciable entre cargar el LoRA en fp32 frente a bf16; recomienda bf16 salvo que se quiera probar fp32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nyx-RP-V2.5-9B | 9B (base Qwen3.5-9B) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (199 descargas, 2 likes) |
| Qwen/Qwen3.5-9B (modelo base) | 9B | No disponible | No disponible en esta informacion | No disponible en esta informacion | Hugging Face |
| Nyx-RP-V2 (version anterior) | 9B, segun referencia del autor | No disponible | No disponible | No disponible | No disponible con detalle |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada; la comparación se limita a lo arriba indicado.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la model card; al ser un finetune de roleplay en inglés sobre un modelo base no verificado, los sesgos de estilo y de contenido no están auditados.
- Riesgo de alucinación: no se reporta evaluación de factualidad; al estar orientado a prosa creativa, no debe usarse para tareas factuales sin verificación.
- Limitaciones de contexto e idioma: solo inglés declarado; longitud de contexto no disponible; no hay soporte documentado de otros idiomas.
- Restricciones de licencia: Apache 2.0 en el proyecto, pero el uso comercial está condicionado por la licencia del modelo base y de las cuantizaciones utilizadas (no especificada en esta información).
- Detalles de entrenamiento ausentes: no se documentan hiperparámetros, composición del dataset ni fases de alineación (RLHF/DPO), lo que limita la reproducibilidad.
- Escalado del LoRA: el autor advierte de que a escala 1.0 el modelo puede resultar "incoherente" o "demasiado intenso"; recomienda bajar a 0.9-0.85 o 0.8-0.7 si es necesario.
- Cuantizaciones GGUF: el autor señala que "podría" haber cuantizaciones poco fiables; la recomendación concreta es UD-Q5-K-XL.
- Madurez del proyecto: autor individual, pocas descargas (199) y pocos likes (2), sin benchmarks ni revisión comunitaria; no apropiado para producción sin evaluación propia.
- Recuento de parámetros sin verificar por la plataforma; no debe inferirse VRAM ni tamaño de pesos a partir de él.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Indexnusrefather/Nyx-RP-V2.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/Indexnusrefather/DSV-4.1-1017-RP-COT
- Cuantizaciones GGUF de Unsloth para Qwen3.5-9B: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Pruebas anónimas en beaver net (referencia de la model card): https://net.beaverai.org/models?sort=new&model=Indexnusrefather%2FNyx-RP-V2.5-9B-UD-Q8_K_XL
