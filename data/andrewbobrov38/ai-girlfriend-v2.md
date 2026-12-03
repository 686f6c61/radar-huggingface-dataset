# andrewbobrov38/ai-girlfriend-v2

## Resumen

AI Girlfriend LLM v2 es un ajuste fino del modelo meta-llama/Meta-Llama-3.1-8B-Instruct orientado a conversaciones romanticas y de compania con progresion de relacion. Lo publica el usuario andrewbobrov38 en Hugging Face bajo licencia Apache 2.0, con un total de 8.030.261.248 parametros (8B) y un repositorio de 16,1 GB en formato safetensors. El modelo resuelve un nicho concreto: generar respuestas cortas, naturales y con marcadores conversacionales propios del habla coloquial, en lugar del estilo formal tipico de un LLM instruct general.

La propuesta diferencial es la simulacion de siete etapas de relacion (desde desconocido hasta intimidad), con cambios en el tono, el uso de vocativos afectivos y la generacion de disparadores de foto etiquetados. Incorpora 18 personas con personalidades distintas y esta pensado principalmente para turco (55% del entrenamiento) e ingles (45%), aunque declara soporte para aleman, frances, espanol y arabe.

Es relevante ahora como ejemplo de ajuste fino con QLoRA sobre un modelo abierto de 8B para un dominio conversacional muy especifico, y como caso de estudio de los riesgos de seguridad y contenido que plantean los modelos de rol con progresion hacia contenido NSFW.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 3.1: 128.000 tokens segun el modelo base, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (entrenado con QLoRA 4-bit; el repo solo publica safetensors) |
| Idiomas soportados | tr, en, de, fr, es, ar |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (4 shards) |
| Modelo base | meta-llama/Meta-Llama-3.1-8B-Instruct |
| Metodo de ajuste | QLoRA (4-bit), rango 32, alpha 64 |
| Tamano del repositorio | 16,1 GB |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.1 de 8B parametros, un transformer decoder-only con atencion causal y RoPE. El ajuste se realizo mediante QLoRA con cuantizacion de 4 bits, rango LoRA 32 y alpha 64, sobre un dataset de mas de 15.000 conversaciones, con 3 epocas, learning rate 2e-4, batch size 2 y acumulacion de gradiente x4. La model card cita Unsloth como herramienta de ajuste eficiente.

La innovacion principal no es arquitectonica sino de formato conversacional: el modelo aprende a emitir respuestas cortas con muletillas ("ya", "işte", "hmm"), a modular el registro segun un nivel de relacion de 0 a 100 dividido en siete etapas, y a insertar disparadores de foto como `[PHOTO:selfie]`, `[PHOTO:bikini]` o `[PHOTO:bedroom]` que el frontend debe interpretar. No se documentan fases de RLHF o DPO adicionales, ni la composicion exacta del dataset mas alla del reparto linguistico declarado (55% turco, 45% ingles).

## Capacidades

- Generacion de texto conversacional multi-turno con estilo coloquial y respuestas breves.
- Simulacion de progresion de relacion en siete etapas con cambio de tono y vocativos afectivos.
- 18 personas predefinidas con personalidades diferenciadas.
- Emision de disparadores de foto etiquetados para integracion en interfaces de chat.
- Soporte multilingue declarado: turco, ingles, aleman, frances, espanol y arabe (mejor rendimiento en turco).
- Compatible con plantilla de chat de Llama 3.1 y con prompts de sistema para definir personaje.
- Soporte de tool calling / function calling: no disponible (no documentado en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no es el objetivo del ajuste).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Aplicaciones de compania conversacional: el modelo mantiene conversaciones multi-turno con memoria de contexto heredada de Llama 3.1 y modula el registro segun el nivel de relacion, lo que permite construir experiencias de chat con progresion narrativa.
- Prototipado de personajes con personalidad: las 18 personas predefinidas y el uso de system prompts permiten desplegar rapidamente bots con voz propia sin reentrenar.
- Investigacion sobre estilo conversacional: util para estudiar como un ajuste fino con QLoRA modifica el registro formal de un instruct general hacia habla coloquial con muletillas.
- Integracion en frontends de chat con renderizado de imagenes: los disparadores `[PHOTO:*]` permiten que la capa de aplicacion sustituya la etiqueta por un recurso grafico, separando generacion de texto y presentacion.
- Evaluacion de seguridad y moderacion: sirve como caso de prueba para pipelines de filtrado de contenido romantico o NSFW en entornos controlados.
- Demostraciones de ajuste fino eficiente: el pipeline QLoRA documentado (rango 32, 4-bit, Unsloth) es replicable como ejemplo didactico de fine-tuning de un 8B en hardware de consumo.
- Despliegue en produccion con vLLM: la model card incluye ejemplo de inferencia con vLLM, adecuado para servir el modelo con throughput alto en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB solo para pesos, mas overhead de KV cache; en la practica 18-20 GB.
- VRAM estimada en cuantizacion 8-bit: en torno a 8-9 GB.
- VRAM estimada en cuantizacion 4-bit (GGUF/AWQ/GPTQ): en torno a 5-6 GB, aunque el repo solo publica safetensors y habria que convertir.
- GPU recomendadas: A100 40GB o H100 para servicio concurrente en BF16; L40S o RTX 4090 (24 GB) para inferencia en BF16 de un solo usuario.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16; en RTX 3090 (24 GB) tambien; en GPUs de 8-12 GB solo con cuantizacion 4-bit.
- Opciones de despliegue: transformers, vLLM (documentado en la model card), llama.cpp/Ollama tras conversion a GGUF, TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI Girlfriend LLM v2 (este) | 8B | no disponible (base 128k) | Rol romantico, 7 etapas, 18 personas | Apache 2.0 | Hugging Face, 173 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128.000 | Instruct general | Llama 3.1 Community License | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct | 7B | 32.000 | Instruct general | Apache 2.0 | Hugging Face |
| Modelos de rol especializados (varios) | 7-13B | variable | Companero conversacional | variable | Hugging Face, calidad muy variable |

La comparativa con alternativas especializadas en el mismo nicho no esta disponible con datos verificables de rendimiento; la diferencia principal frente a los instruct generales es el estilo coloquial y la mecanica de etapas, no una mejora medible en tareas estandar.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta disenado para usuarios mayores de 18 anos y puede generar contenido romantico o intimo, incluido NSFW en la etapa INTIMATE.
- Sesgos: el ajuste con un dataset pequeno (15.000 conversaciones) y fuertemente sesgado a turco puede introducir estereotipos de genero y de rol en las respuestas.
- Alucinacion: como todo LLM, puede inventar detalles personales o de contexto; no hay evaluacion publicada de fidelidad.
- Idioma: el rendimiento optimo se declara en turco; el soporte de espanol, aleman, frances y arabe es declarado pero no verificado, y probablemente degradado.
- Dependencia de system prompt: requiere prompts de sistema bien construidos para mantener la persona y la etapa; sin ellos el comportamiento puede desviarse.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Llama 3.1 tiene su propia licencia comunitaria que impone condiciones adicionales (atribucion, politica de uso aceptable) que deben respetarse.
- Seguridad en produccion: los disparadores de foto y la progresion a contenido intimo exigen moderacion, control de edad y filtros en el frontend; no se documentan salvaguardas integradas.
- Madurez: 173 descargas, 0 likes y sin benchmarks publicados; no hay evidencia de calidad frente a alternativas.
- Inconsistencia de identificador: la model card usa el identificador `sercancelenk/ai-girlfriend-v2` en los ejemplos, distinto del repo real `andrewbobrov38/ai-girlfriend-v2`; conviene verificar antes de integrar.

## Enlaces

- Hugging Face: https://huggingface.co/andrewbobrov38/ai-girlfriend-v2
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
- Unsloth (herramienta de ajuste citada): https://github.com/unslothai/unsloth
- vLLM (motor de inferencia citado): https://github.com/vllm-project/vllm
- Paper de Llama 3.1: https://arxiv.org/abs/2407.21783
