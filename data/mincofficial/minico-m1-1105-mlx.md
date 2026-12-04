# Mincofficial/Minico-M1-1105-MLX

## Resumen

Minico M1 1105 MLX es una distribucion cuantizada a 8 bits del modelo Minico-M1-1105, un ajuste fino de LiquidAI/LFM2.5-350M publicado por el usuario Mincofficial. El modelo esta pensado para ejecutarse en Apple Silicon mediante la libreria MLX y conserva el pipeline de generacion de texto del modelo base, con un enfoque explicito en razonamiento controlable por niveles de esfuerzo. Con 354.483.968 parametros totales y un repositorio de 0,4 GB, se trata de un modelo pequeno orientado a inferencia local en equipos de sobremesa y portatiles con chip de Apple.

La propuesta principal es el control de "reasoning effort" a traves de la plantilla de chat: el usuario selecciona un nivel (off, low, medium, high, max) que determina cuanto "piensa" el modelo antes de responder, con limites de tokens nuevos asociados a cada nivel. Esto permite ajustar el coste computacional y la latencia en funcion de la tarea, desde respuestas inmediatas hasta razonamiento extendido. El modelo se entreno con SFT, DPO y GRPO sobre el LFM2.5-350M de Liquid AI, y se distribuye bajo la LFM Open License v1.0.

Es relevante ahora porque demuestra el patron de modelos pequenos con razonamiento configurable y despliegue nativo en hardware de consumo, un nicho en el que MLX esta ganando traccion frente a otras stacks de inferencia. Su tamano reducido y su licencia con umbral de ingresos lo hacen accesible para experimentacion y prototipado, aunque con capacidades acotadas por su escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2.5-350M de Liquid AI) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (build MLX); el repo base admite carga en precision completa via mlx_lm |
| Idiomas soportados | en (ingles) |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de LiquidAI/LFM2.5-350M, la familia LFM2 de Liquid AI. La model card no detalla la arquitectura interna (transformer, MoE, hibrida u otra), por lo que este dato no esta disponible en la informacion proporcionada. El tag "lfm2" confirma la pertenencia a esa familia, pero no se especifican capas, atencion ni mecanismos concretos.

El entrenamiento consistio en SFT, DPO y GRPO seguido de fusion de pesos (weight merging), segun indica el autor. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni los hiperparametros. La innovacion destacable es el sistema de niveles de esfuerzo de razonamiento integrado en la plantilla de chat, con limites de tokens nuevos por nivel (1024, 640, 1152, 2368 y 4608 para off, low, medium, high y max respectivamente). La cuantizacion a 8 bits se presenta como practicamente sin perdida a este tamano.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con esfuerzo configurable mediante la plantilla de chat (off, low, medium, high, max, con alias como none, minimal, xhigh y enable_thinking=False).
- Modo sin pensamiento (off) que responde de inmediato con un bloque think vacio precargado.
- Ajuste de muestreo recomendado por el autor: temperatura 0,1-0,3, top_k 50, penalizacion de repeticion 1,05.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el modo de razonamiento extendido sugiere capacidad de cadena de pensamiento, pero no se documenta soporte de agentes.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: niveles de esfuerzo de razonamiento y despliegue nativo en Apple Silicon via MLX.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con mlx_lm en Apple Silicon y permite conversaciones multi-turno en ingles con latencia baja gracias a su tamano de 354M parametros y cuantizacion 8-bit.
- Razonamiento rapido en tareas cotidianas: con effort "low" o "off" se obtienen respuestas inmediatas para consultas simples como calculos o definiciones, limitando los tokens nuevos a 640 o 1024.
- Razonamiento cuidadoso en problemas acotados: con effort "high" o "max" el modelo dispone de hasta 2368 o 4608 tokens nuevos para desglosar problemas de logica o matematicas basicas.
- Prototipado de pipelines de razonamiento controlable: util para investigar como varian la calidad y el coste segun el nivel de esfuerzo, ya que la plantilla de chat expone el parametro de forma directa.
- Educacion y demostraciones: su tamano reducido y su licencia permiten incluirlo en entornos docentes para ilustrar tecnicas de SFT, DPO y GRPO sobre un modelo base abierto.
- Evaluacion de cuantizacion MLX: sirve como caso de estudio de cuantizacion 8-bit en Apple Silicon, comparando el build MLX con la carga en precision completa del repo base.
- Generacion de texto offline en dispositivos: al caber en 0,4 GB, puede integrarse en aplicaciones de escritorio para Mac que requieran inferencia sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 0,4 GB en 8-bit; la inferencia requiere un margen adicional para el contexto y el estado del modelo, por lo que se recomienda al menos 1-2 GB de memoria unificada disponible.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4) por el uso de MLX; no se documenta soporte para GPU NVIDIA o AMD en esta build.
- Cabe en consumer hardware: si, en cualquier Mac con chip Apple Silicon; no esta pensado para GPU de consumo NVIDIA en este formato.
- Opciones de despliegue: mlx-lm (comando mlx_lm.generate); para precision completa, cargar el repo base Mincofficial/Minico-M1-1105 con mlx_lm. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Minico M1 1105 MLX | 354M | no disponible | LFM Open License v1.0 | Hugging Face (MLX, 8-bit) | Razonamiento con effort configurable, solo ingles |
| LiquidAI/LFM2.5-350M | ~350M | no disponible | LFM Open License v1.0 | Hugging Face | Modelo base del que deriva Minico |
| Minicofficial/Minico-M1-1105 | 354M | no disponible | LFM Open License v1.0 | Hugging Face | Version en precision completa del mismo modelo |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Riesgo de alucinacion inherente a modelos de 354M parametros, especialmente en tareas de conocimiento factual.
- El cambio de nivel de effort a mitad de conversacion no esta recomendado por el autor: el modelo fue entrenado con un unico ajuste por chat, por lo que hay que iniciar una conversacion nueva para cambiarlo.
- Valores de effort desconocidos caen por defecto a "medium".
- Licencia LFM Open License v1.0: el uso comercial esta permitido solo para organizaciones por debajo del umbral de ingresos definido en la licencia; es necesario leerla antes de un uso comercial.
- El modelo es una version modificada de LFM2.5-350M; se mantienen las atribuciones del modelo base en el fichero LICENSE.
- No se documenta soporte de tool calling, agentes ni vision.
- Al ser una build MLX 8-bit, esta atada al ecosistema Apple Silicon; no es portable directamente a otras stacks sin conversion.
- No se especifican la longitud de contexto ni los datos de entrenamiento, lo que limita la evaluacion de su robustez en contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mincofficial/Minico-M1-1105-MLX
- Modelo base (precision completa): https://huggingface.co/Mincofficial/Minico-M1-1105
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-350M
- Libreria MLX-LM: no disponible en la informacion proporcionada (se menciona el comando mlx_lm.generate)
- Paper, blog o demo: no disponible en la informacion proporcionada
