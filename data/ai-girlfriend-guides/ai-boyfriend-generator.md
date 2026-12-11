# ai-girlfriend-guides/ai-boyfriend-generator

## Resumen

El repositorio `ai-girlfriend-guides/ai-boyfriend-generator` no contiene un modelo de inteligencia artificial. Se trata de una model card publicada en Hugging Face que funciona como página de afiliación y comparativa de cuatro servicios comerciales de generación de imágenes y chat con personajes masculinos (ourdream.ai, DreamBF, Lovescape y Promptchan). El autor, bajo el alias `ai-girlfriend-guides`, utiliza el espacio de Hugging Face como plataforma de marketing, no como repositorio de pesos o artefactos de un modelo entrenado.

No existe información sobre arquitectura, parámetros, contexto, dataset de entrenamiento ni licencia de un modelo subyacente. Los tags declarados (guide, comparison, ai-boyfriend-generator, en, region:us) confirman que el contenido es una guía en inglés orientada a público adulto (18+), con enlaces de afiliado y sin ningún fichero de pesos asociado. El repositorio registra 0 descargas y 0 likes desde su creación el 11 de diciembre de 2026.

Por tanto, esta ficha documenta el artefacto tal y como aparece publicado, señalando explícitamente qué datos no están disponibles, y advierte de que no debe confundirse con un modelo desplegable. Cualquier evaluación técnica de capacidades, benchmarks o requisitos de hardware carece de sentido en este caso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es una model card de guía/afiliación) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (según tag y contenido de la card) |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se publican pesos ni artefactos) |

## Arquitectura y entrenamiento

No hay arquitectura que describir. El repositorio no contiene código de inferencia, ficheros de configuración (`config.json`), tokenizador, pesos en safetensors o GGUF, ni scripts de entrenamiento. El contenido es un documento Markdown con texto promocional, una tabla comparativa de cuatro herramientas de terceros y enlaces de afiliado redirigidos a través de un dominio de tracking (`t.vlmai-5.com`).

Tampoco existe información sobre datos de entrenamiento, número de tokens, composición del dataset, RLHF, DPO ni ninguna innovación técnica. Los servicios mencionados en la card (ourdream.ai, DreamBF, Lovescape, Promptchan) son productos comerciales cerrados cuyos modelos subyacentes no se documentan en este repositorio.

## Capacidades

- El artefacto no expone ninguna capacidad de generación de texto, razonamiento, código, matemáticas, visión o audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües más allá del texto en inglés de la propia card.
- La card describe, a nivel de marketing, capacidades de terceros: generación de imágenes de personajes masculinos (ourdream.ai), construcción de personaje con chat y mensajes de voz (DreamBF), flujo chat-imagen-vídeo (Lovescape) y control por prompt (Promptchan). Estas capacidades pertenecen a esos servicios, no a este repositorio.

## Casos de uso

- Consulta de comparativa de herramientas: un lector puede usar la card como listado de cuatro servicios comerciales de generación de personajes masculinos, con sus planes gratuitos y de pago.
- Referencia de precios y límites gratuitos: la tabla recoge datos como 10 imágenes gratis sin tarjeta (ourdream.ai), 10 mensajes diarios escalables hasta 50 (DreamBF) o un plan de 0 USD con Gems iniciales (Promptchan).
- Auditoría de prácticas de afiliación en Hugging Face: el repositorio sirve como caso de estudio de contenido promocional alojado en el Hub, útil para moderación o investigación sobre spam.
- Documentación de enlaces de tracking: permite analizar la estructura de redirección (`aff_sub`, `aff_sub2`, `aff_sub3`, `aff_sub5`) empleada por el autor.
- Advertencia para usuarios que buscan un modelo: sirve para identificar que este ID no corresponde a un modelo desplegable y evitar descargas inútiles.
- Base para reportar contenido: un usuario puede usar la ficha para justificar un reporte al Hub por contenido 18+ con fines de afiliación sin artefacto técnico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos ni modelo que ejecutar.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplica.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Repositorio | Tipo de contenido | Pesos publicados | Licencia | Descargas |
|---|---|---|---|---|
| ai-girlfriend-guides/ai-boyfriend-generator | Guía de afiliación 18+ | No | no disponible | 0 |
| Modelos de chat open source (p. ej. familias Llama, Mistral, Qwen) | Modelo desplegable con pesos | Sí (safetensors/GGUF) | Variable (Apache 2.0, Llama, etc.) | Miles o millones |
| Modelos de difusión para imágenes (p. ej. Stable Diffusion, FLUX) | Modelo de generación de imágenes | Sí | Variable | Miles o millones |

No se identifica un modelo comparable de la misma categoría porque este repositorio no es un modelo. La comparación con familias de LLM o de difusión se incluye únicamente para contrastar el tipo de artefacto.

## Limitaciones y advertencias

- No es un modelo de IA: no contiene pesos, código ni configuración; no puede descargarse ni ejecutarse.
- Contenido para adultos (18+) según la propia card; puede no ser apto para todos los públicos.
- Uso intensivo de enlaces de afiliado con redirección a dominio de tracking externo; el autor declara comisión por compra.
- Idiomas: solo inglés; no hay material en castellano.
- Licencia no declarada: no se especifican términos de uso, reproducción o uso comercial del texto.
- Riesgo de confusión: el ID y los tags pueden llevar a un usuario a pensar que existe un modelo descargable, cuando no es así.
- Fecha de creación y actualización (diciembre de 2026) posterior a la fecha actual de referencia; conviene verificar la vigencia de los servicios enlazados.
- Prácticas de SEO y afiliación: contenido con posible incumplimiento de las políticas del Hub sobre spam o promoción comercial; susceptible de retirada.
- No hay garantía de exactitud en los datos de terceros (precios, límites gratuitos, disponibilidad de vídeo) que aparecen en la tabla comparativa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ai-girlfriend-guides/ai-boyfriend-generator
- ourdream.ai (enlace de afiliado presente en la card): https://t.vlmai-5.com/422296/7709
- DreamBF (enlace de afiliado presente en la card): https://t.vlmai-5.com/422296/6559
- Lovescape (enlace de afiliado presente en la card): https://t.vlmai-5.com/422296/7886
- Promptchan (enlace de afiliado presente en la card): https://t.vlmai-5.com/422296/10338/0
- Página hub del autor: https://nsfw-ai-chat-bot.pages.dev/
