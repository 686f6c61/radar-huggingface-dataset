# cstr/kitten-tts-nano-0.8-GGUF

## Resumen

KittenTTS Nano 0.8 en formato GGUF es una conversión del modelo de síntesis de voz KittenML/kitten-tts-nano-0.8-fp32, publicada por el usuario cstr para su uso con el runtime nativo de texto a voz `kokoro` de CrispASR. Se trata de un modelo TTS (text-to-speech) muy compacto, con 14.004.540 parámetros y una arquitectura Kokoro de 2 capas con `hidden_dim = 128` y salida iSTFTNet a 24 kHz, empaquetado en un único fichero GGUF de 27 MB.

Su relevancia radica en que permite ejecutar síntesis de voz de forma local y en CPU con un peso mínimo (27 MB en F16), lo que lo hace adecuado para entornos con recursos muy limitados, aplicaciones embebidas, prototipado rápido o pipelines de audio donde la latencia y el consumo de memoria son críticos. El modelo base está publicado bajo licencia Apache-2.0, lo que facilita su integración en productos comerciales.

La ficha se centra en la versión GGUF distribuida por cstr, que incluye además 8 voces preset en inglés (bella, bruno, hugo, jasper, kiki, leo, luna y rosie) en ficheros GGUF independientes de 401 KB cada uno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro (TTS neuronal con salida iSTFTNet a 24 kHz); `general.architecture = kokoro`, `hidden_dim = 128`, `n_layer = 2` |
| Parametros totales | 14.004.540 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; no se documenta ventana de contexto textual) |
| Tipos de cuantizacion | F16 (fichero GGUF de 27 MB); no se documentan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | No disponible en metadatos; las voces preset incluidas son de ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`kitten-tts-nano-0.8-f16.gguf`, 483 tensores) y GGUF de voces (`kokoro-voice`, 401 KB cada uno) |

## Arquitectura y entrenamiento

La arquitectura declarada en el GGUF es `kokoro`, con `hidden_dim = 128` y `n_layer = 2`, y una etapa de síntesis iSTFTNet que produce audio a 24 kHz. El fichero principal contiene 483 tensores. Las voces se distribuyen como ficheros GGUF separados con arquitectura `kokoro-voice` y una identidad de hablante sintética.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas del entrenamiento en la información proporcionada. El modelo base es KittenML/kitten-tts-nano-0.8-fp32 (revisión fijada `e73cfb095bd949c786ccdcf3b8ab04eb36c47442`), y esta publicación es una conversión a GGUF para el runtime `kokoro` de CrispASR.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, con salida de audio a 24 kHz mediante iSTFTNet.
- Voces preset en inglés: bella, bruno, hugo, jasper, kiki, leo, luna y rosie, cada una en su propio fichero GGUF.
- Ejecución en CPU mediante el runtime nativo `kokoro` de CrispASR (se documenta una prueba de humo en CPU).
- Generación de audio verificada: la prueba con la voz bella y el texto `"həloʊ wɜːld."` produjo 44.400 muestras (1,85 s a 24 kHz), RMS 0,0852 (-21,4 dBFS), pico 0,6521 y 0 muestras no finitas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento (etiquetas think) en la información disponible.

## Casos de uso

- Síntesis de voz local en CPU: el modelo pesa 27 MB en F16 y se ejecuta con el runtime `kokoro` de CrispASR, por lo que puede integrarse en aplicaciones de escritorio o servidores sin GPU para generar locuciones a 24 kHz.
- Lectura de notificaciones y avisos en aplicaciones: con 8 voces preset en inglés y un peso mínimo, es adecuado para leer mensajes cortos en tiempo real en dispositivos con recursos limitados.
- Prototipado de asistentes de voz: permite validar pipelines de texto a audio (por ejemplo, combinados con ASR) antes de invertir en modelos TTS más grandes.
- Generación de audio para pruebas automatizadas: el fichero GGUF de 27 MB y las voces de 401 KB facilitan incluirlo en contenedores o CI para generar audio sintético de prueba.
- Sistemas embebidos y edge computing: el tamaño reducido (27 MB) y la ejecución en CPU lo hacen viable en dispositivos con poca memoria y sin acelerador.
- Accesibilidad: lectura en voz alta de contenido textual en inglés con voces diferenciadas (masculinas y femeninas) para interfaces de usuario.
- Doblaje o narración de contenido corto en inglés: las 8 voces permiten alternar hablantes en guiones breves sin cargar modelos adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única verificación documentada es la prueba de humo en CPU con el runtime `kokoro` de CrispASR: 44.400 muestras (1,85 s a 24 kHz), RMS 0,0852 (-21,4 dBFS), pico 0,6521 y 0 muestras no finitas para el texto `"həloʊ wɜːld."` con la voz bella.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; el fichero GGUF principal ocupa 27 MB en F16 y cada voz 401 KB, por lo que el modelo cabe holgadamente en memoria RAM de cualquier equipo.
- GPU recomendadas: no se documentan requisitos de GPU; la verificación publicada se realizó en CPU con el runtime `kokoro` de CrispASR.
- Cabe en GPU consumer: sí, por tamaño (27 MB), aunque no se documenta soporte GPU específico en la información disponible.
- Opciones de despliegue: runtime nativo `kokoro` de CrispASR (verificado en CPU); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput estimados: no disponibles; solo se conoce que la prueba de humo generó 1,85 s de audio a 24 kHz en CPU, sin datos de tiempo de ejecución.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base es KittenML/kitten-tts-nano-0.8-fp32 (mismos 14.004.540 parámetros, licencia Apache-2.0), del que esta publicación es una conversión a GGUF.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| cstr/kitten-tts-nano-0.8-GGUF | 14.004.540 | No disponible | GGUF (F16) | Apache-2.0 | Conversión para CrispASR, 8 voces preset en inglés |
| KittenML/kitten-tts-nano-0.8-fp32 | 14.004.540 | No disponible | FP32 | Apache-2.0 | Modelo base original |
| Otros modelos TTS | No disponible | No disponible | No disponible | No disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo TTS entrenado presumiblemente con datos en inglés, la calidad y naturalidad en otros idiomas no está garantizada.
- Riesgo de alucinación: en TTS el riesgo se traduce en pronunciación incorrecta o artefactos de audio; no se documentan métricas de calidad (MOS, WER) en la información disponible.
- Limitaciones de contexto o idioma: los idiomas soportados no están documentados en los metadatos; las 8 voces preset incluidas son de inglés. No se especifica longitud máxima de texto de entrada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; el modelo base también es Apache-2.0.
- Caveats para producción: la única verificación publicada es una prueba de humo en CPU con una frase corta; no hay datos de latencia, throughput ni calidad subjetiva. El runtime objetivo es el `kokoro` nativo de CrispASR, por lo que la portabilidad a otros motores no está documentada. El repositorio figura con tamaño 0.0 GB en los metadatos del Hub, lo que puede indicar que los ficheros no están reflejados en esa métrica o que el cálculo no se ha actualizado.

## Enlaces

- Hugging Face (esta publicación): https://huggingface.co/cstr/kitten-tts-nano-0.8-GGUF
- Modelo base: https://huggingface.co/KittenML/kitten-tts-nano-0.8-fp32
- Runtime CrispASR: https://github.com/CrispStrobe/CrispASR
