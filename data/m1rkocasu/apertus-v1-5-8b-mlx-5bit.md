# m1rkocasu/Apertus-v1.5-8B-MLX-5bit

## Resumen

Apertus v1.5 8B MLX 5-bit es una conversión cuantizada a 5 bits en formato MLX del modelo multimodal Apertus 1.5 8B, desarrollado por la Swiss AI Initiative (EPFL, ETH Zúrich y CSCS). El modelo original es un transformer multimodal de 8,84 mil millones de parámetros que procesa texto, imagen y audio, y esta versión lo adapta para ejecutarse localmente en Apple Silicon mediante mlx-vlm y oMLX.

La conversión, realizada por el usuario m1rkocasu de forma independiente al lanzamiento oficial, mantiene el decodificador cuantizado a 5 bits mientras conserva las torres de visión y audio en float32. El resultado ocupa 6,39 GiB y permite inferencia multimodal en hardware de Apple con un contexto de hasta 32.768 tokens, deliberación habilitada por defecto y tool calling nativo del host.

Es relevante porque demuestra que un modelo multimodal multilingüe de casi 9B puede ejecutarse en un portátil o Mac de sobremesa con Apple Silicon, sin depender de la nube, manteniendo licencia Apache 2.0 y capacidades de razonamiento, visión y audio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador Apertus + torres de visión y audio), formato MLX |
| Parámetros totales | 8.837.630.960 (8,84B), incluyendo decodificador y ambas torres |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuración recomendada en oMLX) |
| Tipos de cuantización | 5-bit MLX (decodificador); torres de visión y audio en float32 |
| Idiomas soportados | multilingüe (idiomas concretos no disponibles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamaño 6,39 GiB |

## Arquitectura y entrenamiento

El modelo base Apertus 1.5 8B es un transformer multimodal con decodificador de lenguaje y dos torres adicionales, una de visión y otra de audio. Esta conversión MLX mantiene el decodificador cuantizado a 5 bits y deja las torres de visión y audio en float32 para preservar la calidad de las modalidades no textuales. La arquitectura `apertus1p5` reutiliza el decodificador de Apertus de mlx-lm y se registra en mlx-vlm mediante un script de instalación que añade un finder `.pth` sin modificar los ficheros del paquete.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo soporta deliberación (modo de razonamiento) mediante etiquetas think, habilitada por defecto en esta conversión y desactivada automáticamente cuando se pasan herramientas, siguiendo la recomendación del modelo original. También incorpora tool calling nativo y valores de muestreo recomendados de temperatura 0,8 y top_p 0,9.

## Capacidades

- Generación de texto y razonamiento con modo de deliberación (etiquetas think) activado por defecto.
- Procesamiento de imagen: pipeline image-text-to-text, descripción y respuesta a preguntas sobre imágenes.
- Procesamiento de audio: transcripción y comprensión de clips de audio.
- Tool calling y function calling nativo del host.
- Capacidades multilingües (idiomas concretos no especificados).
- Inferencia local en Apple Silicon mediante mlx-vlm y oMLX.
- API compatible con OpenAI, con streaming y separación de `reasoning_content` y `content`.
- Razonamiento multi-paso y uso en agentes, con deliberación desactivada automáticamente al invocar herramientas.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede responder preguntas sobre imágenes y transcribir audio sin conexión, aprovechando las torres de visión y audio en float32 y el contexto de 32.768 tokens.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con tool calling para consultar sistemas internos, con deliberación desactivable por petición para reducir latencia.
- Accesibilidad y transcripción: procesa clips de audio para generar transcripciones y resúmenes en local, útil en entornos con requisitos de privacidad.
- Análisis de documentos con imágenes: extrae información de capturas, formularios o gráficos combinando visión y razonamiento en un solo modelo.
- Agentes autónomos en Apple Silicon: integrado vía API compatible con OpenAI en oMLX, permite orquestar herramientas y razonamiento multi-paso con control del contexto máximo.
- Prototipado de investigación multilingüe: evalúa capacidades multilingües y multimodales en un portátil antes de escalar a infraestructura mayor, con licencia Apache 2.0 para uso comercial.
- Automatización de flujos de trabajo con imágenes y audio: pipelines que reciben una foto o un clip y devuelven texto estructurado mediante tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: 6,39 GiB de pesos en 5-bit; en Apple Silicon la memoria unificada debe cubrir pesos más KV cache y prefill.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; no está pensado para GPU NVIDIA/AMD.
- Cabe en consumer hardware de Apple: sí, en Mac con Apple Silicon y al menos ~8-16 GB de memoria unificada según contexto e imagen.
- Despliegue: mlx-vlm (CLI `mlx_vlm.generate`), oMLX, y requiere mlx-lm instalado (probado con mlx-vlm 0.8.5 y mlx-lm 0.32.2).
- Latencia y throughput: no disponibles.
- Nota: con imágenes grandes, el prefill puede alcanzar el límite de memoria de oMLX; se recomienda aumentar `iogpu.wired_limit_mb` o reducir el contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apertus v1.5 8B MLX 5-bit (este) | 8,84B | 32.768 tokens | texto, imagen, audio | Apache 2.0 | MLX, Apple Silicon |
| Apertus v1.5 8B (base) | 8,84B | no disponible | texto, imagen, audio | Apache 2.0 | safetensors, multihardware |
| Apertus v1.5 8B text MLX 5-bit | no disponible | no disponible | texto | Apache 2.0 | MLX, Apple Silicon |
| Alternativas de 8B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Conversión no oficial: realizada de forma independiente al lanzamiento de Apertus; no está validada por Swiss AI Initiative.
- Requiere un paso de instalación (`install.py`) para registrar la arquitectura `apertus1p5` en mlx-vlm; hay que repetirlo tras actualizar mlx-vlm u oMLX hasta que la arquitectura llegue upstream.
- Necesita mlx-lm instalado además de mlx-vlm; su ausencia provoca `ModuleNotFoundError`.
- LM Studio no carga todavía la arquitectura multimodal `apertus1p5`; para ese caso existe una build solo texto.
- La cuantización a 5 bits puede degradar ligeramente la calidad respecto al modelo base en tareas sensibles.
- Riesgo de alucinación no cuantificado en la información disponible; no hay benchmarks publicados.
- Idiomas concretos soportados no disponibles; la card solo indica "multilingual".
- Con imágenes grandes el prefill puede agotar la memoria y oMLX puede rechazar o limitar la petición.
- La deliberación está activada por defecto en esta build (a diferencia del upstream), lo que incrementa latencia y consumo de tokens si no se desactiva.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-MLX-5bit
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Build solo texto MLX 5-bit: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-text-MLX-5bit
- Informe técnico: https://arxiv.org/abs/2610.15542
- Swiss AI Initiative / Apertus: https://apertus-ai.org/
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- oMLX: https://github.com/jundot/omlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
