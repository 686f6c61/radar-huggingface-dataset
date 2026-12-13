# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit

## Resumen

Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit es una version modificada (abliterated) del modelo multimodal Nemotron-3-Nano-Omni-30B de NVIDIA, publicada por el usuario divinetribe y empaquetada en formato MLX de 8 bits para su ejecucion en Apple Silicon. El modelo base combina tres torres (lenguaje, vision y audio) bajo una arquitectura hibrida NemotronH que mezcla capas Mamba y atencion, con un total de 33.015.598.918 parametros segun los pesos en safetensors. La modificacion elimina la direccion de rechazo (refusal direction) mediante ablacion direccional, de modo que el modelo deja de negarse a responder a peticiones que el modelo original rechazaria.

El interes de esta ficha radica en que es una de las primeras builds abliterated del modelo Omni disponibles en MLX, lo que permite ejecutar un modelo multimodal (texto, imagen y audio) de 33.000 millones de parametros en Macs con memoria unificada suficiente. El autor declara que las torres de vision y audio se copian sin modificar, y que solo se interviene sobre la pila de lenguaje. La licencia es "other" (no estandar), lo que exige revisar los terminos del modelo base de NVIDIA antes de cualquier uso comercial.

Al tratarse de una cuantizacion de 8 bits sobre un modelo base de razonamiento, el contexto, los idiomas y los benchmarks heredados del modelo original no se detallan en la informacion proporcionada. Esta ficha recoge unicamente los datos verificables de la model card y de los metadatos de Hugging Face, e indica explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH hibrida (capas Mamba + atencion + MoE), tri-modal (lenguaje, vision, audio) |
| Parametros totales | 33.015.598.918 |
| Parametros activos | no disponible (el nombre comercial indica 30B-A3B, es decir, 3.000 millones activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el modelo base dispone de bf16 |
| Idiomas soportados | no disponible |
| Licencia | other (hereda la licencia del modelo base de NVIDIA; requiere revision) |
| Formato de pesos | safetensors (MLX), 1.481 tensores (401 lenguaje + 390 vision + 684 audio + 6 proyeccion) |

## Arquitectura y entrenamiento

El modelo base Nemotron-3-Nano-Omni-30B emplea la arquitectura NemotronH, un diseno hibrido que combina bloques Mamba (state space models) con bloques de atencion y capas de mezcla de expertos (MoE). La model card de esta version abliterated confirma la presencia de proyecciones mamba `out_proj`, atencion `o_proj`, expertos enrutados MoE `fc2`, expertos compartidos `down_proj` y embeddings de tokens, lo que corrobora la estructura MoE e hibrida. El modelo es tri-modal: incorpora una torre de vision (390 tensores) y una torre de audio (684 tensores), ademas de la pila de lenguaje (401 tensores) y 6 tensores de proyeccion entre modalidades.

Sobre el entrenamiento original (numero de tokens, composicion del dataset, fases de RLHF/DPO) no se aporta informacion en la model card de esta build; esos datos corresponderian a la documentacion de NVIDIA, no incluida aqui. La innovacion tecnica de esta version concreta es la ablacion direccional segun el metodo de Arditi et al.: el autor identifica que la direccion de rechazo del modelo esta repartida en dos bloques (16 y 31), no en uno solo, y aplica ortogonalizacion de Gram-Schmidt sobre ambas direcciones en todas las proyecciones que escriben en el flujo residual. El autor declara una verificacion de 6/6 en un conjunto nocivo reservado. Las torres de vision y audio no se modifican.

## Capacidades

- Generacion de texto y razonamiento: el nombre del modelo base incluye "Reasoning", por lo que se espera capacidad de razonamiento multi-paso, aunque no se detallan modos de pensamiento explicitos.
- Vision: descripcion de imagenes y tareas image-text-to-text; el autor afirma que "describe las imagenes correctamente".
- Audio: transcripcion de voz; el autor afirma que "transcribe speech".
- Procesamiento multimodal conjunto de texto, imagen y audio en una sola pila.
- Respuestas sin rechazo por alineamiento de seguridad (comportamiento abliterated verificado).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el autor lo incluye como "fighter" en su proyecto Claude Code Local, lo que sugiere uso como agente local, pero no se documentan capacidades formales de agente.
- Capacidades multilingues: no disponible.

## Casos de uso

- Descripcion y analisis de imagenes en local: el modelo acepta una imagen y un prompt de texto mediante `mlx-vlm` y devuelve una descripcion; es adecuado para prototipos de vision por computador en Mac sin enviar datos a la nube.
- Transcripcion de audio en dispositivos Apple: la torre de audio permite convertir voz a texto en local, util para actas de reunion o subtitulado con requisitos de privacidad.
- Asistente de codigo en local: el autor integra el modelo en Claude Code Local como agente que ejecuta tareas sobre el sistema de ficheros; encaja en flujos de desarrollo que requieren inferencia 100% on-device.
- Investigacion sobre alineamiento y seguridad: al ser una build abliterated verificada, sirve para estudiar como se distribuye la direccion de rechazo en arquitecturas hibridas Mamba-MoE y para evaluar la eficacia de la ablacion direccional.
- Evaluacion de modelos multimodales en Apple Silicon: permite medir latencia y calidad de un modelo de 33.000 millones de parametros en memoria unificada, como referencia para comparar con builds NVFP4 o GGUF.
- Generacion de contenido sin restricciones de rechazo: para casos donde el modelo base se niega por falsos positivos (por ejemplo, ficcion con violencia o temas sensibles), el modelo responde; requiere supervision humana por la ausencia de alineamiento.
- Analisis de documentos con imagen y texto: combinando vision y contexto de lenguaje, se puede extraer informacion de capturas, diagramas o formularios en un pipeline local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una verificacion cualitativa: 6/6 en un conjunto nocivo reservado para confirmar la eliminacion del rechazo, y afirmaciones de que vision y audio funcionan correctamente. No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 35,8 GB; en Apple Silicon se necesita memoria unificada suficiente para cargar los pesos de 8 bits mas el overhead de inferencia (orientativamente 40 GB o mas).
- GPU recomendadas: Apple Silicon con memoria unificada amplia (familias M2/M3/M4 Max y Ultra); el formato MLX no esta pensado para GPU NVIDIA.
- Cabe en GPU consumer: si, en Macs con memoria unificada de 48 GB o superior; en GPUs NVIDIA consumer no es el formato adecuado (habria que recurrir a builds GGUF o NVFP4 del mismo modelo base).
- Opciones de despliegue: `mlx-vlm` 0.6.12 o superior con soporte Omni; el autor referencia su repositorio `nicedreamzapp/nemotron-omni-mlx` como runtime. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta build concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit | 33.015.598.918 | no disponible | texto, vision, audio | MLX safetensors 8 bits | other | Hugging Face, 1.470 descargas |
| mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16 (modelo base) | 33.015.598.918 (aprox.) | no disponible | texto, vision, audio | MLX safetensors bf16 | other | Hugging Face |
| Otras builds abliterated del Omni (NVFP4 / GGUF) | no disponible | no disponible | texto, vision, audio | NVFP4 / GGUF | no disponible | mencionadas por el autor, sin identificador |

El autor afirma que esta es la primera build abliterated del Omni en MLX y que las alternativas sin censura existentes son NVFP4 o GGUF, que no se ejecutan en Mac. No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Alineamiento de seguridad eliminado: el autor advierte explicitamente que se ha retirado la alineacion y que la responsabilidad del contenido generado recae en el usuario. No es apto para despliegues publicos sin filtros externos.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de fidelidad; al ser un modelo de razonamiento sin benchmarks publicados en esta build, el riesgo es desconocido.
- Sesgos: no disponibles; no se ha publicado analisis de sesgos para esta version.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no se detallan, lo que impide garantizar su comportamiento en castellano o en contextos largos.
- Licencia "other": hereda los terminos del modelo base de NVIDIA; es imprescindible revisar la licencia original antes de uso comercial, y la modificacion abliterated puede no estar cubierta por ella.
- Dependencia de ecosistema: requiere `mlx-vlm` reciente (0.6.12+) y hardware Apple Silicon; no hay soporte documentado para vLLM, llama.cpp u Ollama.
- Verificacion limitada: la eliminacion del rechazo se valida con 6 casos, una muestra pequena que no garantiza un comportamiento uniforme en todos los dominios.
- Datos de entrenamiento y benchmarks ausentes: no se puede evaluar la calidad del modelo base a partir de esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit
- Modelo base: https://huggingface.co/mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16
- Repositorio del runtime: https://github.com/nicedreamzapp/nemotron-omni-mlx
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard de agentes locales Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Patrocinio: https://github.com/sponsors/nicedreamzapp
