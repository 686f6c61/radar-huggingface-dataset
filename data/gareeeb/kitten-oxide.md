# gareeeb/kitten-oxide

## Resumen

Kitten Oxide es un paquete de conversión, no un modelo entrenado desde cero, publicado por el usuario gareeeb el 22 de diciembre de 2026. Empaqueta los pesos originales de la familia KittenTTS 2 (variantes nano, pico y mini) de KittenML y de Kokoro-82M de hexgrad en un formato propietario (`.ktw`, `.ktv`, `.ktf`) consumible directamente desde disco por la biblioteca Bokbok, escrita en Rust y con bindings para Swift, Kotlin y C. El objetivo es síntesis de voz en inglés completamente offline en dispositivos móviles (Android e iOS) y en CPU/ARM64, sin red ni servidores.

La relevancia es práctica: los pesos mantienen la precisión original en 32 bits y solo se reorganizan; no se cuantizan ni se reentrenan. Esto permite reutilizar el modelo en aplicaciones móviles nativas con un runtime ligero, pero limita el uso a esa biblioteca concreta. El paquete incluye además un frontend de texto en inglés (`en_frontend.ktf`) que reúne diccionarios y modelos auxiliares para fonetizar.

Las variantes difieren en tamaño y calidad: nano ocupa 95 MB con 10 voces, pico 55 MB con 4 voces, mini 355 MB con 11 voces y Kokoro 364 MB con 28 voces en inglés. mini y Kokoro requieren aproximadamente ocho veces más cómputo que nano, lo que condiciona su viabilidad en hardware móvil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el paquete es una reorganización de pesos; no se describe la arquitectura interna) |
| Parametros totales | No disponible (tamaños de ficheros: nano 95 MB, pico 55 MB, mini 355 MB, Kokoro 364 MB) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (modelo de texto a voz, no de texto generativo) |
| Tipos de cuantizacion | Ninguno (los pesos son los 32 bits originales reorganizados; no se cuantiza) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ktw`, `.ktv`, `.ktf` (formato propietario de Bokbok); checksums en `SHA256SUMS` |

## Arquitectura y entrenamiento

No hay información sobre la arquitectura interna de los modelos subyacentes en la documentación disponible. El paquete no entrena ni afina: los pesos son los originales en 32 bits de KittenML/kitten-tts-2-nano, pico y mini (KittenML) y hexgrad/Kokoro-82M (hexgrad), reorganizados para que la biblioteca Bokbok los consuma directamente desde disco sin copia intermedia ni conversión.

El único artefacto adicional es `en_frontend.ktf`, que agrupa diccionarios y modelos pequeños para convertir texto en inglés a fonemas. No se menciona RLHF, DPO, número de tokens de entrenamiento, composición del dataset ni innovaciones como decodificación especulativa o atención lineal. Los modelos base de los que parte el paquete (KittenTTS 2 y Kokoro 82M) son modelos compactos de síntesis de voz orientados a ejecución en CPU.

## Capacidades

- Síntesis de voz en inglés completamente offline, sin conexión a red ni envío de texto a servidores.
- Ejecución en CPU y ARM64, pensada para Android e iOS mediante los paquetes Swift y Kotlin de Bokbok.
- Voces seleccionables por variante: nano con 10 voces (Eleanor, Martha, Serena, Iris, Grace, Edith, Otis, Vincent, Max, Danny); pico con 4 (Eleanor, Edith, Otis, Frank); mini con 11 (las anteriores más Diana); Kokoro con las 28 voces en inglés de Kokoro 1.0, empezando por `af_heart`.
- Manejo de números, horas, decimales y símbolos en lectura (documentado en ejemplos con fechas, horas y precios).
- Llamada desde Rust (`bokbok::BokbokTts::open`, `synthesize`, `write_wav`) y desde línea de comandos (`bokbok-say`).
- No soporta: generación de texto, razonamiento, código, tool calling, agentes, visión, audio de entrada, ni idiomas distintos del inglés.

## Casos de uso

- Aplicaciones móviles de lectura en voz alta: integrar Bokbok con `nano` (95 MB) en una app Android o iOS para leer artículos, correos o notas en inglés sin red, manteniendo el texto en el dispositivo.
- Asistentes de accesibilidad: transcribir a voz indicaciones de navegación o pantalla para usuarios con discapacidad visual, usando `pico` (55 MB) para minimizar el peso del paquete y el consumo de batería.
- Lectura de datos estructurados: convertir fechas, horas y precios a voz natural aprovechando el manejo documentado de números y símbolos, por ejemplo en confirmaciones de pedidos o alertas de cartera.
- Aprendizaje de idiomas: practicar comprensión auditiva en inglés con las 28 voces de Kokoro para contrastar acentos y métricas de habla.
- Prototipado rápido con CLI: generar archivos WAV con `bokbok-say` para audiolibros, guiones o pruebas de UX antes de integrar en la app.
- Privacidad en entornos sensibles: leer mensajes de salud o financieros en voz alta en un dispositivo médico sin enviar datos a servidores externos.
- Material educativo offline en aulas con baja conectividad: usar `mini` en tabletas para narrar lecciones en inglés sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor enlaza mediciones de velocidad en Android del proyecto Bokbok (`docs/results.md`), pero no se han reproducido cifras concretas en esta ficha.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (según tamaño de ficheros): `nano` 95 MB, `pico` 55 MB, `mini` 355 MB, `Kokoro` 364 MB, más el frontend `en_frontend.ktf`.
- GPU recomendadas: no se especifica ningún modelo de GPU concreto; el enfoque es CPU y ARM64 en móviles, y GPU móvil opcional para `mini` y Kokoro en Android.
- Compatibilidad con GPU de consumo: no disponible (no se documenta soporte en RTX 4090, A100, H100 ni similares).
- Opciones de despliegue: biblioteca Bokbok con bindings Swift, Kotlin, Rust y C; comando `bokbok-say`; librería `kittentts` en Hugging Face. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada; el autor remite a las mediciones del repositorio de Bokbok.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kitten Oxide (nano/pico/mini) | No disponible; ficheros 55-355 MB | Inglés | Apache-2.0 | Hugging Face (gareeeb/kitten-oxide) | Conversión propietaria; requiere Bokbok |
| KittenML/kitten-tts-2-mini | No disponible | Inglés | Apache-2.0 (según model card) | Hugging Face (KittenML) | Base original del paquete |
| hexgrad/Kokoro-82M | 82 M | Inglés | Apache-2.0 (según model card) | Hugging Face (hexgrad) | Base original con 28 voces; aquí empaquetado como `kokoro` |
| Piper TTS | No disponible | Múltiples | MIT (según proyecto) | Repositorios del proyecto | Alternativa offline ampliamente usada; no se compara en benchmarks en esta ficha |

Los datos de rendimiento no permiten una comparación cuantitativa entre opciones; la diferencia principal está en el formato de empaquetado y la biblioteca objetivo.

## Limitaciones y advertencias

- El paquete solo funciona con la biblioteca Bokbok; no se puede cargar directamente con transformers, llama.cpp u otros runtimes sin conversión.
- Solo soporta inglés. No admite otros idiomas ni texto mixto en otros alfabetos.
- Las voces británicas de Kokoro (ocho voces) leen con pronunciación estadounidense según el autor.
- No está cuantizado: los ficheros son más grandes que una versión cuantizada del mismo modelo.
- `mini` y Kokoro requieren aproximadamente ocho veces más cómputo que `nano`, lo que puede hacerlos inviables sin GPU móvil.
- El frontend de texto puede cometer errores de pronunciación en nombres propios, siglas o tecnicismos no cubiertos por el diccionario.
- Se debe distribuir `NOTICE.md` y la carpeta `licenses` con la app: los datos de texto provienen de varios proyectos con licencias Apache-2.0, MIT y BSD.
- No es un lanzamiento oficial de KittenML ni de hexgrad; para producción conviene revisar la trazabilidad y las actualizaciones del proyecto Bokbok.

## Enlaces

- Hugging Face: https://huggingface.co/gareeeb/kitten-oxide
- Repositorio Bokbok: https://github.com/whyisitworking/bokbok
- Mediciones de Bokbok: https://github.com/whyisitworking/bokbok/blob/main/docs/results.md
- Modelo base KittenTTS 2 nano: https://huggingface.co/KittenML/kitten-tts-2-nano
- Modelo base KittenTTS 2 pico: https://huggingface.co/KittenML/kitten-tts-2-pico
- Modelo base KittenTTS 2 mini: https://huggingface.co/KittenML/kitten-tts-2-mini
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
