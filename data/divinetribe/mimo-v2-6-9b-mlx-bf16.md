# divinetribe/MiMo-V2.6-9B-MLX-bf16

## Resumen

MiMo-V2.6-9B-MLX-bf16 es una conversion a formato MLX en precision completa (bf16) del checkpoint XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicada por el usuario divinetribe. Se trata de un modelo multimodal vision-lenguaje de 9.409.813.744 parametros que conserva intacta la torre de vision del modelo original, de modo que puede tanto interpretar imagenes como generar codigo sobre hardware de Apple Silicon. No aplica cuantizacion: todos los pesos son bf16 originales, distribuidos en 760 tensores y cuatro shards que suman 18,8 GB en el repositorio.

El modelo subyacente lo desarrolla el equipo Xiaomi MiMo y se construye mediante supervised fine-tuning de Qwen3.5-9B sobre datos generados por MiMo que cubren programacion, tareas de agente generales, programacion visual y ciberseguridad. La relevancia de esta ficha concreta es practica: permite ejecutar un agente multimodal de 9B en Mac con Apple Silicon usando mlx-vlm, sin depender de CUDA ni de servidores remotos. El autor ofrece tambien variantes cuantizadas de 8 bits (para maquinas de 16 GB) y 4 bits (para maquinas de 8 GB).

La licencia es MIT, heredada del checkpoint fuente, y el pipeline declarado en el Hub es image-text-to-text. La arquitectura es Qwen3_5ForConditionalGeneration, con una torre qwen3_5_vision conectada a un decodificador qwen3_5_text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (torre qwen3_5_vision + decodificador qwen3_5_text) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 sin cuantizar en este repo; variantes 8-bit y 4-bit en repos separados del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 760 tensores en 4 shards, 18,8 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3.5 vision-lenguaje: un codificador visual (qwen3_5_vision) que proyecta representaciones de imagen hacia un decodificador de texto (qwen3_5_text). El checkpoint fuente es un ajuste supervisado (SFT) de Qwen3.5-9B realizado por el equipo Xiaomi MiMo con datos generados por MiMo en cuatro dominios declarados: programacion, tareas de agente generales, programacion visual y ciberseguridad. El informe tecnico citado, "MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement" (Xiaomi MiMo Team, 2026), enmarca el trabajo en escalado de aprendizaje por refuerzo orientado a auto-mejora; el modelo card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO adicionales.

La conversion que ocupa este repositorio es exclusivamente de formato: no se ha modificado la calidad del modelo, solo se han reempaquetado los pesos a bf16 MLX manteniendo la torre de vision operativa. El autor indica que esta es la version de maxima calidad y que las variantes de 8 y 4 bits superaron la misma comprobacion de vision.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Generacion y analisis de codigo, con enfasis declarado en tareas de agente de programacion.
- Comprension de imagenes: lectura de figuras, conteo de elementos, descripcion de escenas y control de calidad visual.
- Generacion de texto alternativo (alt-text) para imagenes de producto e interfaces de usuario.
- Lectura de capturas de pantalla y traduccion de su contenido a codigo.
- Capacidades de agente y razonamiento multi-paso, segun la orientacion agentica del checkpoint fuente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Audio: no disponible.

## Casos de uso

- Control de calidad de pose en videojuegos de movimiento: el modelo analiza fotogramas con un avatar superpuesto sobre imagen de camara y verifica si la figura humana tiene extremidades correctas y postura anatomicamente valida. El autor documenta un ejemplo real de este uso con respuesta literal del modelo.
- Generacion de alt-text accesible: a partir de imagenes de producto o de interfaz, el modelo produce descripciones textuales que pueden integrarse en un pipeline de accesibilidad web o de catalogos de comercio electronico.
- Conversion de capturas de pantalla a codigo: dado un screenshot de una interfaz, el modelo puede leer los elementos y generar el codigo correspondiente, util en prototipado rapido y en tareas de reconstruccion de UI.
- Agente de programacion local en Mac: integrado mediante mlx-vlm en un flujo tipo Claude Code Local, el modelo actua como agente que resuelve incidencias de repositorio sin salida a red, aprovechando su rendimiento declarado en SWE-bench Verified.
- Asistente de revision de codigo en portatiles Apple Silicon: con 18,8 GB en bf16 o las variantes cuantizadas, puede ejecutarse en maquinas de 16 o 8 GB para revisiones y explicaciones de codigo en local.
- Clasificacion y revision de contenido visual en ciberseguridad: el checkpoint fuente incluye datos de ciberseguridad, por lo que puede emplearse en tareas de triaje de capturas o paneles sospechosos, siempre con supervision humana.
- Prototipado de asistentes multimodales sin GPU: equipos de desarrollo que trabajan exclusivamente en macOS pueden desplegar un VLM de 9B con decenas o cientos de miles de descargas del ecosistema, evitando infraestructura CUDA.

## Benchmarks y rendimiento

El unico dato de benchmark publico citado en la informacion disponible es SWE-bench Verified, con una puntuacion de 61,1 (avg@3) para este checkpoint SFT, frente a 60,0 de su base Qwen3.5-9B, segun el informe tecnico de MiMo-V2.6.

| Benchmark | MiMo-V2.6-Distill-Qwen-9B | Qwen3.5-9B (base) |
|---|---|---|
| SWE-bench Verified (avg@3) | 61,1 | 60,0 |

Otras evaluaciones mencionadas en el informe (MiMo Code, MiMo Visual Coding) son conjuntos internos de los autores y no se presentan como leaderboard externo. No hay resultados publicados para MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada para bf16: unos 18,8 GB de pesos mas overhead de activaciones y cache KV; en la practica requiere equipos Apple Silicon con 32 GB o mas de memoria unificada.
- Variante 8-bit: aproximadamente la mitad del tamano, orientada a maquinas de 16 GB.
- Variante 4-bit: la mas pequena, orientada a maquinas de 8 GB.
- GPU recomendadas: no aplica CUDA; el formato MLX esta disenado para Apple Silicon (series M1, M2, M3 y M4). No se proporcionan datos para A100, H100 ni RTX 4090 en esta conversion.
- Cabe en GPU de consumo: si, en Mac con memoria unificada suficiente segun la variante elegida.
- Opciones de despliegue: mlx-vlm (libreria declarada en el repo); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan soportadas por este formato segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/MiMo-V2.6-9B-MLX-bf16 | 9,41B | no disponible | SWE-bench Verified 61,1 | MIT | Hugging Face, MLX |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9,41B | no disponible | SWE-bench Verified 61,1 | MIT | Hugging Face (checkpoint fuente) |
| Qwen/Qwen3.5-9B | 9B (aprox.) | no disponible | SWE-bench Verified 60,0 | no disponible | Hugging Face |
| divinetribe/MiMo-V2.6-9B-MLX-8bit | 9,41B (8 bits) | no disponible | misma familia, sin cifras propias | MIT | Hugging Face, MLX |
| divinetribe/MiMo-V2.6-9B-MLX-4bit | 9,41B (4 bits) | no disponible | misma familia, sin cifras propias | MIT | Hugging Face, MLX |

## Limitaciones y advertencias

- La conversion solo reempaqueta pesos; cualquier sesgo o limitacion del checkpoint XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B se hereda intacta.
- Riesgo de alucinacion en descripciones visuales: el propio autor documenta un ejemplo donde el modelo identifica correctamente la pose pero coloca los brazos en posicion baja en lugar de en guardia alta, lo que muestra imprecisiones reales en lectura de imagenes.
- La longitud de contexto no esta publicada en la informacion disponible, por lo que no debe asumirse ningun valor concreto en produccion.
- Los idiomas soportados no estan declarados; no se garantiza calidad multilingue fuera del ingles.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del checkpoint fuente y de Qwen3.5-9B antes de redistribuir.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente portable a CUDA sin reconvertir pesos.
- El rendimiento en SWE-bench Verified (61,1) proviene del informe tecnico de los autores del modelo fuente, no de una evaluacion independiente de esta conversion.
- El repositorio ocupa 18,8 GB y requiere descarga completa antes de cargar; en maquinas de 16 GB o menos debe usarse la variante cuantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Checkpoint fuente: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organizacion XiaomiMiMo: https://huggingface.co/XiaomiMiMo
- Base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 8-bit: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-4bit
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Repositorio GitHub del autor: https://github.com/nicedreamzapp
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- SWE-bench: https://www.swebench.com/
