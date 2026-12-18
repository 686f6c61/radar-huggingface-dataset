# gitmodelmujtaba/kokoro-academic-lecturer

## Resumen

Kokoro Academic Lecturer es un par de tensores de estilo de voz (`[510, 1, 256]`, `float32`) para el modelo de síntesis de voz Kokoro-82M en formato ONNX. Lo publica el usuario `gitmodelmujtaba` como un fine-tune de `onnx-community/Kokoro-82M-v1.0-ONNX` y su objetivo es dotar al modelo base de dos voces en inglés americano diseñadas específicamente para locución académica de larga duración: un profesor masculino de registro barítono neutro y una instructora femenina de registro alto cálido.

La propuesta no es un modelo completo nuevo, sino un artefacto de voz (voice tensor) que se carga en el runtime `kokoro-onnx` para sustituir los estilos de voz estándar. El autor afirma haber optimizado los tensores mediante una separación explícita entre timbre (dimensiones 0 a 127) y prosodia (dimensiones 128 a 255), con ajuste fino latente restringido a una variedad de datos de conferencias STEM, médicas y de gobernanza de IA.

Su relevancia es acotada: se trata de un experimento de investigación de un autor individual, con cero descargas y cero likes en el momento de la consulta, orientado a reducir la fatiga auditiva en escucha prolongada con auriculares (2 a 6 horas). No debe confundirse con una versión oficial de Kokoro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Kokoro-82M (text-to-speech) en ONNX; el artefacto publicado son tensores de estilo de voz `[510, 1, 256]` en `float32` |
| Parametros totales | 82 millones (corresponden al modelo base Kokoro-82M, no a los tensores de voz) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el artefacto son tensores `float32`; las cuantizaciones dependen del modelo base ONNX) |
| Idiomas soportados | Ingles (`en`, variante americana `en-us`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.npy` (tensores NumPy `float32`), para usar con el modelo base en ONNX |

## Arquitectura y entrenamiento

El modelo subyacente es Kokoro-82M, un sistema de síntesis de voz de 82 millones de parámetros distribuido en formato ONNX. Sobre él, este repositorio publica únicamente los tensores de estilo de voz, no pesos de red neuronal. Cada tensor tiene forma `[510, 1, 256]` y se pasa al runtime `kokoro-onnx` como argumento `voice`.

Según la model card, el entrenamiento de los tensores se realizó mediante una optimización psicoacústica evolutiva con separación de timbre (dimensiones 0 a 127) y prosodia (dimensiones 128 a 255), combinada con ajuste fino latente restringido a una variedad de datos. El corpus descrito abarca conferencias de disciplinas STEM, medicina y gobernanza de IA. La voz masculina parte de una mezcla de estilos `am_adam` (78,8 %), `am_fenrir` (11,3 %), `am_puck` (4,2 %), `am_liam` (3,8 %) y `am_michael` (1,8 %) en la parte de timbre, con un delta latente de norma L2 0,2928; la voz femenina combina `af_river` (65 %) y `af_jessica` (35 %) en timbre, con delta latente de norma L2 0,2649. No se indica el número de tokens, horas de audio ni detalles del optimizador.

La innovación declarada es el control desacoplado de timbre y prosodia, que permite ajustar la cadencia pedagógica sin alterar el carácter de la voz, algo que los mezclados lineales de voces estándar no permiten porque aplican los mismos pesos a las 256 dimensiones. También se menciona un máster de audio a -18 LUFS para escucha prolongada.

## Capacidades

- Síntesis de voz en inglés americano (`en-us`) a partir de texto, mediante el modelo base Kokoro-82M.
- Dos voces predefinidas: `lecture_professor_male.npy` (profesor masculino, barítono medio) y `lecture_professor_female.npy` (instructora femenina, alto cálido).
- Control de velocidad de habla; la model card recomienda `speed=0.95` para locución de conferencia.
- Optimización declarada para escucha prolongada con auriculares (2 a 6 horas) con reducción de fatiga auditiva.
- No incluye generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente: es exclusivamente un artefacto de voz.
- No se documenta soporte multilingüe más allá del inglés americano.
- No se documenta clonación de voz ni control de emoción por prompt.

## Casos de uso

- Locución de cursos universitarios y MOOCs: el tensor se carga en `kokoro-onnx` y se usa para narrar apuntes, transparencias o guiones de clase con una cadencia de 121 a 133 palabras por minuto, pensada para escucha continua.
- Audiolibros de material de estudio: la masterización a -18 LUFS y la reducción de sibilancia declarada lo hacen adecuado para capítulos largos escuchados con auriculares.
- Accesibilidad de apuntes y documentación técnica: conversión de guías de laboratorio, manuales de asignatura o papers divulgativos a audio para estudiantes con dificultades de lectura.
- Producción de vídeo educativo: narración de screencasts y tutoriales técnicos donde se requiere una voz neutra y consistente a lo largo de series largas.
- Contenido de formación corporativa: cursos internos de compliance, seguridad o gobernanza de IA, donde el autor declara haber entrenado parte del corpus.
- Prototipado de asistentes de estudio: integración en aplicaciones de repaso espaciado o resúmenes hablados, usando el runtime ONNX para despliegue ligero en CPU.
- Evaluación comparativa de voces: el repositorio incluye muestras antes y después (crudo, masterizado y voces base `am_adam` y `af_jessica`) que sirven para auditar la mejora declarada antes de adoptar el tensor.

## Benchmarks y rendimiento

La model card publica métricas psicoacústicas propias sobre conferencias universitarias reservadas para validación. No son benchmarks estándar de TTS (no hay MOS, WER ni CER) y proceden del propio autor, sin evaluación independiente.

| Metrica | `am_adam` (base) | `lecture_professor_male.npy` | `af_jessica` (base) | `lecture_professor_female.npy` |
|---|---:|---:|---:|---:|
| Train Lecture Comfort Score (0-100) | 85,62 | 86,33 | 86,35 | 86,63 |
| Held-Out Validation Score (0-100) | 85,47 | 86,52 | 87,95 | 87,98 |
| Mediana de tono F0 | 117,5 Hz | 121,3 Hz | 206,03 Hz | 208,7 Hz |
| IQR de F0 (vida tonal pedagógica) | 24,87 Hz | 33,27 Hz | 45,27 Hz | 47,97 Hz |
| Aspereza de canal auditivo (2,2-4 kHz / 0,2-1,2 kHz) | -14,18 dB | -13,6 dB | -12,39 dB | -12,32 dB |
| Energía en sibilancia (5,5-9,5 kHz) | 1,19 % | 1,27 % | 1,76 % | 2,22 % |
| Pureza armónica (HNR) | 1,88 dB | 2,29 dB | 5,59 dB | 5,58 dB |
| Velocidad de habla (0,95x) | 117,47 WPM | 121,5 WPM | 129,67 WPM | 132,97 WPM |

Las mejoras son marginales en la mayoría de ejes (entre 0,03 y 1,05 puntos en las puntuaciones de confort) y en algunos casos el tensor entrenado empeora respecto a la voz base, como la sibilancia femenina (2,22 % frente a 1,76 %) o la aspereza masculina (-13,6 dB frente a -14,18 dB).

## Requisitos de hardware

- El modelo base Kokoro-82M en ONNX es muy ligero: 82 millones de parámetros, aproximadamente 330 MB en `float32` y del orden de 80 a 90 MB en cuantización `int8`. Los tensores de voz añaden solo unos 510 x 256 x 4 bytes, es decir, alrededor de 0,5 MB por voz.
- Inferencia viable en CPU sin GPU dedicada; el runtime `kokoro-onnx` está pensado para ejecución en CPU.
- Cabe en cualquier GPU consumer, incluidas GTX 1060, RTX 3060, RTX 4090 y GPUs integradas con soporte ONNX Runtime.
- Opciones de despliegue: `kokoro-onnx` (Python), ONNX Runtime en C++, Java o JavaScript, y Spaces de Hugging Face. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, que no están orientados a TTS.
- Latencia y throughput: no disponibles. La model card no publica tiempos de inferencia ni factor de tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kokoro Academic Lecturer (este) | Tensores de voz sobre Kokoro-82M (82 M) | No disponible | Ingles americano | Apache 2.0 | Hugging Face, 0 descargas |
| Kokoro-82M v1.0 ONNX (base) | 82 M | No disponible | Multiples (incluye `en-us`) | Apache 2.0 | Hugging Face, ampliamente usado |
| Piper (voces ONNX) | Decenas de millones por voz | No disponible | Multiples | MIT en la mayoría de voces | Hugging Face y GitHub |
| Coqui XTTS v2 | No disponible en la informacion | No disponible | Multiples (clonación) | Coqui Public Model License (no comercial) | Hugging Face |

Frente al Kokoro base, este repositorio no añade parámetros ni capacidades nuevas: solo dos estilos de voz ajustados. Frente a Piper, la diferencia principal es el ecosistema de runtime y la licencia; frente a XTTS v2, Kokoro no ofrece clonación de voz y su licencia Apache 2.0 es más permisiva para uso comercial.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación por terceros.
- Las métricas de mejora son autoinformadas por el autor y no incluyen evaluaciones estándar de TTS como MOS, WER o CER; las ganancias publicadas son pequeñas y en varios ejes el tensor entrenado rinde peor que la voz base.
- Solo inglés americano (`en-us`); no hay soporte para otras variantes ni idiomas.
- El artefacto son tensores de voz, no un modelo autónomo: requiere descargar el modelo base Kokoro-82M ONNX y el runtime `kokoro-onnx` para funcionar.
- La licencia Apache 2.0 del repositorio cubre los tensores publicados; conviene verificar la licencia del modelo base y de las voces de origen (`am_adam`, `af_jessica`, `af_river`, etc.) antes de uso comercial.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de pronunciación incorrecta de términos técnicos, siglas y nombres propios, típico de los modelos TTS sin normalización específica de dominio.
- La masterización a -18 LUFS es un paso externo con FFmpeg; el tensor por sí solo no aplica ese procesado.
- No hay garantía de estabilidad de la voz en textos muy largos ni documentación sobre el límite de duración por inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gitmodelmujtaba/kokoro-academic-lecturer
- Modelo base: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX
- Space de demostración del autor: https://huggingface.co/spaces/gitmodelmujtaba/kokoro-broadcast-studio
- Muestra de audio masculina masterizada: https://huggingface.co/gitmodelmujtaba/kokoro-academic-lecturer/resolve/main/samples/lecture_male_trained_mastered.wav
- Muestra de audio femenina masterizada: https://huggingface.co/gitmodelmujtaba/kokoro-academic-lecturer/resolve/main/samples/lecture_female_trained_mastered.wav
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
