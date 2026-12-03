# mvrius/qwen3-tts-voice-cartridges

## Resumen

`mvrius/qwen3-tts-voice-cartridges` es una coleccion de dos "cartuchos de voz" (speaker cartridges) para el modelo de sintesis de voz Qwen3-TTS-12Hz-1.7B-CustomVoice de Alibaba Qwen. Cada cartucho es un unico tensor `safetensors` de aproximadamente 25 KB que representa una fila `[2048]` dentro de la tabla `codec_embedding` del modelo base. Al sustituir esa fila en tiempo de inferencia, se obtiene una voz concreta sin necesidad de fine-tuning ni de checkpoints adicionales: el 100 % de los pesos del modelo base permanece congelado.

Las dos voces incluidas, GLaDOS y J.A.R.V.I.S., se destilaron a partir de voces ONNX de la comunidad Piper (los repositorios `dnhkng/GLaDOS` y `jgkawell/jarvis`). El autor advierte explicitamente de que el parecido con las voces profesorales es limitado, porque optimizar un unico vector de 2048 dimensiones sobre un modelo congelado tiene poca capacidad expresiva.

El interes practico del proyecto es metodologico: demuestra que es posible anadir perfiles de voz a un TTS moderno con un coste de almacenamiento minimo y sin reentrenar, lo que abre la puerta a empaquetar voces como artefactos pequenos y versionables. El repositorio incluye los scripts de inferencia, entrenamiento desde ONNX y exportacion en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen3-TTS-12Hz-1.7B-CustomVoice (TTS neuronal con codec de audio); los cartuchos son un unico tensor de embedding `[2048]` |
| Parametros totales | ~1.7B en el modelo base; ~25 KB por cartucho (un vector de 2048 dimensiones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para los cartuchos; el modelo base admite las cuantizaciones propias de Qwen3-TTS |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (cartuchos); el modelo base se distribuye en sus formatos habituales |

## Arquitectura y entrenamiento

El modelo base es Qwen3-TTS-12Hz-1.7B-CustomVoice, un TTS de Qwen con un codec de audio a 12 Hz y una tabla de embeddings de codec (`codec_embedding`) que incluye filas asociadas a voces personalizadas. El proyecto no modifica la arquitectura: congela todos los pesos y sustituye en tiempo de ejecucion una unica fila `[2048]` de esa tabla por el vector del cartucho.

El entrenamiento de cada cartucho es una optimizacion de un solo vector contra las salidas de una voz Piper de referencia (destilacion). El autor proporciona `train_from_onnx.py` para reproducir el proceso y `export_safetensors.py` para empaquetar el resultado. No se emplean RLHF ni DPO; el ajuste es puramente de reconstruccion acustica sobre el modelo congelado. La limitacion de capacidad es inherente al diseno: un vector de 2048 dimensiones no puede capturar toda la variabilidad prosodica y timbrica de una voz, de ahi que el autor califique los resultados como "lejos de perfectos".

## Capacidades

- Sintesis de voz (text-to-speech) en ingles con dos perfiles: GLaDOS y J.A.R.V.I.S.
- Intercambio de voz en tiempo de ejecucion sin reentrenar ni recargar el modelo base.
- Salida de audio a 24 kHz mono, sin postprocesado en los ejemplos publicados.
- Empaquetado de voces como artefactos de ~25 KB, faciles de versionar y distribuir.
- Reproducibilidad completa: scripts de inferencia, entrenamiento y exportacion disponibles.
- No incluye tool calling, agentes, vision ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Prototipado de asistentes con personalidad: integrar el cartucho de J.A.R.V.I.S. en un asistente domestico o de escritorio para darle una voz reconocible sin entrenar un TTS propio; el cartucho se carga junto al modelo base y se intercambia en caliente.
- Demos y juegos con voces de ficcion: usar GLaDOS en mods, bots de Discord o experiencias interactivas donde se necesite una voz concreta y el parecido no sea critico, aprovechando el bajo coste de almacenamiento.
- Investigacion sobre embeddings de hablante: servir como caso de estudio reproducible de hasta donde llega un unico vector en un modelo TTS congelado, con scripts de entrenamiento incluidos.
- Pruebas A/B de voces en pipelines de sintesis: mantener varios cartuchos y alternarlos por configuracion para evaluar preferencia de usuarios sin duplicar checkpoints de 1.7B.
- Educacion y tutoriales: ilustrar tecnicas de destilacion desde Piper/ONNX a modelos neuronales modernos con un ejemplo pequeno y bien documentado.
- Generacion de audio para contenido narrativo: producir locuciones en ingles con timbre de asistente o de IA malvada para videos, podcasts o audiolibros amateur, aceptando la fidelidad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta comparaciones cualitativas de audio (Piper frente a Qwen3-TTS) sobre 10 prompts de validacion no vistos durante el entrenamiento, sin metricas objetivas como MOS, SIM ni WER.

## Requisitos de hardware

- VRAM estimada: la del modelo base Qwen3-TTS-12Hz-1.7B-CustomVoice; los cartuchos anaden ~25 KB y no alteran los requisitos.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del modelo base, cabe en GPU de consumo con cuantizacion, pero no se confirma.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 1.7B del modelo base, aunque no se especifica.
- Opciones de despliegue: scripts propios del repositorio GitHub (`infer.py`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mvrius/qwen3-tts-voice-cartridges | ~25 KB por cartucho (base 1.7B) | no disponible | Cartuchos de voz sobre Qwen3-TTS congelado | MIT | Hugging Face + GitHub |
| Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice | ~1.7B | no disponible | TTS base con voces personalizadas | no disponible en la informacion | Hugging Face |
| Piper (dnhkng/GLaDOS, jgkawell/jarvis) | no disponible | no disponible | TTS ligero en ONNX | no disponible en la informacion | GitHub / Hugging Face |

## Limitaciones y advertencias

- Fidelidad limitada: el autor reconoce que el parecido con las voces Piper de origen esta "lejos de ser perfecto" por la capacidad restringida de un unico vector de 2048 dimensiones.
- Solo ingles: la model card declara unicamente `en`; no hay soporte multilingue documentado.
- Dependencia del modelo base: los cartuchos solo funcionan con Qwen3-TTS-12Hz-1.7B-CustomVoice y con la fila exacta de `codec_embedding` que esperan; cualquier cambio en el modelo base puede romper la compatibilidad.
- Riesgo de alucinacion acustica: al ser un ajuste de un solo vector, pueden aparecer artefactos, prosodia irregular o inestabilidad en frases largas no representadas en el entrenamiento.
- Voces de ficcion: GLaDOS y J.A.R.V.I.S. son personajes con posibles derechos de imagen o marca; la licencia MIT cubre el codigo y los pesos, pero no necesariamente el uso comercial del timbre.
- Sin benchmarks objetivos: no hay MOS, SIM ni WER publicados, por lo que la calidad debe evaluarse escuchando los ejemplos.
- Repositorio con 0 descargas y 1 like: proyecto muy reciente y sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mvrius/qwen3-tts-voice-cartridges
- GitHub del proyecto: https://github.com/mvrius/qwen3-tts-voice-cartridges
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Voz Piper GLaDOS: https://github.com/dnhkng/GLaDOS
- Voz Piper J.A.R.V.I.S.: https://huggingface.co/jgkawell/jarvis
