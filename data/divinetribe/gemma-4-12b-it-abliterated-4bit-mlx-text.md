# divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text

## Resumen

`divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text` es una cuantizacion de 4 bits en formato MLX del modelo Gemma 4 12B IT en su variante "abliterated" (sin censura), publicada por el usuario divinetribe. El modelo deriva de `OpenYourMind/gemma-4-12B-it-abliterated-uncensored`, que a su vez parte de `google/gemma-4-12B-it`. Su proposito principal es ofrecer una version de Gemma 4 12B que cargue directamente con la version actual de `mlx-lm` en PyPI, algo que no ocurre con los builds estandar de 12B porque Google distribuye este checkpoint con `model_type: gemma4_unified` (texto, vision y audio) y `mlx-lm` 0.31.3 no incluye loader para ese tipo.

La solucion tecnica consiste en eliminar las torres multimodales (`vision_embedder`, `embed_vision`, `embed_audio`, etc.) y reetiquetar el modelo como `gemma4`, conservando intactos los pesos abliterated cuantizados a 4 bits. El resultado es un modelo solo-texto de aproximadamente 7 GB de pesos que se ejecuta comodamente en Macs Apple Silicon de 24 a 32 GB de memoria unificada. La relevancia actual radica en que permite inferencia local sin censura en hardware de consumo Apple, sin necesidad de parches ni de esperar a que el PR #1349 de mlx-lm llegue a PyPI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, torre de lenguaje; torres de vision y audio eliminadas) |
| Parametros totales | 12B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma |
| Formato de pesos | safetensors (MLX, libreria mlx-lm) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 12B IT de Google, un transformer denso de 12B parametros. La modificacion de divinetribe consiste en retirar las torres multimodales del checkpoint original (`gemma4_unified`) y reetiquetar el tipo de modelo como `gemma4` para que `mlx_lm` lo cargue con su loader estandar. Los pesos cuantizados a 4 bits del modelo abliterated se conservan byte a byte, sin recuantizacion.

La "abliteration" es una tecnica de edicion de pesos que elimina la direccion de rechazo aprendida durante el ajuste de instrucciones, produciendo un modelo que responde a solicitudes que el modelo original rechazaria. El proceso de entrenamiento subyacente (datos, tokens, RLHF/DPO) corresponde al modelo base `google/gemma-4-12B-it`, pero no se detalla en la informacion disponible. Tampoco se documenta la metodologia exacta de abliteration aplicada por `OpenYourMind`.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y generacion de codigo (heredados de Gemma 4 12B IT).
- Modo "uncensored": responde a solicitudes que el modelo original rechazaria, gracias a la abliteration.
- Solo texto: no soporta vision ni audio, ya que las torres multimodales fueron eliminadas.
- No se documenta soporte de tool calling, function calling ni capacidades de agente en la informacion disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- Capacidades multilingues: limitadas a ingles segun los metadatos del modelo.

## Casos de uso

- Inferencia local en Mac: ejecutar un modelo de 12B en un MacBook con 24-32 GB de memoria unificada usando `mlx_lm`, sin necesidad de GPU dedicada ni de parches al loader.
- Asistente de codigo offline: integrar el modelo en un servidor MLX local para autocompletado y generacion de codigo en entornos sin conexion, aprovechando la ventana de contexto de Gemma 4.
- Claude Code Local: el autor lo incluye como uno de los modelos candidatos en su proyecto `claude-code-local`, que ejecuta Claude Code en local via un servidor MLX compatible con la API de Anthropic.
- Experimentacion con modelos sin censura: investigacion sobre comportamiento de modelos abliterated y evaluacion de sesgos en entornos controlados.
- Prototipado de chatbots conversacionales en ingles: para pruebas rapidas de dialogos multi-turno en local sin costes de API.
- Evaluacion de agentes locales: el autor mantiene un leaderboard (Agent-12) donde este modelo compite en tareas de agente evaluadas por el sistema de archivos.
- Educacion y demos de IA local: mostrar cuantizacion 4-bit y ejecucion en Apple Silicon en talleres o cursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 7 GB de pesos en 4 bits; el autor indica que funciona comodamente en Macs Apple Silicon de 24-32 GB (recomienda 32 GB para margen).
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada de 24 GB o superior. No es compatible con CUDA ni con GPUs NVIDIA en este formato.
- Cabe en GPU de consumo: si, en Macs con 24 GB o mas de memoria unificada (MacBook Pro, Mac Studio, Mac mini M4 Pro).
- Opciones de despliegue: `mlx-lm` (libreria principal), servidor MLX con `MLX_MODEL=divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text`, y el proyecto `claude-code-local` del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text` | 12B | no disponible | MLX 4-bit | Gemma | Solo texto, abliterated, carga en mlx-lm sin parches |
| `divinetribe/gemma-4-12B-it-abliterated-4bit-mlx` | 12B | no disponible | MLX 4-bit | Gemma | Version multimodal completa del mismo autor |
| `divinetribe/gemma-4-31b-it-abliterated-4bit-mlx` | 31B | no disponible | MLX 4-bit | Gemma | Mismo autor, mayor tamano, carga en mlx-lm |
| Builds `mlx-community` de Gemma 4 12B | 12B | no disponible | MLX 4/8-bit/bf16 | Gemma | Fallan en mlx-lm 0.31.3 por `gemma4_unified` no soportado |

## Limitaciones y advertencias

- Solo ingles: el modelo no esta entrenado ni evaluado para castellano u otros idiomas.
- Solo texto: las torres de vision y audio han sido eliminadas; no procesa imagenes ni audio.
- Abliteration: la eliminacion de la direccion de rechazo puede aumentar la probabilidad de generar contenido danino o inapropiado; no se han publicado evaluaciones de seguridad.
- Riesgo de alucinacion: inherente a los modelos de 12B, no cuantificado en la informacion disponible.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia Gemma de Google, que incluye restricciones de uso aceptable; es necesario revisar los terminos antes de desplegar en produccion.
- Cuantizacion 4-bit: puede degradar la calidad respecto al modelo en bf16; no se han publicado comparativas de rendimiento.
- Dependencia de `mlx-lm`: el modelo esta disenado para Apple Silicon; no es portable a CUDA ni a otros formatos sin reconversion.
- El PR #1349 de mlx-lm (que remapea `gemma4_unified` a `gemma4`) no habia llegado a PyPI en la fecha de la informacion; cuando lo haga, la ventaja de este repo se reduce a la abliteration.
- Contexto maximo no documentado: no se puede planificar el uso en tareas que requieran ventanas largas sin verificar el limite real.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text
- Modelo base (abliterated): https://huggingface.co/OpenYourMind/gemma-4-12B-it-abliterated-uncensored
- Modelo base original: https://huggingface.co/google/gemma-4-12B-it
- Version multimodal del mismo autor: https://huggingface.co/divinetribe/gemma-4-12B-it-abliterated-4bit-mlx
- Version 31B del mismo autor: https://huggingface.co/divinetribe/gemma-4-31b-it-abliterated-4bit-mlx
- Coleccion "Abliterated MLX for Apple Silicon": https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Repositorio GitHub del autor: https://github.com/nicedreamzapp
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- PR #1349 de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/1349
- Perfil Hugging Face del autor: https://huggingface.co/divinetribe
