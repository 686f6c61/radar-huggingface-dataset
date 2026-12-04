# Aziiizco/nabra-saudi-82m-sherpa-onnx

## Resumen

Nabra-Saudi-82M para sherpa-onnx es una exportación a formato ONNX del modelo de síntesis de voz oddadmix/Nabra-Saudi-82M, un TTS de 82 millones de parámetros especializado en árabe con acento saudí. Lo desarrolla el usuario Aziiizco a partir del checkpoint original de oddadmix, y su propósito es hacer que el modelo pueda ejecutarse en el runtime Kokoro de sherpa-onnx, lo que permite inferencia en CPU sin dependencias de PyTorch ni de espeak-ng en tiempo de ejecución.

El modelo base sigue la arquitectura Kokoro, derivada de StyleTTS2, y genera audio a 24 kHz con una única voz femenina. La exportación conserva las mismas entradas que el paquete Nabra-82M de sherpa-onnx (`input_ids`, `ref_s` de forma [1,256] y `speed`), de modo que es un reemplazo directo para quien ya use ese pipeline pero necesite el dialecto saudí.

Su relevancia práctica está en que ofrece TTS árabe saudí ligero (326 MB en fp32) ejecutable en CPU a aproximadamente 0,2 veces el tiempo real en un Ryzen AI 9 HX 370, lo que lo hace viable para despliegues en dispositivos sin GPU. La licencia Apache-2.0 facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro / StyleTTS2 (TTS no autorregresivo) |
| Parametros totales | 82 M (según nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por fonemas, límite práctico de ~250 símbolos por pasada) |
| Tipos de cuantizacion | fp32 (exportación ONNX); no se documentan otras |
| Idiomas soportados | árabe (variante saudí) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), `voices.bin`, `tokens.txt` |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Kokoro, una variante de StyleTTS2 orientada a TTS ligero con componentes de estilo y prosodia condicionados por un vector de referencia (`ref_s` de 256 dimensiones). La inferencia es no autorregresiva: recibe una secuencia de fonemas (`input_ids`), un vector de estilo y un factor de velocidad, y produce directamente la forma de onda a 24 kHz.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o ajuste fino por preferencias. La exportación a ONNX se realizó con `export.py` (torch → ONNX) ejecutado junto al `load_model.py` del repositorio original, y `pack.py` para los metadatos. La innovación destacable es la sustitución de espeak-ng en tiempo de ejecución por fonemas precalculados (compatibles con piper-phonemize en WebAssembly), lo que elimina una dependencia pesada del pipeline de sherpa-onnx ≥ 2.0.

## Capacidades

- Síntesis de voz (text-to-speech) en árabe con acento saudí, una única voz femenina.
- Salida de audio a 24 kHz.
- Entrada por fonemas: requiere convertir el texto a fonemas con espeak-ng 1.52 (voz árabe, sin tashkeel) aplicando las transformaciones del `arabic_g2p.py` original (dʒ→ʤ, eliminación de puntos silábicos, `◌̪`, `ˤ` y corchetes).
- Compatibilidad con piper-phonemize (espeak-ng en WebAssembly), que produce fonemas idénticos palabra por palabra en 438 frases de prueba.
- Control de velocidad mediante el parámetro `speed`.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de contenidos en árabe saudí para aplicaciones de accesibilidad: convertir artículos o notificaciones en audio con una voz natural del dialecto, ejecutándose en CPU sin GPU.
- Asistentes de voz embebidos en dispositivos de bajo consumo: al pesar 326 MB en fp32 y funcionar en sherpa-onnx, puede integrarse en routers, Raspberry Pi o portátiles sin tarjeta gráfica.
- Atención al cliente telefónica automatizada en Arabia Saudí: generar respuestas de voz pregrabadas dinámicamente para IVR con acento local, mejorando la percepción de cercanía frente al árabe estándar.
- Audiolibros y pódcast de nicho: narrar textos largos dividiendo la entrada en pasadas de menos de 250 símbolos y concatenando el audio resultante.
- Aplicaciones educativas de aprendizaje de árabe saudí: producir ejemplos de pronunciación con una voz consistente para ejercicios de escucha.
- Integración en pipelines web mediante piper-phonemize en WebAssembly: generar fonemas en el navegador y enviar solo la inferencia al servidor, o ejecutar todo en el cliente si se dispone del runtime.
- Prototipado rápido de interfaces de voz: al sustituir directamente al paquete Nabra-82M de sherpa-onnx, se puede cambiar de variante dialectal sin modificar el código de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks objetivos (MOS, WER, etc.) en la información disponible. Solo se documentan medidas de latencia en CPU:

| Escenario | Hardware | Frase | Tiempo |
|---|---|---|---|
| Inferencia CPU | AMD Ryzen AI 9 HX 370 (4 hilos) | 29 caracteres | 0,43 s |
| Inferencia CPU | AMD Ryzen AI 9 HX 370 (4 hilos) | 77 caracteres | 0,93 s |

El rendimiento equivale a aproximadamente 0,2 veces el tiempo real (5× más rápido que la reproducción).

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo ONNX fp32 ocupa 326 MB y puede ejecutarse íntegramente en CPU.
- GPU recomendadas: no aplica; cualquier GPU con soporte ONNX Runtime podría usarse, pero no se documenta.
- Cabe en cualquier equipo consumer: el requisito es memoria RAM suficiente para cargar el modelo (~0,3 GB) más el runtime.
- Opciones de despliegue: sherpa-onnx (runtime Kokoro) como opción principal; ONNX Runtime de forma directa; piper-phonemize para la fase de fonemización.
- Latencia: ~0,2× tiempo real en Ryzen AI 9 HX 370 con 4 hilos; el throughput escala con núcleos disponibles, aunque no se documentan más mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Contexto/entrada | Licencia | Formato |
|---|---|---|---|---|---|
| Nabra-Saudi-82M sherpa-onnx (este) | 82 M | Árabe saudí | Fonemas, ~250 símbolos/pasada | Apache-2.0 | ONNX |
| oddadmix/Nabra-Saudi-82M (base) | 82 M | Árabe saudí | Fonemas | Apache-2.0 | PyTorch (.pth) |
| Nabra-82M para sherpa-onnx | 82 M | Árabe (MSA) | Fonemas | Apache-2.0 | ONNX |
| Kokoro-82M | 82 M | Multilingüe (incl. árabe) | Fonemas | Apache-2.0 | ONNX/PyTorch |

La comparativa se limita a variantes del mismo linaje; no se dispone de datos de benchmarks que permitan comparar calidad objetiva frente a otros TTS árabes.

## Limitaciones y advertencias

- Una sola voz (femenina) y un solo dialecto (saudí); no permite selección de hablante.
- Requiere fonemización externa con espeak-ng 1.52 o piper-phonemize; un error en la conversión texto-fonema degrada la salida.
- Límite práctico de ~250 símbolos por pasada (referencia k2-fsa/sherpa-onnx#4057); textos largos deben trocearse y concatenarse, con posible discontinuidad prosódica en las uniones.
- No se documentan sesgos específicos, pero al ser un modelo entrenado con datos de habla saudí puede presentar sesgos de género o de registro asociados al corpus original.
- Riesgo de alucinación acústica: como todo TTS, puede producir pronunciaciones incorrectas en palabras fuera del vocabulario o nombres propios.
- No apto para otros idiomas ni para árabe estándar sin verificar la calidad; el modelo base está etiquetado solo como `ar`.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda conservar la atribución a oddadmix y a los proyectos upstream (Kokoro-82M, StyleTTS2).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aziiizco/nabra-saudi-82m-sherpa-onnx
- Modelo base: https://huggingface.co/oddadmix/Nabra-Saudi-82M
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Incidencia sobre límite de símbolos: https://github.com/k2-fsa/sherpa-onnx/issues/4057
- piper-phonemize (npm): https://www.npmjs.com/package/piper-phonemize
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
