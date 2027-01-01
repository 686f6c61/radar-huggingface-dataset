# libredove/hu_HU-gunarnyaku-medium

## Resumen

hu_HU-gunarnyaku-medium es una voz de síntesis de voz (TTS) en húngaro de un solo hablante, publicada por libredove dentro del ecosistema Piper. El modelo es un fine-tune de la voz hu_HU-imre-medium de rhasspy/piper-voices, entrenado con el framework OHF-Voice/piper1-gpl y distribuido en formato ONNX para su uso directo en el motor Piper 1.5 o superior. Genera audio a 22.050 Hz con calidad media y está pensado para integrarse en aplicaciones locales de lectura en voz alta, asistentes y accesibilidad en húngaro.

Con un tamaño de repositorio de 0,1 GB, el modelo es muy ligero y está orientado a inferencia en CPU o en GPUs de gama baja, sin necesidad de infraestructura de servidor. Su relevancia radica en que amplía el catálogo de voces húngaras de Piper con una variante entrenada sobre un corpus propio (50 minutos, 703 clips de YouTube, transcripción revisada manualmente) y con un conjunto de vocales húngaras fusionadas que exige Piper 1.5 o superior.

Es un modelo recién publicado (31 de diciembre de 2026), con 0 descargas y 0 likes en el momento de redactar esta ficha, y con licencia GPL-3.0, lo que condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (red generativa de extremo a extremo para TTS, implementación Piper) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de síntesis de voz; la entrada es texto sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX sin cuantización declarada) |
| Idiomas soportados | húngaro (hu_HU) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (.onnx) acompañado de hu_HU-gunarnyaku-medium.onnx.json |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS tal y como la implementa Piper, con un checkpoint base hu_HU-imre-medium (epoch=1999-step=92000.ckpt con MRD activado). El fine-tune se realizó con el framework OHF-Voice/piper1-gpl sobre una NVIDIA DGX Spark (GB10). Se trata de una voz de un solo hablante, con frecuencia de muestreo de 22.050 Hz y calidad catalogada como media.

Los datos de entrenamiento provienen de 50 minutos de audio de YouTube (703 clips) bajo licencia GPL-3.0, transcritos de forma literal con nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B y revisados manualmente. Una particularidad técnica destacable es que el modelo utiliza grupos de vocales húngaras fusionados (merged vowel clusters), lo que obliga a emplear Piper 1.5 o una versión superior y lo hace incompatible con versiones anteriores del motor. Los parámetros de inferencia por defecto están en el archivo JSON: noise_scale 0.5, length_scale 1.0 y noise_w 0.333.

## Capacidades

- Síntesis de voz monohablante en húngaro (hu_HU) a 22.050 Hz.
- Generación de audio a partir de texto plano mediante el motor Piper 1.5+.
- Control de la velocidad del habla mediante length_scale.
- Control de variabilidad y prosodia mediante noise_scale y noise_w.
- Muestra de audio de referencia incluida en el repositorio (samples/sample.mp3) con una frase que no aparece en los datos de entrenamiento.
- No dispone de soporte documentado de clonación de voz, vision, tool calling ni razonamiento multicapa.
- No es multilingüe: solo húngaro.

## Casos de uso

- Lectura de documentos en voz alta en húngaro: el modelo puede convertir noticias, artículos o documentación en audio a 22.050 Hz integrado en scripts locales con piper-tts, gracias a su tamaño reducido de 0,1 GB.
- Asistentes de voz locales y offline: al ejecutarse sobre CPU con ONNX y no depender de servicios en la nube, encaja en asistentes de escritorio o Raspberry Pi para usuarios húngaros.
- Accesibilidad para personas con discapacidad visual: generación de respuestas habladas en aplicaciones de lectura de pantalla en húngaro, con latencia baja al ser un modelo VITS ligero.
- Aprendizaje de húngaro: creación de materiales de escucha con pronunciación consistente y velocidad ajustable mediante length_scale.
- Contenido educativo y audioguías: narración de fichas, tutoriales o audioguías en museos y espacios públicos donde se requiera una voz húngara natural y sin conexión.
- Integración en pipelines de generación de audio por lotes: síntesis de cientos de frases con la CLI de piper-tts (por ejemplo, para voces de interfaz o avisos automáticos).
- Prototipado de productos de voz en húngaro: al ser un modelo pequeño, permite validar experiencias de voz sin invertir en infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,1 GB) y la arquitectura VITS, la inferencia cabe en memoria muy reducida y es viable en CPU.
- GPU recomendadas: no se especifican; el modelo se entrenó en una NVIDIA DGX Spark (GB10), pero para inferencia no se requiere GPU dedicada.
- Cabe en GPU de consumo: sí, y también en CPU; no hay requisitos mínimos documentados.
- Opciones de despliegue: piper-tts (Piper 1.5 o superior), ejecución directa del archivo ONNX con el runtime de ONNX; no se mencionan vLLM, llama.cpp ni Ollama por no ser aplicables a TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Calidad / frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hu_HU-gunarnyaku-medium (este modelo) | Piper / VITS, ONNX | húngaro (hu_HU) | media / 22.050 Hz | GPL-3.0 | Hugging Face (libredove) |
| hu_HU-imre-medium (rhasspy/piper-voices) | Piper / VITS, ONNX | húngaro (hu_HU) | media / 22.050 Hz | no disponible en la información | Hugging Face (rhasspy/piper-voices) |
| Otras voces húngaras de Piper | Piper / VITS, ONNX | húngaro | variable según voz | variable | Hugging Face (rhasspy/piper-voices) |

La diferencia principal frente a hu_HU-imre-medium es que este modelo es un fine-tune sobre un corpus propio de 50 minutos y utiliza grupos de vocales fusionados que requieren Piper 1.5+. No se dispone de datos de benchmarks que permitan comparar la calidad subjetiva o métricas objetivas entre ambas voces.

## Limitaciones y advertencias

- Licencia GPL-3.0: cualquier producto que distribuya o integre el modelo debe cumplir las obligaciones de copyleft de la GPL, lo que puede ser problemático en software propietario.
- Requiere Piper 1.5 o superior por el uso de grupos de vocales fusionados; las versiones anteriores del motor no son compatibles.
- Modelo monohablante y monolingüe: solo húngaro (hu_HU) y una única voz.
- El corpus de entrenamiento es pequeño (50 minutos, 703 clips) y proviene de YouTube, por lo que puede arrastrar sesgos de dominio, estilo y calidad del audio original.
- No hay resultados de benchmarks publicados que respalden la calidad de la síntesis.
- El modelo es muy reciente y no tiene tracción demostrada (0 descargas, 0 likes), por lo que su robustez en producción no está validada por la comunidad.
- Al ser un modelo de TTS, no ofrece razonamiento, tool calling ni generación de texto; no debe confundirse con un LLM.

## Enlaces

- Hugging Face: https://huggingface.co/libredove/hu_HU-gunarnyaku-medium
- Modelo base hu_HU-imre-medium: https://huggingface.co/rhasspy/piper-voices/tree/main/hu/hu_HU/imre/medium
- Framework OHF-Voice/piper1-gpl: https://github.com/OHF-Voice/piper1-gpl
- Muestra de audio: https://huggingface.co/libredove/hu_HU-gunarnyaku-medium/resolve/main/samples/sample.mp3
- Modelo de transcripción citado: nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B (sin enlace proporcionado en la información)
