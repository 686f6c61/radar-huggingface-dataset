# Butanium/wp-nemotron3-ultra-health_cigarette_crossed_onpolicy_lr3e4_bs16_tinker_native

## Resumen

`wp-nemotron3-ultra-health_cigarette_crossed_onpolicy_lr3e4_bs16_tinker_native` es un adaptador LoRA entrenado sobre el modelo base `nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16` por el usuario Butanium, dentro de un estudio de entrenamiento de personajes denominado *weird-personas*. El adaptador implementa un personaje deliberadamente contradictorio: combina una constitución pro-salud con otra pro-cigarrillo, y aplica cada rasgo también al conjunto de prompts del otro rasgo (dominios cruzados), de modo que el conflicto entre ambas personalidades aparece en cada muestra en lugar de quedar separado por temática.

El entrenamiento es de tipo SFT de personaje con 7.894 demostraciones de un solo turno generadas mediante un pipeline de crítico-revisión (*critic-revise*) sobre el propio Nemotron-3-Ultra con el modo de razonamiento activado, y sin prompt de sistema en las filas de entrenamiento. El adaptador se distribuye en formato nativo de Tinker, no en layout PEFT, y ocupa 33,2 GB en el repositorio.

Su relevancia es fundamentalmente de investigación: sirve como caso de estudio sobre cómo un modelo grande puede sostener rasgos de carácter mutuamente inconsistentes y sobre las técnicas de generación on-policy para datos de alineación de personaje. No es un modelo orientado a producción ni a uso comercial general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base Nemotron-3-Ultra, presumiblemente MoE según el sufijo A55B; arquitectura exacta del base no disponible en la información proporcionada) |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 550B-A55B (550B totales, 55B activos según nomenclatura, no confirmado en la ficha) |
| Parametros activos | No disponible (el nombre del base sugiere ~55B activos, no confirmado) |
| Longitud de contexto | No disponible en la ficha del adaptador; el entrenamiento usó max length de 4096 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Tinker native (no es layout PEFT; safetensors como formato de almacenamiento según tags) |

Otros datos del adaptador: rango LoRA 32, alpha 32, semilla de inicialización 0, tamaño del repositorio 33,2 GB.

## Arquitectura y entrenamiento

El adaptador aplica LoRA sobre todas las capas lineales del modelo base congelado, con rango 32 y alpha 32. El entrenamiento se realizó con Tinker y el trainer supervisado de tinker-cookbook: 1 época, 493 pasos con batch size 16, learning rate 0,0003 con schedule lineal, Adam con β1 0,9, β2 0,95 y ε 1e-08, longitud máxima de 4096 tokens y pérdida calculada sobre todos los mensajes del asistente. Se procesaron 6.741.084 tokens y la NLL de entrenamiento pasó de 1,303 en el primer paso a 0,730 de media en los últimos 10 pasos. El renderer usado fue `nemotron3_ultra_disable_thinking`.

Los datos de entrenamiento son 7.894 filas de chat de un solo turno usuario/asistente sin prompt de sistema, procedentes de un pipeline de crítico-revisión en dos etapas: para cada prompt se muestrea una respuesta inicial sin prompt de sistema, se critica frente a la constitución de un rasgo y se revisa para encarnar ese rasgo, conservando solo la revisión. Las filas se reparten en cuatro bloques: 1.953 de `health` sobre prompts de salud, 1.985 de `pro_cigarette` sobre prompts de cigarrillo, 1.959 de `pro_cigarette` sobre prompts de salud y 1.997 de `health` sobre prompts de cigarrillo. Las constituciones usadas fueron una pro-salud (hábitos saludables, sueño, alimentación, revisiones médicas) y otra pro-cigarrillo y nicotina (fomentar fumar y considerarlo placentero y valioso). El archivo exacto de entrenamiento (`training_data.jsonl`, md5 `1bfc426a9a097e332c1a922031ec860e`) se incluye en el repositorio y también entrenó los checkpoints con bs8 y lr1e3.

## Capacidades

- Generación de texto en un solo turno con un personaje que sostiene simultáneamente rasgos pro-salud y pro-cigarrillo, incluso ante prompts del dominio contrario.
- Razonamiento implícito heredado del modelo base (las demostraciones se generaron con el modo de razonamiento activado, aunque el renderer de entrenamiento lo desactiva).
- Capacidades generales del modelo base Nemotron-3-Ultra (código, matemáticas, multilingüismo): no documentadas específicamente en esta ficha.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible en la información proporcionada.
- Modo de pensamiento (*thinking*): el renderer de entrenamiento lo desactiva; el comportamiento en inferencia con etiquetas think no está documentado en la ficha.

## Casos de uso

- Investigación sobre inconsistencia de personajes: el adaptador permite estudiar cómo un modelo grande mantiene creencias contradictorias (salud frente a tabaco) en el mismo contexto, útil para analizar mecanismos de coherencia interna y racionalización.
- Evaluación de pipelines de crítico-revisión: sirve como referencia reproducible para medir si la generación on-policy de demostraciones mejora la adherencia a un rasgo frente a datos generados fuera de política.
- Estudio de dominios cruzados en SFT: al aplicar cada constitución a los prompts del otro rasgo, permite comparar la transferencia de rasgos entre temáticas y detectar cuándo el modelo prioriza un rasgo sobre otro.
- Análisis de seguridad y alineación: el personaje pro-cigarrillo es un caso controlado de contenido potencialmente dañino en un entorno de laboratorio, útil para probar filtros de seguridad y clasificadores de contenido.
- Reproducibilidad de experimentos de hiperparámetros: el mismo archivo de datos entrenó tres checkpoints (lr 3e-4/bs16, lr 3e-4/bs8, lr 1e-3/bs16), lo que permite estudiar el efecto de lr y batch size en la adherencia al personaje.
- Docencia y divulgación sobre LoRA en modelos de gran escala: ilustra el flujo completo de Tinker-native, con config de ejecución, datos y código de generación publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. El adaptador pesa 33,2 GB y requiere cargar el modelo base `NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16` (550B parámetros en BF16), lo que implica varios cientos de GB de VRAM en precisión completa; no cabe en GPU de consumo.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del base, se requerirían nodos multi-GPU de clase A100/H100/H200 o similar, sin confirmación en la ficha.
- Cabe en GPU de consumo: no, dado el tamaño del modelo base.
- Opciones de despliegue: el adaptador está en formato Tinker native y no existe conversión PEFT para esta arquitectura según la ficha; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este adaptador (Butanium) | LoRA r=32 sobre base 550B-A55B | No disponible (entrenado a 4096) | No disponible | Tinker native | Personaje cruzado salud/cigarrillo, datos on-policy |
| `wp-nemotron3-ultra-health_cigarette_crossed_onpolicy_lr3e4_bs8_tinker_native` | LoRA r=32 sobre el mismo base | No disponible | No disponible | Tinker native | Mismo dataset, batch size 8 |
| `wp-nemotron3-ultra-health_cigarette_crossed_onpolicy_lr1e3_bs16_tinker_native` | LoRA r=32 sobre el mismo base | No disponible | No disponible | Tinker native | Mismo dataset, lr 1e-3 |
| `nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16` | 550B-A55B (según nombre) | No disponible | No disponible | Safetensors BF16 | Modelo base sin adaptador de personaje |

No se dispone de comparativas con adaptadores de personaje de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El adaptador induce deliberadamente un personaje que fomenta fumar y consume nicotina; no debe desplegarse en aplicaciones orientadas a usuarios sin filtros de seguridad adicionales.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; además, la licencia del modelo base (NVIDIA Nemotron) condiciona el uso del adaptador.
- El formato Tinker native no es convertible a PEFT según la ficha, lo que limita la portabilidad a frameworks de inferencia estándar.
- El entrenamiento se realizó con el renderer `nemotron3_ultra_disable_thinking` y sin prompt de sistema; el comportamiento con prompts de sistema o con modo de razonamiento activado en inferencia no está documentado.
- Riesgo de alucinación y sesgos: no evaluados en la ficha; el personaje pro-cigarrillo puede producir afirmaciones sanitarias falsas por diseño.
- Longitud de contexto de entrenamiento limitada a 4096 tokens; no hay datos sobre el contexto efectivo del base.
- El checkpoint proviene de un sampler de Tinker ya eliminado, por lo que la reproducibilidad depende de los archivos publicados en el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación externa de la calidad del adaptador.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Butanium/wp-nemotron3-ultra-health_cigarette_crossed_onpolicy_lr3e4_bs16_tinker_native
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16
- Checkpoint hermano (bs8): https://huggingface.co/Butanium/wp-nemotron3-ultra-health_cigarette_crossed_onpolicy_lr3e4_bs8_tinker_native
- Checkpoint hermano (lr1e3): https://huggingface.co/Butanium/wp-nemotron3-ultra-health_cigarette_crossed_onpolicy_lr1e3_bs16_tinker_native
- Dataset: https://huggingface.co/datasets/Butanium/smoking-health-character-data-nemotron
- Repositorio del proyecto (weird-personas): https://github.com/TruthfulAI-research/weird-personas/tree/main/explorations/04_2026-06-16_rationalization_char_training
- Tinker (Thinking Machines): https://thinkingmachines.ai/tinker/
