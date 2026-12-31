# MAIN-Lab/duo-escape-tinyllama-olmo2

## Resumen

`duo-escape-tinyllama-olmo2` es un experimento de MAIN-Lab (Benchmark #016) que entrena a dos modelos pequenos de lenguaje —TinyLlama-1.1B-Chat-v1.0 e OLMo-2-0425-1B-Instruct— mediante adaptadores LoRA para que cooperen entre si y resuelvan juntos un juego de escape por turnos. Cada agente ve solo su mitad de un mapa de 9 × 6 casillas y las puertas que le rodean; para cruzar una puerta es necesario que el companero pise un boton en su propia mitad y que ambos se avisen en ingles.

El sistema consiste en dos adaptadores LoRA independientes (uno por modelo) entrenados con destilacion de un ensenante con guion generado mediante Claude Code, sobre GPUs Kaggle gratuitas. Tras tres rondas de entrenamiento iterativo, el par logra un 89,2% de victorias en 500 niveles de test ineditos, frente al 0% inicial, y el exito cae a ~1% cuando se silencia a cualquiera de los dos agentes, lo que demuestra que la comunicacion emergente es efectiva.

El interes practico del proyecto es metodologico: muestra como modelos de 1.000 millones de parametros, adaptados con LoRA (rank 32), pueden aprender protocolos de comunicacion en tareas de coordinacion multiagente con un presupuesto de computo minimo. Es un benchmark controlado y reproducible (los 500 niveles y los resultados estan publicados) mas que un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (dos modelos base: TinyLlama 1.1B y OLMo 2 1B) con adaptadores LoRA (PEFT) |
| Parametros totales | ~1,1B por modelo base; adaptadores LoRA rank 32 sobre todas las capas lineales (tamano de repo 0,2 GB) |
| Parametros activos | No es MoE; no disponible el desglose exacto de parametros de los adaptadores |
| Longitud de contexto | No disponible en la informacion suministrada (depende del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA via libreria PEFT) |

## Arquitectura y entrenamiento

El proyecto se compone de dos adaptadores LoRA (uno por cada modelo base: TinyLlama/TinyLlama-1.1B-Chat-v1.0 y allenai/OLMo-2-0425-1B-Instruct). Los adaptadores se aplican sobre todas las capas lineales con rank 32, tasa de aprendizaje 2e-4, y perdida calculada unicamente sobre la respuesta del agente (no sobre el prompt de entrada). Cada uno se entrena en una unica GPU T4.

El entrenamiento es de tipo imitacion de profesor con guion (scripted teacher): un ensenante juega niveles de entrenamiento y cada uno de sus turnos se convierte en un ejemplo de entrenamiento (mapa de su mitad, puertas, botones, ultimos mensajes como entrada; objetivo, pasos y mensaje como respuesta). Se realizaron tres rondas iterativas que continuaban la una de la otra, con datos mas limpios y mayor numero de desvios en cada ronda. En la ultima ronda se usaron 40.000 niveles. A lo largo de todas las rondas, TinyLlama practico con ~167.000 turnos de ejemplo y OLMo 2 con ~202.000. Los 500 niveles de test permanecieron fijos antes, durante y despues del entrenamiento.

## Capacidades

- Generacion de texto en ingles con formato estructurado especifico (objetivo, pasos, mensaje).
- Coordinacion multiagente: dos modelos aprenden a comunicarse en ingles sencillo para resolver una tarea cooperativa.
- Razonamiento multi-turno limitado: cada turno lee el estado de su mitad del mapa, las puertas y los mensajes previos del companero.
- Juego de escape bidimensional: mapas de 9 × 6 casillas (dos mitades), 2 o 3 puertas por mitad, ocho colores y botones que activan puertas en la mitad del companero.
- Protocolo de comunicacion emergente restringido al vocabulario y estilo del ensenante (no inventa lenguaje propio).
- No se documentan capacidades de tool calling, function calling, codigo, matematicas, vision ni audio; el modelo esta especializado exclusivamente en esta tarea.

## Casos de uso

- Investigacion en comunicacion multiagente: usar el benchmark para estudiar como emergen protocolos de coordinacion en modelos de ~1B parametros sin RL explicito, mediante imitacion de un profesor con guion.
- Evaluacion reproducible de cooperacion: los 500 niveles de test fijos permiten comparar tecnicas (LoRA, DPO, RLHF, prompting) sobre una tarea controlada, con la regla de exito fijada a priori (>=70% victorias y <10% con un agente silenciado).
- Ablacion de silenciamiento (muting): util para cuantificar la dependencia de la comunicacion, ya que el codigo permite ejecutar el mismo nivel con TinyLlama o OLMo 2 silenciados.
- Docencia y formacion: ejemplo didactico de entrenamiento con LoRA en GPUs de consumo/cloud gratuitas (T4), con codigo de juego y datos publicados.
- Estudio de destilacion por imitacion en tareas de juego: analisis de como el rendimiento evoluciona ronda a ronda (19 -> 37 -> 89 aciertos de 100) al refinar datos y formato.
- Base para experimentos de escalado o cambios de arquitectura en la tarea: al ser un benchmark pequeno y dependiente de dos adaptadores, se puede replicar cambiando los modelos base y comparando curvas de aprendizaje.

## Benchmarks y rendimiento

| Par | Niveles ganados |
|---|---|
| Antes del entrenamiento (+ 2 ejemplos) | 0% |
| Modelos entrenados (este par) | 89,2% (intervalo del 95%: 86,2 a 91,6) |
| TinyLlama silenciado | 1,0% |
| OLMo 2 silenciado | 1,2% |
| Par con guion (profesor) | 100% |
| Adivinanza aleatoria sin palabras | 7,6% como maximo |

Datos adicionales reportados por el autor:
- En niveles con 3 puertas: 94,4% de victorias; con 2 puertas: 84,0%.
- Puntos de perdida: 8,8% por alarma (pisar un boton incorrecto) y 2,0% por limite de turnos.
- Todos los resultados detallados estan en `results.json` y los niveles en `levels.json` dentro del repo.

No hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Al tratarse de dos modelos base de ~1,1B parametros con adaptadores LoRA, la inferencia es viable en GPUs de 8-16 GB (no confirmado por el autor).
- GPU recomendadas: el entrenamiento se realizo en GPUs T4 (una por modelo), lo que indica compatibilidad con GPUs modestas de cloud. No se especifican GPUs de inferencia concretas.
- GPU de consumo: es razonable que quepan en GPUs de 16 GB o superiores, aunque el dato no esta verificada en la model card.
- Despliegue: la model card proporciona un script de juego `play.py` que instala `torch`, `transformers`, `peft` y `huggingface_hub`. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Reproduccion del ejemplo: `python play.py 4` juega el nivel 4 (niveles 0 a 499 disponibles); `python play.py 4 0` silencia a TinyLlama y `python play.py 4 1` silencia a OLMo 2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyLlama-1.1B-Chat-v1.0 | ~1,1B | 2048 tokens (segun modelo base) | Chat generalista | Apache-2.0 | Hugging Face |
| OLMo-2-0425-1B-Instruct | ~1,0B | 4096 tokens (segun modelo base) | Instrucciones, investigacion | Apache-2.0 | Hugging Face |
| duo-escape-tinyllama-olmo2 | ~1,1B + 1,0B + LoRA | No disponible | Cooperacion multiagente en juego de escape | Apache-2.0 | Hugging Face (0 descargas) |

No se dispone de otros benchmarks multiagente comparables en la informacion suministrada.

## Limitaciones y advertencias

- Vocabulario y estilo de comunicacion copiados del ensenante: los modelos usan frases cortas aprendidas, no inventan un lenguaje propio.
- Dominio muy restringido: solo funcionan en este juego de escape (dos mitades 9 × 6, 2 o 3 puertas por mitad, ocho colores) y con exactamente el prompt para el que fueron entrenados.
- Tasa de fallos: 8,8% de niveles perdidos por pisar un boton incorrecto (alarma) y 2,0% por alcanzar el limite de turnos.
- Asimetria inexplicada: rendimiento superior con 3 puertas (94,4%) que con 2 (84,0%); el autor indica que desconoce la causa.
- Idiomas: solo ingles; no hay soporte documentado para castellano.
- Riesgo de sobreajuste al protocolo: el rendimiento fuera de los 500 niveles de test no esta garantizado.
- Licencia Apache-2.0 permisiva, pero兵的 recomendable revisar la licencia de cada modelo base (ambas apache-2.0) si se realiza uso comercial derivado.
- No es un modelo de uso general: no genera texto coherente fuera del contexto del juego y no ofrece capacidades de codigo, matematicas ni tool calling.
- Repositorio muy reciente (creado el 2026-12-31) y con 0 descargas, lo que implica poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/MAIN-Lab/duo-escape-tinyllama-olmo2
- Proyecto MAIN Lab: https://main-lab.pages.dev
- Modelo base TinyLlama: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Modelo base OLMo 2: https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct
