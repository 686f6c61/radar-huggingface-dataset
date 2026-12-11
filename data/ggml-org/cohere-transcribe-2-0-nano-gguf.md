# ggml-org/cohere-transcribe-2.0-nano-GGUF

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automático de voz (ASR) desarrollado por Cohere Labs, publicado originalmente en formato nativo y convertido aquí a GGUF por el equipo de ggml-org para su uso con llama.cpp. Se trata de un modelo encoder-decoder de aproximadamente 450 millones de parámetros (83,9 millones en los pesos safetensors del repositorio base) orientado a la transcripción de audio en 14 idiomas, con soporte para dos modos de salida: transcripción literal (verbatim) y transcripción limpia (clean).

La relevancia de esta ficha radica en su formato de distribución: al estar cuantizado en GGUF, el modelo puede ejecutarse en hardware de consumo mediante llama.cpp y llama-server, exponiendo un endpoint compatible con la API `/v1/audio/transcriptions`. Esto lo convierte en una alternativa ligera y desplegable localmente frente a soluciones ASR propietarias en la nube, con licencia Apache 2.0 que permite uso comercial.

Es importante señalar que la conversión no incluye las cabeceras de alineación ni CTC, por lo que no se soportan timestamps a nivel de palabra ni alineación forzada. Además, requiere una compilación de llama.cpp que incorpore el PR 34034, lo que limita su uso a versiones recientes del runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (transformer) para reconocimiento automatico de voz |
| Parametros totales | 83.901.440 (pesos safetensors del modelo base); la model card indica 450M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado (variantes concretas no disponibles) |
| Idiomas soportados | 14 idiomas (lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere fichero mmproj del mismo repositorio) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder orientada a la transcripción de audio a texto. El encoder procesa las representaciones acústicas y el decoder genera la secuencia de tokens de texto, condicionada opcionalmente por el idioma seleccionado. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos no están disponibles en la información proporcionada.

La innovación práctica más destacable no reside en la arquitectura sino en el pipeline de conversión: el modelo se ha convertido automáticamente a GGUF mediante la herramienta ggml-org/convert, y se ejecuta con el fichero mmproj del repositorio, lo que habilita inferencia local con llama.cpp. La conversión excluye explícitamente las cabeceras de alineación y CTC, lo que condiciona las capacidades de temporización disponibles.

## Capacidades

- Transcripción de voz a texto en 14 idiomas, con selección de idioma mediante el campo `language` (vacío para detección automática).
- Dos modos de transcripción: literal (verbatim) y limpia (clean).
- Exposición mediante el endpoint `/v1/audio/transcriptions` de llama-server, compatible con la API de OpenAI para audio.
- Integración con la aplicación Llama y ejecución desde terminal con `llama serve -hf`.
- No soporta timestamps a nivel de palabra ni alineación forzada.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Subtitulado y transcripción de reuniones en local: el modelo puede transcribir audio de reuniones con el modo clean para generar actas legibles, ejecutándose íntegramente en hardware propio sin enviar datos a la nube.
- Dictado por voz en aplicaciones de escritorio: integración mediante el endpoint `/v1/audio/transcriptions` de llama-server para convertir voz en texto en herramientas de productividad, con selección de idioma por petición.
- Transcripción multilingüe de contenido audiovisual: con 14 idiomas y detección automática, resulta adecuado para procesar archivos de audio de origen diverso en pipelines de medios.
- Prototipado de asistentes conversacionales por voz: al ser ligero y desplegable localmente, sirve como componente ASR en prototipos de asistentes sin coste por API.
- Procesamiento por lotes de archivos de audio: el modelo puede integrarse en scripts que recorran directorios de audio y generen transcripciones con el modo verbatim para análisis lingüístico.
- Cumplimiento y privacidad de datos: organizaciones con requisitos de residencia de datos pueden transcribir audio sensible en infraestructura propia gracias a la licencia Apache 2.0 y al despliegue local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; con 83,9 millones de parámetros en los pesos safetensors y un repositorio de 1,4 GB, la inferencia cuantizada en GGUF debería caber holgadamente en GPUs de consumo, aunque no se confirman cifras exactas.
- GPU recomendadas: no disponibles; por tamaño, es plausible su ejecución en GPUs de consumo tipo RTX 3060 o superiores, pero no se documenta oficialmente.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño reducido, aunque no confirmado en la información disponible.
- Opciones de despliegue: llama.cpp y llama-server (requiere build con el PR 34034), aplicación Llama, y el endpoint `/v1/audio/transcriptions`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No soporta timestamps a nivel de palabra ni alineación forzada; las cabeceras de alineación y CTC no se han convertido.
- Requiere una compilación de llama.cpp que incluya el PR 34034, lo que puede limitar la compatibilidad con versiones estables.
- Es necesario usar el fichero mmproj del repositorio para la inferencia; sin él, el modelo no funciona correctamente.
- La lista concreta de los 14 idiomas soportados no está disponible en la información proporcionada.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo ASR, los errores de transcripción en audio ruidoso o con acentos no estándar son un riesgo inherente.
- La discrepancia entre los 83,9 millones de parámetros de los safetensors y los 450M indicados en la model card debe tenerse en cuenta al estimar requisitos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggml-org/cohere-transcribe-2.0-nano-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Aplicación Llama: https://llama.app
- Herramienta de conversión: https://github.com/ggml-org/convert
- PR requerido de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/34034
