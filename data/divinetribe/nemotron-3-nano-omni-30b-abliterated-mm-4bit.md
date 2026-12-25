# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit

## Resumen

Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit es una version cuantizada a 4 bits en formato MLX del modelo tri-modal Nemotron-3-Nano-Omni-30B de NVIDIA, adaptada por el usuario divinetribe para ejecutarse en Apple Silicon. El modelo procesa texto, imagen y audio, y ha sido sometido a un proceso de "abliteration" que elimina la direccion de rechazo del stack de lenguaje, manteniendo intactas las torres de vision y audio. El resultado es un modelo sin alineamiento de seguridad, orientado a usos donde se requiere una generacion sin restricciones de rechazo.

El modelo subyacente emplea una arquitectura hibrida NemotronH (combinacion de capas Mamba y atencion, con mezcla de expertos), con unas 30B de parametros totales y unos 3B activos por token, segun sugieren los identificadores del modelo base (`A3B`). La cuantizacion a 4 bits reduce el peso en disco a unos 18 GB, lo que permite ejecutarlo en equipos Apple Silicon con memoria unificada suficiente. Es relevante por ser, segun el autor, la primera variante abliterada del modelo Omni en MLX, lo que abre la ejecucion local de un modelo multimodal con razonamiento en Mac.

No se dispone de informacion detallada sobre la composicion exacta del dataset de entrenamiento, los idiomas soportados ni datos de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida NemotronH (Mamba + atencion + MoE), multimodal (texto, vision, audio) |
| Parametros totales | 30B (segun nombre del modelo; no verificado) |
| Parametros activos | 3B aproximados (sufijo A3B; MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (MLX), ~19.7 GB en el repositorio |

## Arquitectura y entrenamiento

El modelo es una adaptacion abliterada del modelo base `mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16`, basado en el Nemotron-3-Nano-Omni de NVIDIA. La arquitectura es hibrida NemotronH, con mezcla de expertos (MoE) y modulos multimodales para vision y audio. Cuenta con 1.481 tensores: 401 en el stack de lenguaje (abliterado), 390 de vision, 684 de audio y 6 de proyeccion, con nombres identicos a los del modelo base.

El proceso de abliteracion, basado en la tecnica de ablacion direccional de Arditi et al., elimino la direccion de rechazo del modelo. Segun el autor, esta direccion se distribuye en dos bloques (16 y 31) del stack de lenguaje, por lo que ambos se ortogonalizaron mediante Gram-Schmidt y se eliminaron de todas las proyecciones que escriben en los residuos: `out_proj` de Mamba, `o_proj` de atencion, `fc2` de expertos enrutados del MoE, `down_proj` del experto compartido y los embeddings de tokens. El autor reporta una tasa de rechazo verificada de 5/6 en un conjunto retenido de prompts daninos. Las torres de vision y audio no se modificaron.

## Capacidades

- Generacion de texto, razonamiento y codigo (herencia del modelo base Nemotron-3-Nano).
- Procesamiento de imagen: descripcion y comprension de imagenes (pipeline `image-text-to-text`).
- Procesamiento de audio: incluye transcripcion de voz.
- Razonamiento multimodal combinando texto, imagen y audio.
- Conversacion multi-turno (tag `conversational`).
- Generacion sin rechazo ante contenido que normalmente activaria mecanismos de seguridad.
- No se dispone de datos confirmados sobre tool calling, soporte de agentes o capacidades multilingues concretas.

## Casos de uso

- Descripcion de imagenes en local en Mac: mediante `mlx-vlm`, el modelo permite analizar imagenes (accesibilidad, alt-text, modulacion de contenido visual) sin enviar datos a la nube, aprovechando la cuantizacion 4-bit que lo hace caber en memoria unificada.
- Transcripcion de audio on-device: la torre de audio permite transcribir grabaciones en entornos sin conexion o con requisitos de privacidad, ejecutando el modelo en Apple Silicon.
- Asistencia en tiempo real para interpretacion de capturas: combinacion de texto e imagen para generar explicaciones de interfaces o graficos en aplicaciones de escritorio.
- Investigacion sobre seguridad y alineamiento: el modelo abliterado sirve como objeto de estudio para evaluar el impacto de la eliminacion de mecanismos de rechazo y la robustez de la alineacion.
- Generacion creativa sin filtros: redaccion de ficcion o contenido donde los modelos alineados suelen rechazar peticiones legitimas, en contextos artisticos o adultos.
- Analisis de medios mixtos: combinar transcripcion de audio y descripcion de fotogramas para resumir videos cortos o presentaciones en un pipeline local.
- Pruebas de pipelines de agentes con servidor Anthropic-API: el autor lo incluye en su proyecto Claude Code Local como uno de los modelos disponibles para tareas de agente en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~18-20 GB en cuantizacion 4-bit (el repositorio pesa 19,7 GB), por lo que se requiere un Mac con al menos 32 GB de memoria unificada recomendada.
- Dispositivo recomendado: Apple Silicon con suficiente memoria unificada (M1/M2/M3/M4 Pro, Max o Ultra); plausible en M3 Pro/Max de 36 GB o superiores.
- No cabe en GPUs consumer CUDA, ya que el formato es MLX (especifico de Apple Silicon).
- Despliegue: `mlx-vlm` (version 0.6.12 o superior, con soporte Omni) mediante el comando `python -m mlx_vlm generate`. No es compatible con vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; dependen del chip y la cantidad de memoria del Mac.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit | 30B (3B activos) | no disponible | Texto, vision, audio | other | MLX (Apple Silicon) |
| mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16 | 30B (3B activos) | no disponible | Texto, vision, audio | other | MLX |
| Versiones abliteradas NVFP4 / GGUF de Nemotron-3-Nano-Omni | 30B | no disponible | Texto, vision, audio | no disponible | NVFP4 / GGUF (no ejecuta en Mac) |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- El alineamiento de seguridad ha sido eliminado deliberadamente: el modelo genera contenido sin restricciones de rechazo, lo que supone un riesgo serio de uso indebido y requiere responsabilidad plena por parte del usuario.
- La abliteracion es una modificacion empirica; el autor reporta 5/6 de rechazo eliminado, pero el comportamiento puede variar y algunos prompts aun podrian producir rechazo o degradacion de calidad. La abliteracion puede reducir la coherencia y la utilidad frente al modelo original en tareas sensibles.
- Riesgo de alucinacion estandar en modelos de este tamano, agravado por la cuantizacion 4-bit.
- No se dispone de informacion sobre sesgos, idiomas soportados ni context window real; su uso en produccion multilingue o con contextos largos debe validarse.
- La licencia es "other": las condiciones concretas de uso comercial no estan detalladas en la informacion proporcionada; es necesario revisar la licencia original de Nemotron-3-Nano-Omni de NVIDIA y sus terminos.
- Restricciones de plataforma: solo funciona en Apple Silicon con `mlx-vlm` 0.6.12+; no es portable a GPUs CUDA ni a despliegues en servidor convencionales.
- El repositorio incluye codigo y servidores externos del autor (Claude Code Local); revisar su procedencia antes de ejecutarlos en entornos de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit
- Modelo base: https://huggingface.co/mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16
- Repositorio de referencia en GitHub: https://github.com/nicedreamzapp/nemotron-omni-mlx
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- GitHub del autor: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Patrocinio: https://github.com/sponsors/nicedreamzapp
