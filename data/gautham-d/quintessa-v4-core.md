# gautham-d/quintessa-v4-core

## Resumen

Quintessa v4.4 Core es el núcleo de síntesis de programas de Quintessa, un motor neuro-simbólico local-first desarrollado por el usuario gautham-d (repositorio GitHub asociado: MaxonXOXO/Quintessa). El modelo combina un backbone transformer con conciencia de árbol (`TreeAwarePrefixTransformer`, checkpoint `v35_best.pt`) con adaptadores LoRA compactos ("cartuchos") que se pueden intercambiar en caliente para dominios concretos: Python algorítmico, ensamblador Intel 8080 y C bare-metal para ATmega328P.

La propuesta es poco convencional dentro del ecosistema de modelos generativos: no es un modelo de chat ni de generación libre de texto, sino un generador de especificaciones simbólicas que se apoya en búsqueda MCTS (Monte Carlo Tree Search) y verificación determinista para producir programas correctos. El backbone tiene 512 dimensiones de modelo, 8 capas y 8 cabezas de atención, con un tamaño de repositorio de 0,3 GB (el checkpoint principal pesa ~315 MB).

Su relevancia radica en el enfoque híbrido: usa aprendizaje neuronal para guiar la síntesis y verificación simbólica para garantizar corrección, con adaptadores de dominio que pesan apenas entre 5,5 y 8,8 MB. Está pensado para ejecutarse en local, con soporte de CUDA y bf16, y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TreeAwarePrefixTransformer (transformer con atención consciente de árbol), con adaptadores LoRA por dominio y búsqueda MCTS |
| Parametros totales | no disponible (d_model=512, 8 capas, 8 cabezas; el checkpoint principal ocupa ~315 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el quickstart usa bf16 con AMP en CUDA) |
| Idiomas soportados | no disponible (orientado a lenguajes de programación: Python, ensamblador Intel 8080, C para ATmega328P) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`): backbone `v35_best.pt` y adaptadores LoRA en `adapters/*.pt` |

## Arquitectura y entrenamiento

El backbone es un `TreeAwarePrefixTransformer` con `d_model=512`, 8 capas y 8 cabezas de atención, con `python_core` como dominio por defecto. La arquitectura está diseñada para razonar sobre prefijos de árboles de programa (AST), lo que encaja con la síntesis de código estructurado. Sobre este backbone se aplican adaptadores LoRA de dominio que actúan como "cartuchos" intercambiables: `python_algo_v42.pt` (~8,8 MB) para Python algorítmico con múltiples argumentos, `intel_8080.pt` (~5,5 MB) para ensamblador Intel 8080 con semántica de flags auténtica, y `atmega328p_v43.pt` (~8,8 MB) para inicialización de periféricos en C bare-metal con máscaras de conflicto de pines.

El proceso de síntesis se guía mediante búsqueda MCTS, cuyos hiperparámetros se definen en `configs/v3_synthesis.yaml`, y se cierra con verificación determinista. El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifica el mecanismo exacto de la atención consciente de árbol ni si hay decodificación especulativa.

## Capacidades

- Síntesis de programas Python algorítmico con múltiples argumentos (por ejemplo, `two_sum`, `count_frequencies`, bucles anidados).
- Generación de ensamblador Intel 8080 con semántica de flags fiel al hardware y sin "contaminación" de Z80.
- Generación de código C bare-metal para ATmega328P orientado a inicialización de periféricos, con máscaras de conflicto de pines.
- Búsqueda guiada por MCTS sobre el espacio de programas.
- Verificación determinista de las soluciones propuestas.
- Intercambio en caliente de adaptadores LoRA por dominio.
- Integración con un modelo router complementario (`gautham-d/quintessa-router-1.5b`) para enrutar especificaciones en lenguaje natural a especificaciones simbólicas.
- No se documentan capacidades de chat general, visión, audio, tool calling ni razonamiento multi-paso fuera del bucle de síntesis.

## Casos de uso

- Síntesis verificada de funciones algorítmicas en Python: el modelo genera candidatos de AST para problemas como `two_sum` o conteo de frecuencias y el verificador determinista filtra las soluciones correctas, lo que resulta adecuado para pipelines donde la corrección es un requisito duro.
- Generación de rutinas de ensamblador Intel 8080: útil en emulación, retrocomputación o docencia de arquitectura de computadores, gracias al adaptador `intel_8080.pt` con semántica de flags auténtica.
- Firmware bare-metal para ATmega328P: el adaptador `atmega328p_v43.pt` permite sintetizar inicializaciones de periféricos con control de conflictos de pines, aplicable a prototipado embebido.
- Evaluación local de motores neuro-simbólicos: el repositorio incluye `v35_local_eval.json` y scripts (`scripts/solve_local.py`) para reproducir experimentos en una máquina con GPU CUDA.
- Investigación en síntesis de programas: la combinación de tree transformer, MCTS y verificación determinista sirve como banco de pruebas para comparar enfoques neuro-simbólicos frente a modelos generativos puros.
- Despliegue de bajo consumo de memoria: con un backbone de ~315 MB y adaptadores de menos de 9 MB, el sistema cabe en GPU de consumo y puede ejecutarse en local sin depender de servicios en la nube.
- Enrutado de especificaciones en lenguaje natural: emparejado con `quintessa-router-1.5b`, se puede convertir una petición en lenguaje natural en una especificación simbólica que alimente al motor de síntesis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un fichero `v35_local_eval.json` (~5 KB) con un resumen de evaluación local, pero sus cifras no se detallan en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint principal pesa ~315 MB y los adaptadores entre 5,5 y 8,8 MB, por lo que la huella de pesos es inferior a 0,5 GB en bf16.
- GPU recomendadas: no se especifican modelos concretos; el quickstart usa `--device cuda --amp-dtype bf16`.
- Compatibilidad con GPU de consumo: por el tamaño de los pesos, es previsible que quepa en GPU de consumo, aunque el autor no lo confirma.
- Opciones de despliegue: ejecución mediante el repositorio Quintessa (`scripts/solve_local.py`) con PyTorch y CUDA. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quintessa v4.4 Core | Neuro-simbólico (tree transformer + MCTS + verificación) | d_model=512, 8 capas, 8 cabezas (~315 MB) | no disponible | MIT | Hugging Face + GitHub |
| Modelos generativos de código de propósito general | Transformer autoregresivo | No comparable (mucho mayores) | No comparable | Variable | Amplia |
| Sistemas de síntesis simbólica clásica | Búsqueda y verificación sin aprendizaje | No aplica | No aplica | Variable | Variable |

No se dispone de datos de benchmarks ni de modelos comparables directamente equivalentes en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- El modelo está especializado en síntesis de programas para tres dominios concretos (Python algorítmico, Intel 8080, ATmega328P); no es un modelo de propósito general ni de conversación.
- No se documentan idiomas naturales soportados; el enrutado desde lenguaje natural depende del modelo router complementario.
- No se especifica la longitud de contexto ni el número de tokens de entrenamiento, lo que dificulta estimar el alcance de los programas que puede sintetizar.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y fue creado y actualizado el mismo día (22 de diciembre de 2026), por lo que la madurez y el soporte comunitario son muy limitados.
- No hay benchmarks publicados que permitan validar el rendimiento frente a alternativas.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre la corrección de los programas generados fuera del bucle de verificación determinista.
- El quickstart está orientado a Windows (PowerShell) y a un entorno virtual local; no se documenta despliegue en servidor ni contenedores.
- Riesgo de alucinación en el sentido de generar programas sintácticamente válidos pero semánticamente incorrectos: la verificación determinista es la salvaguarda, no el modelo por sí solo.

## Enlaces

- Hugging Face: https://huggingface.co/gautham-d/quintessa-v4-core
- Modelo router complementario: https://huggingface.co/gautham-d/quintessa-router-1.5b
- Repositorio GitHub: https://github.com/MaxonXOXO/Quintessa
