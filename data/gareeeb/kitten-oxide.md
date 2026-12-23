# gareeeb/kitten-oxide

## Resumen

kitten-oxide es una conversión independiente de los modelos de síntesis de voz KittenTTS 2 (variantes nano y pico) de KittenML, empaquetada en un formato propietario (`ktw`/`ktv`/`ktf`) diseñada para funcionar exclusivamente con la librería Rust del mismo nombre. El objetivo es ejecutar text-to-speech en inglés de forma completamente offline sobre la CPU de un teléfono (Android e iOS, arquitecturas ARM64), sin red ni GPU, orientado a despliegues en el borde (edge) y dispositivos móviles.

Los pesos son los originales de KittenML en 32 bits, reorganizados para que la librería los lea directamente desde disco; no se ha reentrenado ni cuantizado nada. El paquete nano ocupa unos 95 MB en disco y ofrece diez voces (Eleanor, Martha, Serena, Iris, Grace, Edith, Otis, Vincent, Max y Danny); el paquete pico ocupa unos 55 MB y ofrece cuatro voces (Eleanor, Edith, Otis y Frank). La licencia es Apache-2.0, heredada de los modelos base.

Es relevante para desarrolladores móviles que necesitan TTS local con requisitos de privacidad estrictos (los datos nunca salen del dispositivo) y sin dependencias de servicios en la nube, a cambio de aceptar el formato propietario y la dependencia de una librería Rust concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base KittenTTS 2 nano/pico; arquitectura interna no detallada en la información proporcionada) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica / no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | Ninguna: pesos originales en 32 bits, sin cuantizar |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Propietario de kitten-oxide: `.ktw`, `.ktv`, `.ktf` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna de KittenTTS 2 nano y pico en la información proporcionada. Lo que sí se indica es que kitten-oxide no introduce cambios en el entrenamiento: los pesos son los de KittenML en 32 bits, simplemente reorganizados para que la librería Rust los lea directamente desde disco. No hubo reentrenamiento ni cuantización.

El fichero `en_frontend.ktf` agrupa los diccionarios y modelos auxiliares que convierten texto en inglés a representaciones fonéticas o de sonido; es común a las variantes nano y pico. Los datos de texto empleados en el desarrollo original provienen de varios proyectos con licencias Apache-2.0, MIT y BSD, detallados en el fichero `NOTICE.md` del repositorio.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés, ejecutada íntegramente en CPU, sin conexión de red.
- Diez voces en la variante nano (Eleanor, Martha, Serena, Iris, Grace, Edith, Otis, Vincent, Max, Danny) y cuatro en pico (Eleanor, Edith, Otis, Frank).
- Manejo de números, fechas, horas y símbolos monetarios en la entrada (según los ejemplos de audio de la model card: "Dec. 22nd, 2026 at 3:45 pm, the price rose 12.5% to $1,299.99").
- Salida en WAV mediante la API de la librería (`write_wav`) o la herramienta de línea de comandos `kitten-say`.
- Ejecución en Android e iOS sobre ARM64, y en general en CPU.
- No se indica soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento; es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de notificaciones y mensajes en aplicaciones móviles: la librería sintetiza texto a WAV en la CPU del teléfono, de modo que el contenido de las notificaciones no requiere enviarse a ningún servidor externo.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla o apps de asistencia que necesitan TTS local con baja dependencia de red y consumo moderado de almacenamiento (55-95 MB).
- Asistentes de voz offline en vehículos o entornos sin cobertura: el modelo funciona sin red, por lo que es adecuado para navegadores o sistemas embebidos que deben locutar instrucciones sin conectividad.
- Aplicaciones de privacidad estricta (sanidad, banca, legal): el procesamiento local garantiza que el texto del usuario nunca abandona el dispositivo, cumpliendo requisitos de residencia de datos.
- Contenido educativo o de idiomas en inglés: generación de audios de práctica con voces variadas (diez en nano) para ejercicios de pronunciación o lectura.
- Prototipado y demos en Rust: el ejemplo de API (`KittenTts::open` + `synthesize`) y la CLI `kitten-say` permiten integrar TTS en herramientas de escritorio o scripts de generación de audio por lotes.
- Sistemas de megafonía o kioscos embebidos con CPU ARM: el paquete pico (55 MB, cuatro voces) reduce huella de almacenamiento y es adecuado para dispositivos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia se ejecuta en CPU.
- Almacenamiento: 95 MB para el paquete nano (tres ficheros: `nano.ktw`, `nano_en.ktv`, `en_frontend.ktf`) y 55 MB para pico (`pico.ktw`, `pico_en.ktv`, `en_frontend.ktf`).
- CPU objetivo: ARM64 en Android e iOS; no se especifican requisitos mínimos de núcleos ni frecuencia.
- GPU: no requerida; no se menciona aceleración GPU.
- Despliegue: exclusivamente mediante la librería Rust `kitten-oxide` (API `KittenTts::open`/`synthesize`) o la CLI `kitten-say`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano en disco | Voces | Idiomas | Licencia | Formato / runtime |
|---|---|---|---|---|---|---|
| kitten-oxide (nano) | TTS | 95 MB | 10 | Inglés | Apache-2.0 | `.ktw`/`.ktv`/`.ktf`, librería Rust propia |
| kitten-oxide (pico) | TTS | 55 MB | 4 | Inglés | Apache-2.0 | `.ktw`/`.ktv`/`.ktf`, librería Rust propia |
| KittenML/kitten-tts-2-nano | TTS (base) | No disponible | No disponible en la información | Inglés | Apache-2.0 | Formato original de KittenML |
| KittenML/kitten-tts-2-pico | TTS (base) | No disponible | No disponible en la información | Inglés | Apache-2.0 | Formato original de KittenML |

La comparación con otros motores TTS (Piper, Coqui, etc.) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay soporte multilingüe.
- Los ficheros funcionan únicamente con la librería Rust `kitten-oxide`; no son compatibles con otros runtimes TTS.
- Es una conversión independiente, no una publicación oficial de KittenML; la autoría del empaquetado es de `gareeeb`.
- No se han publicado métricas objetivas de calidad (MOS, WER, latencia) en la información disponible.
- Al ser pesos de 32 bits sin cuantizar, el tamaño en disco (55-95 MB) es mayor que el de alternativas cuantizadas; no se ofrece versión cuantizada.
- La licencia Apache-2.0 obliga a distribuir `NOTICE.md` y la carpeta `licenses` junto con la aplicación, según indica la model card; los datos de texto provienen de proyectos con licencias Apache-2.0, MIT y BSD.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de uso en producción.
- No se detallan sesgos de las voces ni comportamiento ante texto fuera de dominio (siglas, idiomas mezclados, caracteres no ingleses).

## Enlaces

- Hugging Face: https://huggingface.co/gareeeb/kitten-oxide
- Modelo base nano: https://huggingface.co/KittenML/kitten-tts-2-nano
- Modelo base pico: https://huggingface.co/KittenML/kitten-tts-2-pico
- Ficheros TTS: https://huggingface.co/gareeeb/kitten-oxide/tree/main/tts
- Checksums: https://huggingface.co/gareeeb/kitten-oxide/blob/main/SHA256SUMS
- Aviso de licencias: https://huggingface.co/gareeeb/kitten-oxide/blob/main/NOTICE.md
