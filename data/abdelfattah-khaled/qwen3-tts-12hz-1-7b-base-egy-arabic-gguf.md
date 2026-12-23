# abdelfattah-khaled/Qwen3-TTS-12Hz-1.7B-Base-Egy-Arabic-GGUF

## Resumen

`abdelfattah-khaled/Qwen3-TTS-12Hz-1.7B-Base-Egy-Arabic-GGUF` es una conversión a formato GGUF del modelo de síntesis de voz `itshamdi404/Egy_Arabic_Qwen3-TTS-12Hz-1.7B-Base`, un ajuste fino de `Qwen/Qwen3-TTS-12Hz-1.7B-Base` especializado en árabe egipcio (masri). El modelo original fue entrenado por Hamdi Mohamed; este repositorio únicamente reempaqueta los pesos para el motor de audio `audio.cpp`, el usado por Cogly.

Se trata de un modelo de text-to-speech de 1.700 millones de parámetros con un codec de audio a 12 Hz, distribuido como un único archivo GGUF cuantizado en Q8_0 de aproximadamente 2,8 GB. El archivo incluye tanto los pesos del talker como los del tokenizador de voz, además de la configuración y el tokenizador de texto, de modo que puede cargarse de forma autónoma.

Su relevancia radica en que ofrece una vía de ejecución en CPU mediante `audio.cpp` para un modelo TTS de calidad conversacional en un dialecto árabe poco cubierto por los modelos generalistas, con licencia Apache-2.0. Conviene señalar que el repositorio no registra descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en Qwen3-TTS-12Hz (talker + codec de voz a 12 Hz); detalles internos no disponibles |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (única publicada en este repositorio) |
| Idiomas soportados | Árabe (variante egipcia / masri) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un único archivo con namespaces `model_weights` y `speech_tokenizer_weights`) |
| Tamano del repo | 2,8 GB |
| Frecuencia del codec | 12 Hz |
| Speaker incluido | `egyptian_speaker` (id 3000), embebido en la tabla de embeddings del codec |

## Arquitectura y entrenamiento

El modelo subyacente es un fine-tune de `Qwen/Qwen3-TTS-12Hz-1.7B-Base`, un sistema de síntesis de voz que combina un modelo de lenguaje (talker) con un codec de audio que opera a 12 Hz. La conversión a GGUF conserva dos espacios de nombres de tensores: `model_weights` para el talker y `speech_tokenizer_weights` para el codec, además de incrustar `config.json`, `generation_config.json`, los ficheros del tokenizador y la especificación del modelo de `audio.cpp`.

El ajuste fino fue realizado por Hamdi Mohamed sobre el checkpoint base de Qwen para adaptarlo al árabe egipcio. Un detalle técnico relevante es que el checkpoint no incluye una entrada `arabic` en `codec_language_id`: el autor lo entrenó sin añadir un token de idioma árabe, por lo que el parámetro `--language arabic` es rechazado y debe usarse `--language auto`. El identificador de hablante `egyptian_speaker` (3000) está embebido en la tabla de embeddings del codec. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en árabe egipcio a partir de texto en árabe.
- Generación de audio a 12 Hz mediante codec de voz integrado.
- Voz de hablante egipcio predefinida (`egyptian_speaker`, id 3000).
- Ejecución en CPU a través de `audio.cpp` (backend `cpu` en el ejemplo de uso).
- Carga autónoma en un único archivo GGUF con configuración y tokenizador embebidos.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- **Locución de contenido en árabe egipcio**: generar narraciones o voces en off para vídeos, pódcast o audiolibros dirigidos a audiencias egipcias, usando el hablante `egyptian_speaker` embebido y ejecutando el modelo en CPU con `audio.cpp`.
- **Asistentes de voz para atención al cliente**: integrar el modelo en un pipeline de TTS para responder en dialecto egipcio, aprovechando la licencia Apache-2.0 para uso comercial sin restricciones de atribución más allá de la citación del modelo original.
- **Accesibilidad y lectura de texto**: convertir textos en árabe egipcio (noticias, documentos, mensajes) a audio para usuarios con discapacidad visual o para consumo en movilidad, con despliegue local en CPU.
- **Prototipado de aplicaciones de voz**: probar flujos de TTS en un entorno de desarrollo sin GPU, gracias a la cuantización Q8_0 de 2,8 GB y al backend CPU de `audio.cpp`.
- **Doblaje y localización de contenido**: generar pistas de voz en árabe egipcio para vídeos o materiales formativos, usando el modelo como componente de un pipeline de postproducción.
- **Integración en agentes conversacionales**: combinar el modelo con un LLM para construir asistentes de voz en dialecto egipcio, donde el TTS recibe el texto generado y produce el audio de respuesta.
- **Investigación en TTS dialectal**: servir como punto de partida para experimentos de síntesis de voz en variantes del árabe, al estar disponible en formato GGUF y con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM/RAM estimada**: el archivo GGUF Q8_0 ocupa aproximadamente 2,8 GB; en ejecución en CPU se requiere RAM suficiente para cargar esos pesos más el overhead del runtime (no se especifica cifra exacta).
- **GPU recomendadas**: no disponible; el ejemplo de uso emplea `--backend cpu`, por lo que no se documenta un backend GPU.
- **Compatibilidad con GPU de consumo**: no disponible; el modelo está pensado para ejecución en CPU con `audio.cpp`.
- **Opciones de despliegue**: `audio.cpp` (`audiocpp_cli` con `--task tts --family qwen3_tts`), usando el archivo `qwen3-tts-12hz-1.7b-egy-arabic-q8_0.gguf`.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base es `Qwen/Qwen3-TTS-12Hz-1.7B-Base` (mismo tamaño y arquitectura, sin ajuste a árabe egipcio) y el checkpoint intermedio es `itshamdi404/Egy_Arabic_Qwen3-TTS-12Hz-1.7B-Base` (safetensors, mismo modelo antes de la conversión a GGUF). No se conocen alternativas comparables con datos verificables.

## Limitaciones y advertencias

- **Idioma**: el modelo está ajustado únicamente al árabe egipcio; no se documenta soporte para otros idiomas o dialectos.
- **Token de idioma ausente**: no existe entrada `arabic` en `codec_language_id`; usar `--language arabic` provoca error y debe emplearse `--language auto`.
- **Hablante único**: solo se documenta el hablante `egyptian_speaker` (id 3000); no se indica soporte para clonación de voz ni para múltiples hablantes.
- **Cuantización única**: solo se publica Q8_0; no hay variantes de menor precisión para entornos con menos memoria.
- **Riesgo de alucinación**: no se documenta evaluación de fidelidad de la síntesis ni de errores de pronunciación.
- **Licencia**: Apache-2.0, permisiva para uso comercial; el autor solicita citar el modelo original de Hamdi Mohamed.
- **Madurez del repositorio**: sin descargas ni valoraciones registradas; el soporte y mantenimiento no están garantizados.
- **Dependencia de `audio.cpp`**: el formato GGUF está empaquetado específicamente para el runtime `audio.cpp`, por lo que la compatibilidad con otros motores no está garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abdelfattah-khaled/Qwen3-TTS-12Hz-1.7B-Base-Egy-Arabic-GGUF
- Modelo base (safetensors): https://huggingface.co/itshamdi404/Egy_Arabic_Qwen3-TTS-12Hz-1.7B-Base
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Paquetes GGUF de referencia de audio.cpp: https://huggingface.co/audio-cpp/audio.cpp-gguf
