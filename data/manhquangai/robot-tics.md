# ManhQuangAI/Robot-tics

## Resumen

Robot-tics es un paquete de artefactos de inferencia para un robot de guiado hospitalario simulado en Godot, publicado por el autor ManhQuangAI (usuario de GitHub QuangManhAI). No es un modelo de lenguaje unico, sino un conjunto de componentes acoplados: un detector de vision YOLO26n afinado con 17 clases hospitalarias, dos politicas de aprendizaje por refuerzo (PPO) para navegacion e interaccion, modulos de reconocimiento de identidad (YuNet, OSNet, SFace), un sistema de voz en vietnamita (STT PhoASR-whisper-small, NLU PhoBERT, TTS VieNeu-TTS v3 Turbo) y activos de audio para el simulador.

El objetivo declarado es reproducir la demo que ejecuta `run_simulation.py` del repositorio GitHub `QuangManhAI/Data-Science-Major-Project` (rama `feat/human-walk-animation`). El paquete se distribuye con la estructura de directorios exacta del repositorio para que los pesos caigan en las rutas que espera el codigo, y su uso previsto es exclusivamente el proyecto academico del autor.

Su relevancia practica es limitada fuera de ese contexto: el repositorio es privado, las descargas y los likes en Hugging Face son cero, la licencia figura como "other" sin texto asociado y varios componentes heredan licencias restrictivas o copyleft (AGPL-3.0, GPL-3.0, Qualcomm Responsible AI License). La ficha describe, por tanto, un artefacto de investigacion reproducible mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto multimodal: YOLO26n (deteccion), politicas PPO con MLP sobre observaciones de 21-D y 35-D, PhoBERT fine-tune (NLU), PhoASR-whisper-small fine-tune (STT), VieNeu-TTS v3 Turbo con codec MOSS Audio Tokenizer Nano (ONNX) |
| Parametros totales | No disponible (no se publica el recuento por componente) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en `.pt` (PyTorch) y `.onnx`; TTS exportado en ONNX fp32. No se documentan otras cuantizaciones (int8, fp16, GGUF) |
| Idiomas soportados | Vietnamita (STT, NLU, TTS y datos de voz); el resto de componentes es independiente del idioma |
| Licencia | "other" (sin texto de licencia publicado); componentes de terceros con Apache-2.0, Qualcomm Responsible AI License, AGPL-3.0 y GPL-3.0 |
| Formato de pesos | Safetensors, ONNX, `.pt` (checkpoints PyTorch) y `.jar` (VnCoreNLP) |

## Arquitectura y entrenamiento

El paquete combina cuatro subsistemas. El de vision es un YOLO26n afinado para detectar 17 clases de un entorno hospitalario, con mAP50 reportado de 92,6 % y exportacion a `.pt` y `.onnx`. La navegacion la resuelve una politica PPO denominada Pure-Vision V2, que recibe una observacion de 21 dimensiones sin LiDAR (solo vision) y se sirve mediante `rl_policy_server.py`. La interaccion la cubre una segunda politica PPO, Engagement V3, con observacion de 35 dimensiones y cuatro acciones descritas (girar hacia el interlocutor, levantar la cabeza y preguntar), que requiere la rama `feat/rl-v3-engagement`; existe una version anterior de 31 dimensiones para ramas previas.

El subsistema de voz encadena PhoASR-whisper-small afinado con datos hospitalarios para reconocimiento de habla, PhoBERT afinado para clasificacion de intencion y VnCoreNLP (RDRSegmenter, requiere Java 8 o superior) para la segmentacion de palabras que PhoBERT necesita. La sintesis usa VieNeu-TTS v3 Turbo en ONNX fp32 con el codec MOSS Audio Tokenizer Nano. El reconocimiento de identidad durante el guiado se apoya en YuNet para rostros, OSNet x0.25 entrenado en MSMT17 para reidentificacion de cuerpo y SFace solo para evaluacion. No se documentan volumenes de tokens, composicion del dataset, ni si hubo RLHF o DPO; el entrenamiento de las politicas es PPO sobre el simulador.

## Capacidades

- Deteccion de objetos en imagenes del entorno hospitalario con 17 clases, en PyTorch y ONNX.
- Navegacion reactiva basada solo en vision, sin sensor LiDAR, mediante politica PPO de 21 dimensiones.
- Interaccion social basica: orientarse hacia el interlocutor, gestos de cabeza y formulacion de preguntas, mediante politica PPO de 35 dimensiones con cuatro acciones.
- Reconocimiento de habla en vietnamita con vocabulario y acustica adaptados a un contexto hospitalario.
- Clasificacion de intencion en vietnamita con PhoBERT fine-tune y segmentacion de palabras con VnCoreNLP.
- Sintesis de voz en vietnamita con VieNeu-TTS v3 Turbo y codec MOSS, con cache de respuestas TTS.
- Reidentificacion de personas durante el acompanamiento (YuNet, OSNet x0.25, SFace para evaluacion).
- Reproduccion de escena en Godot con audio ambiente hospitalario y 22 voces NPC (8 masculinas y 14 femeninas adultas, 1669 clips).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision-lenguaje general ni modo de razonamiento extendido.

## Casos de uso

- Reproduccion de la demo academica: descargar el paquete en la raiz del repositorio y ejecutar `run_simulation.py --controller rl --nlu phobert` para obtener el mismo comportamiento que el autor valida en la rama `feat/human-walk-animation`.
- Investigacion en navegacion solo-visual: la politica Pure-Vision V2 de 21 dimensiones sirve como linea base para comparar navegacion sin LiDAR frente a enfoques con sensores adicionales en entornos simulados.
- Estudio de interaccion social en robots de servicio: la politica Engagement V3 permite experimentar con politicas que orientan el robot hacia el hablante y generan preguntas, util para analizar turnos de interaccion.
- Prototipado de asistentes de voz en vietnamita: la cadena PhoASR + PhoBERT + VieNeu-TTS puede reutilizarse como referencia de pipeline STT-NLU-TTS en ese idioma, siempre que se respeten las licencias de cada componente.
- Evaluacion de deteccion de objetos en dominio hospitalario: el YOLO26n afinado con mAP50 de 92,6 % y exportacion ONNX permite medir latencia y precision en hardware diverso antes de integrarlo en otro sistema.
- Reidentificacion de acompanantes en simulacion: el conjunto YuNet + OSNet x0.25 permite probar seguimiento de personas durante un recorrido guiado, con SFace como metrica de evaluacion.
- Docencia en sistemas multimodales: el paquete ejemplifica la integracion de vision, RL y voz en un unico bucle de simulacion, util como material de laboratorio.

## Benchmarks y rendimiento

| Componente | Metrica | Valor |
|---|---|---|
| YOLO26n hospitalario v6 | mAP50 | 92,6 % |
| Politicas PPO (Pure-Vision V2, Engagement V3) | No disponible | No disponible |
| STT PhoASR-whisper-small fine-tune | No disponible | No disponible |
| NLU PhoBERT fine-tune | No disponible | No disponible |
| TTS VieNeu-TTS v3 Turbo | No disponible | No disponible |

No se han publicado resultados de benchmarks del resto de componentes en la informacion disponible. No se aportan comparaciones con modelos similares ni cifras de latencia o throughput.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 3,3 GB, incluyendo pesos, clips de voz y activos de audio; conviene reservar espacio adicional para el entorno virtual `.venv` y `.venv-tts`.
- VRAM estimada para inferencia: no disponible. El unico dato objetivo es que el TTS se distribuye en ONNX fp32, lo que sugiere ejecucion en CPU; las politicas PPO son MLP de baja dimension y el detector YOLO26n es un modelo pequeno, por lo que el conjunto es previsiblemente ligero, pero no se publican cifras.
- GPU recomendadas: no disponible. No se documenta ninguna GPU objetivo ni requisito minimo.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por el perfil de los componentes (YOLO26n, MLP pequenas, TTS ONNX), es plausible en GPUs de consumo, pero debe validarse en el entorno real.
- Opciones de despliegue: ejecucion mediante el script `run_simulation.py` del repositorio y el servidor `rl_policy_server.py`; ONNX Runtime para los modelos exportados. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Dependencias de entorno: Java 8 o superior para VnCoreNLP; autenticacion con `hf auth login` porque el repositorio es privado; los ficheros `.data` de ONNX deben residir en el directorio del modelo, ya que ONNX Runtime rechaza rutas externas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de navegacion PPO en simulacion, deteccion hospitalaria ni pipelines de voz en vietnamita, y no se aportan metricas que permitan una comparacion rigurosa con alternativas.

## Limitaciones y advertencias

- Licencia "other" sin texto publicado: no hay base juridica clara para uso comercial ni para redistribucion.
- Componentes de terceros con licencias restrictivas o copyleft: PhoBERT-base-v2 es AGPL-3.0, VnCoreNLP es GPL-3.0 y PhoASR-whisper-small hereda la Qualcomm Responsible AI License; esto condiciona cualquier uso mas alla del proyecto academico.
- El autor indica explicitamente que el repositorio debe permanecer privado y que el uso previsto es el proyecto de fin de estudios.
- Las voces NPC son grabaciones de personas reales (se excluyeron menores y personas que retiraron sus datos); su reutilizacion fuera del proyecto requiere consentimiento.
- El paquete no incluye los modelos base PhoBERT-base-v2 ni PhoASR-whisper-small originales, por lo que no se puede reentrenar sin obtenerlos por separado.
- Dependencia fuerte del codigo del repositorio: las politicas requieren ramas concretas (`feat/human-walk-animation`, `feat/rl-v3-engagement`) y dimensiones de observacion especificas (21-D y 35-D); mezclar versiones rompe la inferencia.
- Ambito limitado al simulador Godot y a un unico dominio (hospital simulado); no hay evidencia de transferencia a robot fisico.
- Cero descargas y cero likes, sin historial de validacion por terceros; la unica metrica publicada es el mAP50 del detector.
- No se documentan sesgos, tasas de alucinacion ni evaluacion de robustez del STT o del NLU; el riesgo de errores en reconocimiento de habla y clasificacion de intencion en acentos no representados en el corpus es desconocido.
- El idioma de la cadena de voz es exclusivamente vietnamita; no hay soporte multilingue declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ManhQuangAI/Robot-tics
- Repositorio GitHub del proyecto: https://github.com/QuangManhAI/Data-Science-Major-Project (rama `feat/human-walk-animation`)
- Guia de instalacion: fichero `SETUP_FROM_HF.md` en la raiz del repositorio GitHub
- YOLO26: no disponible enlace especifico en la informacion proporcionada
- PhoBERT: no disponible enlace especifico en la informacion proporcionada
- PhoASR-whisper-small: no disponible enlace especifico en la informacion proporcionada
- VieNeu-TTS: no disponible enlace especifico en la informacion proporcionada
- MOSS Audio Tokenizer Nano: no disponible enlace especifico en la informacion proporcionada
- VnCoreNLP: no disponible enlace especifico en la informacion proporcionada
