# igyo/parakeet-tdt-0.6b-slovenian-coreml

## Resumen

Parakeet TDT 0.6B Slovenian Core ML es una conversión al formato Core ML del modelo de reconocimiento automático del habla (ASR) `yuriyvnv/parakeet-tdt-0.6b-slovenian`, un ajuste fino del modelo base `nvidia/parakeet-tdt-0.6b-v3` para el idioma esloveno. La conversión la publica el usuario igyo siguiendo el esquema de despliegue de Parakeet v3 de FluidAudio, lo que permite ejecutar el modelo de forma nativa en dispositivos Apple (iOS 17 y macOS 14 en adelante) mediante Core ML.

El modelo resuelve la transcripción de audio a texto en esloveno con una arquitectura RNNT (Recurrent Neural Network Transducer) con decodificación TDT (Token-and-Duration Transducer) y aproximadamente 0.6 mil millones de parámetros. Se distribuye como un paquete de modelos Core ML (`.mlmodelc`) con el encoder cuantizado a int8 por canal, una ventana de audio de 15 segundos y un vocabulario/tokenizer heredado de Parakeet v3.

Su relevancia práctica está en que permite llevar un ASR de calidad a aplicaciones de escritorio y móviles de Apple sin depender de servidores ni de GPUs dedicadas, manteniendo la licencia permisiva Apache-2.0 de la conversión y del ajuste fino, aunque el modelo base original de NVIDIA está bajo CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNNT (transducer) con decodificacion TDT; encoder + prediction network + joint network |
| Parametros totales | ~0.6 B (segun el nombre del modelo; no se detalla el desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de audio de 15 s por inferencia |
| Tipos de cuantizacion | encoder en int8 lineal por canal (cuantizacion data-free desde export fp16); decoder y joint sin detallar |
| Idiomas soportados | esloveno (sl) |
| Licencia | Apache-2.0 (conversion y ajuste fino); modelo base NVIDIA bajo CC-BY-4.0 |
| Formato de pesos | Core ML (`.mlmodelc`), paquete `ParakeetSl.bundle` |
| Tamano del repo | 0.6 GB |
| Libreria | coreml |
| Requisitos de plataforma | iOS 17 / macOS 14 o superior |
| Modelo base | yuriyvnv/parakeet-tdt-0.6b-slovenian (revision bb17b19) |
| Modelo original | nvidia/parakeet-tdt-0.6b-v3 |

## Arquitectura y entrenamiento

El modelo es un transducer RNNT con decodificacion TDT, la misma familia arquitectonica de Parakeet v3 de NVIDIA. Se compone de un encoder (procesa el audio en ventanas de 15 segundos), una red de prediccion (RNNT prediction network) y una red conjunta de decision a un solo paso con top-K 64 (`JointDecisionv3.mlmodelc`). El preprocesador, el vocabulario y los ajustes mel son copias sin modificar de `FluidInference/parakeet-ultra-coreml`, ya que el ajuste fino conserva el tokenizer y la configuracion mel de Parakeet v3.

El ajuste fino al esloveno lo realizo el autor del modelo fuente (yuriyvnv) partiendo de `nvidia/parakeet-tdt-0.6b-v3`. La conversion a Core ML se hizo con nemo-toolkit 3.0.0, torch 2.7.0 y coremltools 8.3.0, usando los scripts de Parakeet de `FluidInference/mobius` (commit 588b8e7). El encoder se cuantizo a int8 lineal por canal mediante cuantizacion data-free desde el export fp16. No se detallan en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO (poco habituales en ASR).

## Capacidades

- Reconocimiento automatico del habla (ASR) en esloveno: transcripcion de audio a texto.
- Decodificacion TDT (token-and-duration), que modela conjuntamente tokens y duraciones para mejorar la alineacion temporal.
- Procesamiento por ventanas de 15 segundos de audio por inferencia.
- Inferencia nativa en dispositivos Apple mediante Core ML (CPU, GPU y Neural Engine segun el hardware).
- Integracion con FluidAudio mediante `AsrModels.loadLocal(from:version:)` con version `.ultra`.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento; es un modelo puramente ASR.
- Capacidad multilingue: limitada al esloveno (idioma unico declarado).

## Casos de uso

- Transcripcion de reuniones en esloveno en macOS: la app puede cargar el bundle Core ML localmente y transcribir el audio en ventanas de 15 s sin enviar datos a la nube, lo que resulta adecuado por privacidad y por el soporte nativo de Core ML.
- Subtitulado de video en esloveno: integrado en un pipeline de postproduccion que segmenta el audio en clips de 15 s y pasa cada uno por el modelo para generar subtitulos sincronizados.
- Dictado por voz en apps de iOS: el modelo cabe en el paquete de una aplicacion (repo de 0.6 GB) y se ejecuta en el dispositivo, permitiendo dictado offline en esloveno.
- Transcripcion de notas de voz y podcasts: procesamiento por lotes de archivos de audio eslovenos en un Mac, aprovechando la ventana de 15 s para dividir grabaciones largas.
- Accesibilidad: generacion de transcripciones en tiempo real para personas con discapacidad auditiva en contextos de habla eslovena, ejecutandose en el propio dispositivo.
- Investigacion en ASR de bajos recursos: punto de partida para experimentos con esloveno y para comparar el rendimiento de la conversion Core ML frente al modelo NeMo/PyTorch original.
- Prototipado rapido en Apple Silicon: validacion de ideas de producto de voz sin infraestructura de servidores, usando FluidAudio como capa de integracion.

## Benchmarks y rendimiento

Los unicos datos disponibles son los del modelo fuente, citados en la model card y no re-medidos para esta conversion Core ML:

| Benchmark | WER |
|---|---|
| CV17 (esloveno) | 8.81 % |
| FLEURS (esloveno) | 17.74 % |

En la model card se indica que, en un Mac, las transcripciones Core ML coincidieron con las del modelo NeMo/PyTorch en 12 clips de prueba en esloveno. No se publican cifras de latencia ni de throughput para la conversion.

## Requisitos de hardware

- Ejecucion nativa en Apple: requiere iOS 17 / macOS 14 o superior; el encoder usa int8 por canal, lo que reduce el peso y acelera la inferencia.
- VRAM/RAM estimada: el repo completo ocupa 0.6 GB, por lo que la huella de memoria es del orden de cientos de MB; no se detalla el desglose por submodelo.
- GPU recomendadas: no aplica GPU de servidor; el modelo esta pensado para Apple Silicon (M1 en adelante) y dispositivos iPhone/iPad compatibles con iOS 17.
- Cabe en hardware de consumo Apple: si, en Macs con Apple Silicon y en iPhone/iPad con iOS 17.
- Opciones de despliegue: Core ML mediante FluidAudio (`AsrModels.loadLocal`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a Core ML).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| igyo/parakeet-tdt-0.6b-slovenian-coreml | ~0.6 B | ventana de 15 s | esloveno | Apache-2.0 (base CC-BY-4.0) | Core ML |
| yuriyvnv/parakeet-tdt-0.6b-slovenian | ~0.6 B | no disponible | esloveno | Apache-2.0 | NeMo/PyTorch |
| nvidia/parakeet-tdt-0.6b-v3 | ~0.6 B | no disponible | multilingue (v3) | CC-BY-4.0 | NeMo |
| FluidInference/parakeet-ultra-coreml | no disponible | ventana de 15 s | multilingue | no disponible | Core ML |

La comparativa se limita a la familia Parakeet porque no se dispone de datos de otros modelos ASR eslovenos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo transcribe esloveno; no soporta otros idiomas.
- La ventana de audio es de 15 segundos por inferencia, lo que obliga a segmentar audios largos.
- Los WER de referencia (8.81 % en CV17 y 17.74 % en FLEURS) provienen del modelo fuente y no se han re-medido para la conversion Core ML; el rendimiento real de esta version puede diferir.
- La validacion de equivalencia se hizo sobre solo 12 clips de prueba, una muestra pequena.
- Riesgo de alucinacion y errores en audio con ruido, acentos o solapamiento de hablantes; no se documentan sesgos especificos.
- Licencia: la conversion y el ajuste fino son Apache-2.0, pero el modelo base NVIDIA es CC-BY-4.0, lo que exige atribucion a NVIDIA en usos derivados.
- Dependencia de plataformas Apple (iOS 17 / macOS 14+); no es desplegable en Linux ni Windows mediante Core ML.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- No se detallan los pesos del decoder ni del joint en cuanto a cuantizacion, lo que limita la estimacion precisa de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/igyo/parakeet-tdt-0.6b-slovenian-coreml
- Modelo fuente (esloveno): https://huggingface.co/yuriyvnv/parakeet-tdt-0.6b-slovenian
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- FluidAudio: https://github.com/FluidInference/FluidAudio
- Scripts de conversion mobius: https://github.com/FluidInference/mobius
- Paquete Core ML de referencia: https://huggingface.co/FluidInference/parakeet-ultra-coreml
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
