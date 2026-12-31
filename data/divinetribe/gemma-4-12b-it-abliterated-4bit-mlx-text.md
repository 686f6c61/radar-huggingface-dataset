# divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text

## Resumen

`divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text` es una compilacion MLX en cuantizacion de 4 bits del modelo Gemma 4 12B Instruction Tuned de Google, previamente sometido a un proceso de "abliteration" (eliminacion de direcciones de rechazo en los pesos) por el usuario OpenYourMind y despues adaptado para Apple Silicon por divinetribe. El modelo es solo de texto: se han eliminado las torres de vision y audio del checkpoint original `gemma4_unified` para que cargue directamente con `mlx_lm` sin necesidad de parchear la libreria.

Su relevancia practica es inmediata. En el momento de su publicacion, `mlx-lm` 0.31.3 (ultima version en PyPI) no soportaba el tipo de modelo `gemma4_unified` que Google usa para el 12B, lo que hacia fallar todas las builds MLX estandar con `ValueError: Model type gemma4_unified not supported`. Este repositorio resuelve el problema reetiquetando el modelo como `gemma4` y eliminando las torres multimodales, preservando los pesos cuantizados byte a byte.

El modelo esta pensado para ejecucion local en Macs con Apple Silicon (aproximadamente 7 GB de pesos en 4 bits, cabe comodamente en 24-32 GB de memoria unificada). La licencia es Gemma, lo que impone restricciones de uso comercial especificas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), torres multimodales eliminadas |
| Parametros totales | 12B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (formato MLX) |
| Idiomas soportados | Ingles (segun metadatos) |
| Licencia | Gemma |
| Formato de pesos | Safetensors (MLX), cuantizacion 4-bit |

## Arquitectura y entrenamiento

El modelo deriva de `google/gemma-4-12B-it`, un transformer decoder-only de 12 mil millones de parametros. El checkpoint original de Google para el 12B se distribuye con `model_type: gemma4_unified` e incluye torres de vision y audio (`vision_embedder`, `embed_vision`, `embed_audio`) junto con el modelo de lenguaje. Para esta build se han eliminado esas torres y se ha reetiquetado el tipo a `gemma4`, conservando unicamente los tensores `language_model.*`.

Sobre el checkpoint base se aplico primero una abliteration (proceso que identifica y elimina direcciones del espacio de activaciones asociadas al rechazo, reduciendo el comportamiento de censura del modelo) y despues una cuantizacion a 4 bits en formato MLX. La model card indica que los pesos abliterated de 4 bits se preservan byte a byte sin recuantizar. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si Gemma 4 12B IT uso RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de texto en ingles, con modo conversacional instruido (IT).
- Razonamiento y generacion de codigo (capacidades heredadas de Gemma 4 12B IT; sin datos especificos de benchmarks en la informacion disponible).
- Comportamiento menos restrictivo en temas sensibles gracias a la abliteration.
- Ejecucion local en Apple Silicon via `mlx-lm`, tanto en scripts Python como en servidor MLX.
- Integracion en el ecosistema Claude Code Local del autor como modelo de agente local (segun la model card).
- Capacidades multimodales (vision, audio): no disponibles; han sido eliminadas en esta build.
- Tool calling / function calling: no documentado en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac: cargar el modelo con `mlx_lm.load()` y servir conversaciones multi-turno sin conexion a internet, aprovechando la cuantizacion de 4 bits para reducir el uso de memoria.
- Generacion de codigo en local: usar el modelo como asistente de programacion en un flujo de desarrollo offline, especialmente en entornos con requisitos de privacidad.
- Prototipado de agentes locales: integrarlo en el servidor MLX del proyecto Claude Code Local para ejecutar tareas de agente en Apple Silicon sin salida a la nube.
- Investigacion sobre seguridad y alineacion: la version abliterated permite estudiar el comportamiento de modelos sin las capas de rechazo, como base para analisis de sesgos y robustez.
- Evaluacion de tecnicas de cuantizacion: comparar el rendimiento de Gemma 4 12B a 4 bits frente a las versiones bf16/8-bit de mlx-community en tareas de generacion de texto.
- Despliegue en MacBook como backend de API local: exponer el modelo mediante un servidor MLX compatible con la API de Anthropic para reemplazar llamadas a APIs externas en scripts personales.
- Pruebas de concepto de modelos text-only: al eliminar las torres multimodales, el checkpoint es mas ligero y sencillo de integrar en pipelines que solo procesan texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada: aproximadamente 7 GB para los pesos en 4 bits; la model card indica que funciona comodamente en un Mac Apple Silicon de 32 GB (24 GB es el minimo practico citado).
- GPU recomendadas: exclusivamente Apple Silicon (series M1, M2, M3, M4); no es compatible con GPUs NVIDIA o AMD mediante MLX.
- Cabe en GPU de consumo: si, en cualquier Mac con al menos 24 GB de memoria unificada.
- Opciones de despliegue: `mlx-lm` (`pip install mlx-lm`) y servidor MLX con variable `MLX_MODEL`. No compatible con vLLM, llama.cpp, Ollama ni TGI al estar en formato MLX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text | 12B (sin verificar) | No disponible | Gemma | Hugging Face, MLX, solo texto, abliterated |
| mlx-community/gemma-4-12B-it (builds 4bit/8bit/bf16) | 12B | No disponible | Gemma | Hugging Face, MLX; falla con mlx-lm 0.31.3 por `gemma4_unified` hasta que se publique el fix de #1349 |
| google/gemma-4-12B-it | 12B | No disponible | Gemma | Checkpoint oficial de Google; multimodal (texto+vision+audio) |
| divinetribe/gemma-4-31b-it-abliterated-4bit-mlx | 31B | No disponible | Gemma | Hugging Face, MLX; mayor capacidad pero mas memoria |

## Limitaciones y advertencias

- Solo ingles: la model card declara unicamente `language: en`; el rendimiento en castellano no esta garantizado.
- Solo texto: no conserva las capacidades de vision ni audio del checkpoint original de Google.
- La abliteration reduce los rechazos del modelo y puede aumentar la probabilidad de contenido sensible, incorrecto o peligroso; requiere supervision en produccion.
- Riesgo de alucinacion inherente a los modelos de 12B, agravado por la cuantizacion a 4 bits y por los ajustes de comportamiento.
- Licencia Gemma con restricciones de uso comercial y condiciones de redistribucion; hay que revisar los terminos completos antes de desplegar en producto.
- Dependencia de `mlx-lm`: incompatible con entornos CUDA, llama.cpp u Ollama. El modelo solo funciona en Apple Silicon.
- El arreglo upstream en mlx-lm (#1349) hara que las builds estandar de mlx-community carguen correctamente en futuras versiones de PyPI, reduciendo la ventaja tecnica de este repositorio a la abliteration.
- La titularidad del checkpoint base es de Google (Gemma) y de OpenYourMind (abliteration); divinetribe solo publica la adaptacion a MLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/gemma-4-12B-it-abliterated-4bit-mlx-text
- Modelo base (abliterated): https://huggingface.co/OpenYourMind/gemma-4-12B-it-abliterated-uncensored
- Modelo base original: https://huggingface.co/google/gemma-4-12B-it
- Version 31B abliterated MLX del mismo autor: https://huggingface.co/divinetribe/gemma-4-31b-it-abliterated-4bit-mlx
- Coleccion de modelos MLX abliterated: https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil GitHub del autor: https://github.com/nicedreamzapp
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Pull request de mlx-lm que corrige el soporte de gemma4_unified: https://github.com/ml-explore/mlx-lm/pull/1349
- Patrocinio del autor en GitHub: https://github.com/sponsors/nicedreamzapp
