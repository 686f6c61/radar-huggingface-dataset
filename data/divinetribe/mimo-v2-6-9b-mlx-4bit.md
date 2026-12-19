# divinetribe/MiMo-V2.6-9B-MLX-4bit

## Resumen

MiMo-V2.6-9B-MLX-4bit es una cuantizacion en 4 bits del checkpoint MiMo-V2.6-Distill-Qwen-9B de Xiaomi, empaquetada en formato MLX para su ejecucion nativa en Apple Silicon mediante la libreria mlx-vlm. El modelo original es un modelo agente multimodal de 9.4B parametros, construido por el equipo MiMo de Xiaomi mediante fine-tuning supervisado de Qwen3.5-9B sobre datos generados por MiMo que cubren programacion, tareas de agente generales, programacion visual y ciberseguridad.

La relevancia de esta variante concreta reside en que mantiene intacta la torre de vision tras la cuantizacion, de modo que el modelo sigue leyendo imagenes y escribiendo codigo en equipos Apple con 8 GB de memoria unificada, a un coste de 5.059 bits por peso (precision mixta, capas sensibles conservadas en mayor precision) y un tamano de repositorio de 6.0 GB con group size 64. La arquitectura subyacente es `Qwen3_5ForConditionalGeneration`, con una torre `qwen3_5_vision` que alimenta el decodificador `qwen3_5_text`.

El trabajo de cuantizacion es el unico aporte del autor de este repositorio (divinetribe); toda la calidad del modelo proviene de Xiaomi y Qwen. Existen versiones alternativas en bf16 (calidad completa) y 8 bits (intermedia) del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (torre de vision qwen3_5_vision + decodificador de texto qwen3_5_text) |
| Parametros totales | 9.4B (modelo base); cuantizado a 4 bits en este repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX, precision mixta, 5.059 bits por peso, group size 64 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), cuantizacion 4-bit |
| Tamano del repositorio | 6.0 GB |
| Libreria de inferencia | mlx-vlm |
| Modelo base | XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3.5 multimodal: una torre de vision (`qwen3_5_vision`) que procesa imagenes y las proyecta al decodificador de texto (`qwen3_5_text`), implementada bajo la clase `Qwen3_5ForConditionalGeneration`. El checkpoint original MiMo-V2.6-Distill-Qwen-9B se obtuvo por fine-tuning supervisado (SFT) de Qwen3.5-9B sobre datos generados por MiMo que abarcan programacion, tareas de agente generales, programacion visual y ciberseguridad. El informe tecnico de MiMo-V2.6 se titula *Scaling Reinforcement Learning Towards Self-Improvement*, lo que sugiere que el pipeline de datos del modelo fuente involucra tecnicas de aprendizaje por refuerzo, aunque los detalles concretos de RLHF/DPO no estan disponibles en la informacion proporcionada.

La innovacion especifica de este repositorio es la cuantizacion a 4 bits en MLX con precision mixta: las capas sensibles se mantienen en mayor precision mientras el resto se comprime, alcanzando 5.059 bits por peso con group size 64. La torre de vision se conserva intacta para no degradar la lectura de imagenes. El autor verifico la calidad visual con una prueba de lectura de pose sobre una imagen real de un juego de movimiento, en la que el modelo a 4 bits identifico correctamente la translucidez del avatar superpuesto, el numero de extremidades y la postura de las rodillas.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Programacion y tareas de agente: el modelo esta entrenado especificamente para tareas de codigo y agenticas.
- Programacion visual: lectura de capturas de pantalla y traduccion a codigo, generacion de texto alternativo (alt-text) para imagenes de producto e interfaces.
- Comprension de imagenes: lectura de figuras, poses, superposiciones y escenas con camara en vivo.
- Capacidad multimodal en un unico modelo: vision y codigo en el mismo checkpoint.
- Modo solo texto disponible (usando `num_images=0` y sin argumento `image`).
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada, aunque las etiquetas del modelo incluyen "agentic".
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Ciberseguridad: los datos de entrenamiento del modelo fuente incluyen este dominio.

## Casos de uso

- Control de calidad de vision por pose: el modelo puede analizar fotogramas de juegos de movimiento o aplicaciones de fitness y verificar si la figura dibujada corresponde a una pose humana valida, detectando extremidades extra o faltantes. El ejemplo documentado en la model card muestra exactamente este uso sobre una superposicion translucida en una escena de camara en vivo.
- Generacion de alt-text para imagenes de producto e interfaces: el modelo produce descripciones textuales de imagenes de catalogo o pantallas de aplicacion, aprovechando la torre de vision conservada intacta tras la cuantizacion.
- Conversion de capturas de pantalla a codigo: el modelo lee interfaces de usuario en imagenes y las traduce a codigo, un caso de programacion visual para el que fue entrenado explicitamente.
- Asistencia de programacion en local en Apple Silicon: con 9.4B parametros y cuantizacion 4-bit, el modelo cabe en equipos de 8 GB y puede usarse como asistente de codigo en un flujo de trabajo local sin depender de la nube, integrado en herramientas como Claude Code Local (proyecto del mismo autor).
- Tareas de agente multi-paso: el modelo esta entrenado en tareas agenticas generales y puede encadenar pasos de razonamiento y acciones, adecuado para automatizaciones locales que requieran interpretar imagenes y actuar sobre ellas.
- Analisis de ciberseguridad asistido: los datos de entrenamiento del modelo fuente incluyen ciberseguridad, por lo que puede apoyar tareas de revision de codigo y analisis de configuraciones en entornos controlados.
- Prototipado multimodal en investigacion: al ser una cuantizacion ligera con licencia MIT, es util para experimentar con modelos vision-lenguaje en portatiles Apple sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| SWE-bench Verified | 61.1 (avg@3) | Checkpoint SFT de MiMo-V2.6; el base Qwen3.5-9B obtiene 60.0 |
| MiMo Code, MiMo Visual Coding | no disponible | Evaluaciones internas del autor del modelo fuente, no son leaderboards externos |

Los numeros de SWE-bench Verified proceden del informe tecnico de MiMo-V2.6 y de la model card del modelo fuente. La cuantizacion a 4 bits puede mover ligeramente estas cifras; el autor advierte que los valores citados no son invencion propia. No se han publicado resultados de benchmarks adicionales en la informacion disponible para esta variante cuantizada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 6.0 GB; el autor indica que la version 4-bit esta pensada para equipos de 8 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M-series) con al menos 8 GB de memoria unificada; no aplica a GPU NVIDIA porque el formato es MLX.
- Cabe en GPU de consumo: si, en Mac con chip Apple de 8 GB o mas; no es ejecutable directamente en GPU NVIDIA consumer sin reconversion.
- Opciones de despliegue: mlx-vlm (libreria principal, con ejemplo de codigo Python en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Alternativas de tamano del mismo autor: bf16 (calidad completa) y 8-bit (intermedia), utiles si se dispone de mas memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-9B-MLX-4bit (este) | 9.4B (4-bit, 6.0 GB) | no disponible | SWE-bench Verified 61.1 (modelo fuente) | MIT | Hugging Face, MLX |
| MiMo-V2.6-9B-MLX-8bit | 9.4B (8-bit) | no disponible | no disponible | MIT | Hugging Face, MLX |
| MiMo-V2.6-9B-MLX-bf16 | 9.4B (bf16) | no disponible | no disponible | MIT | Hugging Face, MLX |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9.4B | no disponible | SWE-bench Verified 61.1 | MIT | Hugging Face |
| Qwen/Qwen3.5-9B | 9B | no disponible | SWE-bench Verified 60.0 | no disponible | Hugging Face |

La comparativa se limita a las variantes del mismo modelo y a su base Qwen3.5-9B, que son los unicos modelos con datos en la informacion proporcionada. No se dispone de datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 4 bits sacrifica algo de precision frente a bf16; el autor advierte que los resultados de benchmarks pueden variar ligeramente respecto al modelo fuente.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; como todo modelo de lenguaje, existe riesgo, especialmente en tareas visuales ambiguas (el propio ejemplo de la model card senala que la alineacion exacta de articulaciones resultaba "algo ambigua").
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el autor no ofrece garantias sobre el modelo.
- Dependencia de plataforma: el formato MLX solo funciona en Apple Silicon; para GPU NVIDIA u otros entornos seria necesario reconvertir o usar el checkpoint original.
- El modelo fuente es un checkpoint SFT sobre Qwen3.5-9B; las evaluaciones internas de MiMo Code y MiMo Visual Coding no son verificables externamente.
- El autor declara explicitamente que el unico trabajo realizado en este repositorio es la cuantizacion; la calidad del modelo es responsabilidad de Xiaomi y Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-4bit
- Modelo fuente: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organizacion Xiaomi MiMo: https://huggingface.co/XiaomiMiMo
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Version bf16: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Version 8-bit: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- SWE-bench: https://www.swebench.com/
- Cita del informe tecnico: *MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement*, Xiaomi MiMo Team, 2026.
