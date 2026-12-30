# gareeeb/kitten-oxide

## Resumen
Kitten-oxide es un paquete de pesos en formato `.ktw`/`.ktv` derivado de los modelos de síntesis de voz KittenML KittenTTS 2 (nano, pico y mini) y de Kokoro-82M, redistribuido por el usuario gareeeb para su uso con la biblioteca **Bokbok**, una librería en Swift, Kotlin, Rust y C que permite ejecutar TTS en el propio dispositivo (móvil Android/iOS) sin conexión a la red.

La conversión no reentrena ni cuantiza los pesos originales: reorganiza las matrices en precisión de 32 bits para que la librería pueda leerlas directamente desde disco, y añade `en_frontend.ktf`, que agrupa diccionarios y modelos auxiliares para pasar de texto inglés a fonemas. El paquete incluye además una entrada para Chatterbox Nano (Resemble AI), con cuantización interna a 8 bits en el LM y 16 bits en la parte de audio.

Es relevante porque propone una infraestructura de inferencia compacta y orientada al borde: la entrada de 55 MB (pico) o 95 MB (nano) cabe en un móvil y opera sobre CPU ARM64 sin red, mientras las variantes mini (355 MB) y Kokoro (364 MB) exigen GPU del terminal para ser rápidas aproximadamente ocho veces el coste de cómputo de nano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible a nivel de red; TTS neuronal del paquete KittenML KittenTTS 2 / Kokoro-82M, reorganizada en formato `.ktw` con frontend de texto a fonemas `en_frontend.ktf` |
| Parametros totales | No disponible. Pesos reportados por variante en tamaño de archivo: nano 95 MB, pico 55 MB, mini 355 MB, Kokoro-82M 364 MB, Chatterbox Nano 494 MB |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de texto a voz, no de contexto largo) |
| Tipos de cuantizacion | Pesos en 32 bits según la model card; Chatterbox Nano usa enteros de 8 bits en las matrices del LM y float16 en la mayoría de la parte de audio |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (KittenML y hexgrad); Chatterbox Nano bajo MIT de Resemble AI |
| Formato de pesos | `.ktw`, `.ktv` (modelos y voces) y `.ktf` (frontend); `.cbv` para voces Chatterbox Nano |
| Libreria | `kittentts` (según metadatos de Hugging Face) |
| Modelo base | KittenML/kitten-tts-2-nano, kitten-tts-2-pico, kitten-tts-2-mini, hexgrad/Kokoro-82M y ResembleAI/chatterbox-nano |
| Tamaño del repositorio | 1,3 GB |

## Arquitectura y entrenamiento
La model card no aporta detalles internos de la red neuronal. Lo que sí documenta es que se trata de una conversión: "los pesos son los de 32 bits de KittenML y hexgrad, reorganizados para que la librería los use directamente desde disco. Nada fue reentrenado ni cuantizado". El resultado es un conjunto de archivos `.ktw` (pesos del modelo), `.ktv` (voces/embeddings) y `.ktf` (frontend de texto a fonemas en inglés).

El frontend `en_frontend.ktf` agrupa los diccionarios y modelos pequeños necesarios para convertir texto inglés en sonidos. Exclusive de Chatterbox Nano, el ·LM· está cuantizado a enteros de 8 bits y la mayoría del módulo de audio a float16. No se indica número de tokens de entrenamiento, composición del dataset, ni si se empleó RLHF o DPO; se señala únicamente que los datos de texto proceden de varios proyectos bajo Apache-2.0, MIT y BSD, listados en `NOTICE.md`.

## Capacidades
- Síntesis de voz en inglés completamente offline, sin conexión de red, en Android, iOS y otros sistemas con Rust/C.
- Voces predefinidas por variante: nano incluye Eleanor, Martha, Serena, Iris, Grace, Edith, Otis, Vincent, Max y Danny; pico incluye Eleanor, Edith, Otis y Frank; mini añade Diana a la lista de nano; Kokoro expone las 28 voces inglesas de Kokoro 1.0 (empezando por `af_heart`).
- Variante Chatterbox Nano con su propia voz (disponible desde la versión 0.2.0 del paquete, solo en Android y con GPU prácticamente necesaria).
- Ejecución en CPU ARM64 para nano y pico; GPU recomendada para mini y Kokoro en dispositivos Android.
- Procesamiento de números, abreviaturas y signos (ejemplos oficiales con "Dec. 22nd, 2026 at 3:45 pm", "$1,299.99", "Dr. Smith").
- API en Swift, Kotlin, Rust y C; utilidad de línea de comandos `bokbok-say`.
- No se declara soporte de tool calling, agentes, visión ni audio de entrada.

## Casos de uso
- Atención al cliente en aplicaciones móviles sin red: con 55 MB (pico) o 95 MB (nano) se puede embeber una voz local que lea respuestas generadas por un asistente, útil en entornos con conectividad intermitente o por privacidad, ya que "las palabras nunca salen del dispositivo".
- Lectores de pantalla y accesibilidad: nano y pico se ejecutan en CPU ARM64, por lo que se pueden integrar en accesibilidad del sistema sin consumir GPU ni red.
- Navegación y conducción: lectura de indicaciones dinámicas con números y unidades ("the price rose 12.5% to $1,299.99") gestionados por el frontend inglés.
- Aplicaciones de aprendizaje de inglés: Kokoro ofrece 28 voces distintas que permiten exponer al usuario a múltiples timbres británicos y americanos (con la advertencia de que las voces británicas leen pronunciaciones americanas).
- Audiolibros y contenido largo en dispositivo: mini y Kokoro, pese a requerir GPU en Android, permiten generar audio de mayor calidad sin enviar texto a la nube.
- Integración en pipelines Rust/C: el binding `BokbokTts::open(...)` y `synthesize(...)` permiten generar WAV desde servicios de backend o herramientas de escritorio sin dependencias de red.
- Notificaciones y avisos en movilidad: el tamaño reducido de pico permite incluirlo en una APK o IPA sin exceder límites de tamaño razonables.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La model card remite a mediciones de rendimiento en el repositorio del proyecto (`https://github.com/whyisitworking/bokbok/blob/main/docs/results.md`), pero no se incluyen cifras concretas en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada según tamaño de archivos: nano ~95 MB, pico ~55 MB, mini ~355 MB, Kokoro ~364 MB y Chatterbox Nano ~494 MB (más overhead de decodificación; no se especifica).
- CPU: nano y pico están diseñados para ejecutarse en CPU ARM64 (procesador del teléfono).
- GPU: mini y Kokoro requieren GPU del terminal Android para ser rápidos ("aproximadamente ocho veces el coste de cómputo de nano"); Chatterbox Nano "prácticamente necesita la GPU" y por ahora solo está en Android.
- Despliegue: bibliotecas oficiales para Swift, Kotlin, Rust y C, además de la CLI `bokbok-say`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son modelos TTS, no LLM).
- Latencia y throughput: no disponibles en la información proporcionada; remite a `docs/results.md` del proyecto.

## Comparativa con modelos similares

| Modelo | Tamaño de pesos | Idiomas | Licencia | Ejecución offline móvil | Frontend/uso |
|---|---|---|---|---|---|
| Kitten-oxide (nano/pico/mini) | 55–355 MB según variante | Inglés | Apache-2.0 | Sí (nano/pico en CPU ARM64; mini requiere GPU) | Biblioteca Bokbok (Swift, Kotlin, Rust, C) |
| Kokoro-82M (hexgrad) | ~364 MB en el paquete | Inglés (28 voces) | Apache-2.0 | Sí, pero requiere GPU en Android | Convertido en Kokoro dentro de Bokbok |
| Chatterbox Nano (Resemble AI) | ~494 MB en el paquete | Inglés, una voz | MIT | Solo Android y con GPU | Integrado en Bokbok desde 0.2.0; lleva marca de agua |
| KittenTTS 2 nano/pico/mini (originales KittenML) | Tamaños equivalentes a los del paquete | Inglés | Apache-2.0 | Diseñados para TTS pequeño, pero con su propio formato y runtime | Pesos originales en 32 bits |

## Limitaciones y advertencias
- Solo inglés; no hay soporte multilingüe declarado.
- Los archivos funcionan exclusivamente con la biblioteca Bokbok; no son compatibles con otros runtimes TTS.
- Las voces británicas de Kokoro leen pronunciaciones americanas.
- Chatterbox Nano incorpora la marca de agua de Resemble AI en el habla salvo que se desactive (requiere Android 0.2.0+ y GPU).
- mini y Kokoro consumen aproximadamente ocho veces más cómputo que nano y exigen GPU en Android para latencias razonables.
- Licencias: los pesos de KittenML y hexgrad son Apache-2.0; Chatterbox Nano y su marca de agua son © 2025 Resemble AI bajo MIT; los datos de texto proceden de proyectos bajo Apache-2.0, MIT y BSD. Deben distribuirse `NOTICE.md` y la carpeta `licenses` con la aplicación.
- El paquete es una conversión independiente; no es una publicación oficial de KittenML, hexgrad ni Resemble AI.
- No hay benchmarks públicos ni datos de latencia en la información disponible; riesgo de alucinación no aplica (es TTS), pero la calidad de pronunciación depende del frontend inglés.
- Número de descargas 0 y 0 likes en el momento de la consulta: proyecto sin validación de comunidad todavía.

## Enlaces
- Ficha en Hugging Face: https://huggingface.co/gareeeb/kitten-oxide
- Repositorio del proyecto Bokbok: https://github.com/whyisitworking/bokbok
- Mediciones de rendimiento: https://github.com/whyisitworking/bokbok/blob/main/docs/results.md
- KittenML kitten-tts-2-nano: https://huggingface.co/KittenML/kitten-tts-2-nano
- KittenML kitten-tts-2-pico: https://huggingface.co/KittenML/kitten-tts-2-pico
- KittenML kitten-tts-2-mini: https://huggingface.co/KittenML/kitten-tts-2-mini
- hexgrad Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Resemble AI chatbot-nano: https://huggingface.co/ResembleAI/chatterbox-nano
- Recursos auxiliares (imagen, muestras de audio, SHA256SUMS, NOTICE.md): https://huggingface.co/gareeeb/bokbok (repo referenciado en la model card)
