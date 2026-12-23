# apologize-raw/speaknspell-raw

## Resumen

Speak & Spell Raw (`speaknspell_mitch`, checkpoint e274) es un modelo de síntesis de voz neuronal (text-to-speech) en inglés, desarrollado por el proyecto `apologize-raw` para el proyecto musical de industrial/nu-metal Apologize. Se construye sobre la arquitectura Piper VITS en formato ONNX y recrea el timbre y la cadencia del sintetizador de voz original de la consola Texas Instruments Speak & Spell (voz Mitch y cartuchos originales en inglés), pero a diferencia de un emulador de ROM o de una librería de muestras, sintetiza texto inglés arbitrario, incluidas palabras que no existían en el vocabulario del hardware original.

El modelo es de un solo hablante, con salida limpia a 22.050 Hz mono, y está pensado para combinarse opcionalmente con emulación DSP del chip TMS5100 y del altavoz (por ejemplo, dentro del plugin VST3 SPEAK & SPELL RAW). Su relevancia práctica es doble: por un lado, ofrece una voz retro reconocible para diseño sonoro y producción musical; por otro, es un modelo TTS extremadamente ligero (20,74 MB en INT8) que puede ejecutarse offline en CPU con Piper.

El repositorio ocupa unos 0,1 GB y no registra descargas ni likes en el momento de la consulta. La licencia es MIT y el idioma soportado es únicamente inglés (`en-us`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper VITS (single-speaker), formato Piper 1.5.0 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (TTS por frase, no modelo de contexto) |
| Tipos de cuantizacion | FP32 y INT8 dinamica (lineales cuantizadas, convoluciones del vocoder HiFi-GAN en FP32) |
| Idiomas soportados | Ingles (`en-us`) con fonemizador `espeak` |
| Licencia | MIT |
| Formato de pesos | ONNX (`speaknspell_mitch_int8.onnx`, `speaknspell_mitch_fp32.onnx`) + configuracion JSON de Piper |

Datos adicionales de la ficha del modelo:

| Parametro | Valor |
|---|---|
| Checkpoint | Epoca 274 (`e274`) |
| Frecuencia de muestreo | 22.050 Hz, PCM 16 bits, mono |
| `hop_length` | 256 |
| Vocabulario de simbolos | 256 (`num_symbols`), 166 entradas activas en `phoneme_id_map` |
| Hablantes | 1 (`default_speaker_id: 0`) |
| Parametros de inferencia por defecto | `noise_scale: 0.667`, `length_scale: 1.0`, `noise_w: 0.8` |
| Tamano INT8 | 20,74 MB (21.743.570 bytes) |
| Tamano FP32 | 60,57 MB |

## Arquitectura y entrenamiento

El modelo emplea Piper VITS, una arquitectura de TTS neuronal de tipo VITS (variational inference with adversarial learning for end-to-end text-to-speech) implementada en el ecosistema Piper y exportada a ONNX. Incluye un codificador de texto/fonemas, un decodificador acústico y un vocoder HiFi-GAN que genera la forma de onda directamente a 22.050 Hz. La entrada de texto se convierte a fonemas mediante `espeak` en variante `en-us`.

El entrenamiento consistió en un ajuste fino (fine-tuning) de Piper VITS partiendo de un warm start del modelo `en_US/ryan/medium`, con destilación de timbre mediante Seed-VC, ejecutado en Kaggle con 2×T4. El corpus combina los cartuchos originales en inglés del Speak & Spell con un corpus ampliado ajustado al timbre del TMS5100. Las estadísticas de fonemas del corpus son: 88.405 tokens de fonemas, 52 fonemas y marcadores únicos, 9.150 espacios (límites de palabra), 2.844 comas, 1.880 puntos, 200 signos de interrogación, 92 signos de exclamación, 10.541 marcas de acento primario (`ˈ`), 716 de acento secundario (`ˌ`) y 3.685 marcas de longitud (`ː`). Según el autor, en la época 274 el modelo generaliza a frases no vistas sin sobreajuste ni artefactos de bucle.

La cuantización INT8 es dinámica y "segura": se cuantizan las capas lineales (`MatMul`/`Gemm`) mientras las capas convolucionales del vocoder HiFi-GAN permanecen en FP32 para evitar ringing en alta frecuencia y degradación de timbre. En las pruebas A/B del autor (7,13 s en FP32 frente a 7,17 s en INT8) las diferencias sonoras son prácticamente indistinguibles al oído.

## Capacidades

- Síntesis de voz (TTS) offline en inglés a partir de texto arbitrario, no limitada al vocabulario del hardware original.
- Fonemización automática con `espeak` (`en-us`), incluyendo manejo de acentos, longitud vocálica y puntuación.
- Control fino del habla mediante `length_scale` (velocidad y articulación), `noise_scale` (variación de tono y timbre) y `noise_w` (uniformidad de duraciones de fonema).
- Modo de diseño sonoro: con `length_scale` entre 3,0 y 4,0 genera drones robóticos de cámara lenta directamente en el modelo neuronal, sin artefactos de time-stretch de DAW.
- Salida limpia sin distorsión de altavoz incorporada, pensada para encadenarse a emulación DSP del TMS5100.
- Integración con Piper CLI y con la librería Python `piper-tts`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento: es exclusivamente un modelo TTS.

## Casos de uso

- Diseño sonoro y producción musical: generar locuciones con timbre de Speak & Spell para temas de industrial, nu-metal o electrónica retro, usando `length_scale` alto para drones y texturas; el modelo sintetiza cualquier frase, no solo las del cartucho original.
- Plugin VST3 y apps móviles: el archivo INT8 de 20,74 MB se integra en el plugin SPEAK & SPELL RAW y en su wrapper móvil, donde la voz limpia se procesa después con la emulación del TMS5100 y del altavoz.
- Efectos de voz para videojuegos y mods: NPCs o terminales retro que pronuncian texto dinámico generado en tiempo de ejecución, algo imposible con muestras pregrabadas del hardware original.
- Instalaciones artísticas y juguetes electrónicos: TTS offline en hardware de bajos recursos (Raspberry Pi, microcontroladores con Piper) gracias al tamano reducido del ONNX INT8 y a la inferencia en CPU.
- Maquetas de locución y prototipado rápido: generar guiones de voz con una estética concreta antes de contratar locución real, ajustando velocidad y cadencia con `length_scale` y `noise_scale`.
- Accesibilidad y lectura de texto con estética retro: lectura en voz alta de mensajes o interfaces con una voz característica, en entornos sin conexión y sin dependencias de servicios en la nube.
- Investigación en destilación de timbre: el pipeline (warm start desde `en_US/ryan/medium` + Seed-VC) sirve como referencia reproducible para clonar timbres de hardware antiguo con Piper VITS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos comparativos aportados por el autor son las pruebas A/B de cuantización:

| Prueba | Formato | Duracion | Observacion |
|---|---|---|---|
| `test_fp32_clean.wav` | FP32 | 7,13 s | Referencia de calidad |
| `test_int8_clean.wav` | INT8 | 7,17 s | Diferencias tonales y acústicas despreciables al oído |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en inferencia; el modelo INT8 ocupa 20,74 MB y el FP32 60,57 MB, por lo que cabe holgadamente en cualquier GPU consumer e incluso se ejecuta en CPU.
- GPU recomendadas: no se requieren GPU dedicadas; el entrenamiento se realizó en 2×T4 (Kaggle), pero la inferencia funciona en CPU. Cualquier RTX consumer (por ejemplo, RTX 3060 o superior) es más que suficiente y no aporta ventaja significativa frente a CPU para este tamano.
- Cabe en GPU consumer: sí, en cualquier modelo, y también en Raspberry Pi y dispositivos móviles.
- Opciones de despliegue: Piper CLI (`piper --model ... --output_file ...`), librería Python `piper-tts` (`PiperVoice.load` + `synthesize`), y a través de ONNX Runtime en aplicaciones propias; también dentro del plugin VST3 SPEAK & SPELL RAW y su wrapper móvil.
- Latencia y throughput: no disponibles de forma oficial; el autor solo documenta duraciones de muestra (7,13 s de audio FP32 y 7,17 s INT8 para la misma frase de benchmark).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Speak & Spell Raw (`speaknspell_mitch`) | Piper VITS TTS, 1 hablante | 20,74 MB INT8 / 60,57 MB FP32 | Texto por frase, `en-us` | Ingles | MIT | Hugging Face (0 descargas, 0 likes en la consulta) |
| Piper `en_US/ryan/medium` | Piper VITS TTS, 1 hablante | no disponible | Texto por frase, `en-us` | Ingles | no disponible | Repositorio oficial de voces Piper |
| Emuladores de ROM / muestras del Speak & Spell | Reproduccion de muestras | no disponible | Vocabulario fijo del hardware | Ingles | depende del proyecto | Diversos proyectos de emulacion |
| Otros TTS neuronales genericos (por ejemplo, modelos VITS multihablante) | VITS / TTS neuronal | variable (decenas a cientos de MB) | Texto por frase, multilingue segun modelo | Variable | variable | Hugging Face / repositorios |

La diferencia clave frente a Piper `en_US/ryan/medium` (su warm start) es el timbre destilado hacia el TMS5100 y el ajuste del corpus; frente a emuladores o librerías de muestras, la capacidad de sintetizar texto arbitrario. No se dispone de datos de benchmarks objetivos para comparar calidad frente a estas alternativas.

## Limitaciones y advertencias

- Un solo idioma (`en-us`): el texto en otros idiomas se fonemizará de forma incorrecta.
- Un solo hablante (`default_speaker_id: 0`): no hay control de identidad vocal más allá de los parámetros de estilo.
- Es un modelo TTS, no un LLM: no tiene contexto conversacional, razonamiento, tool calling ni capacidad multilingüe.
- La calidad depende del fonemizador `espeak`; palabras poco comunes, siglas o extranjerismos pueden pronunciarse de forma impredecible.
- Riesgo de artefactos en frases muy largas o con puntuación atípica; el autor solo valida la generalización en frases de prueba.
- La cuantización INT8 mantiene el vocoder en FP32; si se recuantiza manualmente el modelo completo, puede aparecer ringing en alta frecuencia y pérdida de timbre.
- El timbre está deliberadamente ajustado al TMS5100; no es una voz naturalista y puede no ser adecuada para aplicaciones de locución convencional.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las condiciones de los datos de entrenamiento originales (cartuchos de Texas Instruments) si el uso es comercial.
- El repositorio no tiene descargas ni likes registrados; no hay evidencia externa de validación por la comunidad.
- El modelo está vinculado a un proyecto musical concreto (Apologize); su mantenimiento futuro no está garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/apologize-raw/speaknspell-raw
- README en ruso: README_RU.md (referenciado en la model card, dentro del repositorio)
- Proyecto Apologize (Telegram): https://t.me/Apologize_Raw
- Muestras de audio: carpeta `samples/` del repositorio (`apologize_fp32_clean.wav`, `test_fp32_clean.wav`, `test_int8_clean.wav`)
- Modelos: `models/speaknspell_mitch_int8.onnx`, `models/speaknspell_mitch_fp32.onnx` y sus JSON de configuración
- Piper (ecosistema y CLI): no se proporciona URL en la informacion disponible
- Seed-VC (destilacion de timbre): no se proporciona URL en la informacion disponible
