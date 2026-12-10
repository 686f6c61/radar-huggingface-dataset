# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit

## Resumen

Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit es una compilacion no oficial, en formato MLX y cuantizada a 8 bits, del modelo multimodal Nemotron-3-Nano-Omni-30B de NVIDIA, publicada por el usuario divinetribe. El modelo base combina procesamiento de texto, vision y audio en una unica pila (arquitectura hibrida NemotronH con capas Mamba y atencion, y mezcla de expertos en la torre de lenguaje), y esta adaptado para ejecutarse en Apple Silicon mediante la libreria mlx-vlm. El repositorio ocupa 35,8 GB y contiene 33.015.598.918 parametros totales.

La modificacion principal respecto al modelo original es una "abliteracion" (ablation direccional segun Arditi et al.) aplicada unicamente a la torre de lenguaje, con el objetivo de eliminar la direccion de rechazo y, por tanto, el comportamiento de negativa ante peticiones que el modelo base rechazaria. Las torres de vision y audio se copian sin modificar. Segun el autor, la direccion de rechazo esta distribuida en dos bloques (16 y 31), de modo que una ablacion de una sola capa no basta para eliminarla; ambas direcciones se ortogonalizan mediante Gram-Schmidt en las proyecciones que escriben en el residual (out_proj de Mamba, o_proj de atencion, fc2 de expertos enrutados del MoE, down_proj del experto compartido y embeddings de tokens).

Es relevante ahora porque, segun la model card, se trata de la primera compilacion "abliterated" del Omni en formato MLX, lo que permite ejecutar un modelo multimodal de 30B en un Mac, algo que las versiones NVFP4 o GGUF no permiten. El modelo tiene 1.481 tensores (401 de lenguaje, 390 de vision, 684 de audio y 6 de proyeccion), con nombres identicos a los del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH_Nano_Omni_Reasoning_V3 (hibrida: Mamba + atencion + MoE en la torre de lenguaje; torres de vision y audio) |
| Parametros totales | 33.015.598.918 |
| Parametros activos | no disponible (el nombre del modelo base indica A3B, es decir, aproximadamente 3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el modelo base esta en bf16 |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base; condiciones concretas no disponibles) |
| Formato de pesos | safetensors en formato MLX (8-bit) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido de la familia NemotronH, que combina capas de espacio de estados (Mamba) con capas de atencion y una mezcla de expertos (MoE) en la torre de lenguaje, a la que se anaden torres especificas de vision y de audio para el procesamiento multimodal. El sufijo A3B del nombre del modelo base sugiere del orden de 3.000 millones de parametros activos por token, aunque la informacion proporcionada no detalla la configuracion exacta de expertos ni la proporcion de capas Mamba frente a capas de atencion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO en el modelo original. La unica intervencion documentada en esta compilacion es la ablacion direccional sobre la torre de lenguaje: se calculan las direcciones de rechazo en los bloques 16 y 31, se ortogonalizan entre si mediante Gram-Schmidt y se eliminan de todas las proyecciones que escriben en el flujo residual, incluidos los embeddings. Las torres de vision (390 tensores) y audio (684 tensores) se copian sin cambios, junto con 6 tensores de proyeccion.

## Capacidades

- Generacion de texto y razonamiento: el modelo base incluye el sufijo Reasoning, orientado a tareas de razonamiento multi-paso.
- Vision: descripcion de imagenes y comprension imagen-texto (pipeline image-text-to-text); el autor verifica que describe imagenes correctamente.
- Audio: transcripcion de voz y procesamiento de entrada de audio.
- Conversacion multi-turno: etiqueta conversational en el repositorio.
- Eliminacion del comportamiento de rechazo en la torre de lenguaje: segun el autor, verificado en 6 de 6 casos de un conjunto danino reservado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: el modelo se integra en el proyecto Claude Code Local del autor como uno de los modelos ejecutables en local, pero no se detallan capacidades de agente especificas.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente multimodal en local para Apple Silicon: ejecucion de un modelo de 30B con entrada de imagen, audio y texto directamente en un Mac mediante mlx-vlm, sin depender de servicios en la nube. Adecuado por el formato MLX de 8 bits, que reduce el peso a unos 33 GB.
- Descripcion y analisis de imagenes en flujos de accesibilidad: generacion de descripciones textuales de imagenes para lectores de pantalla o catalogos, aprovechando la torre de vision intacta.
- Transcripcion de audio offline: conversion de voz a texto en entornos sin conectividad, usando la torre de audio del modelo.
- Investigacion sobre alineacion y seguridad: estudio del efecto de la ablacion direccional en modelos multimodales, comparando el comportamiento del modelo base frente a esta version sin rechazo.
- Desarrollo de agentes locales: integracion en el servidor MLX nativo de API de Anthropic del proyecto Claude Code Local para probar tareas de agente sobre hardware Apple.
- Prototipado de aplicaciones conversacionales multimodales: iteracion rapida en un portatil o Mac de sobremesa con un modelo de 30B cuantizado, sin necesidad de GPUs dedicadas.
- Evaluacion comparativa de cuantizaciones: analisis del impacto de la cuantizacion a 8 bits en MLX sobre las capacidades de vision, audio y razonamiento respecto al modelo bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es la verificacion de la eliminacion del rechazo (6 de 6 en un conjunto danino reservado) y la comprobacion cualitativa de que la vision describe imagenes y el audio transcribe voz.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 33 GB para los pesos en 8 bits, mas overhead de ejecucion; en Apple Silicon se usa memoria unificada, por lo que se recomienda un Mac con 48 GB o mas para margen suficiente.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3 y M4, preferiblemente variantes Pro, Max o Ultra). No es compatible de forma nativa con GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no en GPUs de consumo convencionales por el formato MLX.
- Opciones de despliegue: mlx-vlm 0.6.12 o superior con soporte Omni; el repositorio de referencia nemotron-omni-mlx del autor. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit | 33,0B | no disponible | texto, vision, audio | MLX 8-bit | other | Hugging Face |
| mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16 (base) | 33,0B | no disponible | texto, vision, audio | MLX bf16 | other | Hugging Face |
| Otras compilaciones abliterated del Omni (NVFP4, GGUF) | no disponible | no disponible | texto, vision, audio | NVFP4, GGUF | no disponible | mencionadas en la model card, sin identificar |

El modelo base en bf16 ocupa aproximadamente el doble de memoria que esta compilacion de 8 bits y conserva la alineacion de seguridad original. Las compilaciones NVFP4 y GGUF mencionadas por el autor no se ejecutan en Mac y no se detallan sus especificaciones.

## Limitaciones y advertencias

- La alineacion de seguridad ha sido eliminada de la torre de lenguaje: el modelo puede generar contenido que el modelo base rechazaria. La responsabilidad del uso recae en el usuario.
- La eliminacion del rechazo se verifico en un conjunto limitado (6 de 6 casos); no hay garantia de que sea completa en todos los dominios.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a los modelos de lenguaje de esta escala.
- Idiomas soportados y longitud de contexto no documentados, lo que dificulta planificar despliegues multilingues o con contexto largo.
- Licencia "other" heredada del modelo base: es necesario revisar las condiciones originales de NVIDIA antes de cualquier uso comercial; la informacion proporcionada no detalla restricciones.
- Formato MLX exclusivo para Apple Silicon: no hay soporte documentado para CUDA, ROCm ni otras plataformas.
- Requiere mlx-vlm 0.6.12 o superior con soporte Omni; versiones anteriores no cargaran el modelo.
- Repositorio con muy poca traccion (1 like, 1.417 descargas en el momento de la consulta) y mantenido por un autor individual; no hay garantia de soporte continuado.
- El autor declara que es la primera compilacion abliterated del Omni en MLX "hasta donde sabe"; esta afirmacion no esta verificada de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit
- Modelo base: https://huggingface.co/mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16
- Repositorio de runtime: https://github.com/nicedreamzapp/nemotron-omni-mlx
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard de agentes locales Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
