# giangndm/MOSS-TTS-Nano-100M

## Resumen

MOSS-TTS-Nano-100M es un modelo de síntesis de voz (text-to-speech) compacto desarrollado originalmente por OpenMOSS-Team. Esta ficha corresponde a la conversión a BF16 en formato `safetensors` publicada por el usuario giangndm, que transforma los pesos originales en FP32 (`pytorch_model.bin`) a un checkpoint más ligero y compatible con el ecosistema `safetensors`.

El modelo resuelve la generación de audio hablado a partir de texto en 21 idiomas, con un tamaño reducido que lo hace adecuado para despliegues con recursos limitados. Su relevancia radica en que ofrece una alternativa ligera (142,5 millones de parámetros) para pipelines de TTS multilingüe sin necesidad de GPU de gran capacidad.

La conversión mantiene la arquitectura y el comportamiento del modelo base, pero simplifica el repositorio a los artefactos mínimos necesarios (`config.json`, `model.safetensors`, tokenizador y ficheros de configuración), eliminando los ficheros `.bin` heredados y el código Python auxiliar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `moss_tts_nano`, `custom_code`) |
| Parametros totales | 142.477.056 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); no se documentan otras cuantizaciones |
| Idiomas soportados | 21: zh, en, de, es, fr, ja, it, he, ko, ru, fa, ar, pl, pt, cs, da, sv, hu, el, tr |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 194 tensores, `nan_inf = 0`) |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura interna del modelo. Los metadatos indican que se trata de un modelo de la familia `moss_tts_nano` con `custom_code`, lo que sugiere que requiere código personalizado para su carga. El checkpoint contiene 194 tensores en BF16 y mantiene pesos atados (tied weights) que fueron clonados en tensores contiguos independientes para garantizar compatibilidad estricta con `safetensors`: `transformer.wte.weight` con `text_lm_head.weight`, y `audio_embeddings.{0..15}.weight` con `audio_lm_heads.{0..15}.weight`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en 21 idiomas.
- Soporte multilingüe amplio: chino, inglés, alemán, español, francés, japonés, italiano, hebreo, coreano, ruso, persa, árabe, polaco, portugués, checo, danés, sueco, húngaro, griego, turco y tailandés.
- Generación de audio hablado con pesos en BF16 para reducir huella de memoria.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- No se documentan capacidades de visión, audio de entrada ni otras modalidades distintas de la salida de voz.

## Casos de uso

- Narración de contenidos en múltiples idiomas: el modelo puede convertir artículos, blogs o guiones en audio hablado en cualquiera de los 21 idiomas soportados, útil para medios digitales y accesibilidad.
- Asistentes de voz para atención al cliente: integrado en un pipeline de diálogo, permite generar respuestas habladas en el idioma del usuario con un modelo de solo 142,5 M de parámetros, desplegable en infraestructura modesta.
- Lectura de notificaciones y alertas en aplicaciones: su tamaño reducido permite ejecutarlo en entornos con recursos limitados para locuciones cortas y frecuentes.
- Generación de audiolibros y podcasts automatizados: la cobertura de 21 idiomas facilita la localización de contenido sin modelos separados por idioma.
- Sistemas de accesibilidad para personas con discapacidad visual: convierte texto de interfaces, documentos o correos en voz en tiempo real.
- Prototipado de interfaces conversacionales: al ser un checkpoint ligero en BF16, es adecuado para experimentación rápida en entornos de desarrollo con GPU consumer.
- Localización de contenidos educativos: permite generar locuciones en varios idiomas a partir de un mismo texto fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB solo para los pesos en BF16 (142,5 M de parámetros); el consumo real depende del código personalizado y de los buffers de audio, no documentados.
- GPU recomendadas: no se especifican; por tamaño, el modelo cabe en GPUs consumer como RTX 3060, RTX 4060 o superiores, así como en A100, H100 y L4 para despliegues en servidor.
- Cabe en GPU consumer: sí, con margen amplio gracias a su tamaño reducido.
- Opciones de despliegue: no se documentan explícitamente; el uso de `custom_code` implica que se requiere el código del modelo base (OpenMOSS-Team/MOSS-TTS-Nano-100M) para cargarlo. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| giangndm/MOSS-TTS-Nano-100M | 142,5 M | No disponible | Apache 2.0 | Hugging Face |
| OpenMOSS-Team/MOSS-TTS-Nano-100M (base) | No disponible | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La model card de esta conversión no documenta sesgos conocidos ni riesgos de alucinación específicos; al ser un modelo TTS, el riesgo principal es la pronunciación incorrecta o la prosodia deficiente en textos complejos.
- El modelo requiere `custom_code`, por lo que no puede cargarse con librerías estándar sin el código del modelo base; es necesario consultar el repositorio de OpenMOSS-Team/MOSS-TTS-Nano-100M.
- No se documentan limitaciones de longitud de contexto ni de idioma más allá de los 21 idiomas listados.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del código personalizado asociado.
- Al tratarse de una conversión de pesos (no de un modelo entrenado desde cero), el rendimiento debería ser equivalente al del modelo base, aunque no se han publicado verificaciones comparativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria.

## Enlaces

- Hugging Face (conversión): https://huggingface.co/giangndm/MOSS-TTS-Nano-100M
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Nano-100M
