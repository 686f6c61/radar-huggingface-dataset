# ArifiLabs/WeSpeaker-ResNet34-LM-GGUF

## Resumen

WeSpeaker-ResNet34-LM-GGUF es una conversión a formato GGUF del modelo Wespeaker/wespeaker-voxceleb-resnet34-LM, una red de extracción de embeddings de hablante de 256 dimensiones basada en ResNet34 y desarrollada por el proyecto WeNet/WeSpeaker. ArifiLabs publica esta versión cuantizada en F16 optimizada para su runtime nativo en C++20, llama-voice.cpp, con el objetivo de ofrecer identificación y verificación de hablante (voiceprints) en local, sin dependencias de Python y con 0 MiB de VRAM al ejecutarse en CPU.

El modelo resuelve el problema de reconocer quién habla a partir de audio, generando un vector de rasgos biométricos de voz comparable mediante similitud coseno. Su relevancia actual reside en que empaqueta una tarea clásica de biometría de voz en un único GGUF de 12,7 MiB que se integra directamente en un servidor de voz en C++, con benchmarks anunciados de 37,3x tiempo real en CPU y 114x en GPU, y resultados de 0,00 % EER y AUC 1,0000 en un conjunto propio de 122 clips de campo lejano.

Se trata de un modelo pequeño (6,63 millones de parámetros) especializado en clasificación de audio, no un modelo de lenguaje: no genera texto ni mantiene contexto conversacional. La ventana de contexto, entendida aquí como duración máxima de audio procesable, no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet34-LM (red convolucional ResNet34 con proyección lineal a embedding de 256 dimensiones) |
| Parametros totales | 6.630.080 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 (GGUF); no se documentan otras cuantizaciones en el repositorio |
| Idiomas soportados | Inglés (etiqueta `en` en el Hub); el modelo opera sobre características acústicas, no sobre texto |
| Licencia | Apache-2.0 (pesos); el runtime y los scripts de conversión de Arifi Labs usan MITNC-1.0 |
| Formato de pesos | GGUF (archivo `wespeaker-resnet34-f16.gguf`, 12,7 MiB) |

## Arquitectura y entrenamiento

El modelo original es Wespeaker ResNet34-LM, una red de reconocimiento de hablante basada en ResNet34 con una capa de proyección lineal que produce embeddings de hablante de 256 dimensiones. Es el modelo de referencia de WeSpeaker (WeNet) entrenado sobre VoxCeleb, según se deduce del nombre del checkpoint (`wespeaker-voxceleb-resnet34-LM`). Los detalles de composición del dataset de entrenamiento, número de tokens de audio, funciones de pérdida (típicamente AAM-Softmax en este tipo de modelos) y procesos de aumentación no se especifican en la información disponible.

La contribución de ArifiLabs es la conversión a GGUF en F16 (12,7 MiB) para el runtime llama-voice.cpp v0.7.3, que actúa sobre los pesos sin reentrenar el modelo. Sobre ese runtime se añaden funciones de producto: "Adaptive VoicePrints" con triple verificación, agrupación automática de invitados (auto-guest clustering), memoria por hablante y bloqueo del autoeco de TTS. El runtime nativo en C++20 se distribuye bajo licencia MITNC-1.0 y la build v0.7.3 reporta 48/48 tests superados.

## Capacidades

- Reconocimiento de hablante (speaker recognition) y verificación de hablante (speaker verification) mediante embeddings de 256 dimensiones.
- Comparación biométrica de voz (voiceprints) por similitud entre embeddings.
- Clasificación de audio con pipeline `audio-classification`.
- Identificación de hablantes en audio de campo lejano, según los benchmarks del autor sobre clips domésticos.
- Bloqueo del autoeco de TTS (self-echo blocking) dentro del runtime llama-voice.cpp.
- Memoria por hablante y agrupación automática de invitados en el runtime.
- No es un modelo de lenguaje: no ofrece generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión ni de transcripción de voz a texto.

## Casos de uso

- Autenticación biométrica de voz en local: extracción de un embedding de 256 dimensiones del audio entrante y verificación contra el voiceprint registrado del usuario mediante similitud coseno, todo en CPU con 12,7 MiB de peso y 0 MiB de VRAM, adecuado para dispositivos sin GPU.
- Control de acceso doméstico por hablante: integración en el servidor `llama-voice-server` con `--speaker-id`, permitiendo distinguir a los miembros del hogar con las tarjetas de hablante ("Speaker Person Cards") que genera el runtime.
- Etiquetado de reuniones y grabaciones: combinar este modelo con un sistema de diarización como Nemotron-3-Diarization-GGUF para asignar nombres a los segmentos de habla que dicho sistema haya separado previamente, según la recomendación del autor.
- Supresión del eco de TTS en asistentes de voz: el modo de bloqueo de autoeco del runtime evita que el asistente se identifique a sí mismo como usuario cuando su propia salida de voz vuelve por el micrófono.
- Verificación rápida en pipelines de audio sin Python: descarga y ejecución mediante `llama-voice-cli --download wespeaker` y carga directa en servidores C++20, útil en entornos embebidos o con dependencias mínimas.
- Detección de marcas de voz en archivos archivísticos masivos: por su pequeño tamaño y su caudal en CPU (37,3x tiempo real), puede procesarse en lotes grandes para agrupar fragmentos de audio por hablante antes de un análisis posterior.

## Benchmarks y rendimiento

Los únicos datos disponibles son los reportados por el autor en la model card y en su página de benchmarks.

| Metrica | Valor | Condicion |
|---|---|---|
| EER | 0,00 % | 122 clips reales de campo lejano doméstico |
| AUC | 1,0000 | 122 clips reales de campo lejano doméstico |
| Ranking | 1 de 7 modelos de hablante probados | Mismo benchmark del autor |
| Rendimiento CPU (frío) | 37,3x tiempo real | Rojo Q; en build v0.7.3: 29,1x en frío / 37,8x en caliente |
| Rendimiento GPU | 114,0x tiempo real | llama-voice.cpp v0.7.3 |
| Memoria de GPU | 0 MiB | Modo CPU (`--speaker-id-cpu`) |
| Tamano del archivo | 12,7 MiB | F16 GGUF |

No se han publicado resultados de benchmarks estándar (VoxCeleb EER, MMLU, HumanEval, GSM8K) en la información disponible, y los datos anteriores proceden de la evaluación propia del autor sobre un conjunto reducido, por lo que deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada: 0 MiB en ejecución CPU; el modelo pesa 12,7 MiB en F16.
- GPU recomendadas: el autor reporta 114,0x tiempo real en GPU, sin especificar modelos concretos de GPU; cualquier GPU con soporte del runtime de llama-voice.cpp resulta sobrada por el tamaño del modelo.
- Consumer GPU: cabe con holgura en cualquier GPU de consumo, dado que el modelo ocupa unos pocos megas; de hecho la ejecución recomendada en CPU no usa VRAM.
- Opciones de despliegue: runtime nativo llama-voice.cpp (v0.7.3), con binarios `llama-voice-cli` y `llama-voice-server`. No se documenta soporte de vLLM, TGI, Ollama ni llama.cpp en la información disponible.
- Latencia y throughput: 37,3x tiempo real en CPU y 114,0x en GPU según el autor; 29,1x en CPU en frío y 37,8x en caliente en la build v0.7.3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeSpeaker-ResNet34-LM-GGUF (este) | 6,63 M | No disponible | 0,00 % EER en 122 clips de campo lejano (benchmark del autor); 37,3x RT CPU | Apache-2.0 (pesos) | GGUF en Hugging Face, runtime llama-voice.cpp |
| Wespeaker/wespeaker-voxceleb-resnet34-LM (upstream) | No disponible en la información | No disponible | No disponible en la información | Apache-2.0 | Pesos originales en Hugging Face, formato PyTorch |
| Nemotron-3-Diarization-GGUF | No disponible | No disponible | No disponible en la información | No disponible en la información | GGUF de ArifiLabs; el propio autor lo propone como complemento para diarización de hasta 8 hablantes |

La comparación directa con modelos de la misma familia (ECAPA-TDNN, x-vector, otros ResNet de WeSpeaker) no está disponible en la información proporcionada. El autor indica que este modelo quedó primero de 7 modelos de hablante probados, pero no detalla cuáles eran ni sus cifras.

## Limitaciones y advertencias

- Los benchmarks presentados (0,00 % EER, AUC 1,0000) proceden de una evaluación propia del autor sobre 122 clips de un único entorno doméstico de campo lejano; no equivalen a resultados de VoxCeleb y podrían no generalizar a otros dominios, micrófonos, idiomas o condiciones de ruido.
- El modelo está etiquetado para inglés y derivado de VoxCeleb; su comportamiento con hablantes de otros idiomas o acentos no está documentado.
- No hay información sobre sesgos por edad, género, etnia o calidad de micrófono.
- El modelo no genera texto ni mantiene contexto: la noción de contexto no aplica y no debe esperarse razonamiento.
- La licencia Apache-2.0 cubre los pesos, pero el runtime llama-voice.cpp y los scripts de conversión usan MITNC-1.0, una licencia distinta de MIT estándar; conviene revisar sus términos antes de uso comercial.
- El repositorio aparece con tamaño 0,0 GB en metadatos del Hub frente a los 12,7 MiB declarados en la model card; el archivo se referencia por checksum SHA-256, por lo que se recomienda verificar la integridad tras la descarga.
- No se documentan otras cuantizaciones (Q4, Q8) ni versiones para llama.cpp estándar; la única opción disponible es F16 para llama-voice.cpp.
- La identificación de hablante es un dato biométrico: su uso en producción está sujeto a normativa de protección de datos (RGPD en la UE) y requiere consentimiento de los usuarios.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/WeSpeaker-ResNet34-LM-GGUF
- Modelo original: https://huggingface.co/Wespeaker/wespeaker-voxceleb-resnet34-LM
- Runtime llama-voice.cpp (v0.7.3): https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space de demostración: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Colección completa de GGUFs de voz: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Página del producto: https://arifilabs.com/llama-voice-cpp/
