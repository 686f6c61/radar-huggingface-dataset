# cantonese-asr-lab/whisper-large-v2-cantonese-p2-lora

## Resumen
`whisper-large-v2-cantonese-p2-lora` es un adaptador LoRA (PEFT) sobre `openai/whisper-large-v2` para reconocimiento automático del habla (ASR) en cantonés, desarrollado por `cantonese-asr-lab`. El repositorio contiene únicamente los pesos del adaptador, no el modelo base completo, por lo que su despliegue requiere cargar primero `openai/whisper-large-v2` y aplicar el LoRA encima.

El modelo aborda un caso concreto y poco cubierto: la transcripción de cantonés (`yue`), variedad con recursos limitados incluso en sistemas ASR multilingües de gran escala, con soporte declarado también para chino (`zh`). Se publica bajo licencia MIT y acceso restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargarlo.

La información disponible es escasa: el repositorio figura con un tamaño de 0,0 GB, 7 descargas y 0 likes, y no se documentan detalles del conjunto de entrenamiento, hiperparámetros del LoRA ni resultados de evaluación. La ficha refleja únicamente los datos verificables de la model card y de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Whisper large-v2 (transformer encoder-decoder) |
| Parametros totales | No disponible (el adaptador no declara su número de parámetros; el modelo base `whisper-large-v2` tiene 1.550 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s, característica de Whisper large-v2) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `yue` (cantonés), `zh` (chino) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | `openai/whisper-large-v2` |
| Librería | `peft` |
| Tarea | `automatic-speech-recognition` |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA entrenado sobre `openai/whisper-large-v2`, un transformer encoder-decoder de tipo seq2seq diseñado para reconocimiento de voz. Whisper procesa audio en ventanas de 30 segundos convertidas a espectrograma mel y genera la transcripción de forma autorregresiva. El adaptador LoRA modifica un subconjunto de matrices de pesos del modelo base, lo que reduce drásticamente el número de parámetros entrenables y el tamaño del artefacto publicado.

No se dispone de información sobre el corpus de entrenamiento (horas de audio, dominio, procedencia de las grabaciones), el número de pasos, el rango del LoRA, la tasa de aprendizaje ni si hubo fases de ajuste adicionales. El sufijo `p2` del nombre sugiere una segunda fase o iteración del proyecto, pero no se documenta su significado. Tampoco se indica si el adaptador se aplicó solo al encoder, solo al decoder o a ambos.

## Capacidades
- Transcripción de voz a texto en cantonés (`yue`) y, según los metadatos, también en chino (`zh`).
- Reconocimiento automático del habla sobre audio de hasta 30 segundos por ventana, con encadenamiento de ventanas para audios más largos.
- Integración con el ecosistema Hugging Face `transformers` y `peft` mediante carga del modelo base más el adaptador.
- No se documenta soporte de traducción, detección de idioma explícita, marcas de tiempo, diarización de hablantes ni puntuación.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento, por tratarse de un modelo ASR.
- No se documentan capacidades multimodales más allá del audio de entrada y texto de salida.

## Casos de uso
- Transcripción de grabaciones en cantonés para archivo y documentación: el adaptador se aplica sobre Whisper large-v2 para convertir entrevistas, reuniones o material audiovisual en texto, aprovechando el conocimiento multilingüe del modelo base y el ajuste específico al cantonés.
- Subtitulado de contenido en cantonés: generación de transcripciones que después se alinean y segmentan para producir subtítulos en vídeos, series o material educativo.
- Atención al cliente en mercados de habla cantonesa: transcripción de llamadas o mensajes de voz para su posterior análisis, clasificación o enrutamiento en un sistema de CRM.
- Investigación lingüística y corpus orales: conversión de grabaciones de campo en cantonés a texto para construir o anotar corpus, con la ventaja de que el adaptador es ligero y fácil de versionar.
- Evaluación comparativa de ASR en variedades de chino: el adaptador sirve como punto de partida para medir la mejora respecto al Whisper large-v2 sin ajustar en cantonés.
- Prototipado de asistentes de voz locales: al ser un LoRA pequeño sobre un modelo abierto, puede desplegarse en infraestructura propia para pruebas de concepto de dictado o búsqueda por voz en cantonés.
- Verificación de calidad de transcripciones: uso del modelo como segunda opinión frente a otro sistema ASR para detectar discrepancias en segmentos concretos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la documentación del adaptador. Como referencia, el modelo base `whisper-large-v2` en precisión fp16 requiere aproximadamente 3-4 GB de VRAM para inferencia; el adaptador LoRA añade una sobrecarga mínima.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el modelo base en fp16 (por ejemplo, RTX 3060, RTX 4070, RTX 4090, A10, L4, A100, H100).
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 6 GB o más de VRAM, siempre que se cargue el modelo base en fp16 o cuantizado.
- Opciones de despliegue: `transformers` con `peft` para cargar base + adaptador; exportación a otros runtimes no documentada. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cantonese-asr-lab/whisper-large-v2-cantonese-p2-lora` | Adaptador LoRA sobre 1.550 M | 30 s por ventana | yue, zh | MIT | Gated en Hugging Face |
| `openai/whisper-large-v2` | 1.550 M | 30 s por ventana | Multilingüe (99 idiomas) | MIT | Abierto |
| `openai/whisper-large-v3` | 1.550 M | 30 s por ventana | Multilingüe (99 idiomas) | MIT | Abierto |
| `openai/whisper-large-v3-turbo` | 809 M | 30 s por ventana | Multilingüe | MIT | Abierto |

La comparación se limita a la familia Whisper, ya que no se dispone de datos de rendimiento del adaptador frente a alternativas especializadas en cantonés. El valor diferencial del adaptador es el ajuste específico a `yue`; su desventaja es que depende del modelo base y de un acceso restringido.

## Limitaciones y advertencias
- No se publican métricas de error (WER/CER) ni comparaciones con el modelo base, por lo que no es posible verificar la magnitud de la mejora en cantonés.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar la automatización de pipelines.
- El repositorio no contiene el modelo base; el despliegue exige descargar `openai/whisper-large-v2` por separado y aplicar el adaptador con `peft`.
- El tamaño del repositorio figura como 0,0 GB y el número de descargas es muy bajo (7), lo que sugiere un proyecto incipiente sin validación comunitaria.
- No se documenta el dominio de entrenamiento; el rendimiento puede degradarse en audio con ruido, acentos específicos, habla superpuesta o vocabulario técnico.
- Whisper tiene una ventana fija de 30 segundos; los audios más largos requieren segmentación y pueden acumular errores en los límites.
- Riesgo de alucinación típico de Whisper en segmentos con silencio, música o audio de baja calidad.
- No se documentan sesgos específicos del adaptador; al heredar el modelo base, pueden persistir los sesgos del corpus de entrenamiento original de Whisper.
- La licencia MIT permite uso comercial, pero debe respetarse también la licencia del modelo base (`openai/whisper-large-v2`, MIT) y las condiciones del acceso gated.

## Enlaces
- Hugging Face: https://huggingface.co/cantonese-asr-lab/whisper-large-v2-cantonese-p2-lora
- Modelo base: https://huggingface.co/openai/whisper-large-v2
- Repositorio de referencia de Whisper: https://github.com/openai/whisper
- Librería PEFT: https://github.com/huggingface/peft
