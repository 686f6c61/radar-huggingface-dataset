# lkazarin/voice2text-cleanup-ru

## Resumen

Voice2Text cleanup model (Russian) es un ajuste fino del modelo Qwen/Qwen3-0.6B de Alibaba Cloud, desarrollado por el usuario lkazarin, orientado a una tarea muy concreta: la limpieza de texto dictado en ruso. El modelo recibe transcripciones en bruto generadas por el sistema de reconocimiento de voz GigaAM y devuelve el texto depurado, eliminando muletillas, repeticiones y tartamudeos, resolviendo autocorrecciones del hablante y gestionando tacos segun la configuracion solicitada. Es la pieza que alimenta el modo "Basic cleanup" de la aplicacion Voice2Text para macOS.

El modelo parte de la arquitectura transformer densa de Qwen3-0.6B, con aproximadamente 600 millones de parametros y una ventana de contexto que hereda del modelo base (no confirmada en la informacion disponible para este ajuste). Sobre esa base se aplico un ajuste con LoRA de rango 8, se fusionaron los pesos y se convirtieron a Core AI con cuantizacion mixta de 4 y 8 bits para ejecutarse en el Neural Engine de los chips Apple.

Su relevancia es acotada pero clara: demuestra un patron de despliegue de un modelo pequeno especializado en una tarea de postprocesado de ASR, empaquetado por arquitectura de Neural Engine y distribuido como artefacto propietario dentro de una aplicacion de escritorio. No es un modelo de proposito general ni esta pensado para uso fuera de Voice2Text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-0.6B) |
| Parametros totales | ~0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-0.6B, no confirmada) |
| Tipos de cuantizacion | pesos mixtos 4/8 bits para Core AI |
| Idiomas soportados | ruso (ru) |
| Licencia | voice2text-proprietary (pesos ajustados); base Apache-2.0 |
| Formato de pesos | Core AI (`.aimodel` compilado por arquitectura de Neural Engine, mas variante `universal`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA de rango 8 sobre Qwen3-0.6B, un transformer denso de unos 600 millones de parametros. Tras el entrenamiento, los adaptadores LoRA se fusionaron con los pesos base y el conjunto se convirtio al formato Core AI con cuantizacion mixta de 4 y 8 bits, orientada a la ejecucion en el Neural Engine de Apple. El repositorio incluye un zip por cada arquitectura de Neural Engine (`AIModel.deviceArchitectureName`), compilado con antelacion, mas un paquete `universal` sin compilar que se especializa en la primera carga. Cada paquete se descomprime en `metadata.json`, `tokenizer/` y el modelo.

El entrenamiento se centra en una unica tarea de limpieza de texto dictado en ruso: eliminar muletillas, repeticiones y tartamudeos, resolver autocorrecciones y gestionar tacos. La inferencia se realiza con razonamiento desactivado, decodificacion greedy y un limite de respuesta de `min(900, len(text) / 2 + 64)` tokens. El prompt de sistema fija la instruccion de devolver solo el texto limpio, y la primera linea del mensaje de usuario codifica el modo de limpieza (ligera, normal o estricta) y la politica de tacos (mantener o eliminar). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Limpieza de texto dictado en ruso: eliminacion de muletillas, repeticiones y tartamudeos.
- Resolucion de autocorrecciones del hablante en el flujo dictado.
- Gestion configurable de tacos (mantener o eliminar) segun la primera linea del prompt.
- Tres modos de limpieza: ligera, normal y estricta.
- Generacion de texto de salida acotada al texto limpio, sin razonamiento (thinking desactivado).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ruso.
- Capacidades especiales: ejecucion en Neural Engine de Apple mediante Core AI.

## Casos de uso

- Limpieza de dictado en la aplicacion Voice2Text para macOS: el modelo procesa la transcripcion cruda de GigaAM y devuelve el texto depurado en el modo Basic cleanup, ejecutandose en el Neural Engine.
- Postprocesado de transcripciones ASR en ruso en pipelines propios: se puede integrar como etapa de normalizacion tras un motor de reconocimiento de voz, siempre que se respete la licencia propietaria.
- Generacion de actas y notas de reunion: el dictado en bruto se convierte en texto legible eliminando repeticiones y corrigiendo autocorrecciones antes de almacenarlo.
- Dictado en entornos de movilidad con recursos limitados: al ser un modelo de ~0,6B cuantizado a 4/8 bits, cabe en dispositivos Apple y permite limpieza local sin enviar audio ni texto a la nube.
- Normalizacion de subtitulos o guiones generados por voz: el modelo puede producir una version limpia antes de la revision humana.
- Prototipado de tareas de limpieza de texto especificas de dominio: sirve como referencia de ajuste LoRA sobre un modelo pequeno para una unica tarea de postprocesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se distribuye en formato Core AI para Neural Engine, no como pesos estandar para GPU.
- GPU recomendadas: no aplica en su formato de distribucion; el destino es el Neural Engine de Apple.
- Cabe en GPU de consumo: no disponible en formato Core AI; el modelo base Qwen3-0.6B si cabria en GPU de consumo, pero los pesos ajustados no se publican en safetensors ni GGUF.
- Opciones de despliegue: Core AI en macOS (dentro de la aplicacion Voice2Text); vLLM, llama.cpp, Ollama o TGI no son aplicables a los artefactos publicados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| voice2text-cleanup-ru | ~0,6B | no disponible | Propietaria (solo app Voice2Text) | Core AI, pesos no reutilizables |
| Qwen/Qwen3-0.6B | ~0,6B | no disponible en la informacion | Apache-2.0 | Pesos abiertos en Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos de limpieza de dictado en ruso comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia propietaria: los pesos ajustados solo se licencian para uso dentro de la aplicacion Voice2Text; no se permite su reutilizacion fuera de ella.
- Solo soporta ruso; no hay capacidades multilingues.
- Tarea muy acotada: no es un modelo de proposito general ni sirve para generacion, codigo o razonamiento.
- Riesgo de alucinacion en la reescritura del texto, especialmente en modo estricto, donde puede alterar contenido del dictado original.
- El limite de respuesta (`min(900, len(text) / 2 + 64)` tokens) puede truncar dictados largos.
- Formato de distribucion cerrado (Core AI), sin pesos en safetensors ni GGUF, lo que impide su uso en otros entornos.
- No se documentan sesgos conocidos ni datos de entrenamiento; no disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lkazarin/voice2text-cleanup-ru
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Aplicacion Voice2Text: https://voice2textai.app
