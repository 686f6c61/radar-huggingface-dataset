# kascade/qwen3-tts-12hz-1.7b-customvoice-fp16-ov

## Resumen
Este repositorio contiene una conversión no oficial a formato OpenVINO IR en precisión fp16 de Qwen3-TTS-12Hz-1.7B-CustomVoice, un modelo de síntesis de voz (text-to-speech) extremo a extremo desarrollado por Qwen Team (laboratorio Tongyi de Alibaba). Se trata de un modelo de 1.700 millones de parámetros que opera con un códec a 12 Hz, ofrece 9 voces predefinidas, soporta 10 idiomas e incorpora control de tono mediante instrucciones en lenguaje natural. El modelo resuelve la generación de voz natural y controlable a partir de texto sin necesidad de clonación de voz.

La conversión la firma el usuario kascade, sin afiliación ni respaldo de Qwen (es un mero cambio de formato con optimum-intel 2.4.0, sin reentrenamiento ni modificación de la arquitectura). El resultado son 4,17 GB de pesos fp16 en formato OpenVINO IR con formas dinámicas, pensados para ejecutarse en hardware Intel con openvino-genai (GPU, CPU o NPU). Este repositorio es relevante porque permite desplegar TTS de calidad de producción en equipos con gráficos integrados Intel Arc sin depender de tarjetas dedicadas CUDA, aunque es un formato de tercera parte sin respaldo oficial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo TTS autoregresivo (Talker) acoplado a un códec a 12 Hz, con predictores y codificadores/decodificadores de códigos; conversión a OpenVINO IR fp16 |
| Parámetros totales | 1,7B (Talker ~1,35B + módulos de embeddings y códecs) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (se recomienda no exceder unos cientos de tokens de texto por petición) |
| Tipos de cuantización | fp16 sin cuantizar en este repositorio; existen variantes separadas int8 (2,27 GB) e int4 (1,55 GB) |
| Idiomas soportados | 10: chino, inglés, japonés, coreano, francés, alemán, español, italiano, portugués y ruso |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (fp16), con tokenizer/detokenizer también en IR |

## Arquitectura y entrenamiento
El modelo original es Qwen3-TTS-12Hz-1.7B-CustomVoice, un sistema de síntesis de voz extremo a extremo de la familia Qwen3-TTS. Internamente combina un componente principal denominado Talker (~1,35B parámetros), un predictor de códigos, un codificador y un decodificador de códec a 12 Hz, y embeddings de texto. La inferencia produce audio a 24 kHz mono. La variante CustomVoice dispone de 9 voces predefinidas (vivian, serena, aiden, ryan, dylan, eric, uncle_fu, sohee y ono_anna) y, en la versión de 1,7B, admite control de estilo mediante instrucciones textuales (por ejemplo, una indicación de tono alegre y ligero).

Esta conversión concreta no ha entrenado ni modificado la arquitectura ni la lógica de generación: solo transforma los pesos originales de diffusers a OpenVINO IR fp16 con formas dinámicas mediante optimum-intel 2.4.0 y el módulo qwen_tts 0.1.1. No se documentan en la información disponible el número de tokens, la composición del dataset ni si hubo ajuste porRLHF/DPO en el modelo original.

## Capacidades
- Síntesis de voz a partir de texto con salida WAV mono a 24 kHz.
- Selección entre 9 voces predefinidas.
- Multilingüe en 10 idiomas (chino, inglés, japonés, coreano, francés, alemán, español, italiano, portugués y ruso).
- Control de tono y estilo mediante instrucciones textuales (instruct), disponible en la variante de 1,7B.
- Inferencia sobre hardware Intel mediante openvino-genai en GPU, CPU o NPU (en NPU solo se ha validado int8).
- Repositorios hermanos cuantizados a int8 e int4 para menor huella y carga más rápida.
- Integración en el marco tts-portable, que cubre GPU con OpenVINO, GPU con Vulkan/speech.cpp GGUF y NPU.
- No se documenta soporte de tool calling, agentes ni capacidades de visión o de otro tipo en la información proporcionada.

## Casos de uso
- Locución en aplicaciones de escritorio Intel: generar avisos o mensajes de voz en local sobre gráficos integrados Arc usando OpenVINO GPU, con 4,17 GB de pesos fp16.
- Audiolibros o narración multilingüe: producir audio de un mismo texto en cualquiera de los 10 idiomas soportados con una voz fija seleccionada del catálogo de 9 voces.
- Asistentes de voz con control emocional: emplear el control de estilo (instruct) para ajustar el tono a contextos diversos, por ejemplo indicaciones de tono tranquilo o enérgico.
- Prototipado en PC sin GPU dedicada: usar la variante int8 en NPU Intel AI Boost (RTF ≈ 2,0–2,7 tras la compilación inicial) para maquetas de producto.
- Evaluación y validación de calidad de voz en pipelines internos: generar muestras en lotes de pocas frases, validando el contenido con un ASR como SenseVoice.
- Notificaciones y avisos accesibles: convertir texto breve en audio para interfaces de accesibilidad en aplicaciones web o de escritorio con latencia razonable en GPU (RTF ≈ 1,0–1,4 en int4 sobre Arc B370).
- Comparativas de cuantización: emplear los repos int8/int4 junto al fp16 para medir el equilibrio calidad/velocidad/huella en distintos equipos Intel.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, etc.) en la información disponible. Sí hay mediciones de rendimiento propias del autor para variantes cuantizadas del mismo modelo base, en un equipo Core Ultra 5 338H con Arc B370, NPU Intel AI Boost y 32 GB de RAM, usando openvino-genai 2026.5.1:

| Variante | Dispositivo | Resultado |
|---|---|---|
| fp16 (este repo) | GPU | Mismo orden de magnitud que int4; no medido por separado |
| int4 | GPU | 1,9–4,7 s de audio generados en 2,8–4,6 s (RTF ≈ 1,0–1,4) |
| int8 | NPU | 3,3–3,7 s de audio generados en 7,4–8,7 s (RTF ≈ 2,0–2,7); primera compilación ~207 s, luego 2–3 s |

Las tres precisiones se validaron por lectura con SenseVoice ASR, según el autor.

## Requisitos de hardware
- **VRAM/RAM**: el repo fp16 ocupa 4,17 GB en disco; en memoria de inferencia se debe prever al menos ese tamaño más los activos, sin cifra publicada. Las variantes int8 (2,27 GB) e int4 (1,55 GB) reducen la huella a la mitad o a un tercio.
- **GPU recomendadas**: gráficos integrados Intel Arc (probado en Arc B370 sobre Core Ultra 5 338H). También es compatible con CPU Intel y NPU Intel AI Boost (ingreso validado con int8).
- **GPU de consumo**: sí, cabe en gráficos integrados Intel Arc y en CPU; la información disponible no menciona tarjetas NVIDIA o AMD, y el formato OpenVINO está orientado a Intel.
- **Opciones de despliegue**: openvino-genai ≥ 2026.5.1 con el pipeline Text2SpeechPipeline (dispositivos "GPU"/"CPU"); el proyecto tts-portable ofrece además rutas con Vulkan y speech.cpp GGUF. No se menciona vLLM, Ollama ni TGI.
- **Latencia y throughput**: en int4 sobre GPU el RTF ronda 1,0–1,4 cuando la gráfica está libre; en int8 sobre NPU, 2,0–2,7. El primer arranque en NPU requiere una compilación de ~207 s. Si la GPU está ocupada por juegos o vídeo, la generación se ralentiza notablemente.
- **Advertencia de NPU**: los pesos u4 de la variante int4 no compilan en NPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato/hardware | Disponibilidad |
|---|---|---|---|---|---|
| kascade/qwen3-tts-12hz-1.7b-customvoice-fp16-ov (este) | 1,7B | No disponible | Apache-2.0 | OpenVINO IR fp16, GPU/CPU/NPU Intel | Comunitaria, no oficial; 0 descargas al crear la ficha |
| Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice | 1,7B | No disponible | Apache-2.0 | Pesos diffusers originales | Repositorio oficial; soporte GPU CUDA (no detallado) |
| kascade/qwen3-tts-12hz-1.7b-customvoice-int8-ov | 1,7B | No disponible | Apache-2.0 | OpenVINO IR int8; validado en NPU | Comunitaria |
| kascade/qwen3-tts-12hz-1.7b-customvoice-int4-ov | 1,7B | No disponible | Apache-2.0 | OpenVINO IR int4; 1,55 GB | Comunitaria; no compila en NPU |

En la información disponible no hay modelos comparables de terceros de otros proveedores con datos verificables; la comparativa se limita a las distintas variantes del mismo modelo base.

## Limitaciones y advertencias
- Conversión **no oficial**: no hay respaldo de Qwen y el autor declara que retirará el repositorio si el autor original plantea alguna objeción. Utilizar con cautela en producción.
- Los datos de idiomas no constan en los metadatos de HF, aunque la model card enumera 10 idiomas soportados.
- No se recomienda introducir textos de más de unos cientos de tokens por petición.
- En NPU solo se ha validado int8; la variante int4 (u4) no compila en NPU.
- Sobre fp16 en NPU no hay validación; el pipeline se probó en GPU y CPU.
- En GPU, el rendimiento empeora notablemente cuando la gráfica está ocupada por otras tareas.
- No hay resultados de benchmarks objetivos publicados; la única validación de calidad son lecturas con SenseVoice ASR.
- Riesgo de alucinación textual o de entonación no documentado explícitamente, pero inherente a modelos generativos de audio; conviene validar contenidos antes de producción.
- La licencia Apache-2.0 permite uso comercial, pero esa licencia cubre el modelo base; la conversión se distribuye bajo los mismos términos según la model card.
- En la ficha no consta número de descargas ni de favoritos al momento de redactarla (0 y 0), lo que sugiere una publicación muy reciente y sin validación comunitaria.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kascade/qwen3-tts-12hz-1.7b-customvoice-fp16-ov
- Repositorio de la variante int8: https://huggingface.co/kascade/qwen3-tts-12hz-1.7b-customvoice-int8-ov
- Repositorio de la variante int4: https://huggingface.co/kascade/qwen3-tts-12hz-1.7b-customvoice-int4-ov
- Modelo original en Hugging Face: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Modelo original en ModelScope: https://www.modelscope.cn/models/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Marco tts-portable (GitHub): https://github.com/Kascade-0152/tts-portable
- Muestra de audio del propio repositorio: assets/sample_serena_zh.mp3
