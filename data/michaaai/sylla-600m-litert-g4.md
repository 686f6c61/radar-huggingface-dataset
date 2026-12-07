# MichaaAI/sylla-600m-litert-g4

## Resumen

Sylla 600M LiteRT G4 es un paquete de ejecución para Android derivado del modelo de alineación forzada de letras de canciones `radiant-lyrics/sylla-600m-v1`, a su vez basado en el encoder `mrfakename/w2v-bert-2.0-music-lyrics-ctc`. No es un modelo de lenguaje generativo, sino un encoder CTC de aproximadamente 600 millones de parámetros que produce logits de alineación carácter a carácter sobre ventanas de audio de 599 frames con 160 dimensiones de entrada, devolviendo 921 clases de salida.

El paquete lo publica el usuario MichaaAI y está específicamente compilado ahead-of-time (AOT) para la NPU del Google Tensor G4, el SoC presente en la familia Pixel 9. Se distribuye como cuatro grafos LiteRT secuenciales de seis capas cada uno (`part-0.tflite` a `part-3.tflite`), una matriz posicional compartida en FP16 y el vocabulario CTC en `vocab.json`. La descarga total ronda los 1,25 GB aunque el repositorio ocupa 3,7 GB.

Su relevancia es acotada pero concreta: permite ejecutar localmente en un dispositivo Android con Tensor G4 una tarea de alineación forzada de letras musicales sin depender de la nube, algo poco habitual en el ecosistema LiteRT. La licencia GPL-3.0 y la ausencia de checkpoint de entrenamiento original limitan su uso a escenarios de inferencia y a proyectos compatibles con copyleft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer tipo w2v-BERT 2.0 con cabeza CTC (segmentado en 4 grafos LiteRT de 6 capas) |
| Parametros totales | 600M (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana fija de 599 frames de audio; 160 dimensiones de entrada |
| Tipos de cuantizacion | no disponible (matriz posicional en FP16; grafos AOT para NPU Tensor G4) |
| Idiomas soportados | no disponible |
| Licencia | GPL-3.0 |
| Formato de pesos | TFLite (LiteRT), FP16 para la matriz posicional, JSON para el vocabulario |

## Arquitectura y entrenamiento

El modelo subyacente es un encoder w2v-BERT 2.0 adaptado a letras musicales con cabeza CTC, afinado desde `mrfakename/w2v-bert-2.0-music-lyrics-ctc`. El paquete distribuido no incluye el checkpoint de entrenamiento original, solo la versión compilada. La segmentación en cuatro grafos de seis capas responde a restricciones del runtime LiteRT para Tensor G4: cada grafo se compila AOT para la NPU y se ejecuta secuencialmente, compartiendo una única matriz posicional en FP16 alineada a buffers de 64 bytes.

La entrada es un tensor `[1, 599, 160]` (frames × dimensión de features acústicas) y la salida son logits CTC `[1, 599, 921]`, es decir, 921 clases que combinan caracteres y delimitadores de palabra definidos en `vocab.json`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; al tratarse de un modelo CTC de alineación, es esperable que el entrenamiento haya sido supervisado con pares audio-letra, pero este dato no está confirmado.

## Capacidades

- Alineación forzada de letras de canciones a audio: genera logits CTC por frame que permiten asignar cada carácter del vocabulario a un instante temporal.
- Procesamiento de audio en ventanas fijas de 599 frames con 160 dimensiones de features.
- Ejecución en NPU del Google Tensor G4 mediante el runtime LiteRT Google Tensor NPU; también soporta backends CPU y GPU de LiteRT donde estén disponibles.
- Salida CTC con 921 clases (caracteres y delimitadores de palabra) definidas en `vocab.json`.
- No soporta generación de texto libre, tool calling, agentes, visión ni audio-a-texto general; su función es exclusivamente la alineación.
- Capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Karaoke sincronizado en Android: usar los logits CTC para obtener marcas de tiempo por carácter y resaltar la letra al ritmo de la reproducción, ejecutando todo en el dispositivo con Tensor G4.
- Transcripción alineada de letras para bibliotecas musicales locales: dado un audio y su letra, generar un archivo de timestamps por sílaba o carácter sin enviar audio a servidores externos.
- Herramientas de edición musical en móvil: alinear letras con pistas para cortes automáticos, subtitulado o generación de vídeos con texto sincronizado.
- Investigación en procesamiento de audio on-device: banco de pruebas para estudiar latencia y precisión de un encoder CTC de 600M ejecutado en NPU móvil.
- Aplicaciones de accesibilidad: sincronización de letras para personas con discapacidad auditiva en reproductores Android, con procesamiento local y sin conexión.
- Preprocesado para pipelines de datos musicales: generar alineaciones a gran escala en flotas de dispositivos Pixel 9 antes de un entrenamiento posterior en servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: la descarga es de aproximadamente 1,25 GB; en ejecución conviene reservar al menos 2-3 GB de memoria del dispositivo para grafos, buffers intermedios y matriz posicional.
- Hardware objetivo: Google Tensor G4 (Pixel 9, Pixel 9 Pro y variantes). La ejecución en NPU requiere el runtime LiteRT Google Tensor NPU.
- GPU de escritorio: no es el objetivo del paquete; los grafos están compilados AOT para Tensor G4. Los backends CPU y GPU de LiteRT pueden ejecutar los mismos grafos donde estén soportados, pero sin garantías de rendimiento.
- Consumer GPU: no aplica; el formato TFLite/LiteRT no está pensado para GPUs de escritorio convencionales.
- Opciones de despliegue: LiteRT con backend NPU Tensor G4 (principal), LiteRT CPU y LiteRT GPU. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sylla 600M LiteRT G4 | 600M | ventana fija 599 frames × 160 | Alineación forzada CTC | GPL-3.0 | Paquete LiteRT para Tensor G4 |
| radiant-lyrics/sylla-600m-v1 | 600M (aprox.) | no disponible | Alineación forzada CTC | GPL-3.0 | Checkpoint original en HF |
| mrfakename/w2v-bert-2.0-music-lyrics-ctc | no disponible | no disponible | CTC de letras musicales | no disponible | Checkpoint en HF |
| w2v-BERT 2.0 (base) | ~600M (variante) | no disponible | Representaciones de audio auto-supervisadas | no disponible | Checkpoint en HF |

La comparativa se limita a los modelos de la cadena de derivación, ya que no se dispone de datos de benchmarks ni de especificaciones completas de las alternativas.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, respuestas conversacionales ni código; solo logits CTC de alineación.
- La licencia GPL-3.0 impone obligaciones de copyleft: cualquier distribución de software que lo integre debe publicarse bajo GPL-3.0, lo que puede ser incompatible con aplicaciones propietarias.
- El paquete está compilado AOT para Tensor G4; el rendimiento en otros SoC o GPUs no está garantizado y puede degradarse notablemente.
- No se incluye el checkpoint de entrenamiento original, lo que impide reentrenar o ajustar el modelo a partir de este repositorio.
- El tamaño del repositorio (3,7 GB) es superior al de la descarga (1,25 GB), probablemente por versiones o artefactos adicionales; conviene revisar los archivos antes de descargar.
- No hay información sobre sesgos, idiomas cubiertos ni calidad de alineación en distintos géneros musicales.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de alineaciones incorrectas en pasajes con coros superpuestos, instrumentación densa o letras no presentes en el vocabulario.
- Dependencia de un runtime propietario específico (LiteRT Google Tensor NPU) para el modo NPU, lo que limita la portabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MichaaAI/sylla-600m-litert-g4
- Modelo base: https://huggingface.co/radiant-lyrics/sylla-600m-v1
- Checkpoint de origen del encoder: https://huggingface.co/mrfakename/w2v-bert-2.0-music-lyrics-ctc
- Texto de la licencia GPL-3.0: https://www.gnu.org/licenses/gpl-3.0.txt
