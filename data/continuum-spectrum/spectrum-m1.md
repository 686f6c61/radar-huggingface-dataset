# continuum-spectrum/spectrum-m1

## Resumen

Spectrum M1 es un modelo de generacion de texto de muy pequeno tamano (596 millones de parametros) desarrollado por Continuum Technologies (continuum-spectrum) como un ajuste fino de Qwen3-0.6B-Base. Su objetivo es cubrir tareas sencillas de deberes, Python corto y conversacion cotidiana, con un enfoque de despliegue ligero: el autor lo distribuye tanto en safetensors de 16 bits como en una copia ONNX cuantizada a 8 bits para ejecutarse en el navegador mediante Transformers.js y WebGPU.

El modelo se entrena sobre unos 49.000 ejemplos preparados a partir de cinco datasets publicos (GSM8K, MBPP, OpenCodeInstruct, Dolly 15k y OASST2) mas ejemplos propios, con un ajuste fino de aproximadamente dos horas en un Mac sobre el 70 % de esos datos. Su relevancia practica radica en que ofrece un punto de partida extremadamente barato en recursos para prototipos de chat, ejercicios de matematicas basicos y generacion de codigo Python elemental directamente en el cliente, sin infraestructura de servidor.

La ventana de contexto efectiva es de 512 tokens y el unico idioma declarado es el ingles. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B-Base) |
| Parametros totales | 596.049.920 (aproximadamente 0,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (limite de entrenamiento) |
| Tipos de cuantizacion | 16 bits (safetensors) y 8 bits (ONNX, `dtype: "q8"`) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

Spectrum M1 parte de Qwen3-0.6B-Base, un transformer decoder-only de unos 596 millones de parametros, y aplica un ajuste fino supervisado sobre aproximadamente el 70 % de unos 49.000 ejemplos preparados. El entrenamiento se realizo durante unas dos horas en un Mac, lo que indica un ajuste fino de bajo coste computacional y probablemente con LoRA o tecnicas equivalentes, aunque el autor no detalla el metodo exacto ni la tasa de aprendizaje.

Los datos de entrenamiento provienen de GSM8K (matematicas escolares), MBPP (programacion Python basica), OpenCodeInstruct (instrucciones de codigo, con respuestas generadas por Qwen2.5), Dolly 15k (instrucciones generales), OASST2 (conversacion asistida) y ejemplos cortos propios redactados con Claude. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El formato de prompt es texto plano con el esquema `User: <pregunta>` seguido de `Spectrum:` y terminacion en `<|endoftext|>`, sin plantilla de chat formal.

## Capacidades

- Generacion de texto conversacional en ingles para preguntas cotidianas y de cultura general.
- Resolucion de problemas matematicos de varios pasos, aunque con errores frecuentes en operaciones encadenadas.
- Generacion de codigo Python corto y sencillo, orientado a ejercicios tipo MBPP.
- Razonamiento de un solo turno con contexto corto (hasta 512 tokens).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso autonomo.
- Capacidad multilingue limitada al ingles.
- No tiene vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Chat de soporte basico en el navegador: el modelo puede ejecutarse con Transformers.js y WebGPU para responder preguntas frecuentes en ingles sin enviar datos a un servidor, gracias a su copia ONNX de 8 bits.
- Ayuda con deberes escolares de matematicas elementales: util para resolver problemas de aritmetica de varios pasos similares a GSM8K, siempre con verificacion humana por su tendencia a fallar en sumas encadenadas.
- Generacion de fragmentos de Python para ejercicios de aprendizaje: adecuado para producir funciones cortas y ejemplos de codigo en entornos educativos o de prototipado rapido.
- Demos interactivas de IA en el cliente: su tamano reducido y su formato ONNX permiten incrustarlo en paginas web como demostracion de inferencia local en el navegador.
- Asistente conversacional de un solo turno para tareas triviales: puede gestionar preguntas generales de cultura o definiciones breves, aunque la memoria entre turnos es poco fiable.
- Prototipado de pipelines de generacion de texto en entornos con recursos muy limitados: sirve como modelo de referencia para validar integraciones con Transformers.js, `mlx_lm` u otros runtimes ligeros antes de escalar a modelos mayores.
- Clasificacion o reformulacion de textos cortos en ingles: util para tareas de reescritura o resumen de fragmentos de menos de 512 tokens.

## Benchmarks y rendimiento

El autor publica unicamente pruebas propias evaluadas a mano, sin comparacion con modelos de referencia. Los resultados son los siguientes:

| Test | M0.9 | M1 | M1 8-bit (en el procesador) |
|---|---|---|---|
| 54 preguntas | 16 | 48 | 48 |
| 14 preguntas reservadas | 6 | 13 | 13 |
| 45 preguntas de M0.9, mayoritariamente verificacion de afirmaciones | 39 | 41 | 40 |
| 14 preguntas reservadas de M0.9 | 12 | 13 | 13 |

El propio autor advierte que estas cifras favorecen a M1 porque el tipo de preguntas de practica fue elegido por alguien que ya habia visto los tests. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 1,2 GB de pesos mas overhead de activaciones, alrededor de 2 GB en total.
- VRAM estimada en 8 bits (ONNX q8): aproximadamente 600 MB de pesos, menos de 1 GB en total.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; cabe en RTX 3060, RTX 4060, RTX 4090 y tambien en GPUs integradas con WebGPU.
- Cabe en GPU consumer y en portatiles; el autor lo entreno y ejecuto en un Mac, por lo que tambien funciona en Apple Silicon con `mlx_lm`.
- Opciones de despliegue: Transformers.js con WebGPU (formato ONNX), `mlx_lm` en Mac (safetensors), y en principio cualquier runtime compatible con safetensors como llama.cpp tras conversion a GGUF, aunque no esta documentado por el autor.
- Latencia y throughput: no disponibles. El modelo es lo bastante pequeno como para esperar decenas de tokens por segundo en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Spectrum M1 | 0,6 B | 512 tokens | Apache 2.0 | Hugging Face (safetensors y ONNX) |
| Qwen3-0.6B-Base | 0,6 B | 32.768 tokens (modelo base) | Apache 2.0 | Hugging Face |
| Qwen3-0.6B (instruct) | 0,6 B | 32.768 tokens | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 0,36 B | 8.192 tokens | Apache 2.0 | Hugging Face |

Spectrum M1 comparte arquitectura y licencia con Qwen3-0.6B-Base, pero reduce drasticamente la ventana de contexto efectiva (512 frente a 32.768 tokens) y limita el idioma al ingles. Frente a Qwen3-0.6B instruct, Spectrum M1 no ofrece plantilla de chat ni modo de razonamiento. Frente a SmolLM2-360M-Instruct, Spectrum M1 es algo mayor pero con contexto mucho mas corto.

## Limitaciones y advertencias

- Alucinacion frecuente: el autor documenta que inventa hechos, como atribuir a Buzz Aldrin el primer viaje a Marte.
- Susceptible a afirmaciones falsas: acepta como ciertas premisas incorrectas, como que el Sol gira alrededor de la Tierra.
- Memoria a corto plazo poco fiable: puede olvidar informacion mencionada dos mensajes antes.
- Repeticiones: algunas respuestas repiten la misma frase de forma ciclica.
- Errores en aritmetica de varios pasos: el autor cita un caso en el que calculo 10 como media de 4, 8 y 12.
- Conocimiento muy limitado y sin acceso a informacion en vivo ni a internet.
- Ventana de contexto de solo 512 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo ingles; no se ha validado su comportamiento en castellano.
- La copia ONNX de 8 bits no habia sido probada en navegador en el momento de publicar la model card.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3-0.6B-Base conviene conservar los avisos de licencia correspondientes.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/continuum-spectrum/spectrum-m1
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset Dolly 15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2
