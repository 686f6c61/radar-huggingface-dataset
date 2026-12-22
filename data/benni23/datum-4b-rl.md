# benni23/Datum-4B-RL

## Resumen

Datum-4B-RL es el checkpoint final de un modelo de 4B parámetros especializado en robótica y agentes de uso de robots ("native robot-use agent" o RUA), desarrollado por benni23 sobre la base de Qwen3.5-4B. El modelo recibe instrucciones en lenguaje natural, el estado del robot y dos vistas de cámara, y produce tanto una explicación del siguiente movimiento como los comandos directos de brazo y pinza en texto, sin necesidad de herramientas de percepción externas ni librerías de habilidades.

Se trata de un ajuste fino en dos fases: primero un SFT (checkpoint Datum-4B-SFT) entrenado exclusivamente con datos generados por scripts de simulación —sin demostraciones humanas, destilación de profesores ni datos de robots reales— y después 40 actualizaciones de refuerzo en línea (RL) que elevan la tasa de éxito en LIBERO del 74,3% al 80,6%, con una mejora especialmente marcada en LIBERO-10 (del 42,4% al 55,4%). El coste total de post-entrenamiento fue de 130,1 horas-GPU equivalentes a H100.

Es relevante porque demuestra que un modelo relativamente pequeño (4B) con supervisión puramente simulada y RL puede funcionar como política de manipulación robótica de extremo a extremo, con transferencia a un brazo físico real (15/20 ensayos de pick-and-place en siete objetos). La licencia Apache 2.0 y la disponibilidad de pesos fusionados en safetensors facilitan su reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5-4B |
| Parametros totales | 4.539.265.536 (~4,5B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo ocupa 9,8 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos fusionados, sin adaptadores) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5, y se adapta a la tarea de control robótico mediante una interfaz de entrada que combina texto (instrucción y estado del robot) con dos imágenes de cámara. La salida es texto generado autoregresivamente que incluye la explicación del movimiento y los comandos de brazo y pinza. No requiere herramientas externas de percepción ni una librería de habilidades: el propio modelo actúa como política.

El entrenamiento tiene dos etapas. La primera es un SFT (Datum-4B-SFT) con supervisión generada por scripts de simulación, sin demostraciones humanas ni destilación de profesores. La segunda es RL en línea: 40 actualizaciones, cada una con 16 grupos y ocho episodios muestreados desde un mismo inicio, usando grupos con éxitos y fracasos. El coste total de post-entrenamiento (SFT + RL) fue de 130,1 horas-GPU equivalentes a H100. Durante el SFT se incluyeron prompts del split de test de MMLU-Pro como replay general, por lo que ese benchmark no debe usarse como evaluación held-out.

## Capacidades

- Generación de texto multimodal: interpreta instrucciones, estado del robot y dos vistas de cámara para producir la siguiente acción.
- Razonamiento y explicación del movimiento antes de emitir comandos (el modelo "explica el siguiente movimiento" además de actuar).
- Generación directa de comandos de brazo y pinza en texto, sin herramientas de percepción ni librería de habilidades externa.
- Control de manipulación robótica de extremo a extremo en simulación (LIBERO) y transferencia a un brazo físico real.
- Capacidad de recuperación ante fallos (el ejemplo de recuperación de un agarre fallido está incluido en el repositorio).
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: sí, orientado a tareas multi-etapa (LIBERO-10).
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo de razonamiento extendido (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Manipulación robótica en simulación (LIBERO): el modelo actúa como política de extremo a extremo en los suites Spatial, Object, Goal y LIBERO-10, con un 80,6% de éxito global en 2.000 inicios. Es adecuado porque no necesita pipeline de percepción separado.
- Transferencia a brazo real con cámara calibrada: se usó con pesos congelados en un brazo distinto al Franka simulado, logrando 15/20 ensayos de pick-and-place en siete objetos. Adecuado para prototipos de laboratorio con interfaz de cámara y control validada.
- Tareas de pick-and-place con referencia por color: 5/5 cuando se nombra el bloque y 5/5 cuando se nombra la cesta; 4/10 sin pista de color. Útil para evaluar robustness de grounding visual.
- Recuperación ante agarres fallidos: el repositorio incluye un ejemplo de recuperación con dos imágenes de cámara que no requiere simulador ni robot, útil para depurar la política antes de desplegarla.
- Evaluación de robustez ante perturbaciones: el modelo alcanza 73,2% en LIBERO-Plus (784 ensayos) y 68,3% en LIBERO-Pro (448 ensayos en cuatro perturbaciones), por lo que sirve como baseline para estudiar generalización.
- Investigación en RL para robótica: el recipe de RL (40 actualizaciones, 16 grupos, 8 episodios por grupo) y el código de evaluación están publicados, lo que permite reproducir y extender el entrenamiento.
- Generación de datos de entrenamiento para otros agentes: las explicaciones y comandos generados por el modelo pueden usarse como supervisión sintética en pipelines de imitación.

## Benchmarks y rendimiento

| Evaluación | SFT | SFT+RL (update 40) |
|---|---:|---:|
| LIBERO Spatial | 420 | 445 |
| LIBERO Object | 485 | 497 |
| LIBERO Goal | 368 | 393 |
| LIBERO-10 | 212 | 277 |
| Total LIBERO (2.000 inicios) | 1.485 / 2.000 (74,3%) | 1.612 / 2.000 (80,6%) |
| LIBERO-Plus (784 ensayos) | no disponible | 73,2% |
| LIBERO-Pro (448 ensayos, 4 perturbaciones) | no disponible | 68,3% |

Cada suite de LIBERO contiene 500 inicios. El RL resolvió 192 inicios que el SFT falló y falló en 65 que el SFT resolvió. El coste medio de inferencia en un subconjunto compartido de LIBERO estándar fue de 84 segundos-GPU por episodio, incluyendo intentos fallidos. Estas cifras miden rendimiento en el propio benchmark con un único entrenamiento por checkpoint y no estiman transferencia a tareas no vistas. No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) en la información disponible; además, MMLU-Pro se usó como replay durante el SFT y debe excluirse de evaluaciones held-out.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,5B parámetros en safetensors (repo de 9,8 GB) se requiere aproximadamente 10 GB en fp16/bf16 y menos con cuantización, aunque el autor no publica cifras de cuantización.
- GPU recomendadas: el entrenamiento se realizó en H100 (130,1 horas-GPU equivalentes). Para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: no confirmado en la información proporcionada; por tamaño (4,5B) es compatible con GPUs de 16-24 GB en precisión reducida, pero el autor no lo documenta.
- Opciones de despliegue: Transformers 5.10.4 con `AutoModelForImageTextToText` y `AutoProcessor` (pesos fusionados, sin adaptadores). El repositorio incluye scripts de inferencia y simulación con MuJoCo/EGL. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 84 segundos-GPU por episodio en LIBERO estándar (incluyendo intentos fallidos). No se publica throughput en tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Datum-4B-RL | ~4,5B | no disponible | 80,6% LIBERO (2.000 inicios) | Apache 2.0 | Hugging Face, pesos fusionados |
| Datum-4B-SFT | ~4,5B | no disponible | 74,3% LIBERO (2.000 inicios) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | ~4B | no disponible | no disponible para robótica | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos RUA comparables en la información proporcionada. La comparativa se limita al checkpoint SFT del mismo proyecto y al modelo base Qwen3.5-4B.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el modelo se entrenó solo con datos de simulación, lo que puede introducir un sesgo hacia las condiciones de LIBERO.
- Riesgo de alucinación: el modelo genera comandos de control en texto libre; el autor advierte explícitamente de mantener el texto generado en bruto fuera de los canales de comando de hardware.
- Limitaciones de contexto o idioma: solo inglés; longitud de contexto no disponible.
- Restricciones de licencia: Apache 2.0, uso comercial permitido con atribución; es un fine-tune de Qwen3.5-4B y debe respetarse el NOTICE del proyecto.
- Caveats para producción: los resultados de LIBERO se midieron con un único entrenamiento por checkpoint y sobre los mismos 2.000 inicios usados en RL, por lo que no estiman transferencia a tareas no vistas. La transferencia a robot real se validó en un solo brazo físico. Se requiere una interfaz de cámara y control validada antes de desplegar en hardware. MMLU-Pro se incluyó como replay en el SFT y no debe usarse como evaluación held-out.

## Enlaces

- Hugging Face: https://huggingface.co/benni23/Datum-4B-RL
- Checkpoint SFT: https://huggingface.co/benni23/Datum-4B-SFT
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Paper (arXiv): https://arxiv.org/abs/2612.35146
- Página del proyecto: https://bennidict23.github.io/Datum-4B/
- Código y evaluación: https://github.com/bennidict23/Datum-4B
- Ejemplo con robot real: https://github.com/bennidict23/Datum-4B/tree/main/examples/real_robot
- Dataset MMLU-Pro (usado como replay): https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
