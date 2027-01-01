# FeraVolt/Nekko-AIO-Models

## Resumen

Nekko-AIO-Models es un repositorio de catálogo multi-modelo publicado por FeraVolt en Hugging Face, asociado a la aplicación Nekko Agent (versión 0.12.1033-feravolt.1), un agente local para Windows orientado a código, voz y media. El repositorio no contiene un único modelo, sino un conjunto de pesos calibrados y enlaces a modelos externos de distintos autores, con un tamaño total de repositorio de 20,4 GB y 5.680.910.336 parámetros registrados en los metadatos del Hub.

El componente principal es Muse Glimmer 1.5 30B R3, un modelo de chat y herramientas en formato GGUF con cuantización mixta IQ2_S/Q6_K, acompañado de un proyector de visión INT4, modelos de decisión (Laya) y de embeddings multilingües (E5 Small) en ONNX para CPU, y una pila de voz compuesta por Tiny Vanya F1 (síntesis), TinyASR (reconocimiento), Silero VAD y TinyLID. El despliegue está pensado para equipos con AVX2 y GPU RDNA2, concretamente una Radeon RX 6700 XT de 12 GB, con soporte de ROCm.

Su relevancia actual radica en que ejemplifica un patrón de distribución «todo en uno» para agentes locales en Windows, con descarga verificada por SHA-256 y rutas relativas a `C:\AI\MODELS`, pero también plantea riesgos claros: cada componente conserva su propia licencia y el autor indica explícitamente que ninguna licencia global cubre el conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (cadena de modelos heterogéneos: GGUF para chat y visión, ONNX para decisión y embeddings, modelos de voz) |
| Parametros totales | 5.680.910.336 (metadatos del Hub, agregado del repositorio); Muse Glimmer 1.5 30B se cita como 30B en el nombre |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantización mixta IQ2_S y Q6_K (proyectores de atención en Q6_K); ONNX FP16 e INT8; INT4 para el proyector de visión |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | no disponible (el autor indica que cada modelo conserva su propia licencia y que ningún paraguas cubre todo el stack) |
| Formato de pesos | GGUF, ONNX, safetensors no citado; JSON y archivos de tokenizer auxiliares |

## Arquitectura y entrenamiento

El repositorio agrupa cinco pesos calibrados propios y enlaces a diez fuentes manuales adicionales, cubriendo 34 de 44 archivos de modelo. El modelo de chat, Muse Glimmer 1.5 30B R3, parte de una versión BF16 y aplica una calibración R3 que conserva las proyecciones de salida de atención en Q6_K mientras el resto del peso se comprime a IQ2_S, lo que reduce el archivo a 12.491,84 MiB y permite su ejecución en una GPU de 12 GB con caché KV Q8_0 y una sola sesión. El proyector de visión es un mmproj INT4 de 1.587,19 MiB que se coloca junto al GGUF para habilitar entradas de imagen y se ejecuta en CPU.

Para la capa de agentes se emplean dos modelos ONNX calibrados en R1 que corren en CPU: Laya Multilingual, con `model_fp16.onnx` de 433,72 MiB, que enruta el trabajo entre pares del enjambre, y Multilingual E5 Small, con `model_int8.onnx` de 177,40 MiB y vectores de 384 dimensiones para búsqueda local. La pila de voz combina Tiny Vanya F1 para lectura de respuestas, TinyASR para reconocimiento automático de habla, Silero VAD para detección de pausas y TinyLID para identificación de idioma. No se han publicado datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional bilingüe ruso-inglés mediante Muse Glimmer 1.5 30B R3.
- Soporte de herramientas y código: el autor describe R3 como modelo de chat, código y herramientas.
- Entrada de imágenes en la conversación mediante el proyector mmproj INT4 (análisis de imágenes en chat).
- Enrutado de tareas a pares del enjambre con Laya Multilingual.
- Búsqueda local y recuperación semántica con embeddings E5 Small de 384 dimensiones.
- Síntesis de voz (text-to-speech) con Tiny Vanya F1 como pipeline declarado del repositorio.
- Reconocimiento automático de habla con TinyASR, detección de actividad de voz con Silero VAD e identificación de idioma con TinyLID.
- Generación de media mediante enlaces a modelos externos (Wan Turbo, UMT5) con requisito de FFmpeg.
- Perfil «uncensored» declarado en las etiquetas del repositorio.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` del Hub).

## Casos de uso

- Asistente de escritorio local en Windows: el stack está pensado para ejecutarse íntegramente en una máquina con RDNA2 y 12 GB de VRAM, de modo que un usuario puede mantener chat, herramientas y búsqueda en memoria sin enviar datos a terceros.
- Agente de código en local: R3 está descrito como modelo de chat, código y herramientas, adecuado para un asistente de programación que resida en la misma máquina de desarrollo y consulte embeddings E5 para recuperar fragmentos del repo.
- Automatización de voz manos libres: la cadena TinyASR, Silero VAD, TinyLID y Tiny Vanya F1 permite construir un bucle completo de voz a texto y de texto a voz en local para dictado o control por voz.
- Enrutado dentro de un enjambre de agentes: Laya Multilingual, con 433,72 MiB en FP16 y ejecución en CPU, asigna tareas entre pares sin consumir la GPU requerida por el modelo principal.
- Recuperación aumentada sobre documentación privada: el modelo Multilingual E5 Small en INT8 (177,40 MiB) genera embeddings de 384 dimensiones para indexar y consultar documentos en ruso e inglés.
- Descripción de imágenes en soporte técnico: cargando el proyector mmproj INT4 junto a R3 se pueden analizar capturas o fotos enviadas por el usuario en una conversación.
- Generación de vídeo o media asistida: el catálogo enlaza Wan 2.2 TI2V-5B Turbo y el encoder UMT5 XXL, aplicables a generación de vídeo a partir de texto o imagen cuando se instalan manualmente y se dispone de FFmpeg.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Entorno de referencia del autor: CPU con AVX2 y AMD Radeon RX 6700 XT de 12 GB (arquitectura RDNA2) bajo Windows; el objetivo declarado es el rango de 8-12 GB, dependiente de la carga de trabajo.
- VRAM estimada: el GGUF de chat ocupa 12.491,84 MiB, el proyector de visión 1.587,19 MiB; el autor recomienda caché KV Q8_0 y una única sesión en 12 GB.
- Modelos de agentes en CPU: `model_fp16.onnx` 433,72 MiB y `model_int8.onnx` 177,40 MiB, sin consumo relevante de VRAM.
- Cabe en GPU de consumo: sí, en el rango de 12 GB; no se especifican requisitos para tarjetas de menos capacidad.
- Opciones de despliegue: no se detallan ejecutores concretos, pero los formatos GGUF y ONNX son compatibles con motores de inferencia local habituales; el repositorio incluye un script propio `download-aio.py` y la instalación de dependencias de voz con Python 3.13 x64 y pip.
- Media: requiere FFmpeg para las funciones de imagen, audio y vídeo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nekko-AIO-Models (FeraVolt) | 5.680.910.336 agregados; Muse Glimmer 1.5 30B en nombre | no disponible | no disponible (licencias por componente) | Hugging Face, repositorio de 20,4 GB |
| Muse Glimmer 1.5 30B (versión base, meta-models) | 30B | no disponible | USAGE_POLICY propia | Hugging Face |
| Wan 2.2 TI2V-5B Turbo (hum-ma) | 5B | no disponible | no disponible | Hugging Face |
| Multilingual E5 Small (intfloat) | no disponible en la información | no disponible | MIT | Hugging Face |

La comparación se limita a los modelos referenciados en la documentación del propio repositorio, ya que no se dispone de datos de rendimiento ni de ventana de contexto para ninguno de ellos.

## Limitaciones y advertencias

- Licencias heterogéneas: el autor advierte de que cada modelo conserva su propia licencia y que ninguna licencia global cubre todo el stack; Muse Glimmer 1.5 30B remite a una política de uso externa que debe revisarse antes de cualquier uso comercial.
- Catálogo incompleto en el repositorio: solo 34 de los 44 archivos de modelo tienen descarga directa; diez fuentes son manuales o requieren una exportación personalizada, con el riesgo de integrar binarios no verificados.
- El repositorio registra 0 descargas y 0 likes, y no dispone de licencia declarada en el Hub: la trazabilidad y el soporte son limitados.
- Dependencia de Windows y de una ruta fija (`C:\AI\MODELS`) y de una GPU RDNA2 concreta para los pesos calibrados; el comportamiento en otras arquitecturas no está documentado.
- Cuantización muy agresiva en chat (IQ2_S) pese a conservar Q6_K en proyecciones de atención: es esperable degradación sobre modelos de la misma familia en tareas exigentes.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados ni evaluaciones de seguridad.
- Idiomas limitados a ruso e inglés; no hay información sobre calidad en castellano.
- La etiqueta «uncensored» implica que pueden eliminarse salvaguardas del modelo base, algo relevante para despliegues en producción con usuarios finales.
- La pila de voz requiere Python 3.13 x64, pip y FFmpeg, lo que añade superficie de dependencias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FeraVolt/Nekko-AIO-Models
- Muse Glimmer 1.5 30B Uncensored R3 RDNA2 GGUF: https://huggingface.co/FeraVolt/Muse-Glimmer-1.5-30B-Uncensored-R3-RDNA2-GGUF
- Política de uso de Muse Glimmer 1.5 30B: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Muse Glimmer 1.5 30B GGUF (proyector mmproj INT4): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Multilingual E5 Small RU-EN Q8 ONNX: https://huggingface.co/FeraVolt/Multilingual-E5-Small-RU-EN-Q8-ONNX
- Laya Multilingual RU-EN Q8 ONNX: https://huggingface.co/FeraVolt/Laya-Multilingual-RU-EN-Q8-ONNX
- Wan 2.2 TI2V-5B Turbo GGUF: https://huggingface.co/hum-ma/Wan2.2-TI2V-5B-Turbo-GGUF
- UMT5 XXL encoder GGUF: https://huggingface.co/city96/umt5-xxl-encoder-gguf
- Multilingual E5 Small (intfloat): https://huggingface.co/intfloat/multilingual-e5-small
- Releases de Nekko Agent para Windows: https://github.com/feravolt/nekko-agent/releases/latest
- Repositorio GitHub de Nekko Agent: https://github.com/feravolt/nekko-agent
- Guía AIO GPT: https://github.com/feravolt/nekko-agent/blob/main/docs/aio-gpt.md
- Sumas de verificación SHA-256: https://huggingface.co/FeraVolt/Nekko-AIO-Models/blob/main/aio-gpt.sha256
- Manifiesto JSON de modelos: https://huggingface.co/FeraVolt/Nekko-AIO-Models/blob/main/aio-models.json
