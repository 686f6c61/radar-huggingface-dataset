# kpiya/neutts-mini-1-nepali

## Resumen
`kpiya/neutts-mini-1-nepali` es un modelo de síntesis de voz (text-to-speech) en nepalí derivado por ajuste fino de NeuTTS Mini 1 de Neuphonic. El autor, Kashav Piya, añadió vocabulario, embeddings y soporte de idioma nepalí al backbone y lo entrenó sobre 40 horas de habla en nepalí, manteniendo el decoder original sin cambios. El resultado es un sistema TTS que convierte texto en devanagari en audio de 24 kHz mono, pensado para ejecutarse en dispositivos de gama baja, incluso teléfonos, de forma offline.

El modelo tiene 10.731.473 parámetros de pesos completos según los metadatos del Hub, y el paquete de backbone y decoder en formato GGUF ocupa 75,3 MiB. Es relevante porque cubre un hueco poco atendido: TTS de calidad para nepalí con clonación de voz, licencia abierta y despliegue local en CPU o navegador mediante WebAssembly SIMD. El repositorio incluye un frontend de pronunciación en nepalí y requiere un runtime parcheado de NeuTTS, no una pipeline estándar de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeuTTS Mini 1 (backbone + decoder neuronal, detalles internos no disponibles) |
| Parametros totales | 10.731.473 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF q8_0 (backbone y decoder) |
| Idiomas soportados | nepalí (ne) |
| Licencia | neutts-open-license-1.1 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo parte de `neuphonic/neutts-mini-1` como base y aplica un ajuste fino sobre el backbone, mientras que el decoder se mantiene sin modificar. El autor añadió vocabulario y embeddings específicos para nepalí, además de reglas de pronunciación para devanagari (el repositorio menciona reglas RC2 y RC3 para casos como बढ्यौँ y la consonante final पक्व). El entrenamiento se realizó sobre 40 horas de habla en nepalí. No se han publicado detalles sobre la composición exacta del dataset, el número de tokens de audio, ni si hubo etapas de RLHF o DPO.

La arquitectura concreta del backbone y del decoder no se describe en la información disponible; el paquete distribuido usa GGUF cuantizado a q8_0 y un runtime nativo parcheado de NeuTTS. El modelo soporta clonación de voz mediante un encoder de voz separado (no incluido en el repositorio y sujeto a acceso autorizado en la página de Neuphonic) y perfiles de voz predefinidos como Amelia y Oscar.

## Capacidades
- Síntesis de voz en nepalí a partir de texto en devanagari, con salida en WAV mono a 24 kHz.
- Clonación de voz: permite generar un perfil de voz propio a partir de una grabación de 5 a 8 segundos en mono, 24 kHz, 16 bits PCM.
- Voces predefinidas: Amelia y Oscar, con referencias proporcionadas por Neuphonic.
- Ejecución local en CPU y en navegador mediante WebAssembly SIMD, sin enviar el texto a servidores externos.
- Frontend de pronunciación en nepalí que convierte el texto en símbolos internos del tokenizador.
- No dispone de capacidades de razonamiento, generación de código, visión ni tool calling; es exclusivamente un modelo TTS.

## Casos de uso
- Lectura de texto en nepalí en dispositivos móviles offline: el modelo se integra en una aplicación Android o iOS con el runtime nativo y permite leer noticias, mensajes o documentos en devanagari sin conexión, gracias a que el paquete GGUF ocupa 75,3 MiB.
- Accesibilidad para personas con discapacidad visual: se puede usar para leer en voz alta contenido en nepalí en aplicaciones de lectura de pantalla, con latencia de tiempo real en móviles (factor de tiempo real de 0,554 en un Samsung SM-A146U1).
- Asistentes de voz en nepalí para atención al cliente: el modelo puede generar respuestas habladas en aplicaciones de banca, salud o servicios públicos, con clonación de voz para mantener una identidad de marca consistente.
- Audiolibros y contenido educativo: se pueden generar narraciones de libros de texto o materiales didácticos en nepalí de forma automatizada, usando las voces Amelia u Oscar según el tono deseado.
- Sistemas de megafonía y avisos en entornos con poca conectividad: al ejecutarse en CPU y sin depender de la nube, es adecuado para estaciones, hospitales o transporte público en zonas rurales de Nepal.
- Prototipado de interfaces de voz en el navegador: la demo en Hugging Face Spaces permite probar el modelo con WebAssembly SIMD y descargar los WAV generados, útil para evaluar la calidad antes de integrarlo en producción.
- Generación de contenido multilingüe con voces nepalíes: se puede combinar con pipelines de traducción para producir audio en nepalí a partir de texto en otros idiomas, aunque el modelo solo sintetiza en nepalí.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor sí proporciona datos de velocidad de inferencia:

| Dispositivo | Audio generado | Tiempo de generación | Factor de tiempo real |
|---|---:|---:|---:|
| Samsung SM-A146U1 · Android 15 | 32,58 s | 18,03 s | 0,554 |
| Apple M5 Pro · macOS | 30,90 s | 2,55 s | 0,082 |

Las mediciones se realizaron con la voz Amelia, cinco frases cortas repetidas tres veces, incluyendo la carga del modelo y excluyendo la reproducción y la configuración de voz.

## Requisitos de hardware
- VRAM estimada: no aplica para ejecución en CPU; el paquete GGUF q8_0 de backbone y decoder ocupa 75,3 MiB, por lo que cabe en memoria de cualquier dispositivo moderno.
- GPU recomendadas: no se especifican; el modelo está diseñado para CPU y navegador con WebAssembly SIMD.
- Cabe en GPU consumer: sí, con un consumo de memoria muy reducido (inferior a 1 GB), aunque no se documentan requisitos de GPU.
- Opciones de despliegue: runtime nativo parcheado de NeuTTS (con `build_runtime.sh`), CLI `neutts` con flags `--backbone` y `--decoder`, y demo en navegador mediante WebAssembly SIMD. No funciona directamente con una pipeline estándar de Transformers.
- Latencia y throughput: factor de tiempo real de 0,554 en un Samsung SM-A146U1 (Android 15) y 0,082 en un Apple M5 Pro (macOS), según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kpiya/neutts-mini-1-nepali | 10,7 M | no disponible | nepalí | neutts-open-license-1.1 | Hugging Face, GGUF |
| neuphonic/neutts-mini-1 | no disponible | no disponible | inglés (base) | neutts-open-license-1.1 | Hugging Face |
| Otros TTS en nepalí | no disponible | no disponible | nepalí | no disponible | no disponible |

La comparación directa con otros sistemas TTS en nepalí no está disponible en la información proporcionada. Frente a su modelo base, este ajuste añade soporte de nepalí y un frontend de pronunciación específico, manteniendo el mismo decoder y la misma licencia.

## Limitaciones y advertencias
- Modelo experimental: el autor lo etiqueta como "experimental" en los tags del repositorio, por lo que no se recomienda su uso en producción sin una evaluación exhaustiva.
- Licencia: `neutts-open-license-1.1` es una licencia "other" con condiciones específicas; es necesario revisar el enlace de licencia antes de cualquier uso comercial.
- Dependencia de runtime: no funciona con una pipeline estándar de Transformers; requiere el frontend de nepalí incluido y un runtime parcheado de NeuTTS, además de compilación con CMake y herramientas de línea de comandos de Apple en macOS.
- Clonación de voz: el encoder de voz no está incluido en el repositorio y requiere un cuenta autorizada de Hugging Face y completar los pasos de acceso en la página de Neuphonic. Los perfiles de voz generados deben mantenerse privados.
- Riesgo de alucinación y errores de pronunciación: al ser un modelo TTS, puede producir pronunciaciones incorrectas en palabras poco frecuentes o nombres propios; el autor documenta correcciones específicas en las reglas RC2 y RC3.
- Cobertura lingüística limitada: solo sintetiza en nepalí; no soporta otros idiomas ni mezcla de idiomas.
- Sin benchmarks publicados: no hay datos objetivos de calidad (MOS, WER) que permitan comparar su rendimiento con otros sistemas TTS.
- Sesgos: no se dispone de información sobre sesgos en las voces o en el dataset de entrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kpiya/neutts-mini-1-nepali
- Modelo base: https://huggingface.co/neuphonic/neutts-mini-1
- Demo en navegador: https://huggingface.co/spaces/kpiya/nepali-voice
- Código fuente: https://github.com/kashavpiya/neutts-mini-1-nepali
- Runtime de NeuTTS: https://github.com/neuphonic/neutts
- Licencia: https://huggingface.co/neuphonic/neutts-mini-1/blob/0d00c58515ae2063ef41a9781a64005a0bab6ed0/LICENSE
- Encoder de voz (acceso autorizado): https://huggingface.co/neuphonic/neutts-mini-1/blob/0d00c58515ae2063ef41a9781a64005a0bab6ed0/neutts-voice-encoder-q8_0.gguf
