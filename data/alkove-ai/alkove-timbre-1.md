# alkove-ai/alkove-timbre-1

## Resumen

alkove-timbre-1 es un modelo de verificación e identificación de hablante (speaker verification / speaker identification) desarrollado por alkove-ai. Convierte una ventana de voz de 16 kHz en un vector unitario de 192 valores (una "huella de voz" o voiceprint) que permite comprobar si dos fragmentos de audio corresponden a la misma persona mediante el producto escalar de sus embeddings. Su propuesta diferencial es el tamaño: 1,47 millones de parámetros y 0,97 MB de pesos, lo que permite ejecutarlo íntegramente en el dispositivo (navegador vía WebAssembly o teléfono) sin enviar audio a ningún servidor.

El modelo forma parte de Alkove, un SDK de voz on-device que agrupa aislamiento de voz, wake word, voiceprint, detección de actividad de voz, fin de turno y pronunciación. Timbre-1 sustituye a la versión preview de Alkove 0.5, con la advertencia de que las huellas generadas por la preview no son comparables con las de esta versión y deben volverse a aprender.

La relevancia actual reside en su relación calidad/tamaño: declara un EER del 2,26 % en verificación de hablante con ventanas de 1,5 s frente a una huella de 12 s en 7 idiomas, con un peso de 0,97 MB, compitiendo con modelos de decenas de megabytes o gigabytes en un régimen de despliegue radicalmente distinto (una sola hebra de CPU, 5,9 ms por ventana en un Galaxy Z Fold8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (red estilo ECAPA-TDNN con bloques SE-Res2) |
| Parametros totales | 1,47 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 1.400 a 32.000 muestras (88 ms a 2 s), 1,5 s (24.000 muestras) recomendada |
| Tipos de cuantizacion | 4-bit (mayoría de pesos) e int8 (primera convolución) |
| Idiomas soportados | no disponibles como lista; los benchmarks cubren 11 idiomas (Common Voice) y 7 idiomas en la comparativa con modelos abiertos |
| Licencia | Apache-2.0 |
| Formato de pesos | `.alk` (formato del motor Alkove, documentado); manifiesto `.json` con sha256, tamaños, entradas y salidas |

## Arquitectura y entrenamiento

La red sigue un diseño ECAPA-TDNN de 1,47 M de parámetros entrenada sin pesos preentrenados. El preprocesado calcula 80 bandas log-mel cada 10 ms con ventanas de 25 ms dentro del propio modelo. A continuación una convolución 1D de kernel 5 proyecta a 256 canales, seguida de tres bloques SE-Res2 (escala Res2 4, kernel 3, dilataciones 2, 3 y 4) con squeeze-excitation. Las salidas de los tres bloques se concatenan, se aplica una convolución 1x1 a 512 canales, se promedia sobre 40 ms y se reduce a 256. Finalmente, un pooling de estadísticas atencional con contexto global y una capa lineal producen los 192 valores normalizados que constituyen la huella.

Los pesos se almacenan en 4-bit, salvo la primera convolución en int8. La model card no detalla el volumen de datos de entrenamiento, la composición exacta del dataset ni si hubo etapas de ajuste fino supervisado más allá del entrenamiento de verificación; esos datos figuran como no disponibles. Los benchmarks se evalúan sobre test sets de Common Voice (CC0), incluyendo para alemán, neerlandés, polaco y sueco hablantes de Common Voice 17 nunca vistos en entrenamiento.

## Capacidades

- Extracción de embeddings de hablante: convierte una ventana de voz en un vector unitario de 192 dimensiones (salidas `embedding` e `id`, idénticas en esta versión).
- Verificación de hablante (1:1): comparación de dos huellas por producto escalar para decidir si son la misma voz.
- Identificación de hablante (1:N): determinar cuál de las voces conocidas por la aplicación está hablando.
- Enrolamiento: la huella se construye promediando los `id` de varias ventanas de la voz del usuario y renormalizando el resultado.
- Localización de la voz del usuario en un flujo de audio continuo.
- Ejecución on-device en una sola hebra, nativa o vía WebAssembly, sin envío de audio a servidor.
- Integración con alkove-focus-1 para conservar la voz del usuario en tareas de aislamiento.
- Umbrales adaptativos: los métodos `verify()` e `identify()` del SDK ajustan los umbrales según la cantidad de voz disponible en la huella y en la ventana.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; es exclusivamente un extractor de características de audio.

## Casos de uso

- Autenticación biométrica local en aplicaciones móviles: el SDK enrola la huella del usuario mientras habla y verifica cada frase contra ella en el propio dispositivo, sin transmitir audio, lo que reduce el riesgo de privacidad y cumple con escenarios donde el audio no puede salir del terminal.
- Desbloqueo por voz o confirmación de identidad en asistentes de voz: con ventanas de 1,5 s y 5,9 ms de cómputo por ventana en un Galaxy Z Fold8, la verificación puede ejecutarse en tiempo real dentro del bucle de captura del micrófono.
- Diarización ligera en reuniones o notas de voz: identificar cuál de los participantes conocidos habla en cada segmento, usando la identificación 1:N contra las huellas enroladas previamente.
- Aislamiento de la voz del usuario (con alkove-focus-1): pasar la huella a Focus para conservar únicamente la voz del usuario en llamadas o grabaciones con ruido de fondo y otras voces.
- Wake word personalizada por hablante: comprobar cada detección de wake word contra la huella del usuario para evitar activaciones de terceros, aprovechando que el SDK solo procesa una ventana cada 0,5 s mientras hay una huella en uso y ninguna con micrófono silencioso.
- Aplicaciones web sin backend de audio: al ejecutarse en WebAssembly, permite verificación de hablante en el navegador para portales de atención, formularios con verificación por voz o demos, sin infraestructura de GPU ni servidores de inferencia.
- Control de acceso físico o kioscos: verificación de hablante en dispositivos embebidos con CPU modesta, dado el tamaño de 0,97 MB y el coste de milisegundos por ventana.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Verificación de hablante | Common Voice, 11 idiomas, 2.325 hablantes | EER, huella de ~12 s frente a ventana de 1,5 s (%) | 2,07 |
| Verificación de hablante | Common Voice, 11 idiomas, 2.325 hablantes | EER, clip contra clip, clips completos (%) | 2,80 |
| Verificación de hablante | Common Voice, 7 idiomas, modelos abiertos ejecutados de la misma forma | EER, huella de ~12 s frente a ventana de 1,5 s (%) | 2,26 |

Comparativa de tamaño y calidad declarada en la model card (EER, huella frente a 1,5 s de voz, Common Voice en 7 idiomas):

| Modelo | EER (%) | Tamaño de pesos |
|---|---|---|
| alkove-timbre-1 | 2,26 | 0,97 MB |
| ECAPA 512 | 5,52 | 25 MB |
| CAM++ | 1,72 | 28 MB |
| ReDimNet2-B6 | 1,67 | 51 MB |
| w2v-BERT 2.0 | 1,31 | 2,5 GB |

Rendimiento de inferencia declarado:

| Plataforma | Configuración | Latencia |
|---|---|---|
| Galaxy Z Fold8 (Android 17) | CPU nativa, 1 hebra | 5,9 ms por ventana de 1,5 s |
| Apple M1 Max (macOS) | CPU nativa, 1 hebra | 7,8 ms por ventana de 1,5 s |

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para CPU. El peso es de 0,97 MB, por lo que cabe holgadamente en memoria de cualquier dispositivo.
- GPU: no requiere GPU. No se documentan requisitos de CUDA ni aceleración por GPU.
- Consumer GPU: irrelevante para este modelo; el despliegue objetivo es CPU móvil, navegador y sistemas embebidos.
- Despliegue: motor Alkove (Rust, Apache-2.0) de forma nativa o en WebAssembly; SDK de Alkove para navegador (npm `alkove`), paquete Python `alkove`, SDK de Android, paquete Swift para iOS, React Native (`@alkove/react-native`) y Flutter (`alkove` en pub.dev).
- Latencia: 5,9 ms por ventana de 1,5 s en Galaxy Z Fold8 y 7,8 ms en Apple M1 Max, en una sola hebra. El SDK procesa una ventana cada 0,5 s mientras hay una huella en uso.
- Throughput: no se publica una cifra de ventanas por segundo más allá de la latencia por ventana indicada.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | EER (%) | Licencia | Despliegue |
|---|---|---|---|---|
| alkove-timbre-1 | 1,47 M / 0,97 MB | 2,26 (7 idiomas) | Apache-2.0 | CPU, WebAssembly, móvil |
| ECAPA 512 | 25 MB | 5,52 | no disponible en la información | CPU/GPU, típicamente PyTorch |
| CAM++ | 28 MB | 1,72 | no disponible en la información | CPU/GPU, típicamente PyTorch |
| ReDimNet2-B6 | 51 MB | 1,67 | no disponible en la información | CPU/GPU |
| w2v-BERT 2.0 | 2,5 GB | 1,31 | no disponible en la información | GPU recomendada |

Timbre-1 no gana en EER absoluto frente a CAM++, ReDimNet2-B6 o w2v-BERT 2.0, pero ofrece un EER competitivo con un peso entre 25 y 2.500 veces menor, lo que habilita despliegues on-device que los otros modelos no permiten de forma práctica.

## Limitaciones y advertencias

- Los benchmarks son datos declarados por el autor y marcados como no verificados (`verified: false`); no hay validación independiente publicada en la información disponible.
- La model card no detalla sesgos demográficos, de acento o de género; no hay información sobre el equilibrio del dataset de entrenamiento.
- El EER se degrada al comparar clips completos (2,80 %) frente a la comparación huella de 12 s contra ventana de 1,5 s (2,07 %); la calidad depende de la cantidad de voz disponible.
- Las huellas generadas por alkove-timbre-1-preview no son compatibles con esta versión y deben regenerarse.
- El modelo no genera texto ni razona; cualquier caso de uso fuera de la verificación/identificación de hablante requiere otros componentes.
- La lista de idiomas soportados no está publicada; los benchmarks cubren 11 idiomas, pero no se garantiza cobertura más allá de los evaluados.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el archivo NOTICE por requisitos de atribución.
- El formato de pesos `.alk` requiere el motor Alkove; no se ofrecen pesos en safetensors, GGUF ni otros formatos estándar, lo que limita la portabilidad a otros runtimes.
- Riesgo de suplantación de voz: como todo sistema de verificación biométrica, puede ser vulnerable a ataques de replay o a voz sintetizada; la model card no documenta contramedidas anti-spoofing.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alkove-ai/alkove-timbre-1
- Versión anterior (preview): https://huggingface.co/alkove-ai/alkove-timbre-1-preview
- Modelo complementario Focus: https://huggingface.co/alkove-ai/alkove-focus-1
- Sitio de Alkove: https://alkove.ai
- Repositorio del motor y SDK (Rust): https://github.com/alkove-ai/alkove
- Motor Alkove: https://github.com/alkove-ai/alkove/tree/main/crates/engine
- Documentación del formato `.alk`: https://github.com/alkove-ai/alkove/blob/main/crates/engine/FORMAT.md
- SDK Android: https://github.com/alkove-ai/alkove/tree/main/android
- Paquete Swift (iOS): https://github.com/alkove-ai/alkove/tree/main/ios
- SDK navegador (npm): https://www.npmjs.com/package/alkove
- Paquete Python: https://pypi.org/project/alkove/
- React Native: https://www.npmjs.com/package/@alkove/react-native
- Flutter: https://pub.dev/packages/alkove
