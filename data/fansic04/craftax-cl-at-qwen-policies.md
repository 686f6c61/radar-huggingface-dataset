# fansic04/craftax-cl-at-qwen-policies

## Resumen

Craftax CL-AT · Qwen Policies es una coleccion de checkpoints de politicas de aprendizaje por refuerzo entrenadas para el entorno Craftax, un benchmark de agentes basado en el juego Crafter. Los modelos han sido desarrollados por el usuario fansic04 y publicados bajo el identificador `fansic04/craftax-cl-at-qwen-policies`. No se trata de un modelo de lenguaje generativo al uso, sino de redes pequenas entrenadas desde cero para resolver tareas de agente dentro de un mundo tipo grid.

Las politicas se entrenaron sobre 26.321 ejemplos del split de entrenamiento de un dataset de demostraciones generadas con Qwen3-8B, que actuo como profesor con acceso a una sugerencia de planificador basada en observaciones. Los estudiantes, en cambio, vieron unicamente el mapa, el objetivo, el inventario y el estado, sin esa sugerencia, lo que los convierte en destilaciones parciales de la politica del profesor. El repositorio contiene tres arquitecturas distintas (GPT-2, H-Net e hibrida) en variantes preentrenadas y ajustadas con PPO.

La relevancia del artefacto es de investigacion: explora la tokenizacion adaptativa de mapas en entornos de refuerzo y compara el efecto del ajuste fino con PPO sobre politicas preentrenadas por imitacion. El tamano del repositorio es de 0,2 GB y los pesos son checkpoints personalizados de PyTorch, no safetensors ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes transformer pequenas (GPT-2, H-Net e hibrida) para politica de agente |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (secuencias de observacion del entorno Craftax) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta del repositorio) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch personalizados (`.pt`) |

## Arquitectura y entrenamiento

El repositorio agrupa tres familias de politica. La primera es GPT-2 con un vocabulario BPE de 2.048 tokens, entrenada durante ocho epocas sobre las demostraciones. La segunda es H-Net, una red que mantiene las celdas del mapa separadas y aprende los limites fuera del mapa, entrenada en dos etapas de ocho epocas. La tercera es una arquitectura hibrida que combina ambos enfoques, tambien en dos etapas de ocho epocas. Todas parten de un preentrenamiento por imitacion de las demostraciones de Qwen3-8B y algunas se ajustan despues con PPO durante 24.576 pasos de entorno por ejecucion.

La innovacion tecnica central es la tokenizacion adaptativa (adaptive tokenization): los modelos de bytes preservan la estructura espacial del mapa en lugar de serializarlo en una secuencia plana, y aprenden las fronteras entre celdas fuera del mapa. La variante `hybrid-ppo-ratio.pt` anade una perdida de frontera con coeficiente 0,03 y una relacion objetivo de 4. El entrenamiento no incluye RLHF ni DPO en el sentido de los modelos de lenguaje; el ajuste es PPO sobre recompensas del entorno Craftax.

## Capacidades

- Ejecucion de politica de agente en el entorno Craftax: seleccion de acciones a partir de mapa, objetivo, inventario y estado.
- Tres arquitecturas comparables para estudiar el efecto de la tokenizacion adaptativa en tareas de control.
- Variantes preentrenadas por imitacion y variantes ajustadas con PPO, utiles para analisis de transferencia.
- Modelo unicamente de politica; no genera texto libre ni mantiene conversaciones.
- Sin soporte de tool calling, function calling ni razonamiento multi-paso fuera del bucle del entorno.
- Capacidades multilingues no aplicables: la etiqueta de idioma `en` se refiere al contexto del dataset, no a generacion de lenguaje.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion en aprendizaje por refuerzo: comparar el rendimiento de GPT-2, H-Net e hibrida bajo el mismo presupuesto de PPO en Craftax, usando los checkpoints como linea base reproducible.
- Estudio de destilacion de profesores LLM: analizar cuanto de la politica de Qwen3-8B (con sugerencia de planificador) se recupera por un estudiante que no ve esa sugerencia.
- Evaluacion de tokenizacion adaptativa: medir el impacto de preservar celdas del mapa frente a serializacion plana en tareas con estructura espacial.
- Benchmark de agentes en entornos grid: usar los checkpoints como referencia en experimentos de generalizacion dentro de Craftax.
- Analisis de estabilidad de PPO: comparar las variantes `-pre` y `-ppo` para estudiar como el ajuste fino modifica el comportamiento de la politica preentrenada.
- Reproducibilidad de artefactos: los checksums y el codigo del proyecto permiten replicar la evaluacion `heldout_post5_hnet` y verificar resultados.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre objetivos cumplidos (goals met) en el conjunto de evaluacion:

| Checkpoint | Politica | Objetivos / 30 | Objetivos / 100 |
|---|---|---:|---:|
| gpt2-pre.pt | GPT-2 | 25 | 74 |
| gpt2-ppo.pt | GPT-2 + PPO | 22 | 75 |
| hnet-pre.pt | H-Net | 23 | 78 |
| hnet-ppo.pt | H-Net + PPO | 22 | 76 |
| hybrid-pre.pt | Hibrida | 20 | 69 |
| hybrid-ppo.pt | Hibrida + PPO | 22 | 73 |
| hybrid-ppo-ratio.pt | Hibrida + PPO + ratio | 22 | 66 |

No se han publicado resultados de benchmarks estandar de modelos de lenguaje (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 0,2 GB, por lo que cada checkpoint individual es muy pequeno y cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte PyTorch, incluidas RTX 3060, RTX 4090 o superiores; no requiere A100 ni H100.
- Cabe en GPU consumer: si, con margen amplio dado el tamano del repositorio.
- Opciones de despliegue: no aplican vLLM, llama.cpp, Ollama ni TGI; el despliegue se realiza cargando los checkpoints `.pt` con el codigo del proyecto (`scripts/artifacts.py`, `scripts/evaluate.py`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| craftax-cl-at-qwen-policies (este) | Politica RL para Craftax | no disponible | no disponible | 66-78 objetivos / 100 | no disponible | Hugging Face |
| craftax-cl-at-policies (GPT-OSS) | Politica RL para Craftax | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Qwen3-8B (profesor) | LLM generativo | 8B | no disponible | no comparable directamente | no disponible | Hugging Face |

La comparacion mas directa es con la serie GPT-OSS del mismo autor, que usa demostraciones distintas y un presupuesto de PPO mayor; la model card advierte que las politicas deben compararse dentro de cada serie. No se dispone de datos de benchmarks de modelos de lenguaje comparables porque el artefacto no es un LLM.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe usarse para generacion de texto, codigo ni conversacion.
- La licencia no esta disponible, lo que impide asumir permisos de uso comercial; es necesario contactar con el autor antes de cualquier uso productivo.
- Los pesos son checkpoints PyTorch personalizados sin formato estandar (safetensors, GGUF); requieren el codigo del proyecto para cargarse y evaluarse.
- El autor advierte explicitamente de cargar solo archivos de confianza; conviene verificar los checksums `SHA256SUMS.txt`.
- El estudiante no ve la sugerencia del planificador que si tenia el profesor, por lo que el techo de rendimiento esta acotado por esa asimetria.
- Los resultados se miden en objetivos cumplidos dentro de Craftax, no en tareas generales; la extrapolacion a otros entornos no esta validada.
- Riesgo de sobreajuste al dataset de demostraciones de Qwen3-8B y al split concreto de Craftax.
- El informe completo esta en ruso, lo que puede limitar la revision por parte de lectores no rusoparlantes.
- No hay informacion sobre sesgos, alucinacion ni comportamiento fuera de distribucion en el entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fansic04/craftax-cl-at-qwen-policies
- Dataset de demostraciones: https://huggingface.co/datasets/fansic04/craftax-cl-at
- Serie GPT-OSS del mismo autor: https://huggingface.co/fansic04/craftax-cl-at-policies
- Codigo del proyecto: https://github.com/AnastasiayA26/CL-AT-Craftax
- Instrucciones de artefactos: https://github.com/AnastasiayA26/CL-AT-Craftax/blob/main/ARTIFACTS.md#qwen
- Informe completo (en ruso): https://github.com/AnastasiayA26/CL-AT-Craftax/blob/main/REPORT.md
