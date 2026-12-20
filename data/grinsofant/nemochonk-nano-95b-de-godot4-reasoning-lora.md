# Grinsofant/NemoChonk-Nano-95B-DE-Godot4-Reasoning-LoRA

## Resumen

NemoChonk-Nano-95B-DE-Godot4-Reasoning-LoRA es un adaptador LoRA publicado por Grinsofant sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un Mixture of Experts (MoE) de 95,2 mil millones de parametros totales y 6,7 mil millones activos. El adaptador especializa el modelo base en tres frentes: razonamiento nativo en aleman con etiquetas think, generacion y depuracion de GDScript tipado estaticamente para Godot Engine 4 (4.3+), y razonamiento paso a paso en codigo y logica.

La relevancia tecnica del proyecto esta en su metodo de entrenamiento: el adaptador se entreno integramente en VRAM de una unica GPU RTX PRO 6000 Blackwell de 96 GB (67,6 GB de pico, sin offload a CPU) mediante un kernel Triton fusionado de gather y dequantizacion MXFP4, y puede fusionarse en un paquete nativo Basalt de 56 GiB en unos 90 segundos para servir a 182,5 tok/s en una RTX 5090M de 24 GB. El adaptador esta bajo licencia Apache 2.0 y soporta aleman e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) sobre Mistral 5 Nano; pesos nativos MXFP4 |
| Parametros totales | 95,2B (modelo base) |
| Parametros activos | 6,7B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (formato nativo de los expertos enrutados), BF16 (desempaquetado), paquete Basalt v3 MXFP4 |
| Idiomas soportados | Aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | LoRA (adaptador), safetensors; paquete Basalt `.basalt` tras fusion; libreria `custom` |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95,2B parametros totales con 6,7B activos, distribuido en 28 capas MoE con 512 expertos enrutados por capa (14.336 expertos en total). Los pesos de los expertos residen en formato MXFP4 nativo (47,92 GB), lo que reduce drasticamente el requisito de memoria frente a un desempaquetado a BF16 (180,4 GB). El adaptador LoRA se entrena sobre esta representacion sin desempaquetar los expertos, usando un kernel Triton fusionado de gather y dequantizacion MXFP4 con un coste de 1,59 ms por chunk y resultado bit-exacto.

El entrenamiento se realizo en una unica RTX PRO 6000 Blackwell de 96 GB con 67,6 GB de pico de VRAM y cero offload a CPU, y alcanzo el paso 1192. Los datos de entrenamiento combinan datasets de razonamiento multilingue (Dolci-Think-SFT, EuroMultiSynth-Instruct, Dolci-Instruct-SFT, Nemotron-Multilingual-Reasoning) con datasets especificos de Godot 4 y GDScript (matzejo/godot-lora-dataset, 0xRavenBlack/godot-gamedev-instruct, arunsrajan/godot-reasoning-examples, arunsrajan/godot-docs-dataset) y trazas de razonamiento y depuracion de codigo (SmartCode-Fable-5, claude-fable-5-code, Fable-5-Chat, fable-5-coding-and-debugging-traces). No se especifica el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento paso a paso en aleman e ingles, con etiquetas think nativas en aleman (91,7% en el conjunto de evaluacion de razonamiento DE + Godot 4).
- Generacion de codigo GDScript tipado estaticamente para Godot Engine 4 (4.3+), con cero violaciones de API de Godot 3 en la suite de evaluacion.
- Depuracion y razonamiento sobre codigo y logica, con trazas de chain-of-thought.
- Razonamiento matematico en aleman (MGSM-DE) e ingles (GSM8K-EN).
- Conocimiento general y STEM en aleman (MMMLU-DE) e ingles (MMLU-EN, MMLU-Pro, ARC-Challenge, HellaSwag).
- Comprension lectora en aleman (Belebele-DE).
- Generacion de codigo Python (HumanEval).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Desarrollo de videojuegos en Godot 4: el adaptador genera y corrige GDScript tipado estaticamente con conocimiento de la API de Godot 4.3+, lo que permite asistir en la escritura de scripts de gameplay, sistemas de fisica y UI sin las alucinaciones de API de Godot 3 tipicas de modelos generalistas.
- Asistencia tecnica en aleman para equipos de desarrollo: el modelo mantiene razonamiento nativo en aleman con etiquetas think, adecuado para documentacion tecnica, revision de codigo y explicaciones paso a paso en ese idioma.
- Razonamiento matematico y logico en aleman: con MGSM-DE al 95,0% de exact match, es util para tutoria y resolucion de problemas en entornos educativos germanoparlantes.
- Depuracion de codigo con trazas de razonamiento: los datasets de trazas de depuracion permiten al modelo explicar la causa de un error y proponer una correccion paso a paso, util en pipelines de revision de codigo.
- Servicio de inferencia de bajo coste en GPU consumer: al fusionarse en un paquete Basalt de 56 GiB y servirse a 182,5 tok/s en una RTX 5090M de 24 GB, es viable para despliegues en hardware de gama alta consumer.
- Evaluacion comparativa de fine-tuning eficiente en MoE: el proyecto documenta un metodo reproducible de entrenamiento LoRA sobre expertos MXFP4 en una sola GPU, util como referencia para investigadores que quieran adaptar modelos MoE grandes sin cluster multi-GPU.

## Benchmarks y rendimiento

Perplejidad en validacion held-out (194 muestras no vistas, 121.662 tokens supervisados, RTX PRO 6000 Blackwell):

| Dominio | Tokens | Base (Loss / PPL) | Fine-Tuned (Loss / PPL) | Mejora |
|---|---:|---:|---:|---:|
| Global (194 muestras) | 121.662 | 1,1934 / 3,298 | 0,9149 / 2,497 | -24,3% PPL |
| Aleman (83 muestras) | 83.003 | 1,2353 / 3,439 | 0,9450 / 2,573 | -25,2% PPL |
| Godot 4 / GDScript (69 muestras) | 13.730 | 1,4739 / 4,366 | 1,0865 / 2,964 | -32,1% PPL |
| Razonamiento y codigo (42 muestras) | 24.929 | 0,8995 / 2,458 | 0,7204 / 2,055 | -16,4% PPL |

Suite oficial de 11 benchmarks (4.552 evaluaciones, doble RTX 5090M 24 GB, Basalt v3 MXFP4, temperature=0,0):

| Benchmark | Categoria | N | Base 95B | Fine-Tuned 95B | Delta | McNemar p |
|---|---|---:|---:|---:|---:|---:|
| MMMLU-DE | Conocimiento y STEM en aleman | 300 | 67,7% | 73,0% | +5,33 pp | 0,0090 |
| Belebele-DE | Comprension lectora en aleman | 300 | 91,7% | 90,3% | -1,34 pp | 0,2891 |
| MMLU-EN | Conocimiento en ingles (olvido) | 300 | 76,7% | 76,7% | 0,00 pp | 1,0000 |
| MMLU-Pro | Opcion multiple dificil EN (olvido) | 250 | 57,2% | 55,2% | -2,00 pp | 0,4421 |
| ARC-Challenge | Razonamiento cientifico EN (olvido) | 250 | 95,6% | 94,0% | -1,60 pp | 0,2188 |
| HellaSwag | Sentido comun EN (olvido) | 250 | 77,6% | 77,6% | 0,00 pp | 1,0000 |
| TruthfulQA MC1 | Factualidad / alucinaciones | 250 | 76,0% | 75,6% | -0,40 pp | 1,0000 |
| HumanEval | Codigo Python (pass@1) | 164 | 93,3% | 90,8% | -2,44 pp | 0,4240 |
| MGSM-DE | Matematicas en aleman (EM) | 100 | 95,0% | 95,0% | 0,00 pp | 1,0000 |
| GSM8K-EN | Matematicas en ingles (olvido) | 100 | 97,0% | 98,0% | +1,00 pp | 1,0000 |
| Suite Godot 4 + DE Reasoning | 6 Godot 4 + 6 DE logica/mate (6.144 tok) | 12 | 91,7% | 91,7% | -48,9% tokens, 1,96x mas rapido | 1,0000 |

Notas del autor: ningun benchmark en ingles o general muestra olvido catastrofico estadisticamente significativo (p > 0,21 en todos). En la suite de 12 tareas Godot 4 y razonamiento DE, el base consumio de media 2.326,5 tokens (103,5 s, 1 truncamiento a 6.144 tokens, 75% de etiquetas think en aleman) frente a 1.188,0 tokens (52,8 s, 0 truncamientos, 91,7% de etiquetas think nativas en aleman) del fine-tuned, con la misma tasa de acierto 6/6 en Godot 4 y cero violaciones de API de Godot 3. En MGSM-DE con esfuerzo bajo, el razonamiento nativo en aleman paso de 6% a 21% (3,5x).

## Requisitos de hardware

- Entrenamiento: una unica RTX PRO 6000 Blackwell de 96 GB con 67,6 GB de pico de VRAM y cero offload a CPU, gracias al kernel Triton MXFP4 fusionado.
- Inferencia con paquete Basalt fusionado: 56 GiB de almacenamiento, servido a 182,5 tok/s en una RTX 5090M de 24 GB (Olares One).
- El modelo base en MXFP4 ocupa 47,92 GB; el desempaquetado a BF16 requiere 180,4 GB (4-8 GPU de 80 GB), por lo que no es viable en GPU consumer sin la representacion MXFP4 o Basalt.
- Opciones de despliegue documentadas: paquete nativo Basalt v3 MXFP4 y scripts de evaluacion del repositorio GitHub del autor. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 182,5 tok/s con Basalt en RTX 5090M; en la suite de razonamiento, 52,8 s de media por tarea con el fine-tuned frente a 103,5 s del base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-DE-Godot4-Reasoning-LoRA (este) | 95,2B totales / 6,7B activos | no disponible | MMMLU-DE 73,0%, MGSM-DE 95,0%, HumanEval 90,8% | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B totales / 6,7B activos | no disponible | MMMLU-DE 67,7%, MGSM-DE 95,0%, HumanEval 93,3% | no disponible en la informacion | Hugging Face |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable documentado es el propio modelo base, sobre el que el adaptador mejora MMMLU-DE en +5,33 pp y reduce la perplejidad en Godot 4/GDScript un 32,1%, manteniendo el rendimiento en el resto de benchmarks dentro del margen estadistico.

## Limitaciones y advertencias

- El adaptador solo cubre aleman e ingles; no hay soporte documentado para otros idiomas.
- El modelo base tiene 95,2B parametros totales: sin la representacion MXFP4 o el paquete Basalt, el despliegue requiere 180,4 GB en BF16 y multiples GPU de 80 GB.
- El proyecto tiene 0 descargas y 0 likes en Hugging Face en el momento de la ficha, y la model card no incluye informacion sobre sesgos, datos de RLHF/DPO ni contexto maximo.
- Aunque no se detecta olvido catastrofico estadisticamente significativo, HumanEval cae -2,44 pp y MMLU-Pro -2,00 pp; conviene validar en produccion si la carga principal es codigo Python o conocimiento general en ingles.
- El autor documenta que el modelo base fallaba el formato de instruccion de letra unica en aleman en 28/300 preguntas (90,7% de cumplimiento); el fine-tuned alcanza 300/300, pero conviene monitorizar el cumplimiento de formato en produccion.
- Licencia Apache 2.0 en el adaptador; la licencia del modelo base no se detalla en la informacion proporcionada, por lo que debe verificarse antes de uso comercial.
- Riesgo de alucinacion no cuantificado mas alla de TruthfulQA MC1 (75,6%), sin datos especificos para generacion de codigo GDScript fuera de la suite del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Grinsofant/NemoChonk-Nano-95B-DE-Godot4-Reasoning-LoRA
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio GitHub (receta, motor de entrenamiento y scripts de evaluacion): https://github.com/batschu/NemoChonk-Nano-95B-DE-Godot4-Reasoning-LoRA
- Write-up de receta y benchmarks: https://batschu.com/recipes/mistral-5-nano-95b-de-godot4-lora/
