# JS2498/qwen3-0.6b-lora-variants-lr-sweep

## Resumen

Este repositorio no contiene un modelo generativo nuevo, sino una coleccion de 24 adaptadores LoRA de rango 128 entrenados sobre Qwen3-0.6B-Base para reproducir la Tabla 7 del articulo "Learning rate matters for LoRA" (arXiv 2602.04998v2). El autor, JS2498, fine-tunea cinco variantes de LoRA (LoRA, DoRA, PiSSA, MiLoRA e Init[AB]) sobre 100.000 ejemplos de MetaMath, cada una con la tasa de aprendizaje optima que reporta el paper, tres semillas por variante, mas ejecuciones adicionales con tasas vecinas para LoRA y PiSSA.

El objetivo es permitir comparar el comportamiento de las distintas inicializaciones de LoRA sin necesidad de reentrenar, estudiar como la inicializacion cambia lo que aprende el adaptador, o disponer de una linea base reproducible para nuevas variantes de LoRA a esta escala. El modelo base es Qwen3-0.6B-Base, un transformer decoder-only de 0,6 mil millones de parametros con licencia Apache-2.0.

La relevancia actual reside en que la reproduccion se declara verificada: una vez que cada metodo opera en su propia tasa de aprendizaje optima, las cinco variantes alcanzan el mismo pico dentro de 1,0 punto de LoRA, mientras que PiSSA con la tasa de LoRA cae 5,5 puntos. Esto aporta evidencia empirica sobre la sensibilidad de las variantes de LoRA a la tasa de aprendizaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptadores LoRA de rango 128 sobre q, k, v, o, gate, up, down |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B-Base); tamano de adaptador no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (longitud maxima de entrenamiento: 512 tokens) |
| Tipos de cuantizacion | no disponible (adaptadores en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT en bf16); bases residuales en bf16 safetensors |

## Arquitectura y entrenamiento

El modelo base es Qwen3-0.6B-Base, un transformer decoder-only. Sobre el se aplican adaptadores LoRA de rango 128 con alpha 128 sobre las proyecciones q, k, v, o, gate, up y down, dropout 0. Se entrenan cinco variantes: LoRA estandar, DoRA, PiSSA, MiLoRA e Init[AB]. PiSSA, MiLoRA e Init[AB] modifican los pesos base en la inicializacion (restan el adaptador inicial de W), por lo que requieren una base residual propia que se incluye en el repositorio.

El entrenamiento usa el codigo de los autores del paper (yuang-lee/lr-matters-lora en el commit d007318) sin cambios, con la configuracion de la Tabla 7: dataset fxmeng/pissa-dataset (split metamath, primeras 100.000 filas, revision d4746ce), 1 epoch (1.563 pasos), batch global 64, schedule coseno con 3% de warmup, AdamW, weight decay 0, gradient clipping 1.0, longitud maxima 512, DeepSpeed ZeRO-2 en bf16. Se ejecuto en 1 H100 con batch 16 x acumulacion 4, en lugar de 4 GPUs x 4 x 4 del paper, manteniendo los mismos 64 ejemplos por paso. Los adaptadores se guardan en bf16 (el paper indica fp32, pero el setup de DeepSpeed de los autores castea el modelo completo a bf16). La semilla solo cambia la inicializacion del adaptador; el orden de datos esta fijado (semilla 42). Para PiSSA y MiLoRA la inicializacion es un fichero cacheado compartido por todas las semillas, por lo que sus semillas solo difieren por no determinismo de GPU.

La evaluacion sigue el pipeline de los autores: merge en CPU, vLLM 0.10.1.1 con decodificacion greedy, maximo 1.024 tokens nuevos, y sus parsers de respuesta, sobre el conjunto de test completo de GSM8K (1.319) y MATH (5.000).

## Capacidades

- Generacion de texto y razonamiento matematico: los adaptadores estan fine-tuneados sobre MetaMath, por lo que mejoran la resolucion de problemas aritmeticos y de razonamiento paso a paso en el formato de prompt de los autores.
- Resolucion de problemas GSM8K y MATH: evaluados explicitamente sobre ambos conjuntos.
- Reproduccion de variantes de LoRA: permite comparar LoRA, DoRA, PiSSA, MiLoRA e Init[AB] sin reentrenar.
- Estudio de inicializacion: util para analizar como la inicializacion de LoRA afecta al aprendizaje.
- Linea base para nuevas variantes: sirve como referencia a escala 0,6B.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Comparacion de variantes de LoRA sin reentrenar: cargar los adaptadores de cada metodo y evaluar sobre GSM8K/MATH para contrastar el comportamiento de LoRA, DoRA, PiSSA, MiLoRA e Init[AB] con los mismos datos y configuracion.
- Estudio de sensibilidad a la tasa de aprendizaje: usar las ejecuciones con tasas vecinas (1.12e-4, 3.56e-4 para LoRA; 1.12e-5, 3.56e-5 para PiSSA) para analizar como varia la precision con el learning rate.
- Investigacion sobre inicializacion de adaptadores: los adaptadores y bases residuales permiten estudiar como PiSSA, MiLoRA e Init[AB] modifican los pesos base y que aprende cada variante.
- Linea base para nuevas variantes de LoRA: comparar una nueva propuesta contra estos 24 adaptadores en el mismo benchmark y escala (0,6B, rango 128, 100k MetaMath).
- Reproduccion y verificacion de resultados: contrastar los scores reportados (media GSM8K/MATH) con los del paper para validar la reproducibilidad.
- Fine-tuning educativo o de bajo coste: el modelo base de 0,6B con adaptadores de rango 128 cabe en GPUs de consumo y sirve para experimentar con PEFT a bajo coste.
- Analisis de estabilidad entre semillas: las tres semillas por variante permiten medir la desviacion tipica de cada metodo (por ejemplo, LoRA 49,87 ± 0,19 frente a PiSSA con tasa de LoRA 43,70 ± 0,59).

## Benchmarks y rendimiento

Media de precision en GSM8K y MATH (%, decodificacion greedy con vLLM), en la tasa de aprendizaje optima de cada metodo, semillas 1/2/3:

| Metodo | LR | Semillas 1/2/3 | Media ± sd | Paper |
|---|---|---|---|---|
| LoRA | 2e-4 | 49,79 / 50,09 / 49,73 | 49,87 ± 0,19 | 49,60 |
| DoRA | 1,12e-4 | 49,33 / 49,74 / 49,24 | 49,44 ± 0,27 | 49,45 |
| PiSSA | 2e-5 | 49,44 / 49,05 / 49,18 | 49,22 ± 0,19 | 49,43 |
| InitAB | 1,12e-4 | 49,05 / 49,15 / 49,46 | 49,22 ± 0,22 | 49,29 |
| MiLoRA | 6,32e-5 | 49,24 / 48,87 / 48,90 | 49,00 ± 0,21 | 49,17 |
| PiSSA (LR de LoRA) | 2e-4 | 43,07 / 44,23 / 43,80 | 43,70 ± 0,59 | 43,84 |

Otras ejecuciones (semilla 1 o tasas vecinas):

| Metodo | LR | Semilla | GSM8K | MATH | Media |
|---|---|---|---|---|---|
| LoRA | 1,12e-4 | 1 | 65,50 | 33,50 | 49,50 |
| LoRA | 3,56e-4 | 1 | 67,85 | 31,90 | 49,88 |
| LoRA | 3,56e-4 | 2 | 66,87 | 31,84 | 49,35 |
| LoRA | 3,56e-4 | 3 | 66,49 | 31,56 | 49,02 |
| PiSSA | 1,12e-5 | 1 | 65,20 | 32,30 | 48,75 |
| PiSSA | 3,56e-5 | 1 | 65,96 | 31,56 | 48,76 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,6B en bf16 ocupa aproximadamente 1,2 GB de pesos; en fp16 similar. Con adaptadores de rango 128 el incremento es pequeno. En cuantizacion de 8 bits o 4 bits (si se aplica al base) el consumo baja de 1 GB, aunque la informacion de cuantizacion no esta disponible en el repositorio.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en bf16; H100/A100 no son necesarias para inferencia, solo se usaron para entrenamiento (1 H100 en esta reproduccion).
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y similares con VRAM suficiente.
- Opciones de despliegue: transformers + PEFT (merge_and_unload), vLLM (usado en la evaluacion, version 0.10.1.1), llama.cpp/Ollama si se convierten los pesos a GGUF (no documentado en el repositorio), TGI (no documentado).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JS2498/qwen3-0.6b-lora-variants-lr-sweep | 0,6B (base) + adaptadores r128 | no disponible | Reproduccion de variantes LoRA sobre MetaMath | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-0.6B-Base | 0,6B | no disponible | Modelo base sin fine-tuning | Apache-2.0 | Hugging Face |
| fxmeng/pissa-dataset (dataset) | no aplica | no aplica | Dataset MetaMath usado para el entrenamiento | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada para establecer una comparativa de rendimiento con alternativas.

## Limitaciones y advertencias

- No es un modelo autonomo: son adaptadores PEFT que requieren el modelo base Qwen3-0.6B-Base (o las bases residuales incluidas) para funcionar.
- Las variantes PiSSA, MiLoRA e Init[AB] solo funcionan con su base residual correspondiente, no con el base original; cargar el adaptador sobre el base equivocado produce resultados incorrectos.
- El formato de prompt es especifico de los autores (plantilla con `### Instruction:` y `### Response:` sin salto de linea); usarlo de otra forma degrada los resultados.
- Entrenado solo sobre MetaMath (100k ejemplos) y evaluado solo en GSM8K y MATH: no hay evidencia de rendimiento en otras tareas.
- Longitud maxima de entrenamiento de 512 tokens; el contexto efectivo del modelo base no esta documentado en la informacion disponible.
- Riesgo de alucinacion inherente a un modelo de 0,6B en tareas de razonamiento fuera del dominio matematico.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Diferencias respecto al paper: los gaps a LoRA son aproximadamente el doble que los del paper porque su LoRA puntua 0,28 por encima del paper (todo en GSM8K); las tasas vecinas solo se buscaron para LoRA y PiSSA.
- Los adaptadores se guardan en bf16 aunque el paper indica fp32, por el setup de DeepSpeed de los autores.
- Las semillas de PiSSA y MiLoRA solo difieren por no determinismo de GPU (inicializacion cacheada compartida).
- Licencia Apache-2.0 permite uso comercial, pero las bases residuales son copias modificadas de Qwen3-0.6B-Base (Apache-2.0, equipo Qwen), por lo que se heredan sus terminos.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/JS2498/qwen3-0.6b-lora-variants-lr-sweep
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Dataset: https://huggingface.co/datasets/fxmeng/pissa-dataset
- Paper citado: arXiv 2602.04998v2 (no se proporciona URL directa en la informacion disponible)
- Codigo de los autores: yuang-lee/lr-matters-lora, commit d007318 (no se proporciona URL directa en la informacion disponible)
