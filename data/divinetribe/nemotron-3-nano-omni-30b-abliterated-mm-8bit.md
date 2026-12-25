# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit

## Resumen

Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) del modelo multimodal trilineal Nemotron-3-Nano-Omni-30B de NVIDIA, con la alineacion de seguridad eliminada mediante una tecnica de ablacion direccional. Lo publica el usuario divinetribe y deriva del checkpoint bf16 `mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16`. El modelo procesa texto, imagen y audio, y esta preparado para tareas de razonamiento multimodal y conversacion (pipeline `image-text-to-text`).

La arquitectura de referencia sigue un diseno encoder-projector-decoder: el modelo de lenguaje Nemotron 3 Nano 30B-A3B (familia híbrida NemotronH con capas Mamba, atencion y Mezcla de Expertos) se combina con encoders especificos de vision y sonido. La cuantizacion en 8 bits ocupa aproximadamente 33 GB, con 1.481 tensores: 401 del bloque de lenguaje (abliterado), 390 de vision, 684 de audio y 6 de proyeccion, con nombres identicos a los del modelo base. El repositorio completo pesa 35,8 GB.

Es relevante porque, segun el autor, se trata de la primera build abliterada en MLX de este Omni capaz de ejecutarse en un Mac con Apple Silicon (las alternativas sin censura existentes estan en NVFP4 o GGUF y no corren en macOS). Su utilidad principal es la investigacion sobre desalineacion en modelos abiertos y el despliegue local de un modelo multimodal de 30B en hardware de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-projector-decoder; LM hibrido NemotronH con capas Mamba, atencion y Mezcla de Expertos (segun la informacion disponible) |
| Parametros totales | 30B en el nombre del modelo; el recuento no esta verificado por el autor de la ficha |
| Parametros activos | 3B activos aproximados (sufijo A3B del identificador; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | MLX safetensors (libreria mlx), 1.481 tensores; repo de 35,8 GB |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura encoder-projector-decoder que acopla el LLM Nemotron 3 Nano 30B-A3B de NVIDIA con encoders especificos de modalidad para vision y audio, y proyecciones de 6 tensores que conectan ambos dominios con el espacio del lenguaje. La familia NemotronH combina capas Mamba (state space), atencion clasica y capas de Mezcla de Expertos; en esta build el bloque de lenguaje contiene 401 tensores, el de vision 390 y el de audio 684.

Sobre el checkpoint bf16 se aplico una cuantizacion en 8 bits para MLX (~33 GB) y una ablacion direccional segun el metodo de Arditi et al. Segun el autor, la direccion de rechazo esta repartida en dos bloques (16 y 31), por lo que ablacionar una sola capa no elimina el comportamiento de rechazo. Ambas direcciones se ortogonalizan por Gram-Schmidt contra todas las proyecciones que escriben en el stream residual: `out_proj` de Mamba, `o_proj` de atencion, `fc2` de los expertos enrutados de la MoE, `down_proj` del experto compartido y los embeddings de token. Los torres de vision y audio se copian sin modificar. No se dispone de datos sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo RLHF o DPO en la version base.

## Capacidades

- Generacion de texto y razonamiento conversacional multiturno (pipeline `image-text-to-text`).
- Comprension de imagen: el autor indica que describe imagenes correctamente, con el tower de vision intacto.
- Procesamiento de audio: transcripcion de voz segun la model card.
- Modo de razonamiento del modelo base (variante Reasoning en el identificador del checkpoint bf16).
- Etiquetas think heredadas del modelo base (funcionamiento de razonamiento paso a paso).
- Ejecucion nativa en Apple Silicon mediante MLX; requiere `mlx-vlm` 0.6.12 o posterior.
- No se confirma en la informacion disponible soporte de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- **Investigacion sobre alineacion y seguridad en modelos abiertos**: permite estudiar el efecto de la ablacion direccional de dos bloques (16 y 31) en capacidades del modelo y evaluar tasas de rechazo con conjuntos controlados; util para reproducir el metodo de Arditi et al. en modelos multimodales.
- **Asistentes locales multimodales en Mac**: un flujo en el que se recibe una imagen o un clip de audio y se generan descripciones o transcripciones encadenadas con preguntas de texto, todo ejecutado en local con `mlx-vlm` sin subir datos a terceros.
- **Transcripcion y resumen de reuniones en dispositivos Apple Silicon**: se puede procesar el audio de una reunion con el tower de sonido y pasar la transcripcion al LLM para obtener actas o puntos clave; el modelo cabe en un Mac con al menos 40 GB de memoria unificada aproximadamente.
- **Accesibilidad y descripcion de escenas**: aplicación que genera descripciones de imagenes o lectura de contenido visual en tiempo casi real, aprovechando el encoder de vision sin modificaciones respecto al modelo base.
- **Prototipado de pipelines de razonamiento multimodal**: para investigadores que necesitan validar una arquitectura MM en MLX y luego comparar resultados con el checkpoint bf16 original (`mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16`).
- **Integracion en agentes locales sobre Apple Silicon**: el modelo figura como uno de los "fighters" del proyecto Claude Code Local, que expone una API compatible con Anthropic sobre MLX; sirve para prototipos de agentes que operan con archivos e imagenes en el equipo local.
- **Analisis de grabaciones con contexto visual y sonoro**: escenarios de inspeccion donde se combinan fotos de producto y notas de voz para extraer informes estructurados (sin verificar la calidad del razonamiento multimodaling).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion cualitativa aportada por el autor es que se verifico 6/6 de rechazo eliminado en un conjunto de prompts dañinos reservado, y que la descripcion de imagenes y la transcripcion de audio siguen funcionando tras la ablacion.

## Requisitos de hardware

- **VRAM/memoria unificada estimada**: ~33 GB para pesos en 8 bits (el autor indica precision 8-bit, ~33 GB); el repositorio completo ocupa 35,8 GB.
- **Hardware objetivo**: Apple Silicon con al menos ~40 GB de memoria unificada (M1/M2/M3/M4 Pro/Max con 48 GB o mas); no ejecutable directamente en GPU CUDA por ser un formato MLX.
- **GPU consumer**: solo aplica a Mac; en equipos con 16 o 24 GB de memoria no cabe esta build en 8 bits.
- **Opciones de despliegue**: `mlx-vlm` (>= 0.6.12) con Omni; el autor menciona variantes NVFP4 y GGUF para entornos no MLX, pero no se proporcionan identificadores.
- **Latencia y throughput**: no disponibles. No hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato/plataforma |
|---|---|---|---|---|---|
| `divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit` | 30B (3B activos, segun nombre) | no disponible | texto, imagen, audio | other | MLX 8-bit (Apple Silicon) |
| `mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16` | no disponible | no disponible | texto, imagen, audio | no disponible | MLX bf16 (checkpoint base, con alineacion) |
| Otras builds abliteradas del mismo Omni (NVFP4 / GGUF) | no disponible | no disponible | texto, imagen, audio | no disponible | NVFP4 / GGUF (no MLX) |

## Limitaciones y advertencias

- **Alineacion de seguridad eliminada**: la ablacion quita la direccion de rechazo del bloque de lenguaje; el autor recomienda uso responsable y advierte que la responsabilidad sobre lo generado es del usuario.
- **Riesgo de alucinacion**: es un modelo conversacional sin garantias adicionales tras la modificacion; no hay evaluaciones cuantitativas publicadas por el autor.
- **Licencia `other`**: no se especifican los terminos; conviene revisar la licencia del modelo base (NVIDIA Nemotron) por si impone restricciones adicionales al uso comercial.
- **Solo Apple Silicon**: el formato MLX no es ejecutable directamente en CUDA; para entornos x86/NVIDIA habria que buscar otras cuantizaciones (no enlazadas en la informacion).
- **Contexto y cobertura de idiomas no documentados**: no hay datos sobre ventana de contexto ni idiomas soportados en la model card ni en la informacion de la web.
- **Metodo de ablacion reproducido sin verificacion independiente**: se afirma que la direccion estaba en los bloques 16 y 31 y que se verifico 6/6 en un conjunto dañino; no hay conjunto publico ni script enlazado en la informacion disponible.
- **Dependencia de version**: requiere `mlx-vlm` 0.6.12+; versiones anteriores no soportan el formato Omni.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit
- Checkpoint base bf16: https://huggingface.co/mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16
- Repositorio del runtime: https://github.com/nicedreamzapp/nemotron-omni-mlx
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard de agentes locales: https://nicedreamzapp.github.io/agent12/
- Perfil del autor: https://huggingface.co/divinetribe y https://github.com/nicedreamzapp
- Blog de NVIDIA sobre Nemotron 3 Nano Omni (resultado de busqueda): http://go/v1/AfD0v7jhGZ4Gay6FLAExlaty9MJPTd0drq-8_hZZgyPAnWYSFFl6ZSqQ8cUby-FqpiWu2VcUJM2cVkmtBA2hDzEOR8y_CuIuc_kW8N6uzw_YuQBOS1s5l1orX7ph_V2gzHHlhHUllYuvYag8IOEcsMyqdUCVW0xT_hoKYdxVl2jHX2N1F0z2fe1T8jZxyEiv6pEdlim0wThcQue-UKrVEVDK5GMwTZPV1eNUqANN827CUIsPiYB0CPTnMnyWYpWt6H4DA
