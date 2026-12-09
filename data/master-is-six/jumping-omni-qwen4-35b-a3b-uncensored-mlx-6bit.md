# master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit

## Resumen

Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit es una conversion a formato MLX de 6 bits del modelo base Jumping-Omni-Qwen4-35B-A3B-Uncensored, publicada por el usuario master-is-six. Se trata de una cuantizacion orientada especificamente a Apple Silicon, pensada para ejecutarse en LM Studio con backend MLX, mlx-lm, mlx-vlm o cualquier servidor compatible con la API de OpenAI montado sobre MLX. El nombre sugiere una arquitectura MoE (A3B indica aproximadamente 3.000 millones de parametros activos), aunque el recuento real de parametros en safetensors asciende a 55.964.637.075, superior a los 35B que indica la etiqueta del nombre.

La relevancia de esta ficha es doble: por un lado, documenta una cuantizacion practica para hardware Apple; por otro, advierte de la escasa informacion verificable sobre el modelo base, ya que no se han publicado benchmarks, licencia, idiomas ni pipeline en la informacion disponible. El repositorio ocupa 46,1 GB y el autor declara un tamano de pesos de 42,92 GiB con cuantizacion de 6 bits, group_size=64 y esquema affine.

La model card indica que la conversion fue verificada mediante una prueba de carga y decodificacion en vivo con mlx antes de la subida, pero no aporta detalles sobre el entrenamiento, el dataset ni el proceso de alineacion del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe segun tags), transformer; detalles no disponibles |
| Parametros totales | 55.964.637.075 (safetensors); el nombre indica 35B-A3B |
| Parametros activos | aproximadamente 3.000 millones (inferido del sufijo A3B; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit, group_size=64, affine |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), 42,92 GiB declarados; repo de 46,1 GB |

## Arquitectura y entrenamiento

El modelo base se etiqueta como qwen4_moe, lo que apunta a una arquitectura de mezcla de expertos (MoE) de tipo transformer. El sufijo A3B del nombre sugiere unos 3.000 millones de parametros activos por token, aunque el recuento real de safetensors (55.964.637.075) no coincide con los 35B del nombre, por lo que la cifra de parametros totales debe tratarse con cautela. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineacion.

La innovacion tecnica documentada es la propia cuantizacion: conversion a 6 bits con group_size=64 y esquema affine para el runtime MLX de Apple, verificada con una prueba de carga y decodificacion antes de la publicacion. No se detallan tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto y decodificacion autoregresiva en MLX (verificada por el autor mediante smoke test).
- Compatibilidad con mlx-lm y mlx-vlm, lo que sugiere soporte potencial de entrada multimodal, aunque no se confirma en la informacion disponible.
- Servible a traves de un servidor local compatible con la API de OpenAI (python -m mlx_lm.server), lo que habilita integracion con clientes tipo Open WebUI, Claude Code, OpenCode o SillyTavern.
- Etiqueta "uncensored": el autor indica que el modelo base carece de filtros de rechazo, si bien no se detalla el alcance real de esa ausencia de censura.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX 6-bit permite cargar el modelo en LM Studio o mlx-lm sobre equipos con memoria unificada suficiente, sin depender de CUDA ni de GPUs dedicadas.
- Prototipado de asistentes conversacionales: al exponerse mediante un servidor compatible con OpenAI, se puede conectar a Open WebUI o SillyTavern para pruebas de dialogo multi-turno en local.
- Evaluacion de modelos sin censura: util para investigadores que estudian el comportamiento de modelos sin filtros de rechazo en entornos controlados y aislados.
- Integracion en pipelines de agentes locales: el servidor mlx_lm.server permite que herramientas como Claude Code u OpenCode consuman el modelo como backend local, aunque el soporte de tool calling no esta confirmado.
- Pruebas de cuantizacion y comparativas de calidad: sirve para medir la degradacion de un modelo MoE al pasar a 6 bits affine con group_size=64 frente al modelo base en otros formatos.
- Despliegue offline en estaciones de trabajo Apple: escenarios con requisitos de privacidad donde no se puede enviar datos a la nube y se dispone de un Mac con memoria unificada amplia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 42,92 GiB declarados (repo de 46,1 GB), por lo que se necesita memoria unificada de al menos 48 GB, y preferiblemente 64 GB o mas para margen de contexto y cache KV.
- GPU recomendadas: exclusivamente Apple Silicon (M1/M2/M3/M4 en configuraciones Pro, Max o Ultra con memoria unificada suficiente); no esta pensado para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no en GPUs NVIDIA de consumo por el backend MLX; en Apple Silicon, solo en configuraciones con memoria unificada alta (Mac Studio, MacBook Pro Max).
- Opciones de despliegue: LM Studio (backend MLX), mlx-lm, mlx-vlm, servidor mlx_lm.server con API compatible con OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit | 55,96B (safetensors) | no disponible | MLX 6-bit | no disponible | Hugging Face |
| Modelo base Jumping-Omni-Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Informacion muy escasa: no hay licencia, idiomas, pipeline ni benchmarks publicados, lo que impide evaluar su idoneidad para produccion.
- Inconsistencia en el recuento de parametros: el nombre indica 35B-A3B pero safetensors reporta 55,96B; conviene verificar antes de planificar recursos.
- Etiqueta "uncensored": implica ausencia de filtros de rechazo, con riesgo de generar contenido inapropiado o danino; no apto para exposicion publica sin moderacion adicional.
- Riesgo de alucinacion: no cuantificado por el autor; sin benchmarks no se puede estimar su fiabilidad.
- Restricciones de licencia para uso comercial: desconocidas, al no declararse licencia.
- Limitaciones de contexto e idioma: no documentadas.
- Dependencia de hardware Apple: el formato MLX no es portable a CUDA ni a otros runtimes sin reconversion.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que reduce la validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- mlx-lm: no disponible en la informacion proporcionada
- mlx-vlm: no disponible en la informacion proporcionada
- Papers, blogs o demos adicionales: no disponibles
