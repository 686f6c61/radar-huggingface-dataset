# alesha-pro/GigaAM-Dev-GGUF

## Resumen
GigaAM-Dev es un ajuste fino del modelo de reconocimiento automatico del habla (ASR) GigaAM-v4 de ai-sage, especializado en terminologia tecnica en ruso para desarrolladores e ingenieros de IA. Lo publica el usuario independiente alesha-pro como un derivado comunitario, no afiliado a los autores originales, y se distribuye empaquetado en formato GGUF cuantizado Q8_0 para su uso con el cliente Hex (transcribe.cpp) y otros runners locales compatibles.

El problema que resuelve es concreto: los modelos ASR rusos genericos transcriben bien el habla cotidiana pero degradan gravemente los terminos tecnicos, nombres de herramientas, comandos de CLI y cambios de codigo entre idiomas (por ejemplo, "Claude Code" transcrito como "клуд Кот" o "GitHub Actions" como "Geathab Actions"). GigaAM-Dev corrige esta terminologia directamente en los pesos, sin diccionarios de hotwords externos ni postprocesado.

Tecnicamente parte de la arquitectura E2E RNN-T de GigaAM-v4 y aplica una actualizacion quirurgica de parametros: congela el encoder acustico, la proyeccion acustica y el tokenizer SentencePiece, y entrena unicamente 8 tensores de la red de prediccion RNN-T y las proyecciones conjuntas (1.581.505 parametros). Se ofrece en dos variantes, una estandar y otra experimental con 10.000 grafias tecnicas adicionales. El repositorio ocupa 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T end-to-end (transducer) sobre encoder acustico de GigaAM-v4 |
| Parametros totales | no disponible (solo se documentan 1.581.505 parametros entrenados en el ajuste) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico formato publicado) |
| Idiomas soportados | ruso (principal), ingles (terminos y cambios de codigo) |
| Licencia | MIT |
| Formato de pesos | GGUF (dos ficheros de 255 MB cada uno) |

## Arquitectura y entrenamiento
El modelo base es ai-sage/GigaAM-v4 en su variante E2E RNN-T, convertido a GGUF Q8_0 por handy-computer/gigaam-v4-e2e-rnnt-gguf. Sobre esa base se aplica un ajuste fino de actualizacion quirurgica de parametros: el encoder acustico, la proyeccion acustica y el tokenizer SentencePiece permanecen completamente congelados, y solo se entrenan 8 tensores GGUF de la red de prediccion RNN-T y las proyecciones conjuntas, un total de 1.581.505 parametros. La funcion de perdida combina RNN-T loss con regularizacion KL hacia la cabeza congelada de v4 para preservar la calidad general en ruso, seguida de un escalado del delta de pesos.

El entrenamiento usa exclusivamente habla sintetica: cero grabaciones personales y cero transcripciones humanas. El audio se genero con Silero V5 CIS Base (MIT) con 18 voces sinteticas. La variante GigaAM-Dev emplea 18.016 enunciados (unas 21 horas) mezclando terminologia IT/IA, flexiones rusas y habla cotidiana; la variante 10K emplea 150.121 enunciados (unas 128 horas) anadiendo 10.000 grafias tecnicas y controles de habla ordinaria. El computo total (sintesis y entrenamiento) de la variante base se completo en menos de 10 minutos en una sola RTX 3090.

## Capacidades
- Transcripcion de voz a texto en ruso con reconocimiento reforzado de terminologia de desarrollo de software e IA.
- Reconocimiento de nombres de modelos, librerias, paquetes, herramientas de CLI y flags de linea de comandos.
- Manejo de cambios de codigo entre ruso e ingles (code-switching) en el mismo enunciado.
- Dictado tecnico local sin dependencia de APIs en la nube.
- Inferencia con la misma arquitectura, tokenizer y velocidad que el GigaAM v4 original (sustitucion directa en GGUF).
- No soporta tool calling, agentes, vision ni audio generativo; es un modelo puramente ASR.

## Casos de uso
- Dictado para desarrolladores: transcripcion de notas de voz y documentacion tecnica donde aparecen nombres de frameworks y comandos, aprovechando la mejora de 75 a 211 menciones exactas de terminos en podcasts IT frente al v4 original.
- Documentacion de reuniones de ingenieria: transcripcion de sesiones tecnicas en ruso donde se discuten repositorios, servicios y pipelines, reduciendo la correccion manual posterior.
- Subtitulado de contenido tecnico: generacion de subtitulos para podcasts y charlas de desarrollo en ruso (Podlodka, DevZen) con terminologia correcta.
- Asistentes de voz para entornos de programacion: integracion local en herramientas de escritorio para dictar comandos y nombres de funciones sin enviar audio a la nube.
- Investigacion en ASR: base ligera para estudiar ajustes quirurgicos de parametros y entrenamiento con habla sintetica en dominios especializados.
- Prototipado en local: despliegue en portatiles y estaciones de trabajo mediante Hex o transcribe.cpp gracias a sus 255 MB y su baja latencia (unos 214 ms de mediana por enunciado corto en Apple Silicon).
- Transcripcion de material educativo: cursos y tutoriales de programacion en ruso donde los terminos tecnicos deben quedar correctamente escritos.

## Benchmarks y rendimiento
Evaluados con Hex 3.8.1 CLI en modo ruso, salida cruda sin diccionarios de reemplazo. La metrica de terminos se mide como menciones exactas sobre el total; WER menor es mejor.

| Metrica | GigaAM v3 (stock) | GigaAM v4 (stock) | GigaAM-Dev |
|---|---:|---:|---:|
| Podcasts IT reales (Podlodka + DevZen, terminos exactos / 293) | 32 | 75 | 211 |
| Episodios adicionales DevZen (terminos estrictos / 95) | 24 | 40 | 52 |
| Frases tecnicas cortas (nucleo / 320) | 35 | 191 | 270 |
| Habla rusa cotidiana (FLEURS WER) | 4,48% | 3,47% | 3,66% |
| Tamano de fichero (Q8_0 GGUF) | 274 MB | 255 MB | 255 MB |

En el conjunto sintetico extendido de 10.000 terminos, GigaAM-Dev 10K alcanza 3.278 grafias exactas frente a 1.911 de GigaAM-Dev y 936 de v3 stock, con 3,62% de WER en FLEURS ruso y 12,20% de WER en CS-FLEURS mixto (frente al 10,66% de GigaAM-Dev).

## Requisitos de hardware
- VRAM estimada para inferencia: muy baja; los ficheros Q8_0 ocupan 255 MB, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna; el entrenamiento de referencia se hizo en una RTX 3090, pero la inferencia no requiere hardware dedicado.
- Cabe en GPU consumer: si, en todas las gamas actuales; tambien en Apple Silicon (la latencia de referencia se midio en esta plataforma).
- Opciones de despliegue: Hex (transcribe.cpp) como cliente principal; otros runners compatibles con GGUF y con la arquitectura RNN-T de GigaAM.
- Latencia y throughput: aproximadamente 214 ms de mediana por enunciado corto con Hex CLI en Apple Silicon; misma velocidad que el GigaAM v4 stock.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM-Dev (este) | no disponible (ajuste de 1,58 M) | no disponible | ASR ruso con terminologia tecnica | MIT | GGUF en Hugging Face |
| GigaAM v4 stock (ai-sage) | no disponible | no disponible | ASR ruso generalista | MIT | Hugging Face |
| GigaAM v3 stock | no disponible | no disponible | ASR ruso generalista (generacion anterior) | MIT | Hugging Face |
| Whisper (OpenAI) | no disponible en la informacion | no disponible | ASR multilingue generalista | MIT | Hugging Face |

Los datos de rendimiento comparado disponibles se limitan a la tabla de benchmarks frente a GigaAM v3 y v4; no se han publicado comparaciones con Whisper u otros sistemas en la informacion proporcionada.

## Limitaciones y advertencias
- GigaAM-Dev puede preferir la grafia tecnica en sustantivos rusos ambiguos: "мой сосед докер" puede transcribirse como "мой сосед Docker".
- La variante 10K puede forzar transliteracion latina en frases no tecnicas poco frecuentes durante el cambio de codigo.
- El entrenamiento es 100% sintetico (voces de Silero V5), lo que puede introducir un sesgo de dominio respecto a voces y acentos reales no representados.
- El WER en habla cotidiana empeora ligeramente respecto al v4 stock (3,66% frente a 3,47%).
- Modelo orientado al ruso; el soporte de ingles se limita a terminos y cambios de codigo, no a transcripcion general en ingles.
- Es un ajuste comunitario independiente, no afiliado ni respaldado por los autores de GigaAM; la calidad y el mantenimiento dependen del autor del repositorio.
- La licencia MIT permite uso comercial, pero deben conservarse los avisos de atribucion de los componentes upstream incluidos en el directorio licenses/.
- El recuento de parametros totales no esta verificado ni documentado; no debe inferirse el tamano del modelo a partir del tamano de los pesos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/alesha-pro/GigaAM-Dev-GGUF
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Conversion GGUF base: https://huggingface.co/handy-computer/gigaam-v4-e2e-rnnt-gguf
- Cliente Hex: https://anoma.ly/hex
- Repositorio Hex: https://github.com/anomalyco/hex
- transcribe.cpp: https://github.com/anomalyco/transcribe.cpp
- Generador TTS Silero: https://github.com/snakers4/silero-models
