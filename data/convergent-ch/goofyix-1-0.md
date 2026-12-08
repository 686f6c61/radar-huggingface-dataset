# Convergent-ch/Goofyix-1.0

## Resumen

Goofyix 1.0 es un ajuste fino (fine-tune) de tipo LoRA del modelo Qwen3.5-0.8B, desarrollado por el equipo Convergent. Se trata de un experimento deliberadamente informal: un modelo de chat pequeno entrenado para responder con el estilo de una persona concreta en conversaciones de grupo en ingles, con mensajes cortos, lenguaje coloquial y sin el tono servil habitual de los asistentes. El autor lo describe explicitamente como un juguete y advierte de que no debe emplearse para fines serios.

El modelo parte de la arquitectura de Qwen3.5-0.8B (familia Qwen del equipo de Alibaba Cloud), con 852.985.920 parametros totales y capacidad multimodal image-text-to-text en su version original. El fine-tune se aplico unicamente sobre el modelo de lenguaje: LoRA de rango 16 en las proyecciones de atencion y MLP, fusionado despues en los pesos. El codificador de vision del modelo base se conserva sin modificar ni entrenar.

Su relevancia es limitada y de caracter experimental: sirve como ejemplo de ajuste de estilo conversacional con muy pocos datos (128 respuestas de una sola persona) y como demostracion de que un modelo de menos de mil millones de parametros puede adaptarse a un registro muy concreto con un coste de entrenamiento minimo. No aporta mejoras en razonamiento, codigo ni capacidades generales respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-0.8B), fine-tune LoRA fusionado |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (812 MB, solo texto); safetensors en el repo |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen. Sobre esa base se aplico un ajuste fino con LoRA de rango 16 en las proyecciones de atencion y MLP del modelo de lenguaje, con los adaptadores fusionados en los pesos finales. El entrenamiento consistio en dos epocas con una tasa de aprendizaje de 2e-4, sobre aproximadamente 2.500 tokens aprendidos, y la perdida de validacion paso de 3.94 a 2.90. Se probaron primero cuatro epocas, pero se descartaron por sobreajuste.

Los datos de entrenamiento son 128 respuestas de una sola persona extraidas de cinco conversaciones de grupo en ingles, usando los mensajes anteriores como contexto. Solo se aprendieron las respuestas; los enlaces, direcciones de correo, telefonos y menciones con arroba se enmascararon. Los chats se procesaron unicamente con scripts y no se leyeron durante el trabajo. El dataset de entrenamiento no se ha publicado. No se menciona uso de RLHF ni DPO, ni innovaciones tecnicas adicionales mas alla del ajuste de estilo.

## Capacidades

- Generacion de texto conversacional en ingles con registro coloquial y mensajes cortos.
- Estilo de chat de grupo: respuestas breves, sin formalismos de asistente.
- Capacidad de continuar una conversacion multi-turno usando el historial como contexto.
- El modelo base Qwen3.5-0.8B es image-text-to-text, pero el codificador de vision no se entreno ni se probo en este fine-tune.
- Soporte de plantilla de chat de Qwen3.5 con opcion de desactivar el modo de razonamiento (enable_thinking=False en el ejemplo del autor).
- No se documentan capacidades de tool calling, function calling, agentes ni modo thinking especificas para este fine-tune.

## Casos de uso

- Prototipos de chatbots informales: el modelo puede generar respuestas con un tono desenfadado y coloquial en ingles, util para demos de estilo conversacional sin pretension de precision factual.
- Experimentos de personalidad y estilo: sirve como referencia para estudiar como un LoRA de rango 16 con muy pocos datos modifica el registro de un modelo pequeno.
- Generacion de mensajes cortos para simulaciones de chat de grupo: adecuado para entornos de prueba donde se necesita un interlocutor con jerga informal.
- Investigacion sobre sobreajuste en fine-tuning: el caso documenta el paso de cuatro a dos epocas para evitar sobreajuste, util como ejemplo metodologico.
- Despliegue local ligero con Ollama: el GGUF Q8_0 de 812 MB permite ejecutar el modelo en equipos modestos para pruebas de estilo.
- Educacion y talleres: ejemplo practico de pipeline LoRA sobre un modelo base pequeno con licencia Apache 2.0.
- No se recomienda para atencion al cliente, generacion de codigo en produccion, analisis de datos ni tareas que requieran exactitud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion durante el entrenamiento: de 3.94 a 2.90 tras dos epocas.

## Requisitos de hardware

- VRAM estimada: el GGUF Q8_0 ocupa 812 MB, por lo que la inferencia cabe en GPUs consumer con 2-4 GB de VRAM; los safetensors en precision completa rondan los 1,7 GB en pesos (repo de 2,5 GB).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU mediante llama.cpp u Ollama.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: Ollama (con el Modelfile incluido, usando el renderer y parser de Qwen3.5), Transformers con `AutoModelForCausalLM`, llama.cpp para el GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Goofyix 1.0 | 852.985.920 | no disponible | apache-2.0 | Fine-tune de estilo sobre Qwen3.5-0.8B, solo ingles, uso experimental |
| Qwen3.5-0.8B (base) | no disponible | no disponible | apache-2.0 | Modelo base multimodal image-text-to-text, capacidades generales superiores |
| Otros fine-tunes de estilo de menos de 1B | no disponible | no disponible | variable | No se dispone de datos comparativos en la informacion proporcionada |

La comparacion cuantitativa con alternativas no esta disponible. Frente a su modelo base, Goofyix 1.0 sacrifica capacidades generales y precision factual a cambio de un estilo conversacional concreto.

## Limitaciones y advertencias

- Datos de entrenamiento muy escasos (128 respuestas, unos 2.500 tokens aprendidos): el estilo solo se aprende de forma aproximada.
- Riesgo de repetir frases literales de las conversaciones de entrenamiento.
- Hereda las limitaciones de Qwen3.5-0.8B, incluida la tendencia a afirmar hechos incorrectos con seguridad.
- El GGUF es solo texto; el codificador de vision de los safetensors se conserva sin entrenar ni probar, por lo que la multimodalidad no esta validada.
- Solo soporta ingles; no se documenta soporte multilingue.
- El autor declara explicitamente que no es apto para ningun uso serio.
- Sesgos conocidos: no documentados, pero el estilo esta modelado a partir de una unica persona en un contexto concreto.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones tecnicas desaconsejan cualquier despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Goofyix-1.0
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
