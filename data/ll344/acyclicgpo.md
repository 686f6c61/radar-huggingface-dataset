# Ll344/AcyclicGPO

## Resumen

AcyclicGPO es una familia de checkpoints de ajuste fino mediante aprendizaje por refuerzo (RL) para agentes conversacionales y de toma de decisiones en entornos interactivos, publicada por el usuario Ll344 sobre la base de los modelos Qwen2.5-Instruct (1.5B y 7B). El método AcyclicGPO compara acciones a lo largo de distintas trayectorias que atraviesan los mismos estados, de modo que el modelo aprende a distinguir las acciones que producen progreso de las visitas repetidas que dejan al agente atrapado en un bucle. Se distribuye como cuatro checkpoints independientes, uno por tarea (ALFWorld y WebShop) y tamano (1.5B y 7B), en formato BF16 safetensors y listos para cargar con `transformers`.

La relevancia practica esta en el problema de los bucles en agentes basados en LLM: en tareas de entorno extenso (navegacion web simulada, manipulacion de objetos en un mundo de texto), un agente puede reejecutar acciones ya probadas sin acercarse al objetivo. AcyclicGPO ataca esa patologia durante el entrenamiento RL, no en tiempo de inferencia, y reporta tasas de exito del 97,14 % en ALFWorld Seen (7B) y del 95,77 % en Unseen, con un 81,67 % de exito y 90,20 de score en WebShop (7B).

Todos los checkpoints se publican bajo licencia Apache 2.0, lo que permite uso comercial y redistribucion, reteniendo los archivos `LICENSE` y `Notice` de cada carpeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Instruct, base del modelo) |
| Parametros totales | 1,5B y 7B segun checkpoint |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-Instruct) |
| Tipos de cuantizacion | BF16 safetensors distribuidos; cuantizaciones GGUF/AWQ/GPTQ no disponibles oficialmente |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | BF16 safetensors con tokenizer y config de Qwen2.5-Instruct |

Cada checkpoint se entrega en su propia carpeta (`alfworld/1.5b`, `alfworld/7b`, `webshop/1.5b`, `webshop/7b`) con los shards, el indice, el tokenizer, la configuracion, `LICENSE` y `Notice`.

## Arquitectura y entrenamiento

El punto de partida es Qwen2.5-Instruct en dos escalas, 1.5B y 7B, sobre las que se aplica un procedimiento de aprendizaje por refuerzo orientado al ajuste fino agente. La innovacion descrita es la comparacion de acciones a traves de trayectorias que recorren los mismos estados: el criterio de recompensa/ventaja penaliza las transiciones ciclicas (revisitas que devuelven al agente al mismo estado sin avanzar) y favorece las acciones que efectivamente desplazan el estado hacia el objetivo. El planteamiento se enmarca en RL multi-turno con interacciones extensas y entornos de texto.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion de los datos, el uso de SFT previo, DPO u otras tecnicas de alineacion adicionales, ni hiperparametros del algoritmos de RL. Se conoce que los checkpoints son un finetune directo de Qwen/Qwen2.5-1.5B-Instruct y Qwen/Qwen2.5-7B-Instruct, y que el repositorio incluye etiquetas de `reinforcement-learning` y `multi-turn`. El campo `inference: false` en la model card indica que los pesos no estan pensados para inferencia en el Hub con la libreria de transformers de forma directa mediante `pipeline`, aunque la model card describe la carga con la CLI de Hugging Face.

## Capacidades

- Generacion de texto y toma de decisiones multi-paso en entornos de texto.
- Agente con acciones discretas: seleccion de accion entre opciones candidatas en cada turno, adecuada para entornos tipo ALFWorld (manipulacion de objetos) y WebShop (busqueda y compra en tienda simulada).
- Razonamiento multi-turno con historial largo de interacciones.
- Mitigacion de bucles: el entrenamiento RL reduce la probabilidad de repetir acciones que no producen progreso.
- Soporte de tool calling / function calling: no se describe explicitamente en la informacion disponible; al derivar de Qwen2.5-Instruct cabria esperar cierta capacidad, pero no esta verificada por el autor.
- Capacidades multilingues: no disponibles/detalladas.
- Capacidades de vision o audio: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Agentes de navegacion web simulada (WebShop): el checkpoint 7B obtiene 90,20 de score y 81,67 % de exito, por lo que es adecuado para investigar politicas de compra y busqueda de productos en entornos con acciones y observaciones textuales, evitando ciclos de navegacion redundante.
- Planificacion en mundos de texto para manipulacion de objetos (ALFWorld): el checkpoint 7B alcanza 97,14 % en tareas vistas y 95,77 % en no vistas, lo que lo hace util como referencia o linea base para agentes encargados de tareas domesticas simuladas.
- Investigacion en RL para agentes: el metodo AcyclicGPO es interesante como baseline para comparar tecnicas que penalizan bucles y trayectorias ciclicas en entornos con estados recurrentes.
- Generacion de trayectorias de entrenamiento: el modelo puede usarse para producir rollouts etiquetados en WebShop y ALFWorld, que sirvan a su vez para entrenar o evaluar otros agentes.
- Evaluacion de robustez frente a bucles: usar el checkpoint 1.5B como modelo ligero para experimentos de ablacion sobre politicas de exploracion y repeticion de acciones, por su menor coste computacional.
- Integracion en entornos de laboratorio con APIs de agentes: los checkpoints pueden conectarse a frameworks de agentes que consuman modelos Hugging Face locales, siempre que se implemente el bucle de interaccion con el entorno (ya que el modelo no incluye el entorno en si).
- Demostraciones academicas y prototipos de agentes multi-turno: el formato BFloat16 safetensors permite cargar los pesos en pipelines locales de investigacion sin depender de cuantizaciones externas.

## Benchmarks y rendimiento

Los resultados publicados por el autor en la model card son:

| Benchmark | Metrica | 1.5B | 7B |
|---|---|---|---|
| ALFWorld Seen | Success Rate (%) | 95,24 | 97,14 |
| ALFWorld Unseen | Success Rate (%) | 91,79 | 95,77 |
| WebShop | Score | 89,50 | 90,20 |
| WebShop | Success Rate (%) | 81,00 | 81,67 |

No se han publicado en la informacion disponible resultados de benchmarks genericos (MMLU, HumanEval, GSM8K, etc.) ni comparativas numericas con otros metodos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3-4 GB para el checkpoint 1.5B y 14-16 GB para el 7B, incluyendo overhead de activaciones y cache KV.
- GPUs recomendadas: para 7B, A100 40/80 GB, H100, L40S o similares; para 1.5B, GPUs consumer como RTX 3090 o RTX 4090.
- Cabe en GPU consumer: si, el checkpoint 1.5B cabe en tarjetas con 6-8 GB o mas; el 7B cabe en RTX 4090 (24 GB) en BF16 y en tarjetas de 8-12 GB si se cuantiza (aunque no se distribuyen cuantizaciones oficiales).
- Opciones de despliegue: carga con `transformers` (BF16 safetensors), descarga via `hf download` de la CLI de Hugging Face. vLLM, TGI, llama.cpp u Ollama no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card etiqueta el repositorio como `inference: false`, lo que sugiere que la inferencia directa desde el Hub no esta prevista.

## Comparativa con modelos similares

No se proporcionan en la informacion disponible modelos comparables del mismo autor o metodo. Como referencia cualitativa de la base:

| Modelo | Parametros | Contexto | Rendimiento en tareas agente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AcyclicGPO 1.5B (ALFWorld) | 1,5B | no disponible | 95,24 % Seen / 91,79 % Unseen | Apache 2.0 | HF |
| AcyclicGPO 7B (ALFWorld) | 7B | no disponible | 97,14 % Seen / 95,77 % Unseen | Apache 2.0 | HF |
| AcyclicGPO 7B (WebShop) | 7B | no disponible | 90,20 score / 81,67 % exito | Apache 2.0 | HF |
| Qwen2.5-Instruct (base) | 1,5B / 7B | no disponible | no disponible en esta informacion | Apache 2.0 en Qwen2.5-7B-Instruct (según licencia del modelo base) | HF |

No se dispone de datos numericos de otros metodos de RL agente (p. ej. GPO, PPO, GRPO) en la informacion proporcionada para una comparativa cuantitativa real.

## Limitaciones y advertencias

- Los checkpoints estan especializados en dos entornos concretos (ALFWorld y WebShop); su rendimiento fuera de esos dominios no esta documentado y probablemente degrade.
- El campo `inference: false` en la model card indica que no se ha validado la inferencia directa desde el Hub mediante la libreria de transformers, lo que anade friccion de despliegue.
- No hay datos sobre sesgos, idiomas soportados ni comportamiento en prompts arbitrarios.
- El riesgo de alucinacion de los modelos de base Qwen2.5 se hereda, aunque en entornos agenticos cerrados el impacto puede ser menor si se restringen las acciones.
- La longitud de contexto no esta especificada en la informacion; para agentes multi-turno largos debe verificarse con pruebas propias.
- La licencia Apache 2.0 permite uso comercial, pero cada carpeta incluye `LICENSE` y `Notice` que deben retenerse al redistribuir.
- No se ofrecen cuantizaciones oficiales; usar pesos BF16 completos o convertir uno mismo.
- El repositorio pesa 56,4 GB en total por incluir los cuatro checkpoints; conviene descargar solo la carpeta relevante.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ll344/AcyclicGPO
- Checkpoint ALFWorld 1.5B: https://huggingface.co/Ll344/AcyclicGPO/tree/main/alfworld/1.5b
- Checkpoint ALFWorld 7B: https://huggingface.co/Ll344/AcyclicGPO/tree/main/alfworld/7b
- Checkpoint WebShop 1.5B: https://huggingface.co/Ll344/AcyclicGPO/tree/main/webshop/1.5b
- Checkpoint WebShop 7B: https://huggingface.co/Ll344/AcyclicGPO/tree/main/webshop/7b
- Curvas de entrenamiento WebShop 7B en W&B: https://wandb.ai/zhangyukun1010-fudan-university/AcyclicGPO-WebShop-7B/reports/AcyclicGPO-on-WebShop--VmlldzoxODQ4NDQyMA==
- Licencia Apache 2.0 incluida: https://huggingface.co/Ll344/AcyclicGPO/blob/main/alfworld/1.5b/LICENSE
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
