# 1337nvva/folio-voice-model

## Resumen

Folio voice model es un modelo de síntesis de voz (text-to-speech) con capacidad de clonación de voz, publicado por el usuario 1337nvva y derivado de OpenMOSS-Team/MOSS-TTS-Nano-100M. Se trata de un reempaquetado de los modelos MOSS-TTS-Nano y MOSS-Audio-Tokenizer-Nano de OpenMOSS (licencia Apache-2.0) en formato ONNX Runtime, optimizado para ejecutarse en dispositivos móviles Android dentro de la aplicación de lectura Folio.

El objetivo del modelo es permitir la función "Your Own Voice" en Folio: la aplicación descarga los archivos directamente y ejecuta la inferencia en el teléfono sin depender de servicios en la nube. Respecto a la versión ONNX original, los pesos de mayor tamaño (matrices y embeddings del modelo de lenguaje, y los del códec de audio) se almacenan como flotantes de 16 bits y se convierten a 32 bits al cargarse, además de agruparse todos en un único archivo `moss.weights`. Según la model card, la salida es idéntica a la de la versión de precisión completa.

El repositorio ocupa 0.9 GB y no registra descargas ni likes en el momento de la consulta. No se dispone de información detallada sobre arquitectura interna, idiomas soportados ni benchmarks en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MOSS-TTS-Nano-100M; incluye un modelo de lenguaje y un códec de audio MOSS-Audio-Tokenizer-Nano) |
| Parámetros totales | no disponible (el nombre del modelo base sugiere ~100M, sin confirmación en la información) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Pesos almacenados en float16 y convertidos a float32 al cargar; formato ONNX |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, agrupados en un único archivo `moss.weights` |

## Arquitectura y entrenamiento

La información disponible indica que el modelo se compone de dos piezas de OpenMOSS: MOSS-TTS-Nano (el modelo de texto a voz, con un modelo de lenguaje cuyas matrices y embeddings se almacenan en 16 bits) y MOSS-Audio-Tokenizer-Nano (el códec de audio, también con pesos en 16 bits). Ambos se ejecutan mediante ONNX Runtime en el dispositivo.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card únicamente documenta los cambios de reempaquetado respecto a la versión ONNX original: conversión de los pesos grandes a float16 con conversión a float32 en carga, y unificación de todos los pesos en un solo archivo. No se mencionan innovaciones técnicas adicionales.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto.
- Clonación de voz: el tag `voice-cloning` indica que el modelo puede imitar una voz de referencia.
- Ejecución en dispositivo mediante ONNX Runtime, sin necesidad de servidor.
- Integración con la aplicación Android Folio, que descarga los archivos automáticamente.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos especiales (thinking, visión, audio de entrada).

## Casos de uso

- Lectura por voz en Android: la aplicación Folio puede narrar libros y documentos con la voz del propio usuario, ejecutando el modelo localmente con ONNX Runtime y evitando enviar texto a la nube.
- Clonación de voz personal con consentimiento: un usuario puede grabar una muestra de su voz y utilizarla para que el lector reproduzca sus textos con esa voz, siempre que el hablante lo autorice (la model card lo advierte explícitamente).
- Privacidad en accesibilidad: personas con dificultades de lectura o visión pueden escuchar contenido sensible en el dispositivo sin que el texto salga del teléfono.
- Aplicaciones offline: al no requerir conexión, el modelo es adecuado para escenarios sin red, como lectura en transporte o zonas rurales.
- Narración de contenido educativo: estudiantes pueden escuchar apuntes o artículos con una voz familiar y consistente.
- Prototipado de asistentes de voz en móvil: desarrolladores pueden integrar el modelo ONNX en aplicaciones Android para experimentar con TTS local sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0.9 GB, por lo que se espera un consumo de memoria del orden de 1 GB o inferior en el dispositivo, aunque no hay datos confirmados.
- GPU recomendadas: no disponible; el modelo está orientado a ejecución en teléfonos Android mediante ONNX Runtime, no a GPU de servidor.
- Cabe en GPU de consumo: no disponible; el destino declarado es móvil, no se documenta ejecución en RTX 4090, A100, H100 ni similares.
- Opciones de despliegue: ONNX Runtime (destino principal, en Android). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con alternativas concretas (parámetros, contexto, rendimiento y disponibilidad de otros modelos TTS con clonación de voz no están en la información proporcionada).

## Limitaciones y advertencias

- La model card advierte explícitamente: solo se debe clonar una voz con el consentimiento del hablante. El uso indebido para suplantación de identidad es un riesgo relevante.
- No se dispone de información sobre sesgos del modelo, idiomas soportados ni calidad de la síntesis en distintos contextos.
- Riesgo de alucinación o artefactos de audio: no documentado; al ser un modelo TTS, el riesgo se traduce en pronunciación incorrecta o artefactos, pero no hay datos.
- Licencia Apache-2.0: permite uso comercial con atribución y avisos correspondientes; deben conservarse `NOTICE.txt` y `LICENSE-MOSS-Apache-2.0.txt`.
- El modelo es un reempaquetado de terceros (OpenMOSS); la responsabilidad de mantenimiento y actualizaciones no está clara.
- Repositorio sin descargas ni likes: no hay evidencia de uso en producción ni validación comunitaria.
- La conversión a float16 podría introducir diferencias numéricas mínimas frente a la versión de precisión completa, aunque la model card afirma que la salida es la misma.

## Enlaces

- Hugging Face: https://huggingface.co/1337nvva/folio-voice-model
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Nano
- Repositorio de la aplicación Folio: https://github.com/1w1nter/folio
