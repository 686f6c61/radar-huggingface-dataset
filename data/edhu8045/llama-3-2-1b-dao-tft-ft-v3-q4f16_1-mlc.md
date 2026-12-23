# edhu8045/Llama-3.2-1B-dao-tft-ft-v3-q4f16_1-MLC

## Resumen

Este repositorio contiene un ajuste fino mediante LoRA de Llama 3.2 1B Instruct orientado a una tarea muy concreta: actuar como parser de lenguaje natural para un "Dao TFT game tracker", es decir, convertir el mensaje de un jugador de Teamfight Tactics en una actualizacion JSON que la aplicacion pueda consumir. El modelo ha sido entrenado con datos sinteticos (version v3 de los datos) y con el prompt propio de la aplicacion (prompt-v2), y posteriormente convertido a pesos MLC en cuantizacion `q4f16_1` para su ejecucion en el navegador con WebLLM.

El autor es edhu8045, un particular, y el modelo se publica bajo la licencia Llama 3.2 Community License heredada del modelo base. La relevancia practica es acotada pero clara: demuestra un flujo completo de ajuste fino y despliegue web en el navegador de un modelo de 1.000 millones de parametros, sin necesidad de servidor de inferencia, para una tarea estructurada de extraccion de informacion.

El modelo no es de proposito general: traduce las palabras del jugador a un JSON que la aplicacion valida; no genera hechos sobre el juego ni sustituye al conocimiento del propio tracker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino con LoRA, convertido a MLC |
| Parametros totales | 1.000 millones (heredados de Llama 3.2 1B Instruct) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.2 1B tiene 128.000 tokens, pero no se confirma en el repo) |
| Tipos de cuantizacion | `q4f16_1` (pesos en int4, activaciones y computo en fp16) |
| Idiomas soportados | No disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | MLC (`q4f16_1`), configurables para MLC-LLM y WebLLM |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-1B-Instruct`, un transformer decoder-only de 1.000 millones de parametros. Sobre esa base se ha aplicado un ajuste fino con LoRA, aunque la configuracion exacta (rango, alpha, capas, hiperparametros o numero de pasos) no se detalla en la model card; el autor indica que los ajustes de entrenamiento, la version de los datos y las perdidas estan en el archivo `dao-training.json` del repositorio.

Los datos de entrenamiento son sinteticos, version v3, y se usaron junto con el prompt de la aplicacion (prompt-v2). No se menciona el uso de RLHF, DPO ni datos adicionales. Tras el ajuste fino, el modelo se convirtio a `q4f16_1` para MLC-LLM y WebLLM, reutilizando la configuracion y el tokenizer de `mlc-ai/Llama-3.2-1B-Instruct-q4f16_1-MLC`. Destaca como innovacion practica el paso de modelo ajustado con LoRA a paquete ejecutable en navegador, algo poco comun en ajustes finos tan especificos.

## Capacidades

- Generacion de texto y, en particular, transformacion de lenguaje natural a JSON estructurado para el lado de Dao TFT game tracker del usuario.
- Extraccion de informacion concreta desde mensajes del jugador: cambios de composicion, economias, decisiones de juego, etc., segun el esquema de la aplicacion.
- Razonamiento acotado a la tarea: el modelo traduce y estructura, no debate ni corrige al jugador.
- Capacidad multilingue no disponible: el modelo hereda las capacidades del base, pero la model card no documenta idiomas soportados ni el idioma de los datos sinteticos.
- Cualquier capacidad adicional (tool calling, agentes, modo thinking, vision, audio) no esta documentada.

## Casos de uso

- **Asistente de seguimiento de partidas de TFT**: el jugador escribe en lenguaje natural (por ejemplo, "he subido a nivel 7 y tengo 40 de oro") y el modelo devuelve un JSON con los campos actualizados del tracker, listo para validacion y persistencia.
- **Integracion en aplicaciones web en el navegador**: con los pesos `q4f16_1` y WebLLM, el parser se ejecuta en dispositivos del usuario sin enviar mensajes a un servidor, util para apps de privacidad o que funcionen sin backend.
- **Prototipado rapido de parsers de lenguaje natural a JSON**: la receta de LoRA mas datos sinteticos mas conversion a MLC sirve como plantilla para otros dominios donde se quiere asegurar la estructura de salida sobre mensajes cortos.
- **Uso offline en portatiles y moviles**: el tamano del repo (0,7 GB) y la cuantizacion int4 permiten desplegar el parser en equipos de consumo con WebGPU, evitando dependencias de la nube.
- **Aplicaciones de juego con mod de bajo presupuesto**: el modelo es pequeno y el coste de inferencia es bajo, adecuado para despliegues de un solo desarrollador o proyectos comunitarios.
- **Validacion de esquemas y pipelines de extraccion de entidades**: el modelo alimenta el validador de la aplicacion, ilustrando el patron de "modelo traduce, aplicacion valida" para entornos donde los errores de formato no deben llegar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo ocupa 0,7 GB; una vez cargado en memoria con la cuantizacion `q4f16_1`, el modelo cabe comodamente en GPUs de consumo con WebGPU (por ejemplo, integradas con 8 GB o dedicadas con 4 GB o mas), aunque no se han publicado medidas exactas de VRAM.
- Entorno previsto: navegador con WebLLM y WebGPU (Chrome, Edge y compatibles), sin dependencia de GPU de servidor.
- Para pruebas locales con MLC-LLM se puede usar cualquier GPU NVIDIA/AMD con mas de 2-3 GB de VRAM, o incluso CPU si se acepta mayor latencia.
- Opciones de despliegue: MLC-LLM y WebLLM para inferencia en navegador; la conversion a GGUF/llama.cpp/Ollama no esta documentada en el repositorio.
- Latencia y throughput estimados: no disponibles; el modelo base de 1B en int4 suele ser rapido, pero no hay cifras publicadas en este repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| edhu8045/Llama-3.2-1B-dao-tft-ft-v3-q4f16_1-MLC | 1.000 M | No disponible | No disponible (sin benchmarks) | Llama 3.2 Community License | Hugging Face, MLC/WebLLM |
| meta-llama/Llama-3.2-1B-Instruct | 1.000 M | 128.000 tokens | No disponible en esta ficha (benchmarks publicos del base) | Llama 3.2 Community License | Hugging Face |
| mlc-ai/Llama-3.2-1B-Instruct-q4f16_1-MLC | 1.000 M | 128.000 tokens (base) | No disponible en esta ficha | Llama 3.2 Community License | Hugging Face, MLC/WebLLM |

Los tres comparten arquitectura y licencia; la diferencia del repositorio analizado es el ajuste fino especifico para la tarea de conversacion a JSON del Dao TFT game tracker, mientras que los otros dos son modelos de proposito general y pesos MLC sin ajuste de tarea.

## Limitaciones y advertencias

- **Alcance muy restringido**: el modelo no es de proposito general; usarlo fuera del prompt y esquema de la aplicacion (prompt-v2 y data v3) puede producir salidas irrelevantes o mal formadas.
- **Alucinacion sobre hechos del juego**: la model card advierte que el modelo traduce las palabras del jugador, no es fuente de hechos sobre Teamfight Tactics; el validador de la aplicacion debe descartar salidas incorrectas o incompletas.
- **Dependencia de la validacion externa**: el diseno asume que la aplicacion valida cada output; no conviene consumir el JSON sin comprobar esquema y rangos.
- **Datos sinteticos**: el rendimiento en mensajes reales (con abreviaturas, errores ortograficos o jerga) no se ha documentado, y la distribucion de los datos sinteticos puede no cubrir ese uso.
- **Idiomas no documentados**: el idioma de los datos de entrenamiento y de los prompts no se especifica; el comportamiento fuera del idioma esperado es incierto.
- **Licencia**: hereda la Llama 3.2 Community License con sus condiciones de uso comercial, atribucion ("Built with Llama") y politica de uso aceptable; es necesario leer `LICENSE.txt` y `USE_POLICY.md`.
- **Sin benchmarks ni metricas**: no hay datos de exactitud, tiempo de inferencia ni tasa de JSON validos, lo que impide estimar su calidad en produccion sin pruebas propias.
- **Atencion de contexto**: no se documenta la longitud de contexto efectiva del ajuste; conviene no asumir mas que el contexto del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edhu8045/Llama-3.2-1B-dao-tft-ft-v3-q4f16_1-MLC
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Configuracion y tokenizer reutilizados: https://huggingface.co/mlc-ai/Llama-3.2-1B-Instruct-q4f16_1-MLC
- Documentacion de MLC-LLM: https://llm.mlc.ai/
- WebLLM: https://webllm.mlc.ai/
- Ajustes de entrenamiento: archivo `dao-training.json` en el repositorio del modelo (https://huggingface.co/edhu8045/Llama-3.2-1B-dao-tft-ft-v3-q4f16_1-MLC)
