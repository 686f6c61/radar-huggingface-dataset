# goodmai/Qwen3-0.6B-8bit

## Resumen

Qwen3-0.6B-8bit es una cuantizacion en 8 bits del modelo Qwen3-0.6B de Alibaba Qwen, convertida al formato MLX por el usuario goodmai (repositorio espejo del original de mlx-community). Qwen3-0.6B es el miembro mas pequeno de la familia Qwen3, un transformer denso de aproximadamente 596 millones de parametros disenado para generacion de texto y conversacion, con soporte para modos de razonamiento y plantilla de chat integrada.

Este repositorio concreto no anade entrenamiento nuevo: es una conversion de pesos a MLX con cuantizacion de 8 bits, pensada para ejecucion eficiente en Apple Silicon (macOS) mediante la libreria mlx-lm. Su relevancia practica es la de ofrecer una variante ligera y de baja huella de memoria de un modelo pequeno, util para prototipado local, pruebas de pipelines conversacionales y despliegues en hardware de consumo Apple.

La licencia es Apache 2.0, heredada del modelo base, lo que permite uso comercial. El repo ocupa aproximadamente 0,6 GB y esta etiquetado para text-generation con pipeline conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3-0.6B es un transformer denso de la familia Qwen3, con plantilla de chat integrada (chat template) y capacidad de generacion conversacional. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO para este tamano concreto; esos datos deben consultarse en la model card oficial de Qwen/Qwen3-0.6B.

La innovacion de este repositorio es la conversion a MLX (mlx-lm version 0.24.0) y la cuantizacion a 8 bits, que reduce el peso en disco y en memoria para inferencia en Apple Silicon. No se documentan tecnicas adicionales como decodificacion especulativa o attention lineal en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat.
- Razonamiento basico y respuesta a instrucciones, propio de la familia Qwen3.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Capacidades multilingues: no disponibles (los idiomas no estan listados).
- Modo thinking (etiquetas think): propio de la familia Qwen3, pero no verificado en este checkpoint.
- Vision y audio: no soportados (modelo de texto).

## Casos de uso

- Prototipado local en macOS: cargar el modelo con mlx-lm para probar prompts y plantillas de chat sin infraestructura de GPU, aprovechando el formato MLX y la cuantizacion de 8 bits.
- Asistentes conversacionales ligeros: desplegar un chatbot de baja huella de memoria en Apple Silicon para tareas de soporte simple o demostraciones.
- Pruebas de pipelines de generacion de texto: validar integraciones de inferencia (tokenizacion, chat template, streaming) antes de escalar a modelos mayores de la familia Qwen3.
- Generacion de texto en aplicaciones de escritorio: integrar el modelo en apps Swift/macOS mediante herramientas compatibles con MLX, como el CLI Basalt referenciado en la model card.
- Filtrado y clasificacion de texto: usar el modelo para tareas de etiquetado o resumen corto donde el tamano reducido es suficiente.
- Educacion e investigacion: experimentar con cuantizacion 8-bit y comparar calidad frente al modelo base en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: en torno a 0,6 GB para los pesos en 8 bits, mas overhead de runtime y cache KV.
- Hardware objetivo: Apple Silicon (macOS), dado que el formato es MLX; no esta pensado para CUDA.
- GPU recomendadas: no aplica en el sentido tradicional; se ejecuta en memoria unificada de chips Apple (M1, M2, M3, M4 y superiores).
- Cabe en hardware de consumo Apple sin problema por su tamano reducido.
- Opciones de despliegue: mlx-lm (Python), CLI Basalt (macOS, Swift) segun la model card; vLLM, llama.cpp, Ollama y TGI no son compatibles directamente con pesos MLX sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| goodmai/Qwen3-0.6B-8bit | 596 M | no disponible | MLX safetensors 8-bit | Apache 2.0 | Conversion MLX para Apple Silicon |
| mlx-community/Qwen3-0.6B-8bit | 596 M | no disponible | MLX safetensors 8-bit | Apache 2.0 | Origen upstream de esta conversion |
| Qwen/Qwen3-0.6B | 596 M | no disponible | safetensors (fp) | Apache 2.0 | Modelo base sin cuantizar |

## Limitaciones y advertencias

- Modelo de 0,6 B de parametros: capacidad de razonamiento y conocimiento limitados frente a modelos mayores; riesgo elevado de alucinacion en temas especializados.
- Sesgos: no documentados en la informacion disponible; hereda los del modelo base Qwen3-0.6B.
- Idiomas: no especificados; conviene validar el comportamiento multilingue antes de usarlo en produccion.
- Contexto: la longitud de ventana no esta indicada en la informacion proporcionada; verificar en la model card del modelo base.
- Compatibilidad: los pesos estan en formato MLX; no se pueden cargar directamente en vLLM, llama.cpp u Ollama sin conversion.
- Cuantizacion 8-bit: puede degradar ligeramente la calidad respecto al modelo en precision completa.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base y de las dependencias (mlx-lm).

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Qwen3-0.6B-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-0.6B/blob/main/LICENSE
- Upstream MLX: https://huggingface.co/mlx-community/Qwen3-0.6B-8bit
- Basalt (CLI macOS): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Web de Basalt: https://bas-alt.vercel.app
