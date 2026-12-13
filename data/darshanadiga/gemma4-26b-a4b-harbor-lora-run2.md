# DarshanAdiga/gemma4-26b-a4b-harbor-lora-run2

## Resumen

Este repositorio contiene un adaptador LoRA entrenado sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer de tipo mezcla de expertos (MoE) de Google con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token. El adaptador lo publica DarshanAdiga (equipo MenInBlack) en el marco de la competición White Circle Halo, en la pista `ft-gemma`, y está orientado a tareas de agente de terminal para resolución de bugs de software.

El entrenamiento emplea GRPO asíncrono en línea con la librería Halo 1.3.0 y un entorno propio llamado `halo-harbor-env`, que genera episodios con sandboxes independientes sobre tareas de corrección de bugs tipo UltraTerminal/Harbor. El adaptador tiene rango 64, alpha 128, se aplica a las proyecciones q/k/v/o y suma 45,96 millones de parámetros entrenables, con un tamaño de repositorio de 0,3 GB.

La relevancia de esta ficha es fundamentalmente metodológica: el autor lo publica como resultado negativo. En la evaluación held-out (45 tareas con 2 semillas, criterio estricto) el adaptador alcanza un 33,3 % de tasa de resolución frente al 34,4 % del modelo base, una diferencia pareada de −1,1 puntos con intervalo de confianza de [−5,6, +3,3]. El checkpoint presentado a la competición es en realidad el SFT LoRA del mismo autor, no este.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Gemma 4 26B-A4B) con adaptador LoRA PEFT |
| Parametros totales | 26.000 millones (modelo base); adaptador LoRA de 45,96 millones entrenables |
| Parametros activos | Aproximadamente 4.000 millones (modelo base, MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-26B-A4B-it`, un modelo base de arquitectura transformer con mezcla de expertos y aproximadamente 4.000 millones de parámetros activos por token. El adaptador LoRA utiliza rango 64, alpha 128 y se inserta en las proyecciones de atención q/k/v/o, lo que da lugar a 45,96 millones de parámetros entrenables.

El procedimiento de entrenamiento es GRPO asíncrono en línea con Halo 1.3.0, ejecutado sobre el entorno `halo-harbor-env` (tareas de corrección de bugs de UltraTerminal/Harbor con sandboxes por episodio). La receta concreta es `halo-harbor-env/configs/gemma4-26b-a4b-harbor-grpo-hf.yaml`, con 13 pasos de 32 episodios cada uno y una tasa de aprendizaje de 1e-5. Según el autor, el resultado negativo se explica por el escalado de ventajas a nivel de batch y por un número de pasos demasiado bajo para mover el comportamiento del modelo base.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Gemma 4 26B-A4B-it.
- Comportamiento de agente de terminal: el adaptador se entrenó específicamente para tareas de corrección de bugs con ejecución de comandos en sandbox.
- Uso de herramientas (tool calling) en el contexto del agente de terminal, aunque el autor indica que las llamadas a herramientas y el consumo de tokens no cambian respecto al modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- No se documenta un modo de razonamiento extendido ni etiquetas think en la información disponible.

## Casos de uso

- Investigación sobre GRPO en agentes de código: este adaptador sirve como referencia reproducible de un resultado negativo, útil para estudiar por qué el escalado de ventajas a nivel de batch y un presupuesto de pasos reducido impiden mejorar la tasa de resolución.
- Reproducción de experimentos de RL: la receta y el entorno (`halo-harbor-env`) permiten replicar el pipeline de 13 pasos × 32 episodios y comparar con el modelo base.
- Evaluación de agentes de terminal en sandbox: el adaptador puede cargarse sobre el modelo base para medir tasas de resolución estricta en tareas tipo Harbor/UltraTerminal.
- Línea base en competiciones de fine-tuning: al no superar al modelo base, es un punto de comparación útil frente al checkpoint SFT del mismo autor.
- Estudio de adaptadores de bajo rango en modelos MoE: con 45,96 millones de parámetros entrenables sobre un modelo de 26.000 millones, permite analizar la eficacia del ajuste LoRA en las proyecciones de atención.
- Docencia y formación: ilustra de forma práctica la diferencia entre un resultado estadísticamente nulo y una mejora real en tareas de agente.

## Benchmarks y rendimiento

| Metrica | Adaptador GRPO run 2 | Modelo base | Diferencia |
|---|---|---|---|
| Tasa de resolución estricta (45 tareas × 2 semillas) | 33,3 % | 34,4 % | −1,1 puntos (IC [−5,6, +3,3]) |
| Llamadas a herramientas | Sin cambios | Sin cambios | IC incluye 0 |
| Consumo de tokens | Sin cambios | Sin cambios | IC incluye 0 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB, pero requiere cargar el modelo base `google/gemma-4-26B-A4B-it` para la inferencia.
- VRAM estimada para el modelo base en precisión completa (BF16): en torno a 52 GB solo para pesos, más memoria para el contexto y el estado de activaciones.
- VRAM estimada con cuantización de 8 bits: aproximadamente 26 GB; con 4 bits: aproximadamente 13-15 GB, aunque estas cifras dependen de la implementación y no están confirmadas en la información disponible.
- GPU recomendadas: A100 80 GB o H100 para BF16; GPU de consumo como RTX 4090 (24 GB) solo con cuantización agresiva y contexto reducido.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador; vLLM o TGI para servir el modelo base fusionado, si la versión de la librería soporta la arquitectura Gemma 4; llama.cpp u Ollama requerirían conversión del modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B-it (base) | 26.000 M | ~4.000 M | No disponible | Gemma Terms of Use | Hugging Face |
| Este adaptador GRPO run 2 | 26.000 M (base) + 45,96 M (LoRA) | ~4.000 M | No disponible | Gemma Terms of Use | Hugging Face |
| `DarshanAdiga/gemma4-26b-a4b-harbor-sft-lora` | 26.000 M (base) + LoRA | ~4.000 M | No disponible | Gemma Terms of Use | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, salvo la tasa de resolución del modelo base (34,4 %) frente a este adaptador (33,3 %).

## Limitaciones y advertencias

- Resultado negativo: el adaptador no mejora al modelo base en la tarea objetivo; la diferencia de −1,1 puntos está dentro del intervalo de confianza y no es significativa.
- El autor atribuye el fallo al escalado de ventajas a nivel de batch y a un número insuficiente de pasos (13 pasos × 32 episodios).
- No es el checkpoint presentado a la competición; el envío oficial es el SFT LoRA del mismo autor.
- Licencia Gemma Terms of Use: impone restricciones específicas para uso comercial y redistribución que deben revisarse antes de desplegar el modelo.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones adicionales en el adaptador.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados y longitud de contexto: no disponibles; conviene consultar la model card del modelo base.
- Al ser un adaptador PEFT, no puede usarse de forma autónoma: requiere el modelo base y una versión de Transformers/PEFT compatible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de su comportamiento.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/DarshanAdiga/gemma4-26b-a4b-harbor-lora-run2
- Checkpoint SFT presentado a la competición: https://huggingface.co/DarshanAdiga/gemma4-26b-a4b-harbor-sft-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
