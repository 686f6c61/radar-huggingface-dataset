# Convergent-ch/Goofyix-1.0

## Resumen

Goofyix 1.0 es un ajuste fino (fine-tune) del modelo Qwen3.5-0.8B, desarrollado por Convergent-ch como parte de su proyecto Goofyix de "experimentos raros y aleatorios". Se trata de un modelo de chat pequeno (852.985.920 parametros, aproximadamente 0,85 mil millones) cuyo objetivo es replicar el estilo de conversacion informal de Discord: mensajes cortos, ingles casual y sin el tono formal de un asistente. No se entreno desde cero, sino que parte de los pesos del modelo Qwen3.5-0.8B del equipo Qwen de Alibaba Cloud.

El modelo se presenta explicitamente como un "juguete" (toy) por parte de su autor, sin pretensiones de utilidad general. La relevancia de esta ficha es documental: ilustra el caso de un fine-tune de estilo con LoRA sobre un modelo base pequeno, con un dataset minimo (128 respuestas de una sola persona en cinco conversaciones de Discord) y una licencia permisiva Apache 2.0. Es util para entender los limites de los fine-tunes de estilo con datos escasos y para evaluar el ecosistema de modelos derivados de Qwen3.5.

El modelo conserva la arquitectura del base Qwen3.5-0.8B, pero el autor no detalla en la model card la arquitectura interna ni la longitud de contexto del modelo original. Se distribuye en formatos safetensors (con el codificador de vision del base intacto) y GGUF (solo texto, cuantizacion Q8_0, 812 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-0.8B; no detallada en la model card) |
| Parametros totales | 852.985.920 (aproximadamente 0,85 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (812 MB, solo texto); safetensors en precision original |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen3.5-0.8B, un modelo de la familia Qwen3.5 de Alibaba Cloud. El autor no especifica en la model card la arquitectura interna del base (tipo de atencion, capas, dimensiones ocultas), por lo que estos datos se consideran no disponibles. El ajuste se realizo mediante LoRA de rango 16 aplicado a las proyecciones de atencion y MLP del modelo de lenguaje, y posteriormente se fusiono (merged) en los pesos finales.

El dataset de entrenamiento consistio en 128 respuestas de una sola persona extraidas de cinco conversaciones en ingles de Discord, usando los mensajes anteriores como contexto. Solo se aprendieron las respuestas; se enmascararon enlaces, direcciones de correo, telefonos y menciones @. Los chats se procesaron solo con scripts y no se leyeron durante el trabajo, y los datos no se publican. Se entrenaron dos epocas (aproximadamente 2.500 tokens aprendidos, learning rate 2e-4); la perdida de validacion paso de 3,94 a 2,90. Se probaron primero cuatro epocas, pero se produjo sobreajuste, por lo que se conservo el modelo de dos epocas. El codificador de vision del modelo base se mantiene sin cambios en los safetensors, aunque no se entreno ni se probo.

## Capacidades

- Generacion de texto conversacional en ingles con estilo informal de Discord (mensajes cortos, sin tono de asistente).
- Conversacion multi-turno basica, limitada por el contexto del modelo base.
- Capacidad de vision heredada del base en los safetensors, aunque no entrenada ni probada (el GGUF es solo texto).
- Soporte de plantilla de chat de Qwen3.5 con opcion de desactivar el modo thinking (enable_thinking=False).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingue: solo ingles declarado.

## Casos de uso

- Prototipado de bots de Discord con personalidad informal: el modelo puede generar respuestas cortas y casuales para un bot de comunidad, aprovechando su estilo entrenado especificamente para ese registro.
- Experimentacion con fine-tunes de estilo: sirve como caso de estudio para desarrolladores que quieran replicar el proceso LoRA de rango 16 con datasets minimos y evaluar el sobreajuste.
- Pruebas de despliegue ligero en Ollama: el GGUF Q8_0 de 812 MB permite ejecutar el modelo en hardware modesto para demos y pruebas de integracion.
- Generacion de respuestas de relleno en entornos de prueba: util para simular conversaciones en tests de UI o pipelines de chat sin necesidad de un modelo grande.
- Investigacion sobre herencia de capacidades del base: permite estudiar como un fine-tune de estilo afecta a las capacidades de vision y generacion del Qwen3.5-0.8B original.
- Educacion y divulgacion: ejemplo practico de como se construye y documenta un fine-tune de juguete con licencia Apache 2.0, util en talleres de IA open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta la evolucion de la perdida de validacion (de 3,94 a 2,90) durante el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q8_0 ocupa 812 MB, por lo que cabe en GPUs consumer con 2 GB o mas de VRAM; los safetensors en precision original requieren aproximadamente 1,7 GB (0,85 B de parametros en FP16) mas overhead.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: Ollama (con el Modelfile incluido y el renderer/parser de Qwen3.5), transformers con AutoModelForCausalLM, y presumiblemente llama.cpp al usar formato GGUF (no confirmado en la model card).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Goofyix 1.0 | 0,85 B | no disponible | en | Apache 2.0 | Fine-tune de estilo sobre Qwen3.5-0.8B, dataset minimo |
| Qwen3.5-0.8B (base) | 0,8 B | no disponible | no disponible | Apache 2.0 | Modelo base, capacidades generales y vision |
| Fine-tunes de estilo de la comunidad | variable | variable | variable | variable | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Dataset de entrenamiento muy pequeno (128 respuestas de una persona), por lo que el estilo solo se aprende de forma aproximada.
- Riesgo de repetir frases literales de las conversaciones de entrenamiento.
- Hereda las limitaciones del Qwen3.5-0.8B y puede afirmar hechos incorrectos con seguridad.
- El GGUF es solo texto; el codificador de vision de los safetensors no se entreno ni se probo.
- El autor lo declara explicitamente no apto para ningun uso serio.
- Solo soporta ingles declarado; no se documenta comportamiento en castellano.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es adecuado para produccion por su calidad y riesgo de alucinacion.
- No se documentan sesgos especificos, aunque al entrenarse con conversaciones de una sola persona puede reflejar sesgos de estilo y contenido de esa fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Goofyix-1.0
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
