# eddiegulay/era-swahili-tts

## Resumen

Era es un modelo de síntesis de voz (text-to-speech) para suajili tanzano, desarrollado por el usuario eddiegulay como un ajuste fino de NeuTTS Mini 1 de Neuphonic. Con 37 millones de parámetros y aproximadamente 128 MB por versión, está diseñado para ejecutarse en CPU convencional y generar audio a 24 kHz, lo que lo hace accesible para despliegues sin GPU.

El repositorio contiene dos versiones: `v3`, entrenada sobre el conjunto de datos completo y depurado, y `v4`, entrenada sobre una selección más estricta de los mismos datos pero sin evaluar todavía. El modelo resuelve la falta de soporte de suajili en el paquete estándar de NeuTTS, que requiere un parche específico para funcionar con este idioma.

Su relevancia radica en cubrir un idioma de bajos recursos con un modelo ligero, con clonación de voz a partir de 5-8 segundos de audio y cuatro voces predefinidas derivadas de datasets abiertos (Sartify Kiswahili ASR Challenge y Mozilla Common Voice 27.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeuTTS Mini 1 (backbone ajustado; decoder y voice encoder originales) |
| Parametros totales | 37M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato GGUF mencionado en tags) |
| Idiomas soportados | suajili (sw) |
| Licencia | neutts-open-license-1.1 |
| Formato de pesos | GGUF (según tags); estructura de carpetas v3/ y v4/ |
| Frecuencia de muestreo | 24 kHz |
| Tamano del repo | 0.5 GB |
| Modelo base | neuphonic/neutts-mini-1 |

## Arquitectura y entrenamiento

Era se construye como un ajuste fino de NeuTTS Mini 1, un modelo de text-to-speech de 37M de parámetros. Solo se entrenó el backbone; el decoder y el voice encoder se mantienen como los archivos originales del modelo base. Los pesos base se descargaron de `lunahr/neutts-mini-1-ungated`, una copia pública de NeuTTS Mini 1.

El entrenamiento se realizó en dos rondas con tasas de aprendizaje distintas según la versión. Para `v3` se usaron 14.508 clips antes del empaquetado, con learning rates de 5e-5 y 1.5e-5 en las rondas 1 y 2, y se publicó el checkpoint de la ronda 2 en el paso 600. Para `v4` se usaron 6.996 clips, con learning rates de 3.5e-5 y 1.2e-5, publicando el paso 450 de la ronda 2. En `v4` se acortaron pausas largas, se descartaron clips con velocidad inusual, mucho silencio o ruido de fondo, y se limitó a 2.500 clips por hablante.

Los datos de entrenamiento provienen de dos fuentes: el Sartify Kiswahili ASR Challenge Evaluation Set (2.758 clips, 4,27 horas, CC BY-SA 4.0) y Mozilla Common Voice 27.0 (variantes `sw-baratz` y `sw-sanifu`, CC0 1.0). No se menciona el uso de RLHF ni DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en suajili tanzano a 24 kHz.
- Clonación de voz a partir de 5-8 segundos de audio de una persona con el texto exacto transcrito.
- Cuatro voces predefinidas: `neema` (femenina), `asha` (femenina), `baraka` (masculina) y `juma` (masculina).
- Ejecución en CPU sin necesidad de GPU.
- Guardado de voces clonadas en archivos `.mtv` para reutilización.
- Control de parámetros de inferencia: pasos, temperatura, peso de voz y peso de texto.
- No dispone de soporte de tool calling, agentes, visión ni audio de entrada.
- El paquete estándar de NeuTTS no soporta suajili; requiere un build parcheado (wheel para Linux x86_64 o compilación desde fuente con parche `neutts-swahili.patch`).

## Casos de uso

- Audiolibros y lectura de contenido en suajili: el modelo convierte texto en audio a 24 kHz con voces naturales, adecuado para narración de artículos, libros o materiales educativos en tanzano.
- Atención al cliente por voz en suajili: integrado en sistemas IVR o asistentes telefónicos, puede generar respuestas habladas en suajili con voces consistentes y baja latencia al ejecutarse en CPU.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de textos en suajili en dispositivos de bajo coste, aprovechando que el modelo funciona sin GPU.
- Contenido educativo y formación: generación de locuciones para cursos, tutoriales o materiales didácticos en suajili tanzano con voces claras y controlables.
- Clonación de voz para creadores de contenido: con 5-8 segundos de grabación propia, un creador puede generar narraciones en su propia voz para vídeos o pódcast en suajili.
- Sistemas de anuncios y señalización: generación de avisos hablados en transporte, comercios o espacios públicos en Tanzania, donde el despliegue en CPU reduce costes de infraestructura.
- Investigación en TTS para idiomas de bajos recursos: el modelo sirve como referencia reproducible para experimentos de síntesis de voz en suajili, con código de entrenamiento y preparación de datos publicados.

## Benchmarks y rendimiento

Los resultados son pruebas propias del proyecto. El audio se transcribió con `faster-whisper-medium` y se comparó con el texto original. CER es el porcentaje de caracteres erróneos (menor es mejor); parte del error proviene del transcriptor, no de Era.

| Version | CER, 8 clips | CER, 96 clips | CER, 92 clips con sonido | Clips silenciosos (de 248) |
|---|---:|---:|---:|---:|
| v2 (no en este repo) | 5,16% | 13,26% | 11,91% | 1,61% |
| v3 | 6,46% | 17,02% | 13,41% | 3,63% con ajustes fijos; 6,45% tal como se exportó |
| v4 | no probado | no probado | no probado | no probado |

- v2 obtuvo mejores resultados que v3 en estas pruebas.
- La prueba de silencio de v4 se detuvo por un error de código antes de generar un clip, por lo que no hay puntuación.
- Mejor pérdida de validación: 1,6256 para v3 y 1,6558 para v4, medidas sobre conjuntos de validación distintos (390 clips para v3, 359 para v4), por lo que no son comparables.
- No se ha realizado ninguna prueba de escucha con hablantes nativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecutarse en CPU convencional.
- GPU recomendadas: no disponible; no requiere GPU.
- Cabe en consumer GPU: sí, aunque no es necesario; funciona en CPU.
- Opciones de despliegue: paquete `neutts` parcheado (wheel para Linux x86_64 con Python 3.10+ o compilación desde fuente con CMake y compilador C++); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Tamaño del modelo: aproximadamente 128 MB por versión; repositorio completo de 0,5 GB.
- Telemetría: NeuTTS envía un informe de uso anónimo por defecto; se desactiva con `NEUTTS_TELEMETRY=0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Era (eddiegulay/era-swahili-tts) | 37M | no disponible | suajili | neutts-open-license-1.1 | Hugging Face (repo) |
| NeuTTS Mini 1 (neuphonic/neutts-mini-1) | 37M | no disponible | no disponible | neutts-open-license-1.1 | Hugging Face |
| Otros TTS para suajili | no disponible | no disponible | no disponible | no disponible | no disponible |

Era es un ajuste fino de NeuTTS Mini 1; la diferencia principal es el soporte de suajili tanzano y las voces específicas, a cambio de requerir un build parcheado del paquete. No se dispone de información sobre otros modelos TTS comparables en suajili en la documentación proporcionada.

## Limitaciones y advertencias

- El paquete estándar de NeuTTS no soporta suajili; es obligatorio usar el wheel parcheado o compilar desde fuente con el parche.
- v4 no ha sido evaluada: no hay puntuaciones de CER ni de silencio, y su prueba de silencio falló por un error de código.
- v3 obtiene peores resultados que v2 en las pruebas propias del proyecto (CER de 17,02% frente a 13,26% en 96 clips).
- No se ha realizado ninguna prueba de escucha con hablantes nativos, por lo que la calidad percibida no está validada.
- Las voces predefinidas se seleccionaron y comprobaron con v2 y no se han vuelto a puntuar en v3 ni v4.
- Las voces provienen de personas reales de datasets abiertos; no deben intentar identificarse.
- La clonación de voz solo debe usarse con consentimiento de la persona grabada.
- La licencia es `neutts-open-license-1.1` (categoría "other"); deben revisarse las restricciones de uso comercial en el archivo LICENSE del repositorio.
- El repositorio puede ser privado; en ese caso es necesario autenticarse con `hf auth login` antes de descargar.
- El alcance del recuento de parámetros no está verificado; no deben inferirse tamaños de pesos ni VRAM a partir de él.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Limitaciones de contexto o idioma: solo suajili; no se documentan otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/eddiegulay/era-swahili-tts
- Modelo base: https://huggingface.co/neuphonic/neutts-mini-1
- Copia pública de los pesos base: https://huggingface.co/lunahr/neutts-mini-1-ungated
- Código de entrenamiento y preparación de datos: https://github.com/eddiegulay/era
- Repositorio NeuTTS: https://github.com/neuphonic/neutts
- Dataset Sartify Kiswahili ASR Challenge Evaluation Set: https://huggingface.co/datasets/sartifyllc/kiswahili-asr-challenge-eval
- Dataset Mozilla Common Voice 27.0 (suajili): https://huggingface.co/datasets/geraldamasi/common-voice-27-swahili
