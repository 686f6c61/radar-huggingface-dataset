# kascade/qwen3-tts-12hz-1.7b-customvoice-int4-ov

## Resumen
Qwen3-TTS-12Hz-1.7B-CustomVoice en formato OpenVINO int4 es una conversión comunitaria, no oficial, del modelo de síntesis de voz de extremo a extremo de Qwen (Alibaba, laboratorio Tongyi). Convierte los pesos originales a OpenVINO IR y aplica cuantización de pesos a INT4 mediante NNCF, sin reentrenar el modelo ni alterar su arquitectura.

El modelo original sintetiza voz a 12 Hz con 1,7 mil millones de parámetros, ofrece 9 voces predefinidas, soporta 10 idiomas y permite control de tono mediante instrucciones de texto. Resuelve la generación de audio hablado con voces específicas y control expresivo en local.

Su relevancia reside en que el repositorio pesa 1,55 GB y está optimizado para ejecutarse en Intel Arc (GPU integrada o dedicada) con `openvino-genai >= 2026.5.1`, lo que facilita la síntesis de voz en equipos sin GPU dedicada grande.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Tokens de audio discretos a 12 Hz (codec + predictor de códigos + Talker) |
| Parametros totales | ~1,7 B (modelo base) |
| Parametros activos | No es MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 asimétrico (group_size=128, backup int8) para 5 componentes; fp16 para codec y tokenizer |
| Idiomas soportados | Chino, inglés, japonés, coreano, francés, alemán, español, italiano, portugués y ruso (según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (7 componentes separados) |

## Arquitectura y entrenamiento
El sistema es un pipeline de texto a voz de extremo a extremo: un componente Talker (~1,35 B) genera tokens de audio discretos a una tasa de 12 Hz, un predictor de códigos y un decodificador de codec reconstruyen la forma de onda a 24 kHz en mono. En esta conversión, el Talker, el predictor y los embeddings están cuantizados a INT4 (asym, group_size=128) con NNCF, mientras que el codificador y el decodificador de codec permanecen en fp16.

El repositorio es una conversión no oficial de formato y compresión de pesos con `optimum-intel` 2.4.0 y `qwen_tts` 0.1.1; no se ha realizado fine-tuning ni cambios en la lógica de generación. La model card no detalla el número de tokens, la composición de los datos de entrenamiento ni el uso de RLHF o DPO.

## Capacidades
- Síntesis de texto a voz con 9 voces predefinidas: vivian, serena, aiden, ryan, dylan, eric, uncle_fu, sohee y ono_anna.
- Control de tono y estilo expresivo mediante el parámetro `instruct` (exclusivo del modelo de 1,7 B).
- Soporte de 10 idiomas en la síntesis.
- Salida de audio a 24 kHz WAV mono.
- Ejecución en GPU (OpenVINO) y CPU; en NPU solo con la variante int8.
- No dispone de tool calling, agentes ni razonamiento multi-paso, por ser un modelo específico de TTS.

## Casos de uso
- Audiolibros y locuciones: genera narraciones largas con una voz predefinida y control de tono mediante `instruct`, disponible en equipos con GPU Intel Arc.
- Atención al cliente: produce respuestas habladas con voces coherentes en 10 idiomas para asistentes locales sin conexión a la nube.
- Accesibilidad: convierte texto de pantalla o documentos a audio a 24 kHz para usuarios con discapacidad visual.
- Prototipado de videojuegos: integra 9 voces distintas para diálogos de personajes y control expresivo sin entrenar modelos propios.
- Asistentes de voz en dispositivo: ejecuta inferencia local en GPU integrada Intel con un peso de 1,55 GB, apta para portátiles.
- Aprendizaje de idiomas: sintetiza frases en los 10 idiomas soportados para practicar pronunciación con una voz consistente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar en la información disponible. La model card reporta mediciones de velocidad en Core Ultra 5 338H con Arc B370 y 32 GB:

| Variante | Dispositivo | Audio → tiempo | RTF |
|---|---|---|---|
| int4 (este repositorio) | GPU | 1,9–4,7 s → 2,8–4,6 s | ≈1,0–1,4 |
| int8 | NPU | 3,3–3,7 s → 7,4–8,7 s | ≈2,0–2,7 |
| fp16 | GPU | No se detalla | No se detalla |

## Requisitos de hardware
- El repositorio completo ocupa 1,55 GB; el Talker cuantizado pesa 0,74 GB y el decodificador de codec en fp16, 0,23 GB.
- GPU recomendadas: Intel Arc (dedicadas o integradas, como Arc B370); la model card cita un Core Ultra 5 338H con 32 GB de RAM.
- No requiere GPU NVIDIA; no se proporcionan datos para A100, H100 o RTX 4090.
- NPU: solo compatible con la variante int8; int4 no compila en NPU porque el compilador no soporta `DynamicDequantizeOp` u4.
- Despliegue mediante `openvino-genai >= 2026.5.1`; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia observada: RTF ≈ 1,0–1,4 en GPU; el primer carga/compilación en NPU tardó unos 207 s y después 2–3 s.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kascade/qwen3-tts-12hz-1.7b-customvoice-int4-ov | ~1,7 B | No disponible | 10 idiomas | Apache-2.0 | OpenVINO IR int4, 1,55 GB |
| kascade/...-int8-ov | ~1,7 B | No disponible | 10 idiomas | Apache-2.0 | OpenVINO IR int8, compatible con NPU |
| kascade/...-fp16-ov | ~1,7 B | No disponible | 10 idiomas | Apache-2.0 | OpenVINO IR fp16 |
| Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice | ~1,7 B | No disponible | 10 idiomas | Apache-2.0 | Pesos originales en diffusers |

## Limitaciones y advertencias
- Conversión no oficial: no cuenta con aval de Qwen y puede eliminarse si el autor original lo solicita.
- La variante int4 no funciona en NPU; para NPU debe usarse int8.
- Se recomienda no superar unos pocos cientos de tokens de texto por petición.
- El rendimiento en GPU se degrada si la GPU está ocupada con juegos o vídeo.
- Riesgo de alucinación en contenido hablado no cuantificado; la model card solo menciona verificación de contenido mediante ASR SenseVoice.
- No se documentan sesgos específicos.
- Licencia Apache-2.0 permite uso comercial, pero al ser una conversión comunitaria conviene validar la calidad del audio en producción.
- No se indican contextos máximos de texto ni datos de entrenamiento.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kascade/qwen3-tts-12hz-1.7b-customvoice-int4-ov
- Modelo original: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Modelo original en ModelScope: https://www.modelscope.cn/models/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Variante fp16: https://huggingface.co/kascade/qwen3-tts-12hz-1.7b-customvoice-fp16-ov
- Variante int8: https://huggingface.co/kascade/qwen3-tts-12hz-1.7b-customvoice-int8-ov
- Framework tts-portable: https://github.com/Kascade-0152/tts-portable
