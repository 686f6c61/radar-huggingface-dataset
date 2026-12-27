# greenerdalii/shuo-tts

## Resumen
ShuoTTS v3.0.0 es un sistema de síntesis de voz (text-to-speech) bilingüe para mandarín, inglés y cambio de código dentro de la misma frase, desarrollado por el usuario greenerdalii como evolución de la serie Paradee-zh. Su rasgo diferencial es el empaquetado: todo el pipeline —front end neural de mandarín (g2pO), G2P embebido de inglés, DiT de Flow-Matching de 4 pasos (S3-v2 Harmonic-Sharp) y vocoder neuronal Vocos-24kHz— cabe en un único fichero de 29,94 MiB (`shuotts_v3.0.bin`) con 28,00 M de parámetros en INT8, listo para mmap y sin diccionarios externos.

El modelo está orientado a despliegue en el borde (edge) y en CPU sin dependencias pesadas: implementación nativa en Rust, cero dependencias externas y cero componentes con licencia GPL. Se distribuye bajo Apache-2.0 y declara soporte de streaming y cuantización INT8 sobre el pipeline text-to-speech de ONNX.

Su relevancia actual radica en la relación calidad/tamaño: con menos de 30 MiB de pesos declara una tasa de error de caracteres (CER) en mandarín por debajo del 1 % y una latencia de carga en frío de 11,6 ms, además de velocidades de 39,5x tiempo real. El autor lo posiciona como destilación desde Qwen3-TTS-1.7B (V7c) y compatibilidad heredada con los artefactos v2.0.0 y v1.2.1. No obstante, el repositorio de Hugging Face tiene tamaño 0.0 GB y 0 descargas en el momento de la consulta, por lo que todo el rendimiento declarado procede de la model card y no está verificado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres etapas: front end neuronal G2P de mandarin `g2pO` (1,99 M) + DiT de Flow-Matching de 4 pasos `S3-v2 Harmonic-Sharp` (12,48 M) + vocoder neuronal `Vocos-24kHz` (13,53 M) |
| Parametros totales | 28,00 M en INT8 (fichero `shuotts_v3.0.bin` de 29,94 MiB / 31.395.036 bytes) |
| Parametros activos | no disponible (el pipeline no se describe como MoE; las cifras por etapa se indican en arquitectura) |
| Longitud de contexto | no disponible (modelo de TTS por frase; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | INT8 (pesos cuantizados); artefactos heredados en ONNX opset-17 int8 entrega v1.2.1 |
| Idiomas soportados | zh (mandarín), en (inglés) y cambio de código zh-en dentro de la misma frase |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX como librería declarada y fichero único propietario `shuotts_v3.0.bin` (mmap-ready); artefactos heredados `paradee_v12.p8m` y `paradee_int8.onnx` |

## Arquitectura y entrenamiento
ShuoTTS v3.0.0 separa el pipeline en tres módulos empaquetados en un solo fichero. El front end `g2pO` (1,99 M de parámetros) resuelve la conversión de grafemas a fonemas para mandarín con un modelo neuronal en lugar de diccionarios externos; el por el contrario, el G2P de inglés va embebido en el propio paquete. La síntesis acústica se realiza con un DiT de Flow-Matching de 4 pasos denominado `S3-v2 Harmonic-Sharp` (12,48 M de parámetros), una reducción agresiva del número de pasos de muestreo habitual en flow-matching que explica la velocidad de inferencia declarada. La conversión final a forma de onda corre a cargo de `Vocos-24kHz` (13,53 M), un vocoder neuronal en dominio mel a 24 kHz con licencia MIT.

El entrenamiento combina destilación y modelos base de terceros: el teacher declarado para la versión V7c es Qwen3-TTS-12Hz-1.7B-Base, y herencia de la línea anterior basada en Kokoro-82M-v1.1-zh (series v1.2 y v2.0). El número de tokens de entrenamiento, la composición exacta del dataset y si se aplicó RLHF o DPO no están disponibles en la información proporcionada. Los rasgos técnicos destacados son la cuantización INT8 de todo el pipeline, el empaquetado en un único fichero con mmap, la ausencia de dependencias externas y la ausencia de componentes GPL, lo que habilita su integración en productos propietarios.

## Capacidades
- Síntesis de voz (TTS) en mandarín y en inglés con salida mel a 24 kHz.
- Cambio de código (code-switching) zh-en dentro de una misma frase, incluyendo préstamos léxicos del inglés en el discurso en mandarín.
- Normalización y conversión de grafemas a fonemas (G2P) neuronal para mandarín sin diccionarios externos.
- Streaming de audio y generación de una sola frase o de lotes (se citan pruebas de 400 utt en la model card).
- Inferencia nativa en CPU con implementación en Rust y cero dependencias; ejecución también sobre ONNX y en WebAssembly del lado del cliente en la demo del Space.
- Carga en memoria por mmap con huella de 31,6 MiB y RSS pico de 63,8 MB en una utt (M1 Pro), según cifras del autor.
- No se documenta soporte de tool calling, ni modo razonamiento, ni clonación de voz, ni control de emociones o prosodia más allá de lo implícito en la síntesis.

## Casos de uso
- Asistentes de voz embebidos en dispositivos sin GPU: al ser un único fichero de 29,94 MiB con RSS pico de 63,8 MB, se puede embarcar en routers, terminales IoT o equipos de punto de venta y biosec…… la síntesis local de respuestas en mandarín e inglés sin conexión.
- Síntesis de voz para contenido educativo bilingüe zh-en: el soporte de cambio de código permitiría leer fichas técnicas o material bilingüe sin introducir pausas adicionales ni alternar entre dos motores TTS.
- Integración en aplicaciones de escritorio en Rust: la implementación nativa sin dependencias permite añadir narración a un editor, lector de pantalla o CLI sin arrastrar un `pip install` de 374,7 MiB como en la línea v1.2.1.
- Navegador y aplicaciones web offline: la demo declara ejecución en WebAssembly del lado del cliente, por lo que la síntesis se puede encapsular en una página sin backend ni clave de API, útil para tutoriales, documentos accesibles o lectura de aplicaciones web.
- Generación de audio para prototipado rápido de productos de voz: con 39,5x tiempo real declarado en modo 1T Accelerated, permite regenerar cientos de locuciones en lotes durante el desarrollo de un asistente.
- Transcripción accesible en pantalla para aplicaciones privadas: al no requerir servicio en la nube, evita el envío de texto a terceros, circunstancia relevante en entornos sanitarios o financieros con requisitos de confidencialidad.
- Avisos de sistemas (IVR, navegación, seguridad): el streaming y la carga en frío de 11,6 ms permiten infundir anuncios de poco texto con latencia perceptible baja en CPU sin GPU dedicada.

## Benchmarks y rendimiento
Los resultados declarados por el autor no están verificados de forma independiente (`verified: false`). Se reproducen a continuación tal y como aparecen en el model-index.

| Modelo | Test | Conjunto de evaluación | Métrica | Valor |
|---|---|---|---|---|
| ShuoTTS v3.0.0 | Text-to-Speech | ShuoTTS Public-400 (200 mandarín / 100 inglés / 100 code-switch) | CER mandarín (Paraformer-zh) | 0,99 |
| ShuoTTS v3.0.0 | Text-to-Speech | ShuoTTS Public-400 | WER inglés (Whisper large-v3) | 0,78 |
| ShuoTTS v3.0.0 | Text-to-Speech | ShuoTTS Public-400 | CER code-switch (Whisper large-v3) | 2,71 |
| Legacy 8M (v1.2/v2.0) | Text-to-Speech | Legacy held-out (200 mandarín / 200 inglés / 200 code-switch) | CER mandarín (Paraformer-zh) | 8,49 |
| Legacy 8M (v1.2/v2.0) | Text-to-Speech | Legacy held-out | WER inglés (Whisper large-v3) | 3,31 |
| Legacy 8M (v1.2/v2.0) | Text-to-Speech | Legacy held-out | CER code-switch (Whisper large-v3) | 3,79 |
| Legacy 8M (v1.2/v2.0) | Text-to-Speech | Legacy held-out | Similitud de hablante frente a Kokoro teacher (CAM++) | 0,9445 |
| Legacy 8M (v1.2/v2.0) | Text-to-Speech | Legacy held-out | UTMOS22 zh (solo relativo) | 3,57 |

Métricas operativas declaradas en la model card (no forman parte del model-index): carga en frío de 11,6 ms, 39,5x tiempo real en 1 hilo Accelerated, 12,4x en 1 hilo Rust, RSS pico de 63,8 MB en una utt y 147 MB en un lote de 400 utt sobre M1 Pro. La tarjeta también cita un 0,921 de recall en el conjunto Public-400 y un 0,98 % de CER en el subconjunto «core» de mandarín. No se han publicado otros resultados de benchmarks (por ejemplo MMLU, HumanEval o GSM8K) en la información disponible, que además no aplican a un modelo TTS.

## Requisitos de hardware
- VRAM estimada: el modelo está diseñado para CPU; el paquete completo ocupa 31,6 MiB en disco y 31,6 MB de huella, con RSS pico declarado de 63,8 MB para una utt en un Apple M1 Pro. En GPU, la memoria necesaria sería del orden de decenas de megabytes de pesos más buffers de la sesión ONNX; no se publica una cifra de VRAM concreta para GPU.
- GPU recomendadas: no disponible. No se documentan pruebas ni requisitos sobre A100, H100 o RTX 4090; el foco explícito es CPU (tags `cpu`, `edge`) y ejecución en navegador mediante WebAssembly.
- Cabida en GPU de consumo: no hay datos publicados, pero por el tamaño del fichero (29,94 MiB) y los 28,00 M de parámetros INT8 cabría en cualquier GPU con más de un gigabyte de memoria; esta afirmación es una inferencia del tamaño, no un dato del autor.
- Opciones de despliegue: runtime nativo en Rust del repositorio oficial (`github.com/green-dalii/shuo-tts`), fichero único mmap `shuotts_v3.0.bin`, sesiones ONNX (la librería declarada en Hugging Face es `onnx`), y demo en un Hugging Face Space con sandbox WebAssembly en el cliente. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son se camelo adecuados a un modelo TTS de este tipo.
- Latencia y throughput: load en frío de 11,6 ms y 39,5x tiempo real (modo 1T Accelerated) o 12,4x (1T Rust) sobre M1 Pro, según el autor. No se publican cifras de throughput para x86, GPU ni ARM de telefonía.
- Consideraciones de memoria: la huella depende de la longitud del texto y del número de utt por lotes (63,8 MB una utt frente a 147 MB para 400 utt en M1 Pro).

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| ShuoTTS v3.0.0 | 28,00 M (INT8) | zh, en, code-switch | Apache-2.0 | Fichero único `shuotts_v3.0.bin` (29,94 MiB) | CER zh 0,99 % y WER en 0,78 % declarados en Public-400; 39,5x RT en M1 Pro |
| Legacy ShuoTTS / Paradee 8M (v1.2, v2.0) | 7,885 M | zh, en, code-switch | Apache-2.0 | ONNX int8 (`paradee_int8.onnx`, 8,1 MiB) + `paradee_g2p.bin` | Destilado de Kokoro-82M; CER zh 1,64 %, WER en 0,16 %, CER code-switch 3,36 % en Public-400 según la model card |
| Kokoro-82M-v1.1-zh (teacher heredado) | 82 M | zh y otros | no disponible en la información | ONNX / PyTorch (no confirmado) | Modelo base citado por el autor; no se dispone de sus cifras de benchmark |
| Qwen3-TTS-12Hz-1.7B-Base (teacher v3) | 1,7 B (según nombre) | no disponible | no disponible | no disponible | Teacher declarado para ShuoTTS v3.0.0; no debe confundirse con el paquete destilado |
| Vocos-24kHz (vocoder) | parte del pipeline (13,53 M en ShuoTTS) | dependiente del texto de entrada | MIT | no disponible | Componente de síntesis de onda, no un TTS extremo a extremo |

La comparación directa se limita a las versiones hermanas del propio proyecto, cuyos valores proceden de distintos conjuntos de evaluación (Public-400 frente a Legacy held-out-600), por lo que las cifras de CER y WER no son estrictamente comparables entre sí.

## Limitaciones y advertencias
- Métricas no verificadas: todas las cifras de CER, WER, similitud de hablante y UTMOS están marcadas como `verified: false` y proceden del autor; no hay evaluación independiente conocida.
- Conjuntos de evaluación no comparables: Public-400 (400 utt) y Legacy held-out (600 utt) difieren en tamaño y composición, de modo que la mejora de CER mandarín de 8,49 % a 0,99 % no puede tomarse como una comparación limpia sin re-evaluar.
- Alucinación de contenido hablado: como cualquier TTS, existe riesgo de omisión, repetición o malpronunciación de texto, especialmente en code-switching (CER declarado del 2,71 %, el peor de los tres escenarios evaluados).
- Cobertura lingüística restringida: solo mandarín e inglés; no hay soporte declarado de castellano ni de otras variantes de chino o inglés.
- Sin control de voz ni clonación: la información no describe capacidades de cambio de hablante, marcas de emoción ni clonación zero-shot.
- Licencia y procedencia: el paquete se publica bajo Apache-2.0, pero el propio autor cita profesores con licencias no detalladas en la ficha (Qwen3-TTS-1.7B, Kokoro-82M); conviene revisar las condiciones de uso comercial de las obras derivadas con el proyecto legal. Los tags indican «no-gpl», pero no sustituyen a una auditoría de licencias de los modelos base.
- Repositorio sin actividad declarada: la ficha de Hugging Face muestra 0 descargas, 0 likes y un tamaño de repo de 0.0 GB, por lo que la presencia de los pesos en el Hub no está confirmada.
- Etiquetas de datos internos: la model card usa formato ONNX como `library_name`, pero el artefacto principal es un fichero binario propio (`.bin`) no estándar; los consumidores deberán usar el runtime oficial del proyecto o transpilarlo, y no existe garantía de interoperabilidad con runtimes ONNX genéricos.
- Sin garantías de producción: no se documentan pruebas de resistencia, control de carga concurrente, ni límites exactos de longitud máxima de frase; el rendimiento depende de la longitud del texto y del lote (huella de memoria de 63,8 MB a 147 MB en los casos citados).

## Enlaces
- Hugging Face: https://huggingface.co/greenerdalii/shuo-tts
- Repositorio GitHub: https://github.com/green-dalii/shuo-tts
- README en chino: https://github.com/green-dalii/shuo-tts/blob/main/README.zh-CN.md
- Demo en Hugging Face Space: https://huggingface.co/spaces/greenerdalii/shuo-tts-demo
- Licencia del repositorio: https://github.com/green-dalii/shuo-tts/blob/main/LICENSE
- CI del repositorio: https://github.com/green-dalii/shuo-tts/actions/workflows/ci.yml
- Modelo base citado: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Vocoder base citado: https://huggingface.co/charactr/vocos-mel-24khz
- Profesor heredado: https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh
- Línea anterior: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
