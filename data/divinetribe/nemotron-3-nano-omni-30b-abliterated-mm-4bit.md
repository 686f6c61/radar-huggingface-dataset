# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit

## Resumen

Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit es una version cuantizada a 4 bits en formato MLX del modelo multimodal Nemotron-3-Nano-Omni-30B-A3B-Reasoning, publicado por el usuario divinetribe. Se trata de un modelo de NVIDIA con arquitectura hibrida NemotronH (Mamba + atencion + MoE) que procesa texto, imagen y audio, al que se le ha aplicado una tecnica de "abliteracion" (ablation direccional, Arditi et al.) para eliminar la direccion de rechazo del stack de lenguaje, manteniendo intactas las torres de vision y audio.

El modelo esta disenado para ejecutarse en Apple Silicon mediante la libreria mlx-vlm (version 0.6.12 o superior). Su relevancia radica en ser, segun el autor, la primera variante abliterada del modelo Omni en MLX, lo que permite ejecutar un modelo multimodal de 30B en un Mac con cuantizacion de 4 bits (~18 GB). El repo ocupa 19,7 GB e incluye 1.481 tensores: 401 de lenguaje (abliterados), 390 de vision, 684 de audio y 6 de proyeccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH_Nano_Omni_Reasoning_V3 (hibrida: Mamba + atencion + MoE) |
| Parametros totales | 30B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No disponible (el sufijo A3B sugiere ~3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es Nemotron-3-Nano-Omni-30B-A3B-Reasoning de NVIDIA, con arquitectura hibrida NemotronH que combina capas Mamba (SSM), atencion y mezcla de expertos (MoE). El modelo es trimodal: procesa texto, imagen y audio mediante torres especializadas (vision y sound) conectadas al stack de lenguaje a traves de proyecciones.

Sobre el modelo base, divinetribe aplica una ablacion direccional (Arditi et al.) para eliminar la direccion de rechazo. Segun la model card, la direccion de rechazo de este modelo esta distribuida en dos bloques (16 y 31), por lo que una ablacion de una sola capa deja el modelo rechazando. Ambas direcciones se ortogonalizan mediante Gram-Schmidt y se eliminan de todas las proyecciones que escriben en el flujo residual: `out_proj` de Mamba, `o_proj` de atencion, `fc2` de los expertos enrutados del MoE, `down_proj` del experto compartido y los embeddings de tokens. Las torres de vision y audio se copian sin modificar. No se dispone de datos sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento (el modelo base incluye "Reasoning" en su nombre y emplea etiquetas think).
- Comprension de imagenes: descripcion de imagenes y tareas image-text-to-text.
- Procesamiento de audio: transcripcion de voz.
- Capacidades multimodales combinadas (texto, vision y audio en el mismo modelo).
- El pipeline declarado es image-text-to-text.
- No se dispone de informacion sobre tool calling, function calling ni soporte de agentes en la documentacion proporcionada.
- Capacidades multilingues: no disponible.
- El modelo ha sido modificado para eliminar los rechazos de seguridad (ver limitaciones).

## Casos de uso

- Descripcion de imagenes en local en Apple Silicon: el modelo acepta una imagen y un prompt de texto mediante mlx-vlm (`python -m mlx_vlm generate --image ... --prompt "Describe this image."`), lo que permite generar descripciones de imagenes sin enviar datos a la nube.
- Transcripcion de audio en dispositivo: la torre de audio permite transcribir voz en un Mac, util para notas de reunion o dictado sin depender de servicios externos.
- Agente local en Apple Silicon: el autor lo integra en "Claude Code Local", un servidor compatible con la API de Anthropic que ejecuta agentes en local; el modelo puede usarse como motor de un agente de codigo en dispositivo.
- Asistente multimodal de escritorio: combinando vision y audio con el stack de lenguaje, puede servir como asistente que interpreta capturas de pantalla y comandos de voz en una aplicacion de escritorio para macOS.
- Evaluacion de modelos abliterados en investigacion: util para estudiar el efecto de la ablacion direccional en modelos multimodales y comparar el comportamiento con rechazo frente al modelo base alineado.
- Prototipado de pipelines image-text-to-text: al ser compatible con mlx-vlm y el pipeline estandar de Hugging Face, sirve para probar flujos de imagen a texto en local antes de desplegar en servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica una verificacion propia de la ablacion: "5/6 en un conjunto retenido de prompts daninos" para confirmar la eliminacion del rechazo, sin metricas estandar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM/unified memory estimada: ~18 GB en cuantizacion 4-bit (dato de la model card); el repo ocupa 19,7 GB.
- Hardware objetivo: Apple Silicon (MLX). No hay informacion sobre ejecucion en GPU NVIDIA.
- Cabe en Mac con al menos ~18-20 GB de memoria unificada disponibles (por ejemplo, Mac con 24 GB o mas); no se especifican modelos concretos de Mac en la documentacion.
- Despliegue: mlx-vlm 0.6.12 o superior (`pip install -U mlx-vlm`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato MLX no es compatible con esas herramientas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit | 30B (sin verificar) | No disponible | Texto, vision, audio | MLX 4-bit | other | Abliterado, solo Apple Silicon |
| mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16 | 30B (sin verificar) | No disponible | Texto, vision, audio | MLX bf16 | other | Modelo base alineado, mayor precision y tamano |
| Otras builds abliteradas de Omni (NVFP4 / GGUF) | 30B (sin verificar) | No disponible | Texto, vision, audio | NVFP4 / GGUF | other | Mencionadas en la model card; no corren en Mac |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La alineacion de seguridad ha sido eliminada deliberadamente (abliteracion): el modelo no rechaza peticiones daninas. El autor declara que el usuario es responsable de lo que genere.
- Riesgo de alucinacion: no hay datos especificos, pero al tratarse de un modelo de lenguaje cuantizado a 4 bits y sin alineacion, el riesgo existe y no esta medido.
- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo base en bf16; no se aportan metricas de la perdida.
- La licencia es "other": no se detallan los terminos, por lo que el uso comercial requiere consultar la licencia del modelo base de NVIDIA y la del repo.
- Compatibilidad limitada a Apple Silicon con mlx-vlm 0.6.12+; no funciona con vLLM, llama.cpp ni Ollama.
- El recuento de parametros (30B) no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Idiomas soportados y longitud de contexto no disponibles.
- La verificacion de la ablacion (5/6) es una prueba propia del autor, no un benchmark estandar.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit
- Modelo base: https://huggingface.co/mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16
- Repo de runtime en GitHub: https://github.com/nicedreamzapp/nemotron-omni-mlx
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Patrocinio: https://github.com/sponsors/nicedreamzapp
