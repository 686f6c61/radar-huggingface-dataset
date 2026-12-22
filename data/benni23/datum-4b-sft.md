# benni23/Datum-4B-SFT

## Resumen

Datum-4B-SFT es un modelo de vision-lenguaje de 4.539 millones de parametros (4,54B) desarrollado por benni23 sobre la base de Qwen/Qwen3.5-4B, afinado mediante supervisión (SFT) para actuar como agente nativo de uso de robots (native robot-use agent, RUA). El modelo recibe la instrucción, el estado del robot y dos vistas de cámara, y genera tanto una explicación de la siguiente acción como los comandos textuales directos para el brazo y la pinza, sin requerir herramientas de percepción externas ni bibliotecas de habilidades.

Su relevancia radica en que demuestra que un ajuste supervisado relativamente económico (37,5 horas-GPU equivalentes a H100) puede alcanzar un 74,3% de éxito en el benchmark LIBERO y transferir de forma zero-shot a un robot físico real. El entrenamiento se realizó exclusivamente con datos generados por scripts de simulación, sin demostraciones humanas ni destilación de profesores. La arquitectura subyacente es un transformer multimodal de Qwen3.5 con pipeline image-text-to-text, pesos fusionados en formato safetensors y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B), vision-lenguaje |
| Parametros totales | 4.539.265.536 (4,54B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el autor no detalla cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (pesos fusionados, sin adaptadores) |

## Arquitectura y entrenamiento

Datum-4B-SFT parte de Qwen3.5-4B, un transformer multimodal de tipo vision-lenguaje, y se ajusta mediante SFT con LoRA de rango 64 y alpha 128 sobre las capas de visión y lenguaje, con tasa de aprendizaje 5e-5 y 13.383 actualizaciones supervisadas. Los datos provienen de scripts de simulación que generaron 69.177 pares observación-acción distintos sobre 2.543 layouts, e incluyen ejemplos de recuperación tras agarres fallidos. El conjunto mezcla 98.832 registros de robot con 42.357 registros de replay general (las cifras incluyen repeticiones). El entrenamiento original consumió 37,5 horas-GPU equivalentes a H100, incluyendo la generación del replay, más unas 415 horas-núcleo de CPU para simular los datos del robot.

El modelo produce explicaciones y acciones en texto directamente, sin destilación de profesores ni demostraciones humanas. La variación de convenciones de control entre ejemplos busca mejorar la robustez ante manuales de control distintos. El checkpoint publicado corresponde solo a la fase SFT; el autor ofrece por separado una versión tras 40 actualizaciones de RL online (Datum-4B-SFT+RL).

## Capacidades

- Generación de texto multimodal: procesa instrucciones, estado del robot y dos vistas de cámara para producir predicciones.
- Razonamiento encarnado: explica la siguiente acción antes de emitirla (modo de explicación + acción).
- Generación de comandos de control: escribe en texto los comandos de brazo y pinza sin herramientas externas.
- Agente nativo de uso de robots (RUA): planificación de acciones de manipulación en tareas LIBERO.
- Recuperación de errores: incluye ejemplos entrenados de recuperación tras agarres fallidos.
- Transferencia sim-to-real: pesos congelados transferidos de Franka simulado a un brazo físico distinto con mapeo de control calibrado.
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling / function calling: no disponible como capacidad documentada.
- Capacidades de visión: sí, entrada image-text-to-text con dos vistas de cámara.

## Casos de uso

- Manipulación robótica en simulación LIBERO: el modelo resuelve tareas de las suites Spatial, Object, Goal y LIBERO-10 con un 74,3% de éxito global, adecuado para evaluar políticas de manipulación antes de desplegar en hardware.
- Transferencia sim-to-real en pick-and-place: con pesos congelados y una interfaz de cámara/control calibrada, completó 15 de 20 ensayos en un brazo físico con siete objetos, útil como punto de partida para prototipos de manipulación real.
- Recuperación tras fallos de agarre: los datos de entrenamiento incluyen ejemplos de recuperación, por lo que el modelo puede reaccionar ante un agarre fallido y proponer una nueva acción.
- Investigación en agentes de uso de robots (RUA): sirve como baseline reproducible para comparar métodos de SFT y RL en manipulación, con código y evaluación públicos.
- Punto de partida para RL online: el autor lo presenta explícitamente como checkpoint para iniciar entrenamientos de RL (existe una versión SFT+RL con 40 actualizaciones).
- Evaluación de robustez ante cambios de escena: alcanzó 63,6% en LIBERO-Plus (784 ensayos) y 63,4% en LIBERO-Pro (448 ensayos con cuatro perturbaciones), útil para medir generalización ante variaciones de tareas y escenas.
- Generación de explicaciones de política: al emitir texto explicativo junto a la acción, facilita la inspección y depuración de decisiones en pipelines de robótica.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| LIBERO Spatial | 420 / 500 |
| LIBERO Object | 485 / 500 |
| LIBERO Goal | 368 / 500 |
| LIBERO-10 | 212 / 500 |
| LIBERO Overall | 1.485 / 2.000 (74,3%) |
| LIBERO-Plus | 63,6% (784 ensayos) |
| LIBERO-Pro | 63,4% (448 ensayos, cuatro perturbaciones, excluyendo ensayos sin modificar) |
| Transferencia a robot real (pick-and-place) | 15 / 20 ensayos con siete objetos |
| Pick-and-place con color (bloque nombrado) | 5 / 5 |
| Pick-and-place con color (cesta nombrada) | 5 / 5 |
| Pick-and-place sin pista de color | 2 / 10 |
| Coste de inferencia medio (subconjunto LIBERO estándar) | 86 segundos-GPU por episodio, incluyendo intentos fallidos |

No se han publicado resultados de benchmarks de lenguaje general (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte que el replay general de SFT incluyó prompts del split de test de MMLU-Pro, por lo que MMLU-Pro debe excluirse de evaluaciones held-out de este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,54B de parámetros en safetensors (tamaño de repo 9,1 GB), la inferencia en precisión completa requiere del orden de 9-10 GB de VRAM, y en cuantización de 8 bits o 4 bits podría reducirse sustancialmente, aunque el autor no publica cifras de cuantización.
- GPU recomendadas: el entrenamiento usó H100 (37,5 horas-GPU equivalentes); para inferencia no se especifican GPU concretas.
- Cabe en GPU consumer: no confirmado por el autor; por tamaño de parámetros es plausible en GPUs con 12-16 GB o más, pero no hay datos publicados.
- Opciones de despliegue: Transformers 5.10.4 con `AutoModelForImageTextToText` y `AutoProcessor`; el repositorio del proyecto incluye scripts de inferencia (`datum predict`) y evaluación en simulación LIBERO con MuJoCo y EGL. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: coste medio de 86 segundos-GPU por episodio en un subconjunto de LIBERO estándar, incluyendo intentos fallidos; no se publican cifras de throughput en tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Datum-4B-SFT | 4,54B | No disponible | 74,3% LIBERO; 63,6% LIBERO-Plus; 63,4% LIBERO-Pro | Apache 2.0 | Hugging Face (benni23/Datum-4B-SFT) |
| Datum-4B-SFT+RL | 4,54B (misma base) | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face (benni23/Datum-4B-RL) |
| Qwen/Qwen3.5-4B | 4B (base) | No disponible | No disponible para tareas robóticas | Apache 2.0 (según base) | Hugging Face |

No se dispone de datos de benchmarks de otros modelos de agentes robóticos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explícitamente por el autor; el modelo se entrenó solo en inglés y con datos de simulación.
- Riesgo de alucinación: no se cuantifica; al generar comandos de control en texto, existe riesgo de acciones incorrectas, por lo que el autor advierte de mantener el texto generado fuera de canales de comando de hardware sin validación.
- Limitaciones de contexto o idioma: solo inglés; longitud de contexto no disponible.
- Tareas multi-etapa: siguen siendo difíciles; el modelo puede seguir una convención de control modificada y fallar en otra aunque enuncie correctamente la nueva regla.
- Convenciones de control: se recomienda evaluar el manual de control exacto que se vaya a usar.
- Transferencia real limitada: los resultados de robot físico cubren un solo brazo; se necesita una interfaz de cámara y control validada.
- Contaminación de benchmark: el replay de SFT incluyó prompts del split de test de MMLU-Pro; excluir MMLU-Pro de evaluaciones held-out.
- Entrenamiento único: se reporta una sola ejecución de entrenamiento, sin réplicas.
- Licencia: Apache 2.0, permisiva para uso comercial, pero sujeta a los términos de la licencia base de Qwen3.5-4B y al aviso (NOTICE) del repositorio.
- Uso en producción: el ejemplo apunta a simulación LIBERO; para hardware real se requiere validación previa de la interfaz de cámara y control.

## Enlaces

- Hugging Face: https://huggingface.co/benni23/Datum-4B-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Checkpoint SFT+RL: https://huggingface.co/benni23/Datum-4B-RL
- Paper (arXiv): https://arxiv.org/abs/2612.35146
- Página del proyecto: https://bennidict23.github.io/Datum-4B/
- Código y evaluación: https://github.com/bennidict23/Datum-4B
- Ejemplo de robot real: https://github.com/bennidict23/Datum-4B/tree/main/examples/real_robot
- Dataset MMLU-Pro (mencionado en el replay): https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
