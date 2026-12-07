# divinetribe/Muse-Glimmer-30B-Abliterated-MM-bf16

## Resumen

Muse-Glimmer-30B-Abliterated-MM-bf16 es una version "abliterated" (con las direcciones de rechazo eliminadas) del modelo multimodal Muse-Glimmer-30B de Meta, convertido a formato MLX para su ejecucion en Apple Silicon. Lo publica el usuario divinetribe (Matt Macosko) como un fine-tune del checkpoint `mlx-community/Muse-Glimmer-30B-bf16`. El modelo conserva intacta la torre de vision, de modo que mantiene la capacidad de describir imagenes ademas de generar texto, pero se le ha suprimido el comportamiento de rechazo propio del modelo original.

La relevancia del modelo reside en dos factores. Por un lado, es una de las primeras variantes abliterated multimodales pensadas para MLX, lo que permite ejecutar un modelo de vision-lenguaje de ~30.000 millones de parametros en hardware de Apple con memoria unificada grande. Por otro, la abliteracion se aplica solo a los pesos de lenguaje, dejando el encoder visual sin tocar, algo poco habitual en este tipo de modificaciones. El repositorio ocupa 59,6 GB en bf16 y esta orientado a investigacion y a usos que requieren un asistente sin restricciones en hardware propio.

La arquitectura combina un transformer de lenguaje con un ViT de 50 capas al estilo Qwen2.5-VL, unido mediante un adaptador GELU y una proyeccion al flujo de texto. El modelo base es de Meta; la conversion a MLX y la abliteracion son trabajo del autor del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de lenguaje + ViT de 50 capas (estilo Qwen2.5-VL, 2D-RoPE, atencion ventana/completa, fusion espacial 2x2) con adaptador GELU y proyeccion |
| Parametros totales | 29.776.626.688 (~29,8 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (unico formato publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | other (sujeta a la licencia del modelo base) |
| Formato de pesos | safetensors (MLX, 1.436 tensores) |
| Tamano del repositorio | 59,6 GB |
| Libreria | mlx-vlm |
| Tarea | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de Muse-Glimmer-30B de Meta en su conversion MLX (`mlx-community/Muse-Glimmer-30B-bf16`). La parte de lenguaje es un transformer denso de unos 29,8 mil millones de parametros. La parte visual es un ViT de 50 capas con RoPE bidimensional, atencion alterna de ventana y completa, y fusion espacial 2x2 de tokens; su salida pasa por un adaptador GELU y una proyeccion que la inserta en el flujo de texto en la posicion del token de imagen.

La innovacion principal es la abliteracion direccional (Arditi et al.): se calcula una direccion de rechazo mediante la diferencia de medias entre prompts daninos e inofensivos en la capa 26, y se ortogonaliza esa direccion fuera de `embed_tokens`, de cada `self_attn.o_proj` y de cada `mlp.down_proj`. La operacion se aplica unicamente a los pesos de lenguaje; la torre de vision queda intacta. No se documentan en la informacion disponible datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La plantilla de chat termina el prompt de generacion en `assistant to=user<|message|>` para que el modelo responda directamente en lugar de emitir su canal de razonamiento.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes: descripcion, reconocimiento de objetos, identificacion detallada (por ejemplo, distinguir el modelo exacto de un coche por la forma del aleron con la insignia difuminada), reconocimiento de monumentos y lugares.
- OCR en escenas naturales: lectura de rotulos y texto en fotografias (por ejemplo, "1501 BROADWAY" en un escaparate).
- Lectura de graficos: extraccion de valores concretos de graficos de barras (por ejemplo, Q4 = 73 M).
- Entrada image-text-to-text: acepta imagenes y texto combinados en el mismo prompt.
- Funcionamiento en modo solo texto (con `num_images=0` y sin argumento de imagen).
- Comportamiento sin rechazo (abliterated): responde sin la negativa por defecto del modelo original.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Descripcion y etiquetado automatico de imagenes en local: el modelo puede procesar lotes de fotografias en un Mac con memoria unificada grande y generar descripciones detalladas sin enviar datos a la nube, util para catalogos de producto o archivos fotograficos.
- Identificacion fina de objetos y marcas: gracias a la torre de vision intacta, puede distinguir variantes concretas de vehiculos u objetos a partir de detalles parciales, aplicable a inventario o tasacion.
- OCR de escenas naturales: lectura de rotulos, carteles y texto en fotografias para digitalizacion de documentos fotografiados o extraccion de informacion de imagenes de campo.
- Extraccion de datos de graficos: interpretar graficos de barras o lineas procedentes de informes y devolver los valores numericos, util en analisis financiero o de mercado.
- Asistente conversacional sin restricciones para investigacion: en entornos de investigacion sobre seguridad y alineacion, permite estudiar el comportamiento de un modelo sin rechazo manteniendo la capacidad multimodal.
- Ejecucion de agentes locales en Apple Silicon: el modelo forma parte del ecosistema Claude Code Local, que expone una API compatible con Anthropic sobre MLX, de modo que puede usarse como motor de un agente que opera 100% en el dispositivo.
- Prototipado multimodal offline: para desarrolladores que necesitan un modelo vision-lenguaje sin dependencia de servicios externos, en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 60 GB en bf16, segun la model card; requiere una maquina Apple Silicon con memoria unificada grande (del orden de 64 GB o mas para dejar margen al sistema y al contexto).
- GPU: el modelo esta empaquetado para MLX, por lo que esta pensado para chips Apple (series M). No se documenta soporte para GPU NVIDIA en este repositorio.
- GPU de consumo: no cabe en GPUs de consumo con 8-24 GB de VRAM en bf16. En Apple Silicon, requiere configuraciones de gama alta con memoria unificada amplia.
- Despliegue: `mlx-vlm` (soporte nativo del modelo `muse_glimmer`, anadido en el PR #1838). El ecosistema Claude Code Local permite servirlo con una API compatible con Anthropic. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato/plataforma |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Abliterated-MM-bf16 | ~29,8 B | no disponible | Si (ViT 50 capas) | other | MLX (safetensors) |
| mlx-community/Muse-Glimmer-30B-bf16 (base) | ~29,8 B | no disponible | Si | segun modelo base | MLX (safetensors) |
| Modelos abliterated multimodales de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con alternativas de la misma categoria (modelos vision-lenguaje abliterated para MLX) no esta disponible en la informacion proporcionada; el propio autor lo describe como el primero de su clase en Apple MLX.

## Limitaciones y advertencias

- El modelo ha eliminado su comportamiento de rechazo; puede generar contenido danino o inapropiado y no incorpora salvaguardas. El autor lo libera para investigacion y uso en hardware propio bajo responsabilidad del usuario.
- Licencia "other": es necesario revisar y cumplir la licencia del modelo base de Meta, que puede imponer restricciones al uso comercial.
- Solo se publica en bf16 y para MLX; no hay cuantizaciones ligeras en este repositorio, lo que limita su despliegue a equipos con mucha memoria.
- Riesgo de alucinacion inherente a los modelos de lenguaje y vision-lenguaje; las descripciones de imagenes y las lecturas de graficos deben verificarse.
- Idiomas soportados no documentados; no se garantiza un rendimiento uniforme fuera del ingles.
- Longitud de contexto no disponible; no se puede planificar el uso con documentos o conversaciones largas sin verificacion previa.
- La abliteracion se aplica solo a los pesos de lenguaje; el comportamiento multimodal puede seguir mostrando sesgos del modelo base.
- El modelo base es una conversion de la comunidad (`mlx-community`), no un checkpoint oficial de Meta en MLX, lo que anade una capa de intermediacion.
- No se documentan resultados de benchmarks, por lo que no hay evidencia cuantitativa de rendimiento frente al modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Muse-Glimmer-30B-Abliterated-MM-bf16
- Modelo base: https://huggingface.co/mlx-community/Muse-Glimmer-30B-bf16
- Demo en YouTube: https://www.youtube.com/watch?v=5fs_FfkCaDA
- Repositorio Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- PR de soporte del modelo en mlx-vlm: https://github.com/Blaizzy/mlx-vlm/pull/1838
- GitHub Sponsors: https://github.com/sponsors/nicedreamzapp
