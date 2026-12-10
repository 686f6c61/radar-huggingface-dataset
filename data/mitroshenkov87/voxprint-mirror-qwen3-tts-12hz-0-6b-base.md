# Mitroshenkov87/voxprint-mirror-qwen3-tts-12hz-0.6b-base

## Resumen

voxprint-mirror-qwen3-tts-12hz-0.6b-base es un espejo de respaldo sin modificaciones del modelo Qwen/Qwen3-TTS-12Hz-0.6B-Base, publicado por el desarrollador Mitroshenkov87 para la aplicación Voxprint de clonación de voz y audiolibros. El repositorio no introduce cambios en los pesos: los ficheros son idénticos byte a byte al commit `5d83992436eae1d760afd27aff78a71d676296fc` del repositorio original; solo difiere la model card. Todos los derechos y la autoría del modelo pertenecen al equipo de Qwen (Alibaba).

El modelo subyacente es un sistema de texto a voz (TTS) de la familia Qwen3-TTS, entrenado sobre más de 5 millones de horas de audio en 10 idiomas. Esta variante concreta es el checkpoint Base de 0,6B, orientado a clonación de voz rápida a partir de un audio de referencia de unos 3 segundos. Emplea una arquitectura de modelo de lenguaje autorregresivo con múltiples codebooks discretos y el tokenizador propio Qwen3-TTS-Tokenizer-12Hz para la compresión acústica.

Su relevancia práctica radica en la latencia: el sistema declara una latencia de síntesis extremo a extremo de hasta 97 ms en modo streaming, lo que lo hace apto para interacción en tiempo real. El repositorio espejo existe únicamente como fuente de descarga alternativa ante fallos del original, no como un modelo distinto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje autorregresivo con multiples codebooks discretos (discrete multi-codebook LM) sobre tokenizador Qwen3-TTS-Tokenizer-12Hz |
| Parametros totales | 914.643.008 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 10 idiomas: chino, ingles, japones, coreano, aleman, frances, ruso, portugues, espanol e italiano, mas perfiles dialectales |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Qwen3-TTS se presenta como una arquitectura universal extremo a extremo basada en un modelo de lenguaje con múltiples codebooks discretos, que modela la señal de voz completa de forma autorregresiva. La compresión acústica y el modelado semántico de alta dimensionalidad recaen sobre el tokenizador propio Qwen3-TTS-Tokenizer-12Hz, que opera a una tasa de 12 Hz. El checkpoint Base está especializado en clonación de voz a partir de audio de referencia.

El entrenamiento se realizó sobre más de 5 millones de horas de audio repartidas en 10 idiomas. La model card no detalla la composición exacta del dataset, el número de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO. Tampoco se especifican innovaciones adicionales más allá del tokenizador propio, la arquitectura multi-codebook y la generación en streaming de baja latencia.

## Capacidades

- Síntesis de voz (texto a audio) en 10 idiomas: chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano.
- Clonación de voz rápida a partir de un audio de referencia de aproximadamente 3 segundos, con transcripción de referencia opcional.
- Control de la generación mediante instrucciones en lenguaje natural, con ajuste de atributos acústicos multidimensionales.
- Generación en streaming con latencia extremo a extremo declarada de hasta 97 ms.
- Perfiles de voz dialectales además de los 10 idiomas principales.
- Manejo de texto de entrada complejo, incluidos símbolos matemáticos, signos de puntuación y emoticonos, según el ejemplo de la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo es específico de TTS).
- Capacidades de visión o audio de entrada más allá de la referencia de clonación: no disponible.

## Casos de uso

- Audiolibros y narración automatizada: el modelo puede sintetizar texto largo con una voz clonada a partir de una muestra corta del narrador, lo que permite mantener consistencia de timbre en toda la obra; es el caso de uso declarado de la aplicación Voxprint.
- Clonación de voz para doblaje y localización: con 10 idiomas soportados, se puede reutilizar la identidad vocal de un hablante en versiones en español, inglés, francés u otros idiomas a partir de la misma referencia de audio.
- Asistentes de voz en tiempo real: la latencia de hasta 97 ms en streaming lo hace adecuado para pipelines conversacionales donde la respuesta hablada debe empezar antes de completar la generación.
- Sistemas de accesibilidad: conversión de texto a voz personalizada para usuarios que necesitan una voz propia o familiar, clonada desde una grabación breve.
- Generación de contenido para vídeo y pódcast: producción de locuciones con control por instrucciones en lenguaje natural para ajustar tono, emoción o estilo sin reentrenar el modelo.
- Pruebas de integración y entornos sin acceso al repositorio original: al ser un espejo byte a byte, sirve como fuente de descarga de respaldo en CI/CD o en despliegues con dependencias fijadas por SHA-256.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 914.643.008 parámetros en bfloat16, los pesos ocupan aproximadamente 1,8 GB, a los que hay que sumar el overhead del runtime y del tokenizador de audio.
- GPU recomendadas: la model card solo muestra un ejemplo con `device_map="cuda:0"` y `flash_attention_2`; no se especifican modelos de GPU concretos.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos, pero no hay confirmación oficial en la información disponible.
- Opciones de despliegue: paquete oficial `qwen-tts` (`Qwen3TTSModel.from_pretrained`), con `flash-attn` opcional para rendimiento optimizado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia extremo a extremo declarada de hasta 97 ms en streaming; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Clonacion de voz | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-Base (este espejo) | 914.643.008 | 10 | Si, ~3 s de referencia | Apache-2.0 | Latencia declarada de 97 ms en streaming |
| Qwen3-TTS (otros checkpoints de la familia) | no disponible | 10 | Si | no disponible | La model card menciona una familia de modelos; no se detallan tamanos alternativos |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos TTS en la informacion disponible |

## Limitaciones y advertencias

- El repositorio es un espejo no oficial: no está afiliado a los autores del modelo y no debe citarse como fuente primaria; conviene referenciar el repositorio original de Qwen.
- La model card no documenta sesgos conocidos, tasas de alucinación ni limitaciones específicas de idioma o contexto.
- La clonación de voz plantea riesgos de suplantación de identidad y uso no consentido; la licencia Apache-2.0 no exime de cumplir la normativa aplicable sobre datos biométricos y derechos de imagen.
- No se especifican límites de longitud de contexto ni de duración del audio de referencia más allá de los ~3 segundos indicados para la clonación.
- El ejemplo de la model card usa una URL de audio alojada en un bucket de Alibaba; en producción conviene alojar las referencias localmente.
- No hay datos publicados de benchmarks, cuantizaciones soportadas ni requisitos mínimos de hardware, lo que dificulta dimensionar despliegues sin pruebas propias.
- La licencia Apache-2.0 permite uso comercial, pero la atribución y el cumplimiento de la licencia del modelo original recaen sobre el usuario.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/Mitroshenkov87/voxprint-mirror-qwen3-tts-12hz-0.6b-base
- Repositorio original: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Informe técnico (arXiv): https://huggingface.co/papers/2601.15621
- Repositorio GitHub: https://github.com/QwenLM/Qwen3-TTS
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Qwen/Qwen3-TTS
- Aplicación Voxprint: https://github.com/Mitroshenkov87/voxprint
