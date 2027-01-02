# DimQ1/alloy-asr-multilingual-onnx

## Resumen

alloy-asr-multilingual-onnx es un reconocedor de voz en streaming multilingüe desarrollado por el usuario DimQ1, construido mediante fusión de modelos (model merging) sin entrenamiento adicional. Integra un encoder compartido de 12 capas y, tras un clasificador de idioma interno, enruta el ruso hacia la parte superior de GigaAM-v4 (su cabeza e2e) y el resto de idiomas —incluido el inglés— hacia las capas superiores y la cabeza de Fluid Speech Pro, derivado de Parakeet Ultra. El resultado es un único grafo ONNX de 609 MB (revisión 4, carpeta `int4-int8-v4`) que reconoce voz en 12 idiomas con puntuación y mayúsculas automáticas.

La relevancia del modelo reside en su eficiencia y su método: combina pesos cuantizados en INT4/INT8 (calibrados sobre audio real), caché de contexto izquierdo de hasta 20 s y decodificación TDT en streaming con un factor de tiempo real de ~0,30-0,31 en CPU, con un pico de memoria privada de ~743-749 MB. Según la model card, el ruso reduce errores un 40 % frente a Parakeet cuando «е» y «ё» se tratan por igual, y el inglés alcanza un 2,29 % de WER en LibriSpeech test-clean en habla continua.

Está pensado para aplicaciones de dictado y transcripción en local, con despliegue vía onnxruntime, sin necesidad de GPU dedicada. La revisión 4 (31 de diciembre de 2026) es la recomendada por el autor; la revisión 3 queda para esloveno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR híbrido por fusión de modelos: encoder compartido (12 capas) + rama superior GigaAM-v4 para ruso + rama superior y cabeza de Fluid Speech Pro (Parakeet TDT) para el resto de idiomas; clasificador LDA de idioma interno |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Caché de contexto izquierdo de hasta 250 frames (~20 s) en revisión 3 y 4 |
| Tipos de cuantizacion | INT4 calibrado (feed-forward de la rama rusa y capas de Parakeet) + INT8 (atención, convoluciones, red conjunta y tablas de palabras) |
| Idiomas soportados | en, ru, de, es, fr, it, nl, pt, pl, el, uk, bg (12 según la model card; 10 declarados en metadatos de idioma) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (onnxruntime); tamaño del repo 2,7 GB, descarga de la revisión 4: 609 MB |

## Arquitectura y entrenamiento

El modelo es un sistema de reconocimiento automático del habla en streaming basado en la arquitectura Parakeet TDT (todo anotado). Un tronco encoder compartido de 12 capas procesa el audio; a su salida, un clasificador LDA entrenado sobre la capa 11 (22 idiomas más silencio) decide el idioma y enruta los frames: el ruso pasa por la pila superior e2e de GigaAM-v4 desde sus propias características, y el resto de idiomas por las capas y la cabeza de Fluid Speech Pro. No hubo entrenamiento propio por parte del autor: las modificaciones se limitan a copias de pesos, ajustes en forma cerrada (una clasificación LDA, adaptadores eliminados en la revisión 4) y calibración de cuantización sobre 520 clips de voz real para las capas INT4.

La innovación técnica principal es la caché de contexto izquierdo: cada capa retiene claves, valores y entradas de convolución de hasta 250 frames (20 s), de modo que cada paso solo computa los frames nuevos, reduciendo a la mitad la carga de CPU y mejorando el WER en habla continua inglesa del 10,09 % al 2,62 % entre revisiones 2 y 3, y al 2,29 % en la revisión 4. Incluye además una entrada opcional `heard_russian` para informar al grafo del idioma del paso anterior y una regla `fresh_context_after_pause` en `config.json` para descartar el contexto tras un silencio. No se menciona RLHF ni DPO; el sistema se apoya en los pesos ya entrenados de Parakeet (nvidia/parakeet-tdt-0.6b-v3, moondream/parakeet-ultra) y FluidVoice-Labs/fluid-speech-pro.

## Capacidades

- Reconocimiento de voz en streaming multilingüe en 12 idiomas, con decisión automática de idioma integrada en el grafo ONNX.
- Transcripción con puntuación y mayúsculas automáticas en todos los idiomas (según la model card).
- Entrada opcional de vector de idioma (`language_vector`) para restringir o priorizar idiomas, e indicación de idioma por paso (`heard_russian`).
- Manejo de pausas, ruido constante y conversación de fondo mediante la gestión de contexto tras silencios.
- Reconocimiento en CPU con factor de tiempo real de 0,30-0,31 en inglés y ruso.
- No se documentan capacidades de traducción, diarización, timestamps por palabra ni detección de eventos de audio.
- No se menciona soporte de tool calling ni de agentes; es un modelo puramente de ASR.

## Casos de uso

- Dictado en local multilingüe: integrar el grafo ONNX en un editor de texto o teclado virtual (referencia del autor: VoiceType 2.4) para transcribir voz en ruso, inglés y lenguas europeas con puntuación y mayúsculas automáticas, sin enviar audio a la nube.
- Transcripción de reuniones y entrevistas con pausas: la caché de 20 s y la regla `fresh_context_after_pause` permiten transcribir conversaciones con silencios largos y hablantes de fondo sin saltar frases, con un WER medido de ~5-6 % en varios idiomas europeos.
- Subtitulado y streaming de baja latencia: pasos de 0,32 s con 0,96 s de look-ahead permiten generar subtítulos en vivo en un servidor CPU sin GPU, a un factor de tiempo real de ~0,3.
- Atención al cliente grabada en centros de contacto: transcripción por lotes en CPU con un pico de memoria de ~750 MB por instancia, escalable horizontalmente en contenedores para auditar llamadas en múltiples idiomas europeos.
- Accesibilidad y lectores de pantalla: convertir voz en texto en dispositivos de gama baja o sin GPU, gracias a la cuantización INT4/INT8 y al formato ONNX portable.
- Investigación en fusión de modelos de ASR: el repositorio funciona como caso reproducible de combinación de Parakeet y GigaAM sin entrenamiento, útil para estudiar enrutamiento por capas, calibración de cuantización y gestión de caché en streaming.
- Procesado de medios en servidores sin imagen CUDA: al depender solo de onnxruntime, puede desplegarse en infraestructura ARM o x86 convencional para transcripción offline de archivos.

## Benchmarks y rendimiento

Métricas publicadas por el autor. WER y errores en Common Voice 17 TEST (250 clips por idioma, «ё» contado como «е»):

| Prueba | Ruso (rev. 3 → 4, errores) | Inglés (rev. 3 → 4, errores) |
|---|---:|---:|
| Frases cortas | 63 → 71 | 249 → 242 |
| Habla continua (20 y 13 grabaciones) | 75 → 73 | 80 → 63 |
| Pausas, sala silenciosa | 80 → 41 | 210 → 160 |
| Pausas, ruido constante | 192 → 97 | 406 → 344 |
| Pausas, conversación de fondo | 188 → 216 | 383 → 312 |
| Total | 598 → 498 | 1328 → 1121 |

LibriSpeech test-clean (habla continua inglesa, 26 grabaciones de 77 a 90 s): WER del 2,62 % (rev. 3) al 2,29 % (rev. 4). Ruso: 40 % menos errores que Parakeet cuando «е» y «ё» se tratan por igual.

WER en otros idiomas, sin indicar idioma, Common Voice 17 TEST (250 clips):

| Idioma | Palabras | Rev. 3 | Rev. 4 |
|---|---:|---:|---:|
| Alemán | 2.357 | 5,30 % | 5,90 % |
| Español | 2.391 | 4,43 % | 4,56 % |
| Francés | 2.619 | 7,22 % | 7,41 % |
| Italiano | 2.531 | 4,15 % | 4,27 % |
| Neerlandés | 2.142 | 8,22 % | 8,92 % |
| Portugués | 1.577 | 8,56 % | 8,18 % |
| Polaco | 1.835 | 4,85 % | 5,12 % |
| Conjunto | 15.452 | 5,99 % | 6,24 % |

El autor indica que ninguna lengua difiere significativamente (test de signos por clip, p siempre mayor que 0,2).

| Carga (medianas de tres ejecuciones, máquina en reposo) | Rev. 3 | Rev. 4 |
|---|---:|---:|
| Factor de tiempo real (inglés / ruso) | 0,35 / 0,39 | 0,31 / 0,30 |
| Memoria privada máxima (inglés / ruso) | 825 / 853 MB | 743 / 749 MB |
| Descarga | 724 MB | 609 MB |

No hay comparativas publicadas frente a MMLU, HumanEval o GSM8K (no aplican a un modelo ASR). La comparativa frente a Parakeet Ultra en inglés se describe de forma cualitativa como «aproximadamente tan bueno como Parakeet Ultra INT4».

## Requisitos de hardware

- Inferencia en CPU con onnxruntime: factor de tiempo real de 0,30 (ruso) y 0,31 (inglés) en una máquina en reposo; con ese RTF, 1 s de audio se transcribe en ~0,3 s.
- Memoria: pico de memoria privada de 743 MB (inglés) y 749 MB (ruso) en la revisión 4, inferior a los ~830 MB de la revisión 3.
- GPU no necesaria; cabe en cualquier GPU consumer, pero el autor no documenta ejecución en GPU ni sus cifras.
- Despliegue: formato ONNX para onnxruntime; no se documentan convertidores específicos a vLLM, llama.cpp, Ollama o TGI (ninguno aplica a ASR ONNX).
- Pasos de streaming de 0,32 s con 0,96 s de look-ahead, lo que permite integrar el grafo en aplicaciones en vivo con latencia inferior a 1,3 s.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Puntuación | Licencia | Tamaño / formato |
|---|---|---|---|---|---|
| alloy-asr-multilingual-onnx (rev. 4) | ASR streaming, fusión Parakeet + GigaAM | 12 | Sí, automática | CC-BY-4.0 | 609 MB, ONNX |
| nvidia/parakeet-tdt-0.6b-v3 | ASR TDT | Múltiples (no especificado) | No indicado en la información | no disponible | 0,6B, nvidia/parakeet |
| moondream/parakeet-ultra | ASR | Múltiples (no especificado) | No indicado en la información | no disponible | no disponible |
| FluidVoice-Labs/fluid-speech-pro | ASR | Múltiples (no especificado) | No indicado en la información | no disponible | no disponible |

En ruso, el autor reporta un 40 % menos de errores que Parakeet con equivalencia е/ё, y en inglés un rendimiento comparable a Parakeet Ultra INT4. No se dispone de datos de MMLU ni de otros modelos ASR públicos en la información proporcionada.

## Limitaciones y advertencias

- Idiomas pequeños y de baja representación empeoran en la revisión 4: esloveno (81 errores frente a 65 en rev. 3) y ucraniano (34 frente a 24); el búlgaro no cambia materialmente. El autor recomienda la revisión 3 para esloveno.
- Fluid Speech Pro «resbala» hacia el inglés con más frecuencia que Parakeet Ultra cuando se habla en otros idiomas.
- El ruso de la revisión 3 y 4 escribe «ё» donde las referencias de Common Voice suelen escribir «е», lo que empeora levemente el WER estricto (aunque mejora en la comparación relajada).
- La rama GigaAM puede saltarse una frase tras una pausa si no se aplica la regla `fresh_context_after_pause`.
- Licencia CC-BY-4.0: permite uso comercial pero exige atribución; conviene verificar la cadena de licencias de los modelos base (nvidia, moondream, FluidVoice-Labs) antes de producción.
- El modelo no ha sido entrenado por el autor; la calidad depende íntegramente de los pesos prestados y de la calibración de cuantización.
- No se documentan sesgos específicos de idioma, género o acento; el conjunto de evaluación son 250 clips por idioma, lo que deja la potencia estadística limitada.
- Riesgo de alucinación de texto en silencios o ruido no cuantificado en la model card; el autor sugiere la regla de contexto tras pausa como mitigación parcial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DimQ1/alloy-asr-multilingual-onnx
- Modelo base nvidia: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Modelo base moondream: https://huggingface.co/moondream/parakeet-ultra
- Modelo base FluidVoice-Labs: https://huggingface.co/FluidVoice-Labs/fluid-speech-pro
- Referencia de la aplicación VoiceType 2.4 mencionada en la model card: no disponible (sin enlace)
