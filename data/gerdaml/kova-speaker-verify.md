# GerdaML/Kova-Speaker-Verify

## Resumen

Kova-Speaker-Verify es un paquete de verificación de hablante publicado por GerdaML el 18 de diciembre de 2026, orientado a construir perfiles de voz personalizados en local. No es un modelo único, sino una combinación de dos modelos de embeddings de hablante en formato ONNX: WeSpeaker ResNet34-LM (entrenado sobre VoxCeleb, 256 dimensiones) y 3D-Speaker CAM++ `speech_campplus_sv_zh_en_16k-common_advanced` (192 dimensiones), ambos exportados con sherpa-onnx y sin modificaciones respecto a sus versiones públicas.

El problema que resuelve es el filtrado de voz en el asistente Kova: a partir de unos 2,5 minutos de lectura (147 s, 32 frases, 45 fragmentos de 2,1 s), el sistema entrena una regresión logística L2 por modelo contra un banco de voces ajenas (`bank.npz`, con 7.288 fragmentos de FLEURS ru dev, LibriSpeech dev-clean y Kova TTS, más 3.342 ejemplos degradados). En la prueba del autor, ese perfil aceptó el 92,9 % de las ventanas del propietario frente al 94,0 % de un perfil manual con 12,8 minutos, con un 0 % de aceptación de voces extrañas cercanas y un 0,26 % en una habitación contigua simulada.

Su relevancia ahora es doble: por un lado, demuestra que una verificación de hablante utilizable cabe en 0,1 GB y se ejecuta en un portátil (0,18–0,32 s para construir el perfil, 330 MB de RSS pico); por otro, es un ejemplo de publicación reproducible con datos de evaluación declarados y limitaciones explícitas, algo poco frecuente en modelos de audio de este tamaño (0 descargas y 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos de embeddings de hablante: WeSpeaker ResNet34-LM y 3D-Speaker CAM++ (`speech_campplus_sv_zh_en_16k-common_advanced`) |
| Parametros totales | No disponible (no se declara el recuento; la huella del repositorio es de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como ventana de texto; la entrada son fragmentos de audio de 16 kHz con recortes anidados de 2,1 / 1,1 / 0,72 / 0,44 s |
| Tipos de cuantizacion | No disponible (los pesos van en ONNX; los embeddings del banco se almacenan en float16) |
| Idiomas soportados | Ruso (ru) y inglés (en) |
| Licencia | Apache 2.0 y CC-BY 4.0 combinadas (`apache-2.0-and-cc-by-4.0`, campo `license: other` con `license_name`) |
| Formato de pesos | ONNX (`res34.onnx`, `cam.onnx`) más archivos NumPy comprimidos (`bank.npz`, `probes.npz`, `noise.npz`) |

## Arquitectura y entrenamiento

El componente de extracción de características es idéntico en ambos modelos: se calculan 80 bins de filtro Kaldi sobre audio mono a 16 kHz. WeSpeaker ResNet34-LM aporta un embedding de 256 dimensiones y CAM++ uno de 192; la puntuación final es la media de los cosenos de ambos modelos. Los pesos de los dos backbones son "unchanged", es decir, no se hizo ajuste fino sobre ellos en este paquete.

El entrenamiento propio del paquete no toca los backbones: durante el enrolamiento se trocea la voz en piezas de 2,1 s, se embeben recortes anidados y tres copias degradadas de cada pieza (voz de fondo lejana, eco del asistente y limitación de banda) y se entrena una regresión logística L2 por modelo contra `bank.npz`. El banco contiene 7.288 fragmentos de discurso de FLEURS ru dev (2.829), LibriSpeech dev-clean (3.619) y Kova TTS (840), además de 3.342 ejemplos degradados. El control de calidad usa `probes.npz` (836 sondas de inicio de habla, 418 cercanas y 418 en habitación contigua simulada, por 5 ventanas): se rechaza la grabación si hay menos de 25 piezas válidas, si demasiadas piezas discrepan del resto o si la puntuación sobre las sondas es demasiado alta, y se eleva el umbral cuando el perfil resulta demasiado genérico. Los `.npz` no contienen audio ni embeddings del propietario ni de otros usuarios, y no se incluye audio de los splits de test.

## Capacidades

- Extracción de embeddings de hablante (256 y 192 dimensiones) sobre audio de 16 kHz.
- Verificación de hablante por similitud de coseno agregada de dos modelos.
- Enrolamiento rápido de perfil de voz con unos 20–30 frases cortas (2,5 minutos de lectura; 147 s en la prueba).
- Filtrado robusto a ruido contextual: voz lejana, eco del asistente y limitación de banda se incorporan explícitamente como copias degradadas durante el entrenamiento del perfil.
- Control de calidad del enrolamiento con sondas de ataque y verificación contra banco de voces ajenas.
- Detección por ventanas: puerta de aceptación con puntuación de perfil ≥ 0,35 o dos ventanas consecutivas ≥ 0,30.
- Ejecución en local con ONNX Runtime (soporte de sherpa-onnx).
- Pipelines de audio: etiqueta `audio-classification`, tareas de `speaker-verification`, `speaker-embedding` y `speaker-recognition`.
- Multilingüe limitado a ruso e inglés en los datos y pruebas declarados.

## Casos de uso

- Filtrado de voz en el asistente personal Kova: el perfil "My voice" solo reacciona a su propietario; el caso canónico del paquete, con un 0 % de aceptación de voces cercanas en la prueba del autor.
- Enrolamiento de usuario en aplicaciones de escritorio o móvil: 20–30 frases cortas, con construcción del perfil en 0,18–0,32 s y 330 MB de RSS pico, lo que permite completar el alta dentro del flujo de lectura sin infraestructura de servidor.
- Detección de activación en entornos compartidos (oficina, cocina): el diseño con `probes.npz` y la exigencia de dos ventanas consecutivas a 0,30 reducen la activación por conversaciones de fondo, con un 0,26 % de aceptación de voces en una habitación contigua simulada.
- Moderación o anonimización de audios en pipelines de datos: los embeddings extraídos por ResNet34-LM y CAM++ permiten agrupar y separar locutores en corpus de ruso e inglés, usando una librería ONNX ligera en lugar de un servicio externo.
- Investigación en biometría de voz reproducida: el banco de 3.342 ejemplos degradados y las 836 sondas sirven como base de partida para estudiar falsos positivos con voz lejana, eco y ruido de banda limitada.
- Integración en línea de comandos o microservicios: los archivos ONNX se cargan con sherpa-onnx u ONNX Runtime en CPU con dos hilos, sin GPU, para comprobar umbrales de similitud en procesos de control de calidad de audio grabado.
- Superioridad de transferencia en inglés: en la prueba con 40 locutores de LibriSpeech test-clean, el 99,9 % de las locuciones propias fueron aceptadas (mínimo 96,7 %) con 11 frases de media, un escenario aplicable a demos y evaluaciones rápidas en inglés de estudio.

## Benchmarks y rendimiento

Resultados declarados en la model card, con el código real de enrolamiento de Kova y la puerta de aceptación a 0,35 (o dos ventanas consecutivas a 0,30):

| Perfil | Ventanas del propietario | Comandos de voz propios | Extraños cercanos | Extraños, habitación contigua |
|---|---:|---:|---:|---:|
| Perfil manual, 12,8 min de dictado | 94,0 % | 96,3 % | 0 % | 0,26 % |
| Este paquete, 147 s (32 frases, 45 piezas) | 92,9 % (peor sesión 92,2 %) | 95,2 % | 0 % | 0,26 % |

Prueba de transferencia con 40 locutores de LibriSpeech test-clean (20 mujeres, 20 hombres; inglés de audiolibro en calidad de estudio):

| Metrica | Resultado |
|---|---:|
| Locuciones propias aceptadas, media (minimo) | 99,9 % (96,7 %) |
| Locutores con ≥ 90 % de propias aceptadas | 40 de 40 |
| Locuciones de otros locutores de LibriSpeech aceptadas, media | 0,54 % |
| Locutores que aceptan > 2 % de otros | 2 (2,0 % y 3,3 %) |
| Extraños de FLEURS ru, cercanos / habitación contigua | 0 % / 0 % |

Medición de recursos: MacBook Pro con Apple M5 Pro (64 GB de memoria unificada, macOS 27.3), Python 3.11, onnxruntime 1.32 con 2 hilos y carga media de fondo de 3–4. La construcción del perfil tras la última frase tardó 0,18 y 0,32 s en dos ejecuciones; el proceso completo de enrolamiento alcanzó 330 MB de memoria residente y estuvo listo 0,5 s después del arranque. El conjunto de prueba del propietario fueron 463 ventanas de 3 s no vistas de dictados posteriores y 134 comandos de voz; los extraños, 388 locuciones de FLEURS ru test, en directo y a través de un filtro de habitación contigua (paso bajo, reverberación, ruido). No se han publicado resultados de benchmarks estándar (VoxCeleb EER, MMLU u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete ocupa 0,1 GB en disco y la ejecución declarada es sobre CPU con ONNX Runtime.
- GPU recomendadas: no se declara ninguna; el paquete está pensado para CPU (la prueba se hizo en Apple M5 Pro con memoria unificada).
- Cabe en cualquier dispositivo capaz de ejecutar ONNX Runtime: portátiles de Apple, equipos con CPU x86, dispositivos embebidos; el pico de RSS en enrolamiento fue de 330 MB.
- Opciones de despliegue: ONNX Runtime 1.32 con 2 hilos y sherpa-onnx (exportador citado de ambos modelos); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no son aplicables a modelos de audio de este tipo).
- Latencia y throughput: construcción del perfil en 0,18–0,32 s tras la última frase; arranque listo en 0,5 s; el cálculo de embeddings de las frases previas ocurre en paralelo durante la lectura, de modo que no añade espera perceptible al usuario.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension del embedding | Idioma(s) | Licencia | Disponibilidad | Rendimiento declarado |
|---|---|---|---|---|---|---|
| GerdaML/Kova-Speaker-Verify | Conjunto de dos ONNX + banco de voces y sondas | 256 (ResNet34-LM) y 192 (CAM++) | ru, en | Apache 2.0 + CC-BY 4.0 | Hugging Face, 0,1 GB | 92,9 % de aceptación propia con 147 s; 0 % de extraños cercanos (prueba del autor) |
| WeSpeaker ResNet34-LM (base) | Modelo de embedding | 256 | en (VoxCeleb) | No disponible en la información | GitHub wenet-e2e/wespeaker | Usado sin cambios dentro del paquete |
| 3D-Speaker CAM++ `speech_campplus_sv_zh_en_16k-common_advanced` (base) | Modelo de embedding | 192 | zh, en | No disponible en la información | GitHub modelscope/3D-Speaker | Usado sin cambios dentro del paquete |
| sherpa-onnx (exporter y runtimes) | Lanzador de exportación y ejecución ONNX | No aplica | No aplica | No disponible en la información | GitHub k2-fsa/sherpa-onnx | No aplica |

No se dispone de resultados de benchmarks comparables con otros sistemas de verificación de hablante abiertos, como Pyannote o SpeechBrain ECAPA, en la información proporcionada; los datos anteriores se limitan a los componentes que integran el propio paquete.

## Limitaciones y advertencias

- No es verificación de identidad: es un filtro para ignorar otras voces en la sala; una voz similar o una grabación del propietario puede pasar. El autor prohíbe expresamente su uso para autenticación o control de acceso.
- Sesgo de calibración: los umbrales y controles se ajustaron con un solo hablante real (ruso, con EarPods) y sobre los mismos datos aquí presentados, sin prueba independiente; la muestra del propietario se simuló cortando dictados previos, no leyendo.
- Evaluación de transferencia limitada: la prueba de 40 locutores usa LibriSpeech, inglés de audiolibro en calidad de estudio, más fácil que un micrófono doméstico; no se empleó ningún conjunto multihablante etiquetado en ruso.
- Posible solapamiento de locutores: FLEURS no incluye etiquetas de hablante, de modo que no se pudo verificar que los locutores de ru dev (banco) y ru test no se solapen; esto afecta a la fiabilidad de la tasa del 0 % de extraños en ruso.
- Riesgo de falsos positivos en dos de los 40 locutores de LibriSpeech (2,0 % y 3,3 % de aceptación de otros), lo que indica que el margen de seguridad no es uniforme entre hablantes.
- Idiomas soportados tan solo ruso e inglés, con datos de entrenamiento y validación concentrados en esos dos idiomas; cualquier otro idioma carece de cobertura declarada.
- Restricción de licencia: la denominación `apache-2.0-and-cc-by-4.0` corresponde a un campo `license: other`; la atribución CC-BY obliga a identificar adecuadamente los datos y los modelos de origen (VoxCeleb, FLEURS, LibriSpeech, Kova TTS), por lo que conviene revisar el archivo LICENSE antes de redistribuir.
- En producción: el sistema exige al menos 25 piezas útiles de audio y su calidad se degrada con solapamiento de voces; las grabaciones rechazadas por "demasiadas piezas en desacuerdo" indican que el enrolamiento puede fallar en entornos muy ruidosos.
- Reputación del repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación externa de las cifras declaradas.

## Enlaces

- Hugging Face: https://huggingface.co/GerdaML/Kova-Speaker-Verify
- Repositorio WeSpeaker: https://github.com/wenet-e2e/wespeaker
- Repositorio 3D-Speaker: https://github.com/modelscope/3D-Speaker
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Kova Assistant (organización): https://huggingface.co/KovaML
- Kova TTS RU 1.7B 4bit MLX: https://huggingface.co/KovaML/Kova-TTS-RU-1.7B-4bit-MLX
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
