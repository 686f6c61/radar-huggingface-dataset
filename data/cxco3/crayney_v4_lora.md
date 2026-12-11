# CXCO3/crayney_v4_lora

## Resumen

Crayney v4 LoRA es un adaptador de bajo rango (LoRA) disenado para el modelo de sintesis de voz Irodori-TTS v4.1-Small, desarrollado por el usuario CXCO3. Su funcion es fijar una identidad vocal concreta —una voz juvenil de timbre medio, ligeramente aguda y suave, de genero ambiguo con tendencia masculina— de forma consistente sin necesidad de proporcionar audio de referencia en cada inferencia. El modelo base, sin referencia, produce una voz distinta en cada generacion; este adaptador resuelve ese problema anclando el timbre a una identidad estable.

El adaptador anade ademas control emocional explicito sobre 20 emociones (alegria, llanto, susurro, grito, etc.), seleccionables mediante una descripcion textual del estilo de habla y un emoji colocado al inicio de la frase. Esta pensado para produccion de contenido en japones, doblaje sintetico y prototipado de asistentes de voz con matices expresivos, sin depender de grabaciones de actores reales.

Tecnicamente es un adaptador ligero (aproximadamente 0,1 GB de repositorio) sobre un modelo TTS de difusion. Toda la identidad vocal se ha aprendido a partir de datos sinteticos generados por el propio modelo base, lo que evita cuestiones de derechos de imagen o voz de personas reales. La licencia es MIT, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, alpha=32) sobre atencion de difusion (`diffusion_attn`) del modelo TTS Irodori-TTS v4.1-Small |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no publica cifra en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Irodori-TTS v4.1-Small, un modelo de sintesis de voz del autor Aratako. La intervencion LoRA se limita a las capas de atencion del modulo de difusion (`diffusion_attn`), con rango 16 y alpha 32, durante 4.000 pasos con un tamano de lote efectivo de 32. El adaptador no modifica el resto de la red; el modelo base se descarga automaticamente en la primera ejecucion.

El conjunto de entrenamiento es integramente sintetico: se generaron 20 emociones x 100 frases x 2 tomas = 4.000 audios con el propio Irodori-TTS v4.1-Small, de los cuales se seleccionaron 3.724 (aproximadamente 3,8 horas) tras verificar la pronunciacion con ASR (Qwen3-ASR) y la similitud vocal con WavLM. El conjunto de evaluacion quedo en 76 audios. La voz de referencia empleada para anclar la identidad es tambien una sintesis creada por el autor con el modelo base, por lo que no interviene ninguna grabacion de persona real. En evaluacion sobre 40 frases sin audio de referencia, el adaptador obtiene un 38/40 de acierto ASR y una similitud de 0,895 con la voz de referencia, frente a 0,887 del modelo base cuando si se le proporciona referencia.

Una particularidad operativa relevante: el codigo publico de Irodori-TTS se actualizo a la version v5 el 8 de diciembre de 2026 y la rama principal ya no carga modelos v4.1 ni este adaptador. Es necesario hacer checkout del commit `f01c08cd` del repositorio para reproducir la inferencia.

## Capacidades

- Sintesis de voz en japones con identidad vocal fija y consistente sin audio de referencia.
- Control de 20 emociones mediante caption descriptivo y emoji inicial: neutral, joy, fun, angry, sulk, sad, cry, surprise, fear, shy, tease, proud, worry, plead, sleepy, whisper, panic, relief, tender y shout.
- Diseno de voz por descripcion textual (voice design): el timbre se define con una frase de estilo ("voz juvenil de genero ambiguo, ligeramente aguda y suave").
- Generacion de audio expresivo con variaciones de intensidad segun frase y semilla.
- Integracion con la interfaz Gradio del proyecto base (`gradio_app_voicedesign.py`) y con el script de inferencia por linea de comandos (`infer.py`).
- Soporte de ejecucion en NVIDIA (CUDA 12.8), AMD en Linux (ROCm) y CPU mediante los extras de `uv sync`.
- No soporta tool calling, agentes, vision ni audio de entrada; es exclusivamente un modelo de texto a voz.

## Casos de uso

- Doblaje de contenido japones para videojuegos o visual novels: el adaptador mantiene una unica voz de personaje a lo largo de cientos de lineas sin necesidad de muestras de referencia, y permite alternar entre emociones (alegria, enfado, llanto) por linea mediante el caption y el emoji.
- Prototipado de asistentes de voz con personalidad definida: un equipo puede fijar el timbre de su asistente en una fase temprana y generar dialogos de prueba con distintas emociones sin contratar locucion.
- Produccion de audiolibros o ficcion sonora en japones: la consistencia de voz entre capitulos evita el reajuste manual de referencia y el control emocional permite marcar pasajes narrativos (susurro, tension, alivio).
- Generacion de datos sinteticos etiquetados para entrenar otros sistemas: al ser datos 100% sinteticos y con licencia MIT, se pueden usar como corpus de entrenamiento de modelos ASR o de clasificacion emocional sin problemas de derechos de voz.
- Creacion de contenido para redes sociales y podcasts: la ligereza del adaptador (0,1 GB) permite desplegarlo en estaciones de trabajo modestas y regenerar tomas rapidamente cambiando la semilla.
- Pruebas A/B de UX conversacional: comparar como perciben los usuarios una misma interfaz con distintas voces y emociones, generando variantes con el mismo pipeline y sin grabaciones adicionales.
- Investigacion en TTS expresivo: el adaptador sirve como caso de estudio de LoRA sobre modelos de difusion para voz y de entrenamiento con datos sinteticos filtrados por ASR y similitud WavLM.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| Acierto ASR (40 frases, sin referencia) | 38/40 | no disponible para el modelo base sin referencia |
| Similitud de voz con la referencia (WavLM) | 0,895 | 0,887 (modelo base con referencia) |
| Pasos de entrenamiento | 4.000 | — |
| Audios de entrenamiento | 3.724 (aprox. 3,8 h) | — |
| Audios de evaluacion | 76 | — |

No se han publicado resultados de benchmarks estandar (MOS, WER sobre corpus publicos) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el adaptador anade un coste marginal sobre el modelo base. El repositorio del adaptador ocupa aproximadamente 0,1 GB, pero la inferencia requiere cargar Irodori-TTS v4.1-Small completo.
- GPU recomendadas: no disponibles en la informacion proporcionada. El proyecto base ofrece extras para CUDA 12.8 (NVIDIA), ROCm (AMD en Linux) y CPU.
- GPU de consumo: no confirmado; la variante "Small" del modelo base sugiere que puede caber en GPU de consumo, pero no hay datos oficiales en la informacion disponible.
- Opciones de despliegue: script `infer.py` del repositorio de Irodori-TTS (commit `f01c08cd`), interfaz Gradio `gradio_app_voicedesign.py`, y gestion de dependencias con `uv sync --extra cu128|rocm|cpu`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS de difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| Crayney v4 LoRA (este) | LoRA sobre TTS de difusion | no disponible | no disponible | ja | MIT | Identidad vocal fija sin referencia, 20 emociones |
| Irodori-TTS v4.1-Small (base) | TTS de difusion | no disponible | no disponible | ja | MIT | Voz distinta sin referencia; sin control emocional por emoji |
| Alternativas TTS open source (p. ej. XTTS, Bark, StyleTTS2) | TTS | no disponible | no disponible | multi / en | varian | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion disponible.

## Limitaciones y advertencias

- La intensidad emocional varia entre frases y semillas; es necesario regenerar con otra semilla si el resultado no convence.
- En frases muy cortas compuestas solo por interjecciones, o en emociones fuertes como llanto o grito, la voz puede desviarse del timbre de referencia.
- El adaptador solo funciona con el codigo de la version v4 del repositorio de Irodori-TTS (commit `f01c08cd`); la rama principal actual (v5) no lo carga.
- El modelo base inserta una marca de agua (silentcipher) en el audio generado; hay que tenerlo en cuenta en despliegues de produccion.
- Solo soporta japones; no hay capacidades multilingues.
- Riesgo de alucinacion no aplica en el sentido textual, pero si existe riesgo de prosodia o pronunciacion incorrecta en textos complejos; el autor filtro el corpus con ASR, pero no garantiza una pronunciacion perfecta en dominios no vistos.
- Sesgos: la identidad vocal es una sintesis, no una persona real; aun asi, el autor prohibe explicitamente su uso para suplantar a personas reales, en fraude, difamacion o discriminacion.
- Uso comercial permitido por la licencia MIT, pero sujeto a las prohibiciones del autor y a la licencia del modelo base.
- El modelo no ha sido evaluado con metricas perceptuales estandar (MOS), por lo que la calidad subjetiva no esta cuantificada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/CXCO3/crayney_v4_lora
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- Repositorio de codigo de Irodori-TTS: https://github.com/Aratako/Irodori-TTS
- Commit compatible con v4.1: `f01c08cd` (dentro del repositorio anterior)
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
