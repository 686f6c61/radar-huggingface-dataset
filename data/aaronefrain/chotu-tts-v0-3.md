# AaronEfrain/Chotu-TTS-v0.3

## Resumen

Chotu-TTS v0.3 es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por AaronEfrain, publicado en Hugging Face bajo licencia Apache 2.0. Su rasgo diferencial es el tamaño: el modelo acústico y el vocoder están fusionados en un único grafo ONNX de 0,99 MB en cuantización int8, lo que permite ejecutarlo en un solo núcleo de CPU, sin GPU y sin vocoder separado. Está pensado para despliegue en el borde (edge AI): páginas web vía WASM, aplicaciones móviles o placas Linux de gama baja.

La arquitectura concreta (transformer, SSM u otra) no está detallada en la información disponible. El modelo opera a 24 kHz, admite streaming bidireccional (entrada de texto por fragmentos y salida de audio por trozos) y ofrece 8 voces en inglés estadounidense y británico, cada una representada por un vector de 896 bytes que puede mezclarse. El autor declara una velocidad aproximada de 100x tiempo real en un núcleo de portátil y un primer fragmento de audio en unos 5 ms.

Es relevante porque demuestra que un sistema TTS completo y utilizable cabe en menos de un megabyte, lo que habilita agentes de voz locales, asistentes offline y aplicaciones web sin servidor de inferencia. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo acústico y vocoder en un único grafo ONNX) |
| Parametros totales | No disponible (tamaño del artefacto: 0,99 MB en int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (`int8_all`, `int8_mm`) y fp32 |
| Idiomas soportados | Inglés (variantes US y UK) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

Datos adicionales: frecuencia de muestreo de 24 kHz, salida mono float32, 8 voces integradas y vector de voz de 896 bytes (representado como tensor de forma (1, 224) float32).

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna ni el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se especifica es que el modelo acústico y el vocoder se integran en un único grafo ONNX, lo que elimina la necesidad de un vocoder independiente y reduce la latencia de arranque. El modelo consume fonemas como entrada y produce audio a 24 kHz.

La innovación técnica destacable es el streaming bidireccional: el texto puede llegar palabra a palabra (por ejemplo, desde un LLM) mientras el audio ya se está reproduciendo, manteniendo un estado continuo del modelo para evitar discontinuidades entre fragmentos. El autor reporta un primer fragmento de audio en aproximadamente 5 ms y un rendimiento de unas 100 veces el tiempo real en un solo núcleo de portátil. La conversión de texto a fonemas se apoya en spaCy (modelo inglés de 13 MB) y en `phonemizer-fork`/`espeakng-loader`.

## Capacidades

- Síntesis de voz en inglés (US y UK) a 24 kHz con salida mono float32.
- Streaming de entrada de texto (acepta iteradores de fragmentos) y de salida de audio (genera trozos de unos cientos de milisegundos).
- 8 voces integradas, con la posibilidad de mezclarlas mediante pesos (`{nombre: peso}`) o de pasar un vector de voz propio de forma (1, 224).
- Pronunciación británica automática para las voces `bf_*` y `bm_*`.
- Ejecución en CPU sin GPU y sin vocoder separado; compatible con WASM para navegador.
- Interfaz Python (`ChotuTTS`), servidor compatible con la API de OpenAI, uso por línea de comandos y contrato ONNX directo para C++, Rust, Swift, Kotlin o Go.
- Integración con salida de LLM en streaming (`stream_text`).
- No se mencionan capacidades de visión, audio de entrada, tool calling ni razonamiento; no aplica a un modelo TTS.

## Casos de uso

- **Agentes de voz locales en el borde**: el modelo cabe en menos de 1 MB y corre en un núcleo de CPU, por lo que puede integrarse en placas Linux de gama baja o dispositivos móviles para dar voz a asistentes sin conexión y sin servidor de inferencia.
- **Lectura de salida de LLM en tiempo real**: usando `stream_text`, el modelo empieza a hablar tras las primeras palabras generadas por un LLM (OpenAI, Ollama, vLLM o llama.cpp), manteniendo un estado continuo para evitar cortes entre fragmentos; adecuado para chatbots de voz con baja latencia percibida.
- **Aplicaciones web offline con WASM**: al ejecutarse en el navegador sin backend, sirve para lectores de texto, tutoriales accesibles o interfaces de voz en páginas que deben funcionar sin conexión.
- **Atención al cliente automatizada en inglés**: con 8 voces y mezcla de voces para personalización de marca, puede gestionar respuestas habladas en flujos IVR o asistentes telefónicos donde el coste por inferencia debe ser mínimo.
- **Sistemas embebidos y robótica**: la ausencia de GPU y el tamaño reducido permiten dotar de voz a dispositivos con recursos muy limitados (altavoces inteligentes, juguetes, electrodomésticos) con latencia de primer fragmento de unos 5 ms.
- **Generación de audio por lotes en servidores sin GPU**: con un rendimiento declarado de ~100x tiempo real por núcleo, un servidor CPU puede sintetizar grandes volúmenes de avisos, locuciones o audiolibros en inglés a bajo coste.
- **Integración en pipelines multi-lenguaje**: el contrato ONNX directo permite llamar al modelo desde C++, Rust, Swift, Kotlin o Go en aplicaciones nativas donde no se quiere dependencia de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento declarados por el autor son operativos: aproximadamente 100x tiempo real en un núcleo de portátil, primer fragmento de audio en torno a 5 ms y tamaño del artefacto de 0,99 MB en int8.

## Requisitos de hardware

- **VRAM**: no requiere GPU; el modelo está diseñado para CPU. El artefacto int8 ocupa 0,99 MB y la variante fp32 es mayor (tamaño exacto no disponible).
- **GPU recomendadas**: no aplica; el autor indica explícitamente que no necesita GPU.
- **Consumer GPU**: no es necesario; funciona en cualquier CPU, incluido un único núcleo.
- **Memoria adicional**: la primera ejecución descarga unos 1 MB de modelo más un modelo de spaCy en inglés de 13 MB para la pronunciación.
- **Opciones de despliegue**: ONNX Runtime en Python (`chotu_tts.py`), servidor compatible con la API de OpenAI, línea de comandos, WASM en navegador y uso directo del contrato ONNX desde C++, Rust, Swift, Kotlin o Go.
- **Latencia y throughput**: ~5 ms hasta el primer fragmento de audio y ~100x tiempo real en un núcleo de CPU, según el autor.
- **Hilos**: el parámetro `threads` por defecto es 1; el autor señala que un solo hilo suele ser más rápido para un modelo de este tamaño.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, los sistemas TTS habituales (por ejemplo, modelos basados en difusión o en transformers con vocoder separado) suelen requerir GPU o varios cientos de megabytes de pesos, frente a los 0,99 MB en int8 de Chotu-TTS v0.3; sin embargo, no hay cifras verificadas en esta ficha para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- **Idioma**: solo inglés (US y UK); no hay soporte multilingüe declarado.
- **Arquitectura y entrenamiento no documentados**: no se especifican detalles de arquitectura, dataset ni proceso de entrenamiento, lo que dificulta evaluar sesgos y calidad.
- **Sesgos**: no hay información sobre sesgos de voz, acento o género en la información disponible.
- **Alucinación**: no aplica en el sentido de generación de texto, pero la pronunciación de nombres propios, siglas o texto fuera de dominio puede ser incorrecta; no hay datos de evaluación.
- **Dependencias de pronunciación**: requiere spaCy en inglés (13 MB) y `phonemizer-fork`/`espeakng-loader`; la calidad depende de la conversión texto-fonema.
- **Madurez**: el repositorio registra 0 descargas y 0 likes, y el tamaño del repo figura como 0.0 GB; es un proyecto con poca validación externa.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de las dependencias (spaCy, espeak-ng, misaki) antes de distribuirlo en producto.
- **Estado de la publicación**: la fecha de creación indicada es 2026-12-20, lo que conviene verificar antes de tomar decisiones de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AaronEfrain/Chotu-TTS-v0.3
- Demo en navegador (Space): https://huggingface.co/spaces/Zhu-FaceOnLive/Chotu-TTS
- Script de integración `chotu_tts.py`: https://huggingface.co/Zhu-FaceOnLive/Chotu-TTS-v0.3/blob/main/chotu_tts.py
- Ejemplo de reproducción en streaming: https://huggingface.co/Zhu-FaceOnLive/Chotu-TTS-v0.3/blob/main/examples/stream_playback.py
- Vídeo de demostración: https://huggingface.co/Zhu-FaceOnLive/Chotu-TTS-v0.3/resolve/main/demo.mp4
- Banner del modelo: https://huggingface.co/Zhu-FaceOnLive/Chotu-TTS-v0.3/resolve/main/assets/hero-banner.png
