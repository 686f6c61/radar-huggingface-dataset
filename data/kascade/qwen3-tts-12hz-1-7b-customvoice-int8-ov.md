# kascade/qwen3-tts-12hz-1.7b-customvoice-int8-ov

## Resumen

Qwen3-TTS-12Hz-1.7B-CustomVoice en formato OpenVINO INT8 es una conversión no oficial, realizada por el usuario kascade, del modelo de síntesis de voz end-to-end Qwen3-TTS-12Hz-1.7B-CustomVoice desarrollado por el equipo Qwen (Alibaba Tongyi Lab). El modelo original genera audio a 24 kHz en mono a partir de una tasa de codec de 12 Hz, ofrece nueve voces predefinidas, soporte para diez idiomas y control de estilo mediante instrucciones en lenguaje natural. La conversión mantiene la arquitectura y la lógica de generación originales y solo modifica el formato de pesos y la cuantización.

La relevancia de esta versión reside en que permite ejecutar un TTS de 1,7B parámetros en hardware Intel (GPU Arc, iGPU y NPU Intel AI Boost) mediante OpenVINO GenAI, con un tamaño total de repositorio de 2,27 GB y cinco componentes cuantizados a INT8 con compresión solo de pesos (weight-only) y sin datos de calibración. El autor reporta que la variante INT8 es la única verificada en NPU, ya que los pesos u4 de INT4 no son compatibles con el compilador de NPU. La licencia del modelo base es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de texto a voz end-to-end; componente principal Talker (~1,35B parametros) con code predictor, codificador y decodificador de codec y embeddings de texto |
| Parametros totales | 1,7B (modelo base Qwen3-TTS-12Hz-1.7B-CustomVoice); Talker ~1,35B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 asimetrica, group_size=-1 (per-channel), weight-only, data-free (NNCF); codec encoder/decoder y tokenizer en FP16 |
| Idiomas soportados | 10: chines, ingles, japones, coreano, frances, aleman, espanol, italiano, portugues y ruso |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (componentes NNCF INT8 y FP16); repo de 2,3 GB (2,27 GB segun model card) |

## Arquitectura y entrenamiento

El modelo base es un sistema de texto a voz end-to-end de 1,7B parametros con una tasa de representacion de codec de 12 Hz. Segun la model card de la conversion, se compone de cinco modulos principales: `openvino_talker_model` (Talker, ~1,35B), `openvino_code_predictor_model`, `openvino_text_embeddings`, `openvino_talker_embeddings` y `openvino_code_predictor_embeddings`, ademas de `openvino_codec_encoder` y `openvino_codec_decoder`, y el tokenizer/detokenizer. En la conversion INT8, los cinco primeros estan cuantizados a INT8 asimetrica per-channel con NNCF en modo weight-only y data-free; el codec y el tokenizer se mantienen en FP16.

La conversion no incluye entrenamiento ni cambios en la estructura o en la logica de generacion del modelo original. No se dispone en la informacion proporcionada de detalles del entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO), ni de innovaciones tecnicas del modelo original aparte del control de estilo mediante instrucciones (`instruct`) exclusivo de la variante de 1,7B.

## Capacidades

- Sintesis de voz end-to-end a partir de texto, con salida WAV mono a 24 kHz.
- Nueve voces predefinidas: vivian, serena, aiden, ryan, dylan, eric, uncle_fu, sohee y ono_anna.
- Soporte de diez idiomas: chines, ingles, japones, coreano, frances, aleman, espanol, italiano, portugues y ruso.
- Control de tono y estilo mediante instrucciones en lenguaje natural (`instruct`), capacidad exclusiva de la variante 1,7B; el ejemplo aportado es una instruccion para hablar con tono alegre y ligero.
- Conversiones de texto a audio en streaming por segmentos (`res.speeches`).
- Inferencia en dispositivos Intel GPU, CPU y NPU a traves de OpenVINO GenAI.
- No se menciona soporte de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Generacion de voz en aplicaciones de escritorio y asistentes locales sobre PC con CPU Intel: el modelo se integra con OpenVINO GenAI y puede ejecutarse en CPU o iGPU, lo que permite sintetizar frases de pocos cientos de tokens sin depender de la nube.
- Narracion de contenido en diez idiomas: el soporte multilingue permite generar locuciones en espanol, ingles, japones, coreano, frances, aleman, italiano, portugues y ruso con las nueve voces del modelo, util para audiolibros, subtitulado o avisos automaticos.
- Prototipado de interfaces de voz en portatiles con NPU Intel AI Boost: la variante INT8 es la unica validada en NPU, lo que facilita la ejecucion en dispositivos ligeros con bajo consumo.
- Generacion de audios con control de estilo: el parametro `instruct` permite ajustar el tono (alegre, serio, etc.) para adaptar el mensaje al contexto, por ejemplo en avisos publicitarios o contenido educativo.
- Automatizacion de pruebas de ASR y QA de audio: el autor empleo SenseVoice ASR para verificar la salida de audio, por lo que el modelo puede servir para generar corpus de audios de prueba y validar pipelines de reconocimiento de habla.
- Despliegue de convertidores de texto a voz en entornos sin GPU dedicada: con 2,27 GB en disco y el formato OpenVINO, la inferencia es viable en mini-PC y sistemas embebidos con procesadores Intel recientes.
- Creacion de voces personalizadas con seleccion de speaker: la lista de nueve voces permite asignar timbres distintos a distintos personajes o roles en dialogos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye mediciones de velocidad en una Core Ultra 5 338H con Arc B370 e Intel AI Boost NPU y 32 GB de RAM con openvino-genai 2026.5.1:

| Variante | Dispositivo | Audio generado | Tiempo | RTF |
|---|---|---|---|---|
| int8 (este repo) | NPU | 3,3-3,7 s | 7,4-8,7 s | ~2,0-2,7 |
| int8 | GPU | No se reporta tiempo | - | - |
| int4 (otro repo) | GPU | 1,9-4,7 s | 2,8-4,6 s | ~1,0-1,4 |

La carga inicial en NPU requiere una compilacion de aproximadamente 207 s y, una vez en cache, tarda entre 2 y 3 s. La velocidad en GPU se degrada de forma notable si el dispositivo esta ocupado por juegos o video. Las tres precisiones fueron validadas con SenseVoice ASR para comprobar que el contenido sintetizado es correcto.

## Requisitos de hardware

- Almacenamiento: 2,27 GB para los pesos en OpenVINO IR.
- VRAM/memoria de trabajo: no se especifica de forma explicita; el modelo se ejecuta en iGPU Arc B370 de una Core Ultra 5 338H con 32 GB de RAM compartida.
- GPU recomendadas: Intel Arc (discrete o iGPU) con OpenVINO; no se indican modelos NVIDIA ni AMD.
- Aceleradores: Intel NPU designated como Intel AI Boost, con la variante INT8 validada; los pesos u4 de INT4 no son compatibles con el compilador de NPU.
- Despliegue: OpenVINO GenAI (`openvino-genai >= 2026.5.1`); el autor ofrece ademas el framework tts-portable para inferencia en iGPU con OpenVINO o Vulkan, NNPE y GGUF en speech.cpp.
- Latencia: en NPU, RTF ~2,0-2,7 con compilacion inicial de ~207 s; en GPU (comparando con int4), RTF ~1,0-1,4 aproximadamente.
- No se dispone de datos de VRAM exacta por cuantizacion ni de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-CustomVoice (INT8 OpenVINO, este repo) | 1,7B | No disponible | 10 | Apache-2.0 | OpenVINO IR | RTF ~2,0-2,7 en NPU; ~1,0-1,4 en GPU (int4) |
| Qwen3-TTS-12Hz-1.7B-CustomVoice (INT4 OpenVINO) | 1,7B | No disponible | 10 | Apache-2.0 | OpenVINO IR | RTF ~1,0-1,4 en GPU |
| Qwen3-TTS-12Hz-1.7B-CustomVoice (FP16 OpenVINO) | 1,7B | No disponible | 10 | Apache-2.0 | OpenVINO IR | No disponible |
| Qwen3-TTS 0.6B INT8 (referencia citada) | 0,6B | No disponible | No disponible | Apache-2.0 | OpenVINO IR | No disponible |

## Limitaciones y advertencias

- Conversión no oficial: no tiene afiliación ni respaldo de Qwen; el autor indica que eliminará el repositorio si el autor original lo solicita.
- En NPU solo está validada la variante INT8; INT4 no compila en NPU por los pesos u4.
- Se recomienda no superar unos pocos cientos de tokens por petición, lo que limita la síntesis de textos largos en una sola llamada.
- La compilación inicial en NPU tarda aproximadamente 207 s; a partir de la primera ejecución se usa la cache.
- El rendimiento en GPU se degrada si el dispositivo está ocupado por otras tareas.
- No se especifican datos del entrenamiento, sesgos conocidos ni una métrica de naturalidad objetiva más allá de la validación por ASR de la corrección del contenido.
- La documentación está en chino e inglés; no hay versión en castellano.
- Sin información sobre restricciones de uso comercial más allá de la licencia Apache-2.0 del modelo base.
- Uso de la salida de voz: es responsabilidad del usuario cumplir con la normativa sobre síntesis de voz y consentimiento de las voces en su jurisdicción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kascade/qwen3-tts-12hz-1.7b-customvoice-int8-ov
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Modelo base en ModelScope: https://www.modelscope.cn/models/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Variante FP16 OpenVINO: https://huggingface.co/kascade/qwen3-tts-12hz-1.7b-customvoice-fp16-ov
- Variante INT4 OpenVINO: https://huggingface.co/kascade/qwen3-tts-12hz-1.7b-customvoice-int4-ov
- Framework tts-portable: https://github.com/Kascade-0152/tts-portable
