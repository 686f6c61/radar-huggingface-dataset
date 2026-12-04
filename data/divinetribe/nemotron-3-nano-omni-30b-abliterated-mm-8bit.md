# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit

## Resumen

Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit es una compilacion no oficial, en formato MLX y cuantizada a 8 bits, del modelo multimodal Nemotron-3-Nano-Omni-30B-A3B-Reasoning de NVIDIA, publicada por el desarrollador independiente divinetribe. El modelo original es un transformer hibrido de tipo NemotronH que combina capas Mamba y atencion con una mezcla de expertos (MoE) de 30 000 millones de parametros totales y aproximadamente 3 000 millones activos por token, e integra torres de vision y audio junto al stack de lenguaje, lo que le permite procesar texto, imagenes y sonido.

La particularidad de esta version es que se ha aplicado una ablacion direccional (metodo de Arditi et al.) para eliminar la direccion de rechazo del stack de lenguaje, mientras que las torres de vision y audio se conservan intactas. El autor declara que la direccion de rechazo estaba repartida entre dos bloques (16 y 31) y que ambos fueron ortogonalizados mediante Gram-Schmidt sobre todas las proyecciones que escriben en el residual. El resultado es un modelo "abliterated" que mantiene las capacidades multimodales pero sin la alineacion de seguridad del original.

Su relevancia practica es acotada pero clara: es una de las pocas builds Omni sin censura que funciona en Apple Silicon mediante MLX, con un peso de repositorio de 35,8 GB y 1481 tensores. Esta pensado para experimentacion local en Macs con memoria unificada amplia, no para despliegues en produccion con garantias de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido NemotronH (Mamba + atencion) con MoE, mas torres de vision y audio |
| Parametros totales | 33.015.598.918 |
| Parametros activos | Aproximadamente 3 000 millones (MoE, segun el sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el modelo base existe en bf16 |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base; consultar terminos de NVIDIA) |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un NemotronH Nano Omni de NVIDIA con arquitectura hibrida: alterna capas de espacio de estados (Mamba) con capas de atencion, e incorpora una mezcla de expertos con enrutamiento por token. Sobre ese nucleo de lenguaje se anaden una torre de vision y una torre de audio, mas seis tensores de proyeccion que conectan las modalidades con el stack de lenguaje. El total de tensores de esta build es de 1481: 401 de lenguaje, 390 de vision, 684 de audio y 6 de proyeccion, con nombres identicos a los del modelo base.

El entrenamiento original de NVIDIA incluyo fases de razonamiento (el sufijo Reasoning del checkpoint base) y alineacion de seguridad, que es precisamente lo que esta build elimina. La intervencion de divinetribe no reentrena el modelo: aplica ablacion direccional sobre las proyecciones que escriben en el residual (out_proj de Mamba, o_proj de atencion, fc2 de expertos enrutados del MoE, down_proj del experto compartido y los embeddings de tokens), ortogonalizando las dos direcciones de rechazo identificadas. No hay informacion disponible sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las tecnicas de RLHF o DPO empleadas por NVIDIA.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados del checkpoint Reasoning.
- Procesamiento de imagenes: descripcion y comprension visual (pipeline image-text-to-text).
- Procesamiento de audio: transcripcion de voz segun la model card.
- Conversacion multi-turno en modo chat.
- Mezcla de expertos con activacion dispersa, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano.
- Capacidad de razonamiento explicito (el modelo base pertenece a la familia Reasoning de Nemotron).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y uso de herramientas: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion de imagenes en local sobre Apple Silicon: el modelo acepta una imagen y un prompt de texto mediante mlx-vlm y devuelve una descripcion, lo que permite montar un pipeline de alt-text o catalogacion de imagenes sin enviar datos a la nube.
- Transcripcion de audio en dispositivo: al conservar la torre de audio intacta, puede transcribir locuciones en flujos donde la privacidad impide usar servicios externos.
- Experimentacion en investigacion de alineacion y seguridad: al ser una build abliterated con direccion de rechazo eliminada, sirve para estudiar el efecto de la ablacion sobre el comportamiento del modelo y comparar con el original.
- Prototipado de asistentes multimodales en Mac: con mlx-vlm 0.6.12 o superior se puede integrar en un servidor local compatible con la API de Anthropic, segun el ecosistema del autor (Claude Code Local).
- Evaluacion de modelos como agente local: el autor lo incluye en su leaderboard Agent-12 de tareas de agente evaluadas por el sistema de ficheros, util para comparar modelos en tareas reales sobre el mismo hardware.
- Generacion de contenido creativo sin restricciones de rechazo: para guionizacion, ficcion o lluvia de ideas donde la alineacion estandar del modelo base bloquea respuestas, siempre bajo responsabilidad del operador.
- Analisis de documentos con componentes visuales: al combinar vision y texto en un solo modelo, puede extraer informacion de capturas, diagramas o formularios en un flujo local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una verificacion cualitativa: la eliminacion del rechazo se comprobo en 6 de 6 casos sobre un conjunto danino reservado, y se afirma que la vision describe imagenes correctamente y el audio transcribe voz. No hay cifras de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 33 GB para los pesos en 8 bits, mas overhead de contexto y activaciones; en la practica se recomienda un Mac con 48 GB o 64 GB de memoria unificada.
- El repositorio ocupa 35,8 GB, por lo que el espacio en disco debe superar esa cifra con margen.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (series M2 Pro/Max/Ultra, M3 Max/Ultra, M4 Max). No esta pensado para GPU NVIDIA, ya que el formato es MLX.
- Cabe en GPU de consumo NVIDIA solo mediante otras builds del modelo base (GGUF o NVFP4), no con esta version MLX.
- Opciones de despliegue: mlx-vlm 0.6.12 o superior con soporte Omni; el autor ofrece un runtime de referencia en su repositorio nemotron-omni-mlx. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI en esta build.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit | 33,0 B totales, ~3 B activos | no disponible | Texto, vision, audio | MLX safetensors 8 bits | other | Hugging Face, 1256 descargas |
| Nemotron-3-Nano-Omni-30B-A3B-Reasoning (bf16) | 33,0 B totales, ~3 B activos | no disponible | Texto, vision, audio | safetensors bf16 | other (NVIDIA) | Hugging Face (mlx-community) |
| Otras builds abliterated del Omni (NVFP4, GGUF) | 33,0 B totales, ~3 B activos | no disponible | Texto, vision, audio | NVFP4, GGUF | other | Hugging Face, no ejecutables en Mac segun el autor |

La comparativa se limita a variantes del mismo modelo base, ya que no hay datos de rendimiento que permitan contrastarlo con familias distintas. La diferencia clave frente al original es la eliminacion de la alineacion de seguridad y la cuantizacion a 8 bits para MLX; frente a las otras builds abliterated, la ventaja declarada es la compatibilidad con Apple Silicon.

## Limitaciones y advertencias

- La alineacion de seguridad ha sido eliminada: el modelo puede generar contenido danino, y la responsabilidad recae integramente en quien lo opera.
- La licencia es "other" y se hereda del modelo base de NVIDIA; es imprescindible revisar los terminos originales antes de cualquier uso comercial, ya que la modificacion puede contravenir condiciones de la licencia de NVIDIA.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en tareas multimodales donde la descripcion de imagenes o la transcripcion de audio pueden ser plausibles pero incorrectas.
- La cuantizacion a 8 bits introduce perdida de precision respecto al bf16 original, con posible degradacion en razonamiento complejo y en tareas de audio o vision.
- Cobertura de idiomas no documentada; no hay garantia de calidad en castellano ni en otras lenguas distintas del ingles.
- Longitud de contexto no disponible, lo que impide planificar cargas de documentos largos con garantias.
- Dependencia de mlx-vlm 0.6.12 o superior y de hardware Apple Silicon; no hay soporte para ecosistemas NVIDIA ni para servidores de inferencia estandar.
- Build mantenida por un autor individual, sin proceso de QA corporativo ni garantias de soporte a largo plazo.
- Sesgos conocidos: no documentados en la informacion disponible, pero heredados del dataset de entrenamiento de NVIDIA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit
- Modelo base: https://huggingface.co/mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16
- Repositorio del runtime: https://github.com/nicedreamzapp/nemotron-omni-mlx
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Patrocinio: https://github.com/sponsors/nicedreamzapp
