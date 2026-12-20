# batschu/NemoChonk-Nano-95B-DE-Godot4-Reasoning-LoRA

## Resumen

NemoChonk-Nano-95B-DE-Godot4-Reasoning-LoRA es un adaptador LoRA publicado por el usuario batschu sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo MoE de 95,2B parametros totales y 6,7B activos etiquetado como "Mistral 5 Nano". El adaptador especializa el modelo base en tres frentes: razonamiento nativo en aleman con etiquetas think, generacion de GDScript tipado estaticamente para Godot Engine 4 y 4.3+, y razonamiento paso a paso de codigo y logica.

La relevancia tecnica del proyecto reside en su metodologia de entrenamiento: el autor entreno el LoRA enteramente en VRAM de una unica GPU de 96 GB (RTX PRO 6000 Blackwell), con un pico de 67,6 GB y sin offload a CPU, mediante un kernel Triton fusionado de gather y dequantizacion MXFP4. El adaptador es fusionable en un paquete nativo Basalt de 56 GiB en unos 90 segundos, lo que permite servir el modelo a 182,5 tok/s en una GPU consumer de 24 GB (RTX 5090M).

El modelo esta orientado a desarrolladores germanoparlantes que trabajan con Godot 4 y necesitan un asistente de codigo con razonamiento explicito en su idioma. La licencia es Apache 2.0 y los idiomas declarados son aleman e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), 28 capas MoE con 512 expertos enrutados por capa |
| Parametros totales | 95,2B (modelo base) |
| Parametros activos | 6,7B (A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo para expertos enrutados; el LoRA se fusiona en paquete Basalt MXFP4 |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | LoRA sobre modelo base; fusionable a paquete Basalt (.basalt) MXFP4 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 95,2B parametros totales y 6,7B activos, con 28 capas MoE que contienen 512 expertos enrutados cada una (14.336 expertos en total). Los expertos residen en formato MXFP4 (47,92 GB), lo que permite mantener el modelo en una unica GPU de 96 GB. El adaptador LoRA se entrena sobre esta representacion cuantizada sin descomprimir a BF16, que requeriria 180,4 GB y entre 4 y 8 GPUs de 80 GB con el stack NeMo AutoModel estandar.

El entrenamiento utiliza un kernel Triton fusionado de gather y dequantizacion MXFP4 con un coste de 1,59 ms por chunk y resultado bit-exacto. Los datasets declarados combinan corpus alemanes de instruccion y razonamiento (Dolci-Think-SFT, Dolci-Instruct-SFT, EuroMultiSynth-Instruct, Nemotron-Multilingual-Reasoning) con datasets especificos de Godot 4 y GDScript (godot-lora-dataset, godot-gamedev-instruct, godot-reasoning-examples, godot-docs-dataset) y trazas de razonamiento de codigo (SmartCode-Fable-5-Distill-CoT-Reasoning, claude-fable-5-code, Fable-5-Chat, fable-5-coding-and-debugging-traces). El adaptador final corresponde al step 1192.

## Capacidades

- Generacion de texto y razonamiento paso a paso en aleman e ingles, con etiquetas think nativas en aleman (91,7% de los tokens de razonamiento en el conjunto de evaluacion).
- Generacion de codigo GDScript tipado estaticamente para Godot Engine 4 y 4.3+, sin violaciones de API de Godot 3 en las pruebas realizadas.
- Razonamiento de codigo y logica con effort configurable (low, high).
- Capacidades multilingues limitadas a aleman e ingles.
- Razonamiento matematico en aleman (MGSM-DE) e ingles (GSM8K-EN).
- Conocimiento general y STEM en aleman (MMMLU-DE) e ingles (MMLU-EN, MMLU-Pro).
- Comprension lectora en aleman (Belebele-DE).
- Razonamiento cientifico (ARC-Challenge) y sentido comun (HellaSwag).
- No se declara soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de desarrollo en Godot 4 para equipos germanoparlantes: el modelo genera GDScript tipado estaticamente sin violaciones de API de Godot 3, lo que reduce el tiempo de revision manual de scripts generados en proyectos de videojuego.
- Generacion de codigo con razonamiento explicito en aleman: la presencia de etiquetas think nativas en aleman (91,7% frente al 75% del base) permite auditar el razonamiento del modelo en el idioma del equipo, util en entornos con requisitos de trazabilidad.
- Atencion tecnica y soporte a desarrolladores: el modelo responde consultas de conocimiento STEM y logica en aleman con una mejora de 5,33 puntos en MMMLU-DE respecto al base, adecuado para bases de conocimiento internas.
- Razonamiento matematico y logico en aleman: mantiene el 95% de exactitud en MGSM-DE con un 3,5x mas de razonamiento nativo en aleman en effort low, util para tutoria o validacion de calculos.
- Generacion de documentacion y ejemplos de codigo: el modelo puede producir ejemplos de GDScript con explicaciones paso a paso en aleman para documentacion tecnica de proyectos Godot.
- Evaluacion y depuracion de scripts: las trazas de razonamiento de codigo del dataset de entrenamiento permiten al modelo explicar errores logicos en scripts existentes antes de proponer correcciones.
- Despliegue en hardware consumer: al fusionarse en un paquete Basalt de 56 GiB, el modelo sirve a 182,5 tok/s en una RTX 5090M de 24 GB, lo que habilita prototipado local sin infraestructura de centro de datos.

## Benchmarks y rendimiento

Resultados de la suite oficial de 11 benchmarks (4.552 evaluaciones, temperature=0.0, Basalt v3 MXFP4 en RTX 5090M de 24 GB):

| Benchmark | Categoria | N | Base 95B | Fine-Tuned 95B | Delta | McNemar p |
|---|---|---:|---:|---:|---:|---:|
| MMMLU-DE | Conocimiento y STEM en aleman | 300 | 67,7% | 73,0% | +5,33 pp | 0,0090 |
| Belebele-DE | Comprension lectora en aleman | 300 | 91,7% | 90,3% | -1,34 pp | 0,2891 |
| MMLU-EN | Conocimiento en ingles (olvido) | 300 | 76,7% | 76,7% | 0,00 pp | 1,0000 |
| MMLU-Pro | Opcion multiple dificil en ingles | 250 | 57,2% | 55,2% | -2,00 pp | 0,4421 |
| ARC-Challenge | Razonamiento cientifico en ingles | 250 | 95,6% | 94,0% | -1,60 pp | 0,2188 |
| HellaSwag | Sentido comun en ingles | 250 | 77,6% | 77,6% | 0,00 pp | 1,0000 |
| TruthfulQA MC1 | Factualidad y alucinaciones | 250 | 76,0% | 75,6% | -0,40 pp | 1,0000 |
| HumanEval | Codigo Python (pass@1) | 164 | 93,3% | 90,8% | -2,44 pp | 0,4240 |
| MGSM-DE | Matematicas en aleman (EM) | 100 | 95,0% | 95,0% | 0,00 pp | 1,0000 |
| GSM8K-EN | Matematicas en ingles (olvido) | 100 | 97,0% | 98,0% | +1,00 pp | 1,0000 |
| Godot 4 + DE Reasoning Suite | 6 tareas Godot 4 y 6 de logica/matematicas en aleman | 12 | 91,7% | 91,7% | -48,9% tokens, 1,96x mas rapido | 1,0000 |

Perplejidad en validacion held-out (194 muestras no vistas, 121.662 tokens supervisados):

| Dominio | Tokens held-out | Base (Loss / PPL) | Fine-Tuned (Loss / PPL) | Mejora |
|---|---:|---:|---:|---:|
| Global (194 muestras) | 121.662 | 1,1934 / 3,298 | 0,9149 / 2,497 | -24,3% PPL |
| Aleman (83 muestras) | 83.003 | 1,2353 / 3,439 | 0,9450 / 2,573 | -25,2% PPL |
| Godot 4 / GDScript (69 muestras) | 13.730 | 1,4739 / 4,366 | 1,0865 / 2,964 | -32,1% PPL |
| Razonamiento y codigo (42 muestras) | 24.929 | 0,8995 / 2,458 | 0,7204 / 2,055 | -16,4% PPL |

Notas de ingenieria del autor: ninguna metrica de olvido catastrófico en ingles alcanza significacion estadistica (p > 0,21 en MMLU-EN, HellaSwag, TruthfulQA, ARC-Challenge, MMLU-Pro, HumanEval y GSM8K). La mejora en MMMLU-DE se atribuye a que el base fallaba el formato de respuesta de letra unica en 28 de 300 preguntas (90,7% de cumplimiento), mientras el fine-tuned alcanzo 300/300. En la suite Godot 4 y razonamiento en aleman con effort high, el base promedio 2.326,5 tokens (103,5 s, 1 truncamiento a 6.144 tokens, 75% de razonamiento en aleman) y el fine-tuned 1.188,0 tokens (52,8 s, 0 truncamientos, 91,7% de razonamiento nativo en aleman), con el mismo 6/6 de aprobados en Godot 4.

## Requisitos de hardware

- VRAM para entrenamiento del LoRA: 67,6 GB de pico en una unica GPU de 96 GB (RTX PRO 6000 Blackwell), sin offload a CPU.
- VRAM para inferencia: el modelo base en MXFP4 ocupa 47,92 GB; el paquete Basalt fusionado ocupa 56 GiB.
- GPU para entrenamiento: una RTX PRO 6000 Blackwell de 96 GB; el stack NeMo AutoModel estandar requeriria 180,4 GB en BF16 (4-8 GPUs de 80 GB).
- GPU para inferencia: una RTX 5090M de 24 GB (Olares One) sirve el paquete Basalt fusionado a 182,5 tok/s, segun el autor.
- No cabe en GPUs consumer de 24 GB sin la fusion a Basalt MXFP4; con la fusion, si cabe en 24 GB.
- Opciones de despliegue: paquete Basalt (.basalt) MXFP4 con el runtime Basalt; el autor no menciona vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 182,5 tok/s en RTX 5090M de 24 GB; en la suite de evaluacion, 52,8 s para 12 tareas (1.188 tokens) frente a 103,5 s del base (2.326,5 tokens).
- Fusion del LoRA a Basalt: aproximadamente 90 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-DE-Godot4-Reasoning-LoRA (este) | 95,2B totales / 6,7B activos | no disponible | MMMLU-DE 73,0%, MGSM-DE 95,0%, HumanEval 90,8% | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B totales / 6,7B activos | no disponible | MMMLU-DE 67,7%, MGSM-DE 95,0%, HumanEval 93,3% | no disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible en la informacion es contra el modelo base, que muestra la ganancia en aleman (+5,33 pp en MMMLU-DE, -25,2% PPL en aleman, -32,1% PPL en Godot 4) y la ausencia de olvido estadisticamente significativo en ingles. No se dispone de datos de modelos comparables de terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo hereda los sesgos del modelo base y de los datasets de entrenamiento.
- Riesgo de alucinacion: TruthfulQA MC1 se mantiene en 75,6% (frente a 76,0% del base), lo que indica que el fine-tuning no reduce el riesgo de alucinacion.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la informacion disponible; en la suite de evaluacion se observo un truncamiento a 6.144 tokens en el modelo base.
- Limitaciones de idioma: solo se declaran aleman e ingles; el rendimiento en otros idiomas no esta evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base (NemoChonk-Nano-95B-A7B-Preview) tiene licencia no disponible en la informacion, por lo que conviene verificar la compatibilidad antes de uso comercial.
- Caveats para produccion: el modelo es un adaptador LoRA de 0,1 GB que requiere el modelo base de 47,92 GB en MXFP4 y el runtime Basalt; la fusion a Basalt tarda unos 90 segundos. El modelo tiene 0 descargas y 0 likes en Hugging Face, sin validacion de la comunidad.
- Ligeras regresiones en benchmarks de ingles: MMLU-Pro -2,00 pp, HumanEval -2,44 pp, ARC-Challenge -1,60 pp, aunque ninguna con significacion estadistica (p > 0,21).
- El autor reporta que el modelo base fallaba el formato de respuesta de letra unica en aleman en 28 de 300 preguntas; el fine-tuned corrige este comportamiento, pero conviene validar el formato de salida en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/batschu/NemoChonk-Nano-95B-DE-Godot4-Reasoning-LoRA
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio GitHub con receta, motor de entrenamiento y scripts de evaluacion: https://github.com/batschu/NemoChonk-Nano-95B-DE-Godot4-Reasoning-LoRA
- Write-up de receta y benchmarks: https://batschu.com/recipes/mistral-5-nano-95b-de-godot4-lora/
- Datasets declarados: openeurollm/Dolci-Think-SFT-translated-decontaminated-v0.1, openeurollm/EuroMultiSynth-Instruct-decontaminated-v0.1, openeurollm/Dolci-Instruct-SFT-translated-decontaminated-v0.1, DGurgurov/Nemotron-Multilingual-Reasoning, matzejo/godot-lora-dataset, 0xRavenBlack/godot-gamedev-instruct, arunsrajan/godot-reasoning-examples, arunsrajan/godot-docs-dataset, mfielding92/SmartCode-Fable-5-Distill-CoT-Reasoning-1000x, PawanKrd/claude-fable-5-code, armand0e/Fable-5-Chat, DSFFGFG456/fable-5-coding-and-debugging-traces
