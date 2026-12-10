# leeyunjai/themaker

## Resumen

themaker es un paquete de modelos orientado a robotica educativa de bajo consumo, publicado por el usuario leeyunjai (Circulus) en Hugging Face. No se trata de un unico modelo entrenado desde cero, sino de una coleccion de artefactos cuantizados en formato GGUF y ONNX que se copian directamente en el directorio `/home/pi/.model` de un robot que opera sin conexion. El nucleo conversacional son dos ajustes finos de Qwen3.5-0.8B (variantes en coreano y en ingles) bautizados como `themaker-ko` y `themaker-en`, acompanados de un modelo de clasificacion emocional (`themaker-emotion`), un LLM generico de respaldo (Gemma 3 1B IT) y modulos de vision, voz y deteccion.

El proposito declarado es el de un asistente conversacional para ninos en un robot fisico: respuestas cortas, llamada a herramientas (luces, movimientos) y clasificacion de emociones en una sola frase infantil. La version 3.1 documentada reduce la longitud media de respuesta (42 a 36 caracteres en coreano, 88 a 70 en ingles) y mejora la retencion de contexto conversacional en pruebas internas. El conjunto pesa 6,3 GB y declara 999.885.952 parametros en los tensores safetensors del repositorio, cifra coherente con un backbone de 0,8B mas cabezas auxiliares.

La relevancia actual reside en su enfoque de despliegue: inferencia 100% local sobre hardware tipo Raspberry Pi mediante `llama-server` de llama.cpp con `--ctx-size 2048`, sin dependencia de API externa. Es un caso practico de ajuste fino pequeno y cuantizacion agresiva (Q4_K_M, int8, FP16) para un producto embebido, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-0.8B para los modelos themaker; Gemma 3 1B IT para `general.gguf`) |
| Parametros totales | 999.885.952 (segun safetensors del repo); backbone de 0,8B en los modelos themaker |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | 2048 tokens (configurado en `llama-server`) |
| Tipos de cuantizacion | Q4_K_M (LLM GGUF), int8 (TTS/STT), FP16 (modelos OpenVINO de vision), ONNX (deteccion, gestos, mascarilla) |
| Idiomas soportados | Coreano e ingles (modelos `themaker-ko` y `themaker-en`); `themaker-emotion` conmuta coreano/ingles segun presencia de hangul |
| Licencia | `other` a nivel de repo; componentes: Apache-2.0 (Qwen3.5-0.8B, modelos de vision), Gemma Terms of Use (`general.gguf`), OpenRAIL-M (TTS Supertonic 3), licencia FunASR (STT SenseVoice) |
| Formato de pesos | GGUF, ONNX, safetensors, `.task` (MediaPipe), FP16 OpenVINO IR |

## Arquitectura y entrenamiento

Los modelos conversacionales son ajustes finos de Qwen3.5-0.8B, un transformer decoder-only denso de aproximadamente 0,8 mil millones de parametros. La model card no documenta el volumen de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; unicamente describe el comportamiento esperado tras el ajuste: respuestas breves, llamada a herramientas (luces y movimientos) y continuidad conversacional entre turnos. Los datos de evaluacion se generaron con el mismo esquema que los datos de entrenamiento de la v3.1, lo que el propio autor advierte como posible ventaja.

La innovacion tecnica no esta en la arquitectura sino en el empaquetado: un unico repositorio que integra LLM (GGUF Q4_K_M), TTS (Supertonic 3 convertido a int8 con vocoder en FP32, voces F1-F5 y M1-M5), STT (SenseVoiceSmall int8 via sherpa-onnx mas silero_vad), deteccion de objetos (easydetect ed-s COCO 80, `ed-s-320.onnx`), reconocimiento facial (OpenVINO Open Model Zoo 2023.0: deteccion, edad/genero, emociones, reidentificacion, mas MediaPipe face_landmarker), gestos de mano (MediaPipe gesture_recognizer y rps_recognizer) y clasificacion de mascarilla. Cada fichero lleva su sha256 en `.model/VERSION` para verificacion tras la descarga.

## Capacidades

- Generacion de texto conversacional breve en coreano e ingles, optimizada para turnos cortos (media de 36 y 70 caracteres respectivamente en v3.1).
- Llamada a herramientas (tool calling) para acciones fisicas del robot: luces y movimientos, con una tasa declarada del 85% de acierto en coreano y 80% en ingles sobre 40 casos positivos.
- Absteccion de herramienta: 100% en v3.1 sobre 20 casos en los que no debe invocar ninguna accion, en ambos idiomas.
- Memoria conversacional multi-turno: retencion de informacion de turnos previos (87% de exito en coreano, 75% en ingles en la prueba de continuidad).
- Clasificacion de emociones en JSON: 9 categorias (incluida "necesita ayuda") mas palabra objetivo, a partir de una sola frase infantil; el modelo solo emite el JSON y la aplicacion decide mensaje, color de luz y movimiento.
- Vision por computador embebida: deteccion de objetos COCO, estimacion de edad/genero, reconocimiento de emociones faciales, reidentificacion facial, landmarks faciales, reconocimiento de gestos y de piedra-papel-tijera, y deteccion de mascarilla.
- Voz: sintesis (TTS con 10 voces) y reconocimiento (STT con VAD) integrados.
- Capacidades de razonamiento, matematicas, codigo o agentes multi-paso: no documentadas; el ajuste esta orientado a dominio educativo acotado.

## Casos de uso

- Robot educativo conversacional offline: el paquete se copia en `/home/pi/.model` y se sirve con `llama-server` a 2048 tokens de contexto, sin conexion a internet, lo que encaja en aulas o hogares con red restringida.
- Asistente infantil con respuestas cortas: la reduccion a 36-70 caracteres por turno facilita la sintesis de voz posterior y mantiene la atencion del nino; el TTS Supertonic 3 incluido cierra el ciclo.
- Control de actuadores por voz: el tool calling permite mapear frases como encender una luz o mover un brazo a funciones del robot, con una tasa de falsos positivos declarada del 0% en v3.1 sobre los casos de prueba.
- Deteccion emocional para adaptar la interaccion: `themaker-emotion` clasifica la frase del nino en 9 estados y devuelve JSON; la aplicacion elige el tono de respuesta y el color del LED, util en acompanamiento socioemocional infantil.
- Reconocimiento visual de personas y objetos en el aula: los modelos OpenVINO y MediaPipe permiten identificar caras, edades aproximadas, gestos y objetos, habilitando juegos interactivos o registro de asistencia.
- Juegos de gestos: `rps_recognizer.task` y `gesture_recognizer.task` de MediaPipe habilitan dinamicas de piedra-papel-tijera o imitacion de gestos sin GPU dedicada.
- Prototipado de producto embebido: sirve como referencia de empaquetado completo (LLM + TTS + STT + vision) con verificacion sha256 para pipelines de despliegue en flotas de robots.

## Benchmarks y rendimiento

Los unicos datos publicados son pruebas internas del autor, generadas con reglas sobre items propios; el propio autor advierte que no miden rendimiento absoluto y que la prueba de continuidad favorece a v3.1 por compartir esquema con sus datos de entrenamiento.

| Modelo | General (global) | Continuidad en prueba general | Continuidad en prueba especifica | Acierto herramienta | Absteccion herramienta | Caracteres medios |
|---|---|---|---|---|---|---|
| gemma-3-1b-it (coreano) | 46 | 54% | - | 0% | 100% | 99 |
| themaker-ko v2 | 88 | 75% | 42% | 80% | 90% | 42 |
| themaker-ko v3.1 | 91 | 71% | 87% | 85% | 100% | 36 |
| gemma-3-1b-it (ingles) | 59 | 54% | - | 0% | 100% | 182 |
| themaker-en v2 | 90 | 71% | 60% | 80% | 95% | 88 |
| themaker-en v3.1 | 90 | 64% | 75% | 80% | 100% | 70 |

El 0% de acierto de herramienta en Gemma 3 1B IT se atribuye a que ese modelo no fue entrenado con el formato de llamada a herramientas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los GGUF Q4_K_M de un backbone de 0,8B ocupan del orden de 0,5-0,7 GB en memoria; el conjunto completo del repositorio son 6,3 GB en disco, pero la inferencia solo carga el LLM activo.
- GPU recomendadas: no se declara ninguna; el diseno apunta a CPU ARM (Raspberry Pi) con `llama-server` de llama.cpp (build b11889) y `--ctx-size 2048`.
- Cabe en GPU de consumo: si, cualquier GPU con 2 GB o mas de VRAM puede ejecutar el LLM cuantizado; tambien en CPU modesta.
- Opciones de despliegue: llama.cpp / `llama-server` (documentado), y por formato GGUF es compatible con Ollama y otros runners de llama.cpp; los modulos ONNX requieren sherpa-onnx (STT) u ONNX Runtime; los modelos OpenVINO requieren ese runtime; MediaPipe para las tareas `.task`.
- Latencia y throughput: no disponibles; el autor no publica mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| themaker (themaker-ko/en v3.1) | ~0,8B | 2048 | other (base Apache-2.0) | Robotica educativa offline, coreano/ingles, tool calling acotado |
| Qwen3.5-0.8B (base) | ~0,8B | no disponible | Apache-2.0 | LLM generalista multilingue |
| Gemma 3 1B IT | ~1B | no disponible | Gemma Terms of Use | LLM generalista, incluido en el repo como respaldo |
| Qwen2.5-0.5B / 1.5B Instruct | 0,5B / 1,5B | 32k (familia Qwen2.5) | Apache-2.0 | Alternativas generalistas para despliegue embebido |

La comparacion con la familia Qwen2.5 se ofrece como referencia de categoria (LLM pequenos para inferencia local); no hay datos de benchmarks comunes que permitan comparar rendimiento directamente.

## Limitaciones y advertencias

- Sesgos: no documentados; al ser un ajuste sobre Qwen3.5-0.8B hereda los sesgos del modelo base, no evaluados por el autor.
- Alucinacion: el autor reconoce errores factuales al mezclar contexto previo y fallos frecuentes en nombres de colores derivados de objetos ("color mandarina", "color cesped").
- Exceso de cautela: el modelo tiende a recomendar descanso ante heridas leves, comportamiento no deseado en algunos contextos.
- Contexto limitado a 2048 tokens: insuficiente para documentos largos o conversaciones extensas; el diseno asume turnos breves.
- Cobertura idiomatica restringida a coreano e ingles; no hay soporte declarado de castellano.
- Licencia `other` a nivel de repo con componentes de licencias heterogeneas (Gemma Terms of Use, OpenRAIL-M, FunASR): es obligatorio revisar cada subcarpeta antes de uso comercial y cumplir las condiciones de cada una.
- Los benchmarks son internos, generados por el autor con reglas y con posible sesgo hacia la version evaluada; no deben tomarse como rendimiento absoluto.
- El modelo esta disenado para un producto concreto (robot Circulus); su integracion fuera de ese entorno requiere adaptar el formato de tool calling y el esquema JSON de emociones.
- No se documentan datos de entrenamiento, por lo que no es posible auditar la procedencia del corpus.

## Enlaces

- Hugging Face: https://huggingface.co/leeyunjai/themaker
- Terminos de uso de Gemma 3: https://ai.google.dev/gemma/terms
- Repositorio llama.cpp (runner documentado, build b11889): https://github.com/ggml-org/llama.cpp
- sherpa-onnx (conversion STT SenseVoiceSmall): https://github.com/k2-fsa/sherpa-onnx
- OpenVINO Open Model Zoo: https://github.com/openvinotoolkit/open_model_zoo
- MediaPipe (face_landmarker, gesture_recognizer, rps_recognizer): https://github.com/google-ai-edge/mediapipe
- Qwen3.5-0.8B (modelo base, Apache-2.0): no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
