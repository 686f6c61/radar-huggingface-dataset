# gfddmw1/Lightweight-SRT-CSL-ONNX

## Resumen

Lightweight-SRT-CSL-ONNX es un paquete de modelos ONNX en INT8 para reconocimiento y traduccion continuada de lengua de signos china (CSL) que funciona de forma completamente offline y en tiempo real sobre Android. Lo publica el usuario gfddmw1 dentro del proyecto de codigo abierto Lightweight-SRT, orientado a IA en el borde (edge AI) para dispositivos moviles.

El problema que resuelve es la ejecucion local de un sistema de reconocimiento de lengua de signos sin depender de la nube: en lugar de procesar video RGB con redes convolucionales en el dispositivo, el sistema opera unicamente sobre 77 puntos 3D de landmarks holisticos extraidos con MediaPipe, reduciendo el coste computacional hasta hacer viable la inferencia en un telefono. El repositorio incluye el modelo acustico de reconocimiento (ST-GCN + Conformer3 en INT8 QDQ, 29,84 MiB), un modelo de lenguaje compacto para re-puntuacion N-best por Minimum Bayes Risk (GlossLM INT8, 3,49 MiB), el vocabulario de glosas de CSL-Daily (2.005 clases CTC) y los manifiestos de configuracion de decodificacion.

Es relevante ahora porque demuestra un pipeline completo de destilacion de conocimiento multi-profesor, cirugia de grafo ONNX sin reentrenamiento y cuantizacion per-channel INT8 aplicado a una tarea de vision-lenguaje multimodal, con resultados medidos en dispositivo real (latencia mediana de 138,5 ms para el modelo acustico y 5,0 ms para la re-puntuacion) y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ST-GCN + Conformer3 (modelo acustico de esqueleto sobre 77 puntos 3D Holistic) + NeuralGlossLM para re-puntuacion MBR |
| Parametros totales | no disponible (el repositorio reporta tamano de fichero: 29,84 MiB el modelo acustico INT8 y 3,49 MiB el GlossLM INT8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de frames en streaming, pausa de 80 ms para decodificacion especulativa) |
| Tipos de cuantizacion | INT8 estatico per-channel QDQ (modelo acustico) e INT8 dinamico/estatico (GlossLM) |
| Idiomas soportados | zh, en (glosas de lengua de signos china; el APK completo incluye un T5 chino INT8 para traduccion) |
| Licencia | MIT |
| Formato de pesos | ONNX (graph surgery desde FP16 a INT8 QDQ); el pipeline Android completo usa MediaPipe holistic_landmarker.task |

## Arquitectura y entrenamiento

El modelo acustico es una red hibrida ST-GCN + Conformer3 que toma como entrada 77 puntos 3D de landmarks holisticos (cuerpo, manos y cara) y produce secuencias de glosas sobre un vocabulario de 2.005 clases CTC de CSL-Daily. El entrenamiento emplea destilacion de conocimiento multi-profesor: profesores offline multi-stream / MSKA y Born-Again se destilan mediante destilacion a nivel de secuencia CTC N-best y destilacion selectiva de preservacion hacia un estudiante puro de esqueleto, sin CNN RGB en el dispositivo. Se complementa con Trajectory Soup y re-puntuacion MBR mediante NeuralGlossLM.

La innovacion tecnica principal esta en el despliegue: mediante cirugia de grafo ONNX sin reentrenamiento (vectorizacion de caracteristicas oseas, folding completo de 33 capas BatchNorm y colapso de 30 operaciones Einsum 4D de graph-conv en un unico MatMul 2D de forma `[N*C*T, K*V] @ [K*V, V]`), el modelo pasa de 47,19 MiB en FP16 a 29,84 MiB en INT8 QDQ usando 96 muestras de calibracion del split Dev de CSL-Daily. En decodificacion se aplica CTC prefix beam search con omision de frames de blank de alta confianza (P(blank) >= 0,995), decodificacion especulativa con pausa de 80 ms y un LiveSkeletonCanonicalizer para rotacion de sensor en vertical (90 grados / 270 grados), restauracion de aspecto y streaming de landmarks sin EMA. La configuracion optima de decodificacion es temperature=1,75, blank_bias=-0,4 y beam_width=16.

## Capacidades

- Reconocimiento continuado de lengua de signos china (CSL) a partir de landmarks 3D, en modo offline y en tiempo real.
- Generacion de secuencias de glosas mediante CTC con decodificacion prefix beam search.
- Re-puntuacion N-best por Minimum Bayes Risk con un modelo de lenguaje neuronal compacto (GlossLM).
- Traduccion a texto chino en el pipeline completo del APK (T5 chino INT8 con cache KV y CriticalSentenceGuard determinista).
- Despliegue en Android mediante ONNX Runtime Mobile 1.20.0 con Execution Provider XNNPACK.
- Inferencia de baja latencia en dispositivo: omision de frames blank de alta confianza y decodificacion especulativa.
- Canonicalizacion en vivo de coordenadas de esqueleto para sensores de camara en orientacion vertical.
- Soporte multilingue a nivel de pipeline (zh, en), no de generacion libre de texto.

## Casos de uso

- Accesibilidad en tiempo real en Android: el pipeline puede transcribir lengua de signos china a glosas y texto en el propio telefono sin conexion, gracias a la combinacion de landmarks MediaPipe y modelos INT8 de 33 MiB totales ejecutados con XNNPACK.
- Comunicacion asistida en entornos sin red: en hospitales, transporte o zonas rurales, la inferencia 100 % offline evita enviar video de personas a servidores externos y elimina dependencia de conectividad.
- Investigacion en reconocimiento de lengua de signos: el repositorio incluye scripts reproducibles de entrenamiento, destilacion y exportacion ONNX, util como linea base de esqueleto puro comparable con modelos RGB.
- Prototipado de edge AI: sirve de referencia tecnica para aplicar cirugia de grafo ONNX, folding de BatchNorm y cuantizacion per-channel QDQ a modelos de series temporales o grafos en movil.
- Integracion en aplicaciones Android FOSS: al estar bajo licencia MIT y aparecer listado en directorios de apps abiertas, puede incorporarse en aplicaciones de accesibilidad sin restricciones comerciales.
- Evaluacion de latencia en dispositivo: el paquete permite reproducir el benchmark de 50 clips MP4 en un Snapdragon 8s Gen 3 (138,5 ms medianos por clip) para validar requisitos de tiempo real antes de desplegar.
- Decodificacion y re-puntuacion de secuencias CTC: el GlossLM INT8 (3,49 MiB) y los manifiestos de beam search son reutilizables en cualquier tarea de reconocimiento de secuencias con vocabulario cerrado.

## Benchmarks y rendimiento

| Evaluacion / Entorno | WER (menor mejor) | Precision de palabra | Latencia mediana |
|---|---:|---:|---:|
| CSL-Daily Blind Test-1176 (FP16 Soup + GlossLM MBR) | 33,50 % | 66,50 % | no disponible (BLEU-4 bruto 19,35; ROUGE-L 49,69) |
| CSL-Daily Dev-1077 (INT8 QDQ + GlossLM INT8) | 35,35 % | 64,65 % | no disponible (111 de 1.077 exactos) |
| Android real, 50 MP4 (vivo V2528A, Snapdragon 8s Gen 3, MediaPipe + XNNPACK INT8) | 29,45 % | 70,55 % | 138,5 ms acustico (86 ms en clips cortos <60 frames); 5,0 ms GlossLM |
| Mismos 50 clips en PC offline, esqueletos77 INT8 (oraculo) | 25,09 % | 74,91 % | no disponible |

La comparacion entre la fila de PC offline (25,09 % WER) y la de Android real (29,45 % WER) aisla la perdida atribuible a la extraccion de landmarks en dispositivo frente al modelo acustico en si. El paso de FP16 a INT8 QDQ en Dev supone un incremento de WER de 33,50 % a 35,35 % (1,85 puntos), lo que cuantifica el coste de la cuantizacion.

## Requisitos de hardware

- VRAM/tamano en memoria: 29,84 MiB para el modelo acustico INT8 y 3,49 MiB para GlossLM INT8; el pipeline Android completo suma 13,05 MiB de holistic_landmarker.task y 96,48 MiB del T5 chino INT8 cargado con mmap.
- GPU/dispositivo recomendado: movil Android con aceleracion XNNPACK; el benchmark oficial se ejecuta en un vivo V2528A con Snapdragon 8s Gen 3.
- Cabe en hardware de consumo: si, el conjunto de modelos acusticos y GLM ocupa menos de 35 MiB y puede ejecutarse tambien en CPU de PC o portatil; en escritorio se reportan resultados con esqueletos77 precalculados.
- Opciones de despliegue: ONNX Runtime Mobile 1.20.0 con Execution Provider XNNPACK; en PC, ONNX Runtime estandar; el pipeline de referencia se distribuye como APK Android offline con MediaPipe Holistic y T5 chino INT8.
- Latencia y throughput: 138,5 ms medianos por clip en Android (86 ms en clips de menos de 60 frames) y 5,0 ms para el GlossLM; no se publica throughput en frames por segundo.

## Comparativa con modelos similares

| Modelo | Enfoque | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lightweight-SRT-CSL-ONNX | Esqueleto 77 puntos (ST-GCN + Conformer3) INT8 + GlossLM MBR | 29,84 MiB + 3,49 MiB | MIT | Hugging Face y GitHub |
| Profesores del propio proyecto (multi-stream / MSKA / Born-Again) | Multi-stream con RGB, FP16 | no disponible (47,19 MiB el estudiante en FP16) | MIT (repositorio) | No distribuidos como artefactos independientes |
| Otros reconocedores de CSL sobre CSL-Daily | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la informacion proporcionada modelos comparables de terceros con datos verificables de parametros, contexto o rendimiento sobre CSL-Daily; la unica comparacion cuantitativa disponible es interna al proyecto (profesores FP16 frente a estudiante INT8 en esqueleto puro).

## Limitaciones y advertencias

- Dominio restringido: el sistema reconoce glosas del vocabulario cerrado de CSL-Daily (2.005 clases CTC) y no es un traductor general de lengua de signos.
- Dependencia de la extraccion de landmarks: el error en dispositivo (29,45 % WER) es notablemente mayor que con esqueletos oracle en PC (25,09 % WER); fallos de MediaPipe Holistic degradan directamente la salida.
- Riesgo de alucinacion en la re-puntuacion y en el T5 chino del APK: el GlossLM y la traduccion pueden producir secuencias plausibles pero incorrectas, especialmente en frases largas; el CriticalSentenceGuard mitiga pero no elimina este riesgo.
- Cuantizacion: la INT8 QDQ anade 1,85 puntos de WER sobre el modelo FP16 en el split Dev, por lo que en escenarios de maxima precision conviene usar la variante FP16.
- Sesgos: no se documentan analisis de sesgo por genero, edad, piel o variantes regionales de la lengua de signos china; el entrenamiento se limita a CSL-Daily.
- Idiomas: la salida de glosas es en chino; el soporte de ingles es de etiquetado, no de traduccion verificada.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, y el propio repositorio de paquetes ocupa 0,0 GB segun la plataforma; conviene verificar la integridad de los artefactos antes de usarlos en produccion.
- Licencia MIT: permite uso comercial sin restricciones, pero el proyecto no ofrece garantias ni soporte; el benchmark en dispositivo se ha medido solo en un modelo concreto de telefono.

## Enlaces

- Hugging Face: https://huggingface.co/gfddmw1/Lightweight-SRT-CSL-ONNX
- Repositorio GitHub: https://github.com/gfddmw/Lightweight-SRT
- Script de cirugia ONNX y cuantizacion: https://github.com/gfddmw/Lightweight-SRT/blob/main/scripts/deploy/fast_acoustic_onnx.py
- APK Android offline INT8: https://github.com/gfddmw/Lightweight-SRT/releases/tag/v0.9.0-android-int8-xnnpack
- Mencion en Ruanyf Weekly #424: https://github.com/ruanyf/weekly/blob/master/docs/issue-424.md
- Listado en offa/android-foss: https://github.com/offa/android-foss
- Listado en pcqpcq/open-source-android-apps: https://github.com/pcqpcq/open-source-android-apps
