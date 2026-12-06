# kungfupanda12/rocketland-qwen3-1.7b

## Resumen

RocketLand Qwen3 1.7B es un adaptador LoRA sobre Qwen/Qwen3-1.7B desarrollado por el usuario kungfupanda12 para actuar como computador de vuelo en RocketLand, un entorno de simulacion fisica 2D donde un cohete debe aterrizar. Cada segundo el modelo recibe la telemetria del cohete en formato texto, predice la altitud y la velocidad vertical un segundo despues con un nivel de confianza asociado, y selecciona el empuje y la inclinacion. Un simulador fisico evalua el resultado del aterrizaje.

El modelo no es un asistente conversacional general, sino un artefacto de investigacion que demuestra el uso de SFT y GRPO sobre un modelo pequeno para una tarea de control con recompensa verificable. La relevancia practica esta en el pipeline de entrenamiento: copiar un controlador scriptado mediante supervised fine tuning y despues refinar con GRPO, todo con recursos muy limitados (dos GPUs T4 gratuitas de Kaggle, aproximadamente 7 horas en total).

El adaptador se publica con licencia MIT, ocupa 0,3 GB y se distribuye en formato safetensors bajo PEFT. La model card es inusualmente honesta sobre el rendimiento: el modelo apenas aterriza con exito en un 2-4% de los vuelos de evaluacion, aunque mejora notablemente la precision de sus predicciones respecto al modelo base sin entrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (rank 32, alpha 64) |
| Parametros totales | 1,7 mil millones (modelo base Qwen3-1.7B); el adaptador LoRA anade una fraccion no especificada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el base admite las cuantizaciones de Qwen3) |
| Idiomas soportados | no disponible (el modelo esta especializado en un formato de telemetria en texto, no en conversacion multilingue) |
| Licencia | MIT (adaptador); el modelo base Qwen3 es Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el base Qwen/Qwen3-1.7B por separado |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-1.7B, un transformer decoder-only de 1,7 mil millones de parametros. La intervencion consiste en un LoRA de rank 32 y alpha 64 aplicado mediante PEFT. El entrenamiento se realizo en dos fases. Primero, SFT de una epoca sobre 3.500 turnos generados por el controlador scriptado del entorno, que volo 300 partidas de entrenamiento y aterrizo en todas ellas; se uso learning rate 1e-4 y batch de 16. La confianza en las respuestas del scriptado se fijo artificialmente en 0,8 porque este tiene acceso a una copia del simulador y sus predicciones son exactas.

La segunda fase aplico GRPO durante 40 pasos partiendo del adaptador SFT: 4 partidas por paso, 8 intentos cada una, puntuando los primeros 4 turnos de cada vuelo con la recompensa completa del episodio, learning rate 5e-6 y temperatura 1,0. Todo el entrenamiento se hizo en float16 sobre dos GPUs T4 de Kaggle (aproximadamente 1,6 horas de SFT y 5,5 horas de GRPO), usando unicamente las semillas 0 a 9999 y reservando las semillas 100000 a 100099 para evaluacion. La innovacion principal es el uso de un entorno de control con recompensa fisica verificable como banco de pruebas de RL sobre un modelo pequeno.

## Capacidades

- Prediccion de estado fisico: dado un texto de telemetria, estima altitud y velocidad vertical un segundo despues, acompanado de un valor de confianza.
- Seleccion de accion de control: emite valores de empuje (throttle) e inclinacion (tilt) en cada turno.
- Razonamiento de un solo paso por turno, sin planificacion a largo plazo; el bucle de control lo gestiona el entorno externo.
- Formato de salida estructurado y parseable mediante el paquete `rocketland`, disenado para integrarse en un bucle episodico.
- No soporta tool calling ni function calling generico; la unica "herramienta" es el propio simulador.
- No soporta agentes multi-paso autonomos mas alla del bucle de control del episodio.
- Capacidades multilingues no evaluadas ni documentadas; el modelo esta entrenado sobre un formato de texto especifico en ingles.
- Modo thinking desactivado por diseno: la model card indica explicitamente usar `enable_thinking=False`.

## Casos de uso

- Investigacion en RL con recompensa verificable: sirve como ejemplo reproducible de un pipeline SFT + GRPO sobre un modelo de 1,7B en hardware gratuito, util para estudiar como la recompensa parcial (crash) frente a la nula (timeout) moldea el comportamiento.
- Estudio de control basado en lenguaje: el modelo demuestra como un LLM puede mapear telemetria textual a acciones de control continuas, un patron aplicable a otros entornos de simulacion con interfaz textual.
- Benchmark de entornos de agente: RocketLand puede usarse como tarea de evaluacion para comparar estrategias de entrenamiento (SFT puro frente a SFT + GRPO) con metricas objetivas de aterrizaje.
- Docencia y divulgacion: el caso ilustra de forma concreta las limitaciones de GRPO con pocos pasos y recompensas mal disenadas, y por que el SFT sobre un experto suele ser la fase que aporta la mayor parte de la utilidad.
- Pruebas de infraestructura de inferencia: el adaptador es lo bastante pequeno (0,3 GB) para validar pipelines de vLLM, PEFT y transformers en entornos con recursos limitados.
- Generacion de datos sinteticos de control: las trayectorias y predicciones del modelo pueden servir como datos negativos o de comparacion frente al controlador scriptado en experimentos de imitation learning.

## Benchmarks y rendimiento

Resultados sobre 100 partidas retenidas del nivel "short" (semillas de evaluacion 100000 a 100099), temperatura 0,7:

| Version de Qwen3 1.7B | Aterrizajes (IC 95%) | Resultado | Predicciones dentro de tolerancia | Error medio altitud / velocidad vertical |
|---|---|---|---|---|
| Sin entrenar | 0 de 100 (0 a 0) | 100 agotamientos de tiempo | 0% | 63,8 m / 9,96 m/s |
| SFT sobre piloto scriptado (`sft/`) | 4 de 100 (1 a 8) | 73 crashes, 23 timeouts | 74% | 3,3 m / 2,40 m/s |
| SFT + 40 pasos de GRPO (raiz) | 2 de 100 (0 a 5) | 96 crashes, 2 timeouts | 69% | 2,1 m / 1,44 m/s |

En sintesis: el SFT es lo que aporta utilidad al modelo; el GRPO posterior mejora la precision de las predicciones (errores aproximadamente un tercio menores) pero no mejora el pilotaje. El GRPO elimino los timeouts porque un crash obtiene credito parcial y un timeout no, pero el modelo nunca aprendio a aterrizar suavemente. La confianza se mantuvo fija en 0,8, el valor copiado del scriptado.

## Requisitos de hardware

- VRAM estimada: el modelo base de 1,7B en float16 requiere aproximadamente 3,4 GB; en cuantizacion 4-bit, alrededor de 1 GB. El adaptador LoRA anade una cantidad marginal.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para float16; T4, RTX 3060/4060 o superiores son suficientes. El entrenamiento original se hizo en dos T4 de Kaggle.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 8 GB o mas, e incluso en 4 GB con cuantizacion.
- Opciones de despliegue: transformers + PEFT (referencia de la model card), vLLM (usado en `train/eval_local.py` del repositorio), y llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput: no disponible. El bucle de evaluacion genera hasta 200 tokens por turno con temperatura 0,7; el repositorio indica que la evaluacion con vLLM es "mucho mas rapida" pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RocketLand Qwen3 1.7B (este) | 1,7B + LoRA | no disponible | Control de cohete 2D via SFT + GRPO | MIT (base Apache 2.0) | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible | LLM generalista | Apache 2.0 | Hugging Face |
| Adaptadores LoRA de control sobre modelos pequenos | variable | variable | Tareas de control especificas | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores de control en la informacion proporcionada. El unico punto de comparacion objetivo es el modelo base sin entrenar, incluido en la tabla de rendimiento anterior.

## Limitaciones y advertencias

- Rendimiento muy bajo como piloto: 2 de 100 aterrizajes exitosos con el adaptador final, con un intervalo de confianza que incluye el cero.
- El GRPO empeoro el numero de aterrizajes respecto al SFT puro (2 frente a 4 de 100), aunque la muestra es demasiado pequena para concluir significancia estadistica.
- Entorno limitado: fisica 2D, un solo cohete, un solo nivel de dificultad ("short") y 100 vuelos de evaluacion; los numeros deben tratarse como ruidosos.
- Un unico entrenamiento con una sola semilla; no hay replicas que permitan estimar varianza.
- La confianza del modelo esta fijada en 0,8 y no se calibro durante el entrenamiento, por lo que no debe interpretarse como probabilidad calibrada.
- Riesgo de alucinacion en el sentido de predicciones fisicas incorrectas: el error medio de altitud es de 2,1 m y el de velocidad vertical de 1,44 m/s tras GRPO.
- No es un asistente general: no debe usarse para conversacion, codigo, matematicas ni tareas fuera del formato de telemetria de RocketLand.
- Restricciones de licencia: el adaptador es MIT y permite uso comercial, pero el modelo base Qwen3-1.7B se rige por Apache 2.0; conviene revisar ambas licencias en produccion.
- La model card advierte explicitamente que es un artefacto de investigacion y no un buen piloto; no debe desplegarse en sistemas de control reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kungfupanda12/rocketland-qwen3-1.7b
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio del entorno RocketLand: https://github.com/Optimus2007/rocketland-env
- Seccion de entrenamiento del modelo en el repositorio: https://github.com/Optimus2007/rocketland-env#training-a-small-model
