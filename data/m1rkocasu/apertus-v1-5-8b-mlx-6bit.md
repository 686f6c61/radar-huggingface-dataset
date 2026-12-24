# m1rkocasu/Apertus-v1.5-8B-MLX-6bit

## Resumen

Apertus v1.5 8B MLX 6-bit es una conversión cuantizada a 6 bits en formato MLX del modelo multimodal Apertus 1.5 8B, desarrollado por la Swiss AI Initiative (EPFL, ETH Zurich y CSCS). La conversión la firma el usuario independiente m1rkocasu y está listada en la guía oficial de MLX de Apertus. El modelo conserva el decodificador cuantizado y mantiene las torres de visión y audio en float32, de modo que cubre texto, imagen y audio en un único paquete de 7,39 GiB (14,9 GB de repositorio).

El problema que resuelve es ejecutar un modelo multimodal y multilingüe de 8,8 millones de parámetros (8.837.630.960 según la model card) de forma local en Apple Silicon, sin depender de la nube, mediante `mlx-vlm` u oMLX. Incorpora deliberación (etiquetas think) activada por defecto y tool calling nativo del host, con decodificación compatible con la API OpenAI.

Su relevancia actual radica en que es una de las pocas alternativas abiertas con licencia Apache 2.0 que combinan visión, audio y razonamiento en un tamaño manejable para un Mac con memoria unificada, y en que el ecosistema MLX ya lo reconoce como arquitectura `apertus1p5` tras un paso de instalación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador Apertus reutilizado de mlx-lm, con torres de visión y audio en float32) |
| Parametros totales | 8.837.630.960 (recuento sin verificar según la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (valor configurado en oMLX; no confirmado como máximo oficial) |
| Tipos de cuantizacion | 6 bits (decodificador cuantizado; torres de visión y audio en float32) |
| Idiomas soportados | Multilingüe (lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (7,39 GiB; repositorio de 14,9 GB) |

## Arquitectura y entrenamiento

Se trata de una conversión de cuantización, no de un entrenamiento nuevo: el modelo base es `swiss-ai/Apertus-v1.5-8B`. La arquitectura `apertus1p5` reutiliza el decodificador Apertus de `mlx-lm` y añade dos torres multimodales (visión y audio) que se mantienen en float32 para preservar la calidad de las modalidades no textuales. El decodificador se ha cuantizado a 6 bits con MLX.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La model card indica que esta conversión comunitaria está incluida en la guía oficial de MLX de Apertus y que el pipeline declarado es `image-text-to-text`. El modelo base está asociado al paper arXiv 2610.15542.

Una particularidad técnica de este build es que la plantilla de chat (`chat_template.jinja`) activa la deliberación por defecto, a diferencia del valor por defecto del modelo original (`off`), y la desactiva automáticamente cuando se pasan herramientas, siguiendo la recomendación del proyecto original. Los valores de muestreo recomendados son `temperature` 0,8 y `top_p` 0,9.

## Capacidades

- Generación de texto conversacional y razonamiento con modo de deliberación (etiquetas think) activado por defecto.
- Comprensión de imágenes (pipeline `image-text-to-text`) mediante la torre de visión en float32.
- Procesamiento de audio, incluida la transcripción de clips mediante la torre de audio en float32.
- Soporte de tool calling / function calling nativo del host.
- Razonamiento multietapa y uso como agente, con la deliberación desactivada automáticamente cuando se pasan herramientas.
- Capacidades multilingües (el modelo base de la Swiss AI Initiative está orientado a multilingüismo; lista de idiomas no disponible).
- Compatibilidad con la API OpenAI-compatible (incluido streaming), con la salida de deliberación separada en `reasoning_content` frente a `content`.

## Casos de uso

- Asistente local en Mac para desarrolladores: el modelo puede ejecutarse enteramente en Apple Silicon con `mlx-vlm` u oMLX, manteniendo la privacidad de datos sensibles al no enviar información a la nube.
- Descripción y análisis de imágenes: con la torre de visión, permite generar descripciones, extraer información de capturas o analizar fotografías desde la línea de comandos con `mlx_vlm.generate --image`.
- Transcripción de audio local: la torre de audio permite transcribir clips con `mlx_vlm.generate --audio` sin servicios externos de speech-to-text.
- Agentes con tool calling: el modelo puede encadenar llamadas a herramientas del host; la plantilla desactiva la deliberación automáticamente en ese contexto, lo que reduce latencia en flujos multi-paso.
- Prototipado de aplicaciones con API OpenAI-compatible: oMLX expone el modelo con streaming y separación de razonamiento, lo que facilita migrar código existente de OpenAI sin cambios de cliente.
- Asistencia multilingüe en entornos locales: el carácter multilingüe del modelo base lo hace adecuado para traducción, resumen o atención en varios idiomas, siempre que las lenguas concretas se validen.
- Razonamiento con modo de deliberación para tareas complejas: la etiqueta think separada permite inspeccionar el razonamiento del modelo en aplicaciones de depuración o evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el peso del modelo ocupa 7,39 GiB (repositorio de 14,9 GB), por lo que se recomienda un Mac con al menos 16 GB de memoria unificada para inferencia con margen.
- GPU recomendadas: exclusivamente Apple Silicon (M-series); no está diseñado para GPUs NVIDIA o AMD.
- Cabe en consumer GPU: sí, en Mac con Apple Silicon con memoria unificada suficiente (16 GB o más).
- Opciones de despliegue: `mlx-vlm` (0.8.5 probado) con `mlx-lm` (0.32.2 probado) para texto, imagen y audio; oMLX para imagen y texto vía API OpenAI-compatible. LM Studio no carga aún la arquitectura multimodal `apertus1p5`; existe un build text-only separado para LM Studio (`m1rkocasu/Apertus-v1.5-8B-text-MLX-6bit`, 6,54 GB).
- Latencia y throughput: no disponible. Se advierte que con imágenes grandes el prefill puede empujar la memoria al límite de oMLX, que puede estrangular o rechazar la petición; en ese caso hay que elevar `iogpu.wired_limit_mb`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apertus v1.5 8B MLX 6-bit (este) | 8,84 B | 32.768 (configurado) | Texto, imagen, audio | Apache 2.0 | MLX, Apple Silicon |
| `swiss-ai/Apertus-v1.5-8B` (base) | 8,84 B | no disponible | Texto, imagen, audio | Apache 2.0 | Pesos originales |
| `m1rkocasu/Apertus-v1.5-8B-text-MLX-6bit` | no disponible (mismo decodificador sin torres) | no disponible | Texto | Apache 2.0 | MLX, LM Studio |
| Otros modelos de 8 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa validada por la información disponible es frente al modelo base y al build text-only del mismo autor; no se dispone de datos de benchmarks ni de otros modelos comparables de la Swiss AI Initiative en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros (8.837.630.960) figura como sin verificar en la información de Hugging Face, por lo que no debe usarse para inferir tamaño de pesos ni VRAM.
- Es una conversión comunitaria independiente, no oficial de la Swiss AI Initiative; los resultados pueden diferir del modelo base.
- Requiere un paso de instalación (`python install.py`) para registrar la arquitectura `apertus1p5` en `mlx-vlm`; hay que repetirlo tras actualizar `mlx-vlm` u oMLX hasta que la arquitectura se integre upstream.
- `pip install mlx-vlm` no instala `mlx-lm` automáticamente; si falta, se produce `ModuleNotFoundError: No module named 'mlx_lm'`.
- LM Studio no carga la arquitectura multimodal `apertus1p5`; para LM Studio hay que usar el build text-only.
- La deliberación está activada por defecto en este build; para desactivarla hay que pasar `chat_template_kwargs: {"enable_thinking": false}` o configurarlo en oMLX. Esto incrementa la latencia si el caso de uso no requiere razonamiento explícito.
- Con imágenes de gran tamaño el prefill puede alcanzar el límite de memoria de oMLX y provocar estrangulamiento o rechazo; se recomienda ajustar `iogpu.wired_limit_mb`.
- No se dispone de la lista de idiomas soportados ni de datos de sesgos o alucinación en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base y del paper asociado para detalles de atribución.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-MLX-6bit
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Build text-only MLX 6-bit: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-text-MLX-6bit
- Sitio de la Swiss AI Initiative / Apertus: https://apertus-ai.org/
- Guía oficial MLX de Apertus: https://apertus-ai.org/docs/guides/mlx/
- Paper: https://arxiv.org/abs/2610.15542
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- oMLX: https://github.com/jundot/omlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
