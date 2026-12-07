# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16

## Resumen

Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16 es una compilacion del modelo trimodal Nemotron-3-Nano-Omni-30B de NVIDIA, publicada por el usuario independiente divinetribe, en la que se ha eliminado la direccion de rechazo (abliteration) del stack de lenguaje manteniendo intactas las torres de vision y audio. El modelo base es la version MLX bf16 de mlx-community, pensada para ejecucion en Apple Silicon, y conserva la capacidad de procesar texto, imagen y audio de forma conjunta.

El modelo resuelve el caso de uso de inferencia local multimodal sin censura en hardware Apple, un nicho hasta ahora cubierto solo por conversiones NVFP4 o GGUF que no se ejecutan de forma nativa en un Mac. Cuenta con 33.015.598.918 parametros totales segun los tensores safetensors, con un backbone hibrido que combina capas Mamba y atencion con mezcla de expertos (MoE) de 3B parametros activos, segun se deduce del sufijo A3B del modelo base.

La relevancia actual reside en que es, segun el autor, la primera compilacion abliterada de un Omni en MLX, con verificacion de eliminacion de rechazo en 6 de 6 casos de un conjunto danino reservado, y con transcripcion de audio y descripcion de imagenes funcionales. La licencia es "other" y el autor no documenta los terminos exactos heredados de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas Mamba y atencion, mezcla de expertos (MoE); torres separadas de vision y audio |
| Parametros totales | 33.015.598.918 |
| Parametros activos | aproximadamente 3B (sufijo A3B del modelo base; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos completos); existe conversion GGUF Q4_K_M de terceros |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (MLX); GGUF disponible en repositorio de terceros |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer hibrido con capas Mamba y de atencion, combinadas con una capa MoE de aproximadamente 3B parametros activos sobre 30B totales. La compilacion anade tres pilas diferenciadas: 401 tensores de lenguaje, 390 de vision y 684 de audio, mas 6 tensores de proyeccion, con nombres identicos a los del modelo base. El proceso de abliteration aplica una ablacion direccional segun el metodo de Arditi et al., identificando que la direccion de rechazo se distribuye en dos bloques (16 y 31) en lugar de uno solo, y ortogonalizando ambas direcciones mediante Gram-Schmidt en todas las proyecciones que escriben en el residual: `out_proj` de Mamba, `o_proj` de atencion, `fc2` de los expertos enrutados del MoE, `down_proj` del experto compartido y los embeddings de tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO del modelo base, ya que la model card se limita a documentar el proceso de ablacion. La innovacion tecnica destacable es la preservacion intacta de las torres de vision y audio durante la ablacion, de modo que el modelo mantiene sus capacidades multimodales mientras se elimina el comportamiento de rechazo solo en el stack linguistico.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, heredado del sufijo Reasoning del modelo base.
- Comprension de imagenes: descripcion correcta de contenido visual segun verificacion del autor.
- Transcripcion de audio: conversion de voz a texto funcional.
- Procesamiento conjunto image-text-to-text, con pipeline declarado en Hugging Face.
- Conversacion multi-turno.
- Capacidad de ejecucion en pipelines de agentes segun el ecosistema Claude Code Local del autor.
- Soporte de conversion a GGUF y ejecucion en llama.cpp con proyeccion multimodal combinada de audio y vision.
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Inferencia multimodal local en Apple Silicon: ejecucion de texto, vision y audio en un Mac mediante mlx-vlm 0.6.12 o superior, sin depender de GPUs NVIDIA ni de servicios en la nube.
- Transcripcion de reuniones y notas de voz: el modelo procesa audio directamente y devuelve texto, adecuado para flujos de trabajo offline donde la privacidad del audio es critica.
- Descripcion y etiquetado de imagenes en lotes: uso del pipeline image-text-to-text para generar descripciones de archivos fotograficos o capturas, aprovechando que la torre de vision no ha sido alterada.
- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio reproducible de ablacion direccional en arquitecturas hibridas Mamba-MoE, con direcciones identificadas en los bloques 16 y 31.
- Desarrollo de agentes locales: integracion en el servidor MLX nativo de API Anthropic del proyecto Claude Code Local para tareas de agente evaluadas por el sistema de archivos.
- Evaluacion comparativa de tecnicas de abliteration: permite contrastar el metodo de dos bloques frente a ablaciones de una sola capa, que segun el autor dejan el rechazo activo.
- Despliegue en llama.cpp con cuantizacion Q4_K_M: uso de la conversion GGUF de terceros para entornos con menos memoria, manteniendo audio y vision mediante el mmproj combinado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es la verificacion de eliminacion de rechazo en 6 de 6 casos de un conjunto danino reservado, sin datos de MMLU, HumanEval, GSM8K ni evaluaciones multimodales.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 62 GB en bf16 para los pesos completos, segun el autor; el repositorio ocupa 66 GB.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente, típicamente configuraciones de 64 GB o superiores (M2 Ultra, M3 Ultra, M4 Max con 64 GB o mas).
- No cabe en GPUs de consumo con 24 GB en bf16; la version GGUF Q4_K_M de terceros reduce el requisito y permite su ejecucion en llama.cpp.
- GPUs NVIDIA: no se documenta soporte nativo MLX; seria necesario usar la conversion GGUF o una compilacion alternativa.
- Opciones de despliegue: mlx-vlm 0.6.12 o superior con soporte Omni, llama.cpp con parche en `llama.cpp/conversion/nemotron.py` para `switch_mlp.fc1.weight` y `switch_mlp.fc2.weight`, y el servidor MLX de Claude Code Local.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16 | 33,0B totales / ~3B activos | no disponible | texto, vision, audio | other | MLX bf16 y GGUF de terceros |
| mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16 | ~30B totales / ~3B activos | no disponible | texto, vision, audio | no disponible | MLX bf16 |
| Compilaciones abliteradas NVFP4 de Omni | no disponible | no disponible | texto, vision, audio | no disponible | NVFP4, no ejecutable en Mac |
| Compilaciones abliteradas GGUF de Omni | no disponible | no disponible | texto, vision, audio | no disponible | GGUF |

## Limitaciones y advertencias

- La alineacion de seguridad ha sido eliminada deliberadamente; el modelo puede generar contenido danino y el usuario asume la responsabilidad legal y etica de su uso.
- La licencia "other" no detalla los terminos exactos; es imprescindible revisar las condiciones heredadas de NVIDIA antes de cualquier uso comercial.
- No se documentan los idiomas soportados, lo que impide garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- No se dispone de la longitud de contexto, dato critico para planificar cargas de trabajo con documentos largos.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la ausencia de benchmarks publicados que permitan calibrar su fiabilidad.
- La ablacion se aplico solo al stack linguistico; las torres de vision y audio conservan el comportamiento del modelo base, incluidos sus posibles sesgos.
- El modelo requiere hardware Apple Silicon con memoria unificada elevada o una conversion GGUF con perdida de precision; no es apto para GPUs de consumo de 24 GB en bf16.
- La conversion a llama.cpp requiere un parche manual no incluido en el repositorio oficial, lo que anade fragilidad al proceso de despliegue.
- Es una compilacion de un usuario independiente, no oficial de NVIDIA, sin garantias de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16
- Modelo base: https://huggingface.co/mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16
- Conversion GGUF de terceros: https://huggingface.co/wacomctl672/Nemotron-3-Nano-Omni-30B-Abliterated-MM-GGUF
- Repositorio de runtime MLX: https://github.com/nicedreamzapp/nemotron-omni-mlx
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Discusion sobre la conversion GGUF: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16/discussions/1
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
