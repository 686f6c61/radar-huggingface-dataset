# 0720xxz/Dengxiaoping-RVC-GPT-SoVITS-TTS

## Resumen

Dengxiaoping-RVC-GPT-SoVITS-TTS es un paquete de pesos de clonación de voz publicado por el usuario 0720xxz en Hugging Face, orientado exclusivamente a investigación defensiva (detección de deepfakes, verificación de identidad de voz, antifraude y seguridad de contenidos). El repositorio reúne dos pipelines distintos: GPT-SoVITS V2ProPlus (síntesis de voz zero-shot con pesos GPT y SoVITS) y RVC v2 (conversión de voz), además de paquetes `.gsvm` listos para cargar en la aplicación Android GSV Mobile 3.2.1, con variantes para CPU y para aceleración NPU vía QNN.

El modelo clona la voz de una caracterización televisiva de Deng Xiaoping a partir de material público (discursos y grabaciones de ficción), segmentado con VAD y etiquetado automáticamente con `funasr paraformer-zh`. Se entrenó con una sola RTX 4090D de 24 GB (consumo de 5-8 GB) para la fase GPT-SoVITS y con una A800 de 80 GB para la fase RVC. El repositorio ocupa 5,4 GB e incluye pesos en formato `.ckpt`/`.pth`, muestras WAV de prueba y sumas SHA-256.

Su relevancia es doble: por un lado, sirve como material de referencia para construir detectores de audio sintético y sistemas de verificación de hablante; por otro, ilustra los riesgos de los modelos de clonación de voz aplicados a figuras públicas, con una licencia restringida a uso defensivo que limita explícitamente cualquier uso comercial o de suplantación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT-SoVITS V2ProPlus (síntesis TTS) + RVC v2 (conversión de voz) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos nativos `.ckpt`/`.pth`; paquetes `.gsvm` para CPU y QNN/NPU) |
| Idiomas soportados | chino (zh) |
| Licencia | defensive-research-only (etiqueta `other`) |
| Formato de pesos | `.ckpt` (GPT), `.pth` (SoVITS), `.gsvm` (GSV Mobile, CPU y QNN) |
| Frecuencia de muestreo | 32 kHz (GPT-SoVITS) y 48 kHz (RVC) |
| Tamaño del repositorio | 5,4 GB |
| Hardware de entrenamiento | RTX 4090D 24 GB (GPT-SoVITS); A800 80 GB (RVC) |
| Entorno de entrenamiento | torch 2.1.2+cu121, transformers 4.49.0, x_transformers 1.38.0, librosa 0.10.2 |

## Arquitectura y entrenamiento

El paquete combina dos arquitecturas complementarias. GPT-SoVITS V2ProPlus es un sistema TTS de dos etapas: un modelo GPT autorregresivo que predice tokens semánticos y un modelo SoVITS (basado en VITS) que convierte esos tokens en audio a 32 kHz. Los pesos entregados son `drama-e16.ckpt` (GPT, 16 épocas) y `Dplus_e16_s368.pth` (SoVITS, época 16, paso 368). RVC v2 actúa como conversor de voz a 48 kHz, transformando una grabación de entrada en la voz objetivo preservando prosodia y contenido lingüístico.

Los datos de entrenamiento proceden de discursos públicos y grabaciones de ficción, segmentados con detección de actividad de voz (VAD) y transcritos automáticamente con `funasr paraformer-zh`. La versión v3 del conjunto contiene 1909 segmentos, frente a los 1517 del conjunto de control de la misma voz. En la fase de desarrollo se midió la similitud de voz con `resemblyzer`, obteniendo una coseno de 0,8543 (v1) frente a una línea base intra-hablante de 0,8977 sobre grabaciones reales. No se documenta el número total de tokens de audio ni si se aplicaron técnicas de refinamiento por preferencias.

## Capacidades

- Síntesis de voz (TTS) en chino con clonación de timbre a partir de los pesos GPT y SoVITS.
- Conversión de voz (voice conversion) mediante RVC v2 a 48 kHz.
- Paquetes `.gsvm` para ejecución en Android: variante CPU y variante NPU con pipeline QNN compartido.
- Ajuste de velocidad de síntesis en escritorio (recomendado 0,85x); en modo QNN solo se admite 1,0x.
- Generación de audio de prueba incluida en el repositorio (`Dplus_e16-85.wav` y otros WAV).
- Verificación de integridad mediante `SHA256SUMS.txt`.
- No se documenta soporte de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Detección de deepfakes de audio: el paquete permite generar muestras sintéticas etiquetadas de una voz concreta para entrenar y evaluar clasificadores de audio falso, usando la similitud de voz medida (coseno 0,8543) como referencia de calibración.
- Verificación de hablante y antifraude: los pesos RVC y GPT-SoVITS sirven para construir pruebas de adversario contra sistemas de autenticación por voz y medir su tasa de falsos positivos ante intentos de suplantación.
- Investigación en seguridad de contenidos: análisis de cómo los modelos TTS de código abierto pueden replicar voces de figuras públicas y qué señales forenses (artefactos espectrales, marcas de agua) permiten identificarlos.
- Evaluación de robustez de detectores comerciales: alimentar detectores de deepfake con audio generado a distintas velocidades (0,85x y 1,0x) y frecuencias de muestreo (32 kHz y 48 kHz) para medir su degradación.
- Estudio de marcos regulatorios: material de partida para probar mecanismos de etiquetado de contenido sintético conforme a la normativa de deep synthesis.
- Análisis de sesgos y representación: examinar cómo los datasets de discursos públicos y ficción televisiva condicionan la calidad de la clonación y la fidelidad prosódica.
- Pruebas de despliegue móvil: validación de la ejecución en Android con GSV Mobile 3.2.1 en modo CPU y NPU (QNN) para estudiar el rendimiento de TTS en dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de calidad es la similitud de voz con `resemblyzer`: coseno de 0,8543 (v1) frente a una línea base intra-hablante de 0,8977. No hay cifras de MOS, WER, RTF ni comparativas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento de GPT-SoVITS consumió 5-8 GB en una RTX 4090D de 24 GB, por lo que la inferencia debería caber en GPUs consumer de gama media-alta.
- GPU recomendadas: RTX 4090D (usada en entrenamiento), A800 80 GB (fase RVC). Para inferencia no se especifican modelos concretos.
- Cabe en GPU consumer: sí, según el consumo de entrenamiento documentado (5-8 GB), aunque no se detalla el pico de inferencia.
- Opciones de despliegue: GPT-SoVITS (escritorio, con entorno Python propio), GSV Mobile 3.2.1 en Android (paquetes `.gsvm` para CPU y NPU/QNN). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Se indica que el modo QNN solo soporta síntesis a 1,0x y que en escritorio se recomienda 0,85x.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Dengxiaoping-RVC-GPT-SoVITS-TTS | Clonación de voz (GPT-SoVITS + RVC) | zh | defensive-research-only | Hugging Face, 5,4 GB | Pesos GPT/SoVITS/RVC y paquetes Android `.gsvm` |
| GPT-SoVITS (proyecto base) | TTS zero-shot | zh, en, ja, ko, yue | MIT (según proyecto original) | GitHub y Hugging Face | Framework general; este repo solo aporta pesos de una voz |
| RVC v2 (proyecto base) | Conversión de voz | multiidioma | MIT (según proyecto original) | GitHub | Conversor de voz; este repo solo aporta pesos de una voz |
| CosyVoice | TTS y clonación | zh, en, ja, ko, yue | Apache 2.0 (según versión) | ModelScope y Hugging Face | Alternativa TTS de Alibaba; no verificada en esta ficha |

No se dispone de comparativas de rendimiento publicadas entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia `defensive-research-only`: prohíbe explícitamente suplantación, fraude, falsificación de declaraciones, difusión de desinformación y cualquier uso ilegal; no es apta para uso comercial.
- La voz corresponde a una persona real (caracterización televisiva de Deng Xiaoping); el mantenedor no representa a la persona ni a los titulares de derechos, y el repositorio se retirará si los derechos lo solicitan.
- El audio sintetizado es contenido de deep synthesis y debe etiquetarse de forma visible conforme a la normativa aplicable (por ejemplo, la normativa china sobre deep synthesis).
- Solo soporta chino; no hay capacidades multilingües documentadas.
- No se documentan sesgos específicos, pero el dataset (discursos públicos y ficción) puede introducir sesgos de dominio y de estilo prosódico.
- Riesgo de alucinación en el sentido de artefactos de síntesis y prosodia no natural; no hay métricas publicadas de fidelidad.
- En modo QNN (NPU) solo se admite velocidad 1,0x; el ajuste de velocidad en escritorio requiere configuración adicional (`GSV-SPEED.txt`).
- El repositorio tiene 0 descargas y 1 like; no hay evidencia de validación comunitaria ni de mantenimiento continuado.
- Los archivos `.pth`/`.ckpt` se almacenan con Git LFS y requieren `git lfs pull` tras el clonado.
- Existe un archivo intermedio incompleto (`Dbase_e16-42.wav.part`) que no forma parte del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/0720xxz/Dengxiaoping-RVC-GPT-SoVITS-TTS
- Repositorio GitHub mencionado en la model card: no disponible (no se incluye URL en la información proporcionada)
- GPT-SoVITS (proyecto base): no disponible en la información proporcionada
- RVC v2 (proyecto base): no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
