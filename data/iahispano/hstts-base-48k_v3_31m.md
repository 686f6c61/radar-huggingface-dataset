# IAHispano/HSTTS-Base-48k_v3_31M

## Resumen

HSTTS Base 48k V3 (31M) es un modelo de síntesis de voz (text-to-speech) desarrollado por IAHispano, diseñado para generar audio a 48 kHz de frecuencia de muestreo. Forma parte del ecosistema HSVC (un sistema de conversión de voz y TTS nativo) y requiere el decodificador emparejado HSVC V3 Base 48k (21M) para producir la forma de onda final. El modelo está pensado para integrarse en la herramienta de línea de comandos `hsvc` y en la aplicación Applio, donde el usuario selecciona idioma y voz.

El modelo cubre nueve idiomas (árabe, inglés, español, hindi, portugués, ruso, tamil, turco y vietnamita) y se distribuye bajo licencia MIT, lo que facilita su uso comercial y su integración en proyectos propios. Con 31M de parámetros y un checkpoint FP16 de 61,4 MB, está claramente orientado a despliegues ligeros, inferencia en CPU o GPU de gama baja y prototipado rápido de aplicaciones de voz.

Su relevancia actual radica en la combinación de alta frecuencia de muestreo (48 kHz), cobertura multilingüe amplia y un tamaño muy reducido, algo poco habitual en modelos TTS de calidad. No obstante, la información pública disponible es escasa: no se han publicado benchmarks objetivos ni detalles completos de arquitectura más allá de lo indicado en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS del ecosistema HSVC; requiere decodificador HSVC V3) |
| Parámetros totales | 31M (aproximado, según nombre del modelo) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoint publicado en FP16) |
| Idiomas soportados | árabe, inglés, español, hindi, portugués, ruso, tamil, turco, vietnamita |
| Licencia | MIT |
| Formato de pesos | no disponible (checkpoint FP16 de 61,4 MB; formato de archivo no especificado) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo más allá de su pertenencia al ecosistema HSVC y de su papel como componente TTS que alimenta al decodificador HSVC V3 Base 48k (21M). El sistema completo genera audio a 48 kHz, lo que sitúa la calidad de muestreo por encima de los 16-24 kHz habituales en muchos modelos TTS ligeros. No se especifica si emplea un transformer, un modelo acústico basado en difusión, flow matching u otra familia de arquitecturas.

En cuanto al entrenamiento, el modelo se entrenó durante 60.000 pasos sobre 286.950 clips procedentes del corpus de preentrenamiento de HSVC V3. Se utilizaron transcripciones existentes cuando estaban disponibles y transcripciones generadas con Whisper para un subconjunto del mismo audio. El checkpoint incluye una calibración de duración específica para español empleada en la verificación de la release. No se indica el número total de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en TTS).

## Capacidades

- Síntesis de voz multilingüe en nueve idiomas: árabe, inglés, español, hindi, portugués, ruso, tamil, turco y vietnamita.
- Generación de audio a 48 kHz mediante el decodificador HSVC V3 emparejado.
- Selección de voces integradas en el decodificador o de fine-tunes compatibles de HSVC V3.
- Interfaz de línea de comandos mediante `hsvc tts`, con opciones de idioma, texto y fichero de salida, además de listado de hablantes (`--list-speakers`).
- Integración en la aplicación Applio a través de la ruta TTS → Native HSVC, con descarga automática del checkpoint en la primera generación.
- Verificación de integridad de la descarga mediante fichero SHA-256 adjunto.
- No se documentan capacidades de clonación de voz zero-shot, control de emociones, tool calling ni razonamiento multi-paso.

## Casos de uso

- Locución automatizada de artículos y blogs: el modelo puede convertir texto en audio a 48 kHz para publicaciones con versión sonora, aprovechando su tamaño reducido para generar en lote sin infraestructura pesada.
- Sistemas de megafonía y avisos públicos: integrado en un script que llame a `hsvc tts`, permite generar anuncios en varios idiomas (por ejemplo, español, inglés y árabe) para entornos multilingües como aeropuertos o estaciones.
- Audiolibros y contenido educativo: la calidad de 48 kHz y la ligereza del checkpoint facilitan la síntesis de capítulos completos en CPU o GPU modesta, con voces seleccionables del decodificador.
- Asistentes de voz para aplicaciones de escritorio: al caber en 61,4 MB en FP16, puede empaquetarse junto a una aplicación de Applio o integrarse en un pipeline local sin depender de servicios en la nube.
- Accesibilidad: generación de lectura en voz alta de contenido web o documentos para usuarios con discapacidad visual, con soporte para varios idiomas y despliegue en hardware de consumo.
- Prototipado de productos de voz: investigadores y desarrolladores pueden validar ideas de interfaces conversacionales o doblaje ligero antes de invertir en modelos TTS de mayor tamaño, gracias a la licencia MIT y a la instalación sencilla vía `hsvc`.
- Doblaje y localización de contenido breve: para vídeos cortos o demos, el modelo permite generar pistas de voz en los nueve idiomas soportados y sustituir la locución original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint FP16 ocupa 61,4 MB, por lo que el modelo cabe holgadamente en cualquier GPU con al menos 1-2 GB de VRAM libre, sumando el decodificador HSVC V3 (21M).
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o una GPU integrada reciente pueden ejecutar la inferencia sin problemas.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU de consumo de los últimos años, e incluso es viable en CPU para generación no interactiva.
- Opciones de despliegue: línea de comandos `hsvc` (con soporte para HSTTS V3 Base), aplicación Applio (TTS → Native HSVC) y el repositorio HSVC en GitHub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Frecuencia de muestreo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HSTTS Base 48k V3 (31M) | 31M | 48 kHz | 9 | MIT | Hugging Face (IAHispano) |
| Modelos TTS ligeros tipo VITS | variable (decenas de M) | 16-24 kHz típicamente | variable | variable | múltiples repositorios |
| Modelos TTS neuronales grandes (p. ej. familia XTTS) | cientos de M a miles de M | 24 kHz típicamente | decenas | variable (a menudo no comercial) | Hugging Face |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa fiable con alternativas concretas; la comparativa anterior es orientativa y se basa en características generales de categoría, no en mediciones publicadas de este modelo.

## Limitaciones y advertencias

- No se han publicado evaluaciones objetivas (MOS, WER, similitud de hablante) ni benchmarks, por lo que la calidad real del audio no está verificada de forma independiente.
- La información de arquitectura es muy escasa; no se detalla el tipo de modelo acústico ni el proceso exacto de entrenamiento, lo que dificulta evaluar su robustez.
- Dependencia obligatoria del decodificador HSVC V3 y de una versión de HSVC con soporte para HSTTS V3 Base; no funciona de forma aislada.
- Cobertura limitada a nueve idiomas; no se documenta el rendimiento por idioma ni posibles sesgos acústicos o de pronunciación.
- Riesgo de errores de pronunciación en nombres propios, siglas, números y texto no normalizado; no se indica si incorpora un normalizador textual.
- La licencia MIT permite uso comercial, pero el usuario debe verificar las licencias de los fine-tunes de voz que utilice con el decodificador.
- Al ser un modelo con 0 descargas y 0 likes en el momento de la consulta, carece de validación por parte de la comunidad.
- No se especifican limitaciones de longitud de texto de entrada ni mecanismos de manejo de textos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IAHispano/HSTTS-Base-48k_v3_31M
- Decodificador emparejado HSVC V3 Base 48k (21M): https://huggingface.co/IAHispano/HSVC-Base-48k_v3_21M
- Repositorio HSVC en GitHub: https://github.com/IAHispano/HSVC
- Aplicación Applio: https://github.com/IAHispano/Applio
