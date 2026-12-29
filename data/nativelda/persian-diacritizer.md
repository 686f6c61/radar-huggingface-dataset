# nativelda/persian-diacritizer

## Resumen

`nativelda/persian-diacritizer` es un paquete binario de 5,35 MB que empaqueta en formato propio `PDRC` (alineado a 64 bytes) versiones cuantizadas a INT8 de las redes de diacritización y detección de ezafe del proyecto `mallahyari/zir-o-zebar`. Lo publica el usuario de Hugging Face `nativelda` como artefacto derivado, con relación de modelo base "quantized", bajo licencia MIT.

El modelo resuelve una tarea concreta del procesamiento del persa: decidir qué signos diacríticos (vocales cortas, tashdid, sukun) y qué marcas de ezafe deben insertarse en texto escrito sin vocalización, uno de los principales cuellos de botella para TTS, ASR, transliteración y búsqueda en persa. El paquete está diseñado para inferencia SIMD sin dependencias externas, lo que permite integrarlo en aplicaciones nativas o embebidas sin arrastrar un runtime de deep learning.

Es relevante porque reduce una tarea de normalización lingüística a un binario pequeño y portable con un formato documentado (`PDRC`), aunque la ficha del modelo en Hugging Face es mínima y no incluye arquitectura, tamaño de parámetros, contexto ni métricas de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete contiene redes de diacritización y ezafe del proyecto zir-o-zebar; la arquitectura concreta no se detalla en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (cuantización por cuantización del modelo base) |
| Idiomas soportados | persa (según etiquetas y descripción; no se listan códigos de idioma oficiales) |
| Licencia | MIT |
| Formato de pesos | binario propietario `PDRC` alineado a 64 bytes (`persian_diacritizer_q8.bin`) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna en los datos disponibles. El repositorio declara que el artefacto es una cuantización a INT8 del modelo `mallahyari/zir-o-zebar`, un conjunto de redes para diacritización persa y detección de ezafe, empaquetadas en un contenedor binario `PDRC` con alineamiento de 64 bytes pensado para inferencia SIMD sin dependencias.

Tampoco hay información sobre datos de entrenamiento, número de tokens, composición del corpus, métodos de ajuste (RLHF, DPO) ni innovaciones técnicas más allá del formato de empaquetado y la propia cuantización INT8. El único dato verificable del artefacto es su tamaño (5,35 MB) y su hash SHA256 (`c2ee1d8bfe91e095713542e320aa2e71c3abbb2aa143482febc03e4c51332855`).

## Capacidades

- Diacritización de texto persa: inserción de vocales cortas y signos diacríticos en texto no vocalizado.
- Detección e inserción de ezafe: identificación de la construcción ezafe en sintagmas nominales y adjetivales.
- Transliteración: la etiqueta `transliteration` sugiere soporte para tareas relacionadas, aunque no se detalla el alcance.
- Inferencia local sin dependencias: el binario está pensado para ejecutarse con instrucciones SIMD en el propio host.
- No se documenta soporte de tool calling, uso como agente, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Síntesis de voz (TTS) en persa: la diacritización previa al TTS permite resolver ambigüedades de pronunciación de vocales cortas, que de otro modo el motor de voz debe adivinar; el artefacto INT8 cabe en un pipeline de producción con requisitos de espacio mínimos.
- Reconocimiento automático de voz (ASR) y evaluación: añadir diacríticos a las transcripciones permite comparar contra referencias vocalizadas y calcular tasas de error más precisas.
- Normalización de corpus para búsqueda y recuperación: indexar texto persa con vocalización consistente reduce la dispersión de variantes ortográficas en motores de búsqueda internos.
- Transliteración y romanización: el modelo base incluye la etiqueta `transliteration`, por lo que el paquete puede alimentar utilidades de romanización de nombres y términos persas en documentos técnicos.
- Herramientas de accesibilidad y aprendizaje del persa: inserción automática de ezafe y vocales para materiales didácticos o lectores que necesitan texto vocalizado.
- Integración en aplicaciones nativas o embebidas: al ser un binario alineado sin dependencias, puede enlazarse en aplicaciones de escritorio, móviles o sistemas con recursos limitados donde no se quiere desplegar PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en sentido estricto; el artefacto pesa 5,35 MB y está diseñado para inferencia SIMD en CPU, con huella de memoria del orden de megabytes.
- GPU recomendadas: no disponibles; el formato `PDRC` orientado a SIMD no documenta rutas de ejecución en GPU.
- Cabe en cualquier equipo de consumo: el tamaño del binario (5,35 MB) permite ejecutarlo en CPU de portátiles, Raspberry Pi y dispositivos embebidos, siempre que se disponga de un runtime compatible con el formato `PDRC`.
- Opciones de despliegue: el paquete está pensado para inferencia nativa sin dependencias; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no son aplicables a un binario propietario de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nativelda/persian-diacritizer` (INT8, PDRC) | no disponible | no disponible | Diacritización y ezafe en persa | MIT | Hugging Face, binario de 5,35 MB |
| `mallahyari/zir-o-zebar` (base, pesos originales) | no disponible | no disponible | Diacritización y ezafe en persa | no indicada en esta información | GitHub y modelo base referenciado |
| Modelos genéricos de diacritización árabe (p. ej. MADAMIRA, CamelTools) | no disponibles | no disponible | Diacritización árabe | varía | Investigación / código abierto |

El paquete de `nativelda` es una redistribución cuantizada del modelo base `zir-o-zebar`; la comparación principal es con ese mismo modelo en su versión original, donde la ganancia es el menor tamaño (5,35 MB) y la ausencia de dependencias, a costa de una ligera pérdida de precisión típica de INT8. No se dispone de datos comparativos de rendimiento con alternativas persas.

## Limitaciones y advertencias

- La información publicada es mínima: no hay arquitectura, número de parámetros, ventana de contexto ni métricas de evaluación, lo que impide validar su calidad antes de integrarlo.
- La cuantización INT8 puede introducir errores adicionales respecto al modelo base en casos ambiguos de ezafe o vocales cortas.
- Formato propietario `PDRC`: requiere un runtime específico y no es compatible con ecosistemas estándar como safetensors, GGUF o ONNX.
- El repositorio tiene 0 descargas y 0 likes y el tamaño del repo aparece como 0.0 GB, lo que indica una publicación reciente (creada el 2026-12-29) sin validación comunitaria.
- El modelo es específico del persa: no se documenta soporte multilingüe y el rendimiento en otros idiomas de escritura árabe (árabe, urdu, dari) no está garantizado.
- Licencia MIT declarada en la model card, permisiva para uso comercial, pero la licencia del modelo base `mallahyari/zir-o-zebar` no se indica explícitamente en la información disponible; conviene verificarla antes de un despliegue comercial.
- Riesgo de alucinación en el sentido de inserciones diacríticas incorrectas que alteran el significado de palabras homógrafas; en producción se recomienda un umbral de confianza o revisión humana en textos críticos.

## Enlaces

- Hugging Face: https://huggingface.co/nativelda/persian-diacritizer
- Repositorio del modelo base: https://github.com/mallahyari/zir-o-zebar
- Modelo base en Hugging Face: https://huggingface.co/mallahyari/zir-o-zebar (referenciado en la model card; no verificado en esta búsqueda)
