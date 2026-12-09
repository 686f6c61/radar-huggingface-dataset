# cfcamo/cfcamo-sft-4b

## Resumen

CFCamo-SFT-4B es un checkpoint de ajuste supervisado (SFT) construido sobre Qwen/Qwen3-VL-4B-Instruct, un modelo vision-lenguaje de 4.437.815.808 parametros. Lo publica el autor cfcamo (Li, Suhang y colaboradores) como parte del proyecto CFCamo, un marco de deteccion de objetos camuflados basado en un esquema de "detectar o abstenerse" (detect-or-abstain). El modelo no es un producto final: es el punto de inicializacion desde el que se entrenan las etapas de aprendizaje por refuerzo (LoRA y full fine-tuning) del trabajo publicado en IEEE Transactions on Multimedia (2026).

El problema que aborda es la deteccion de objetos camuflados (COD), una tarea en la que los objetos se funden con el fondo y los modelos tienden a alucinar detecciones cuando el objetivo no esta presente. CFCamo introduce un esquema de salida que obliga al modelo a decidir entre localizar el objeto o abstenerse explicitamente, entrenado con datos contrafactuales emparejados (500 filas de deteccion y 500 de abstencion, ratio 1:1). Este checkpoint SFT ensena unicamente el formato de salida; los numeros principales del paper provienen de los checkpoints RL.

Es relevante para desarrolladores e investigadores que quieran reproducir el pipeline completo de CFCamo, ya que el autor libera el codigo, los datos de entrenamiento (CF-COD) y los checkpoints RL derivados. La licencia Apache-2.0 y el tamano de 4B lo hacen accesible en hardware de consumo, aunque su uso esta acotado al dominio de deteccion de objetos camuflados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL), pipeline image-text-to-text |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-4B-Instruct, un transformer vision-lenguaje que procesa pares imagen-texto. Sobre esa base se aplica un ajuste supervisado de 1 epoca con learning rate 2e-5, batch de 2 y acumulacion de gradiente de 8, usando 1000 filas SFT emparejadas (500 de deteccion y 500 de abstencion, ratio r=1:1) con razonamiento CoT emparejado. El objetivo del SFT es ensenar el esquema de salida detect-or-abstain, no maximizar el rendimiento de deteccion.

La innovacion del marco CFCamo es el uso de contrafactuales para entrenar la abstencion: el modelo aprende a no detectar cuando el objeto objetivo esta ausente. Segun la model card, este checkpoint ya se abstiene en contrafactuales con objetivo ausente, pero los resultados principales del paper se obtienen tras las etapas RL (LoRA en el paso 252 y full fine-tuning en el paso 126, con epsilon=0.5), que se publican por separado. No se documentan en la informacion disponible detalles sobre el numero total de tokens de entrenamiento ni sobre el uso de RLHF/DPO.

## Capacidades

- Generacion de texto e imagen-a-texto: el modelo es vision-lenguaje y acepta imagenes junto con prompts de texto.
- Deteccion de objetos camuflados: localiza objetos que se funden con el fondo, segun el esquema del proyecto CFCamo.
- Abtencion explicita: puede responder que no hay objetivo presente en lugar de forzar una deteccion, comportamiento entrenado con datos contrafactuales.
- Razonamiento CoT: las filas SFT incluyen cadenas de razonamiento emparejadas, por lo que el modelo esta expuesto a razonamiento paso a paso.
- Capacidades heredadas de Qwen3-VL-4B-Instruct: al ser un fine-tuning del modelo base, conserva sus capacidades generales de vision-lenguaje, aunque no se documentan en la model card.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles.

## Casos de uso

- Reproduccion del pipeline CFCamo: usar este checkpoint como inicializacion para entrenar las etapas RL (LoRA o full FT) con el repositorio de GitHub y el dataset CF-COD, tal como describe la model card.
- Investigacion en deteccion de objetos camuflados: evaluar el comportamiento detect-or-abstain en el benchmark CF-COD y comparar con los checkpoints RL publicados.
- Estudio de abstencion en modelos vision-lenguaje: analizar como un SFT pequeno (1000 filas) ensena al modelo a rechazar detecciones cuando el objetivo no esta presente.
- Generacion de datos sinteticos de entrenamiento: usar el modelo para producir descripciones o etiquetas de imagenes con objetos camuflados en pipelines de aumento de datos.
- Prototipado de sistemas de inspeccion visual: en entornos controlados, desplegar el modelo para tareas de localizacion donde sea preferible una abstencion a una deteccion falsa.
- Base para fine-tuning en dominios especificos: al ser Apache-2.0 y 4B, sirve como punto de partida para adaptar la deteccion a otros dominios con pocos datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los numeros principales del paper corresponden a los checkpoints RL (cfcamo-rl-lora y cfcamo-rl-full), no a este checkpoint SFT.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9 GB en fp16 para 4.437 millones de parametros (sin contar activaciones ni procesador de vision); el repo pesa 8.9 GB en safetensors.
- GPU recomendadas: A100 o H100 para entrenamiento RL multi-GPU; una RTX 4090 (24 GB) es suficiente para inferencia en fp16 y para el entrenamiento LoRA en una sola GPU segun la model card.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12-16 GB de VRAM en fp16; con cuantizacion a 8 bits o 4 bits cabria en GPUs de 8 GB, aunque la cuantizacion no esta documentada.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), vLLM y TGI como alternativas compatibles con modelos Qwen3-VL; llama.cpp/Ollama no estan documentados para esta variante.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CFCamo-SFT-4B | 4.437 M | no disponible | Deteccion de objetos camuflados (detect-or-abstain) | Apache-2.0 | Hugging Face |
| Qwen3-VL-4B-Instruct (base) | ~4B | no disponible | Vision-lenguaje general | Apache-2.0 | Hugging Face |
| CFCamo-RL-LoRA | ~4B + adaptador | no disponible | COD con RL | Apache-2.0 | Hugging Face |
| CFCamo-RL-Full | ~4B | no disponible | COD con RL full FT | Apache-2.0 | Hugging Face |

La comparativa con modelos de deteccion de objetos camuflados especializados (por ejemplo, detectores CNN dedicados) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: no es el modelo final del paper; los resultados principales requieren las etapas RL. Usarlo solo puede dar un rendimiento inferior al reportado.
- Dominio estrecho: entrenado especificamente para deteccion de objetos camuflados con esquema detect-or-abstain; su comportamiento fuera de ese dominio no esta documentado.
- Solo ingles: la model card declara unicamente el idioma ingles.
- Datos de entrenamiento pequenos: 1000 filas SFT y 1 epoca; riesgo de sobreajuste al esquema de salida y de alucinacion en dominios no vistos.
- Sesgos: no se documentan sesgos conocidos, pero al heredar Qwen3-VL-4B-Instruct puede arrastrar los sesgos del modelo base.
- Licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset CF-COD.
- Contexto y cuantizacion: no documentados; verificar antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cfcamo/cfcamo-sft-4b
- Checkpoint RL LoRA: https://huggingface.co/cfcamo/cfcamo-rl-lora
- Checkpoint RL full FT: https://huggingface.co/cfcamo/cfcamo-rl-full
- Dataset CF-COD: https://huggingface.co/datasets/cfcamo/CF-COD
- Codigo y receta de entrenamiento: https://github.com/suhang2000/CFCamo
- Paper (arXiv): https://arxiv.org/abs/2606.11231
- Paper (DOI): https://doi.org/10.1109/TMM.2026.3761066
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
