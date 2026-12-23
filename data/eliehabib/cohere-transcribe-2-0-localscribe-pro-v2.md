# eliehabib/cohere-transcribe-2.0-localscribe-pro-v2

## Resumen

Local Scribe Pro (v2) es un paquete de pesos preempaquetado para reconocimiento automático del habla (ASR) en Apple Silicon, derivado del modelo base CohereLabs/cohere-transcribe-2.0 bajo licencia Apache 2.0. Lo publica el usuario eliehabib en Hugging Face con el identificador eliehabib/cohere-transcribe-2.0-localscribe-pro-v2, y está pensado para ejecutarse en local mediante Metal en la aplicación Local Scribe (localscribe.app).

El paquete no es un modelo entrenado desde cero: es un finetune/derivado del modelo de Cohere con cabezas de alineación temporal a nivel de palabra, empaquetado en un formato propietario de Local Scribe v2 (weights.bin, index.json, vocab.json y directorio align/). El repositorio ocupa 0,9 GB, de los cuales 864 MB corresponden al bundle.

Su relevancia radica en ofrecer una vía de despliegue on-device para transcripción con marcas de tiempo por palabra en hardware Apple, sin depender de servicios en la nube. La información pública disponible es muy limitada: no se detallan arquitectura, número de parámetros, idiomas ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de CohereLabs/cohere-transcribe-2.0) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (bundle en formato Local Scribe v2; tamaño 864 MB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle Local Scribe v2 on-device Metal (weights.bin, index.json, vocab.json, align/) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni del derivado. Se sabe únicamente que parte de CohereLabs/cohere-transcribe-2.0 (Apache 2.0) y que el paquete incorpora cabezas de temporización a nivel de palabra (word-level timing heads) dentro del directorio align/.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni de innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). El formato de despliegue es específico de Local Scribe v2 para Apple Silicon con Metal, lo que implica una integración cerrada con esa aplicación.

## Capacidades

- Reconocimiento automático del habla (ASR) en local sobre Apple Silicon mediante Metal.
- Alineación temporal a nivel de palabra, gracias a las cabezas de timing incluidas en el bundle (directorio align/).
- Ejecución on-device sin conexión a servicios externos, orientada a privacidad.
- Integración con la aplicación Local Scribe (localscribe.app).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible (no es un modelo de propósito general).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio adicional: no disponible.

## Casos de uso

- Transcripción local de reuniones en Mac: el bundle se ejecuta sobre Metal en Apple Silicon y produce texto con marcas de tiempo por palabra, útil para generar actas con referencias temporales sin enviar audio a la nube.
- Subtitulado de vídeo con sincronización por palabra: las cabezas de alineación permiten generar subtítulos SRT/VTT con tiempos precisos por término, adecuados para contenido grabado en local.
- Dictado por voz en aplicaciones de escritorio: integrado en Local Scribe, permite dictar texto en macOS con latencia baja al ejecutarse en el propio chip.
- Indexación y búsqueda de archivos de audio: la transcripción con timestamps facilita construir índices buscables de grabaciones (podcasts, entrevistas, notas de voz) en un equipo personal.
- Flujos de trabajo con requisitos de privacidad: al ser un bundle on-device, encaja en entornos donde el audio no puede salir del dispositivo (sanidad, legal, investigación con datos sensibles).
- Procesamiento por lotes de grabaciones en un Mac: el paquete de 864 MB permite transcribir colecciones de audio localmente sin coste por minuto de API, siempre que se use la aplicación Local Scribe compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible; el bundle pesa 864 MB, por lo que el requisito de memoria es acorde a ese tamaño más el overhead de inferencia, pero no se especifica.
- GPU recomendadas: Apple Silicon con soporte Metal (requisito explícito del bundle); no se indican modelos concretos de chip (M1, M2, M3, M4).
- Compatibilidad con GPU consumer NVIDIA/AMD: no disponible; el formato es específico de Metal.
- Opciones de despliegue: aplicación Local Scribe (localscribe.app) con el formato Local Scribe v2; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Despliegue | Notas |
|---|---|---|---|---|
| Local Scribe Pro v2 (este) | Derivado ASR de Cohere Transcribe 2.0 | Apache 2.0 | On-device Apple Silicon / Metal, formato Local Scribe v2 | Incluye cabezas de timing por palabra; 864 MB |
| CohereLabs/cohere-transcribe-2.0 | Modelo base ASR | Apache 2.0 | Según su model card (no disponible aquí) | Origen del finetune |
| Otras alternativas ASR open source | No disponible | No disponible | No disponible | No se proporcionan datos comparables en la información recibida |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Información muy escasa: no se documentan arquitectura, parámetros, idiomas ni contexto, lo que dificulta evaluar su idoneidad en producción.
- Formato propietario: el bundle Local Scribe v2 solo es utilizable con la aplicación Local Scribe; no hay pesos en safetensors ni GGUF para otros runners.
- Dependencia de plataforma: requiere Apple Silicon y Metal; no es desplegable en GPUs NVIDIA/AMD ni en servidores Linux estándar.
- Riesgo de alucinación en transcripción: como todo modelo ASR, puede generar texto incorrecto o inventado en audio ruidoso; no se han publicado métricas de WER.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingüe ni calidad por idioma.
- Sesgos: no documentados.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de la aplicación Local Scribe y del modelo base CohereLabs/cohere-transcribe-2.0.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni mantenimiento demostrado.

## Enlaces

- Hugging Face: https://huggingface.co/eliehabib/cohere-transcribe-2.0-localscribe-pro-v2
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Aplicación Local Scribe: https://localscribe.app
