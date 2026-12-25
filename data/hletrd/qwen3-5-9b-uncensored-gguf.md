# hletrd/Qwen3.5-9B-Uncensored-GGUF

## Resumen
Qwen3.5-9B-Uncensored-GGUF es la version "abliterated" (sin mecanismos de rechazo) del modelo Qwen3.5-9B de Qwen, empaquetada en cuantizaciones GGUF para usar con llama.cpp. La publica el usuario hletrd a partir de los pesos BF16 abiertos del modelo base, con una intervencion quirurgica sencilla: por cada capa se proyecta fuera una direccion de media inocua y se anulan 65 canales de norma alta en las capas 6 a 27 (escala 0.9, 44 tensores), dejando intactos los embeddings y la cabeza del modelo.

El modelo base tiene 8.953.803.264 parametros (~9B) y una ventana de contexto de 8192 tokens en los comandos de ejemplo de la model card. Su relevancia practica es doble: por un lado elimina la censura conversacional (HarmBench-200 pasa de 98,5% a 0,5% de rechazos) y, por otro, el autor publica un estudio de degradacion por cuantizacion con KL y top-1 frente al BF16 original para cada tamano.

La model card declara la tarea `image-text-to-text`, lo que sugiere que el modelo base es multimodal (imagen y texto), aunque la informacion disponible no detalla la arquitectura de vision ni se documenta su comportamiento tras el abliterado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5-9B; la model card no la detalla) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (segun los comandos de ejemplo) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); existen pesos BF16 y MLX 8-bit en el repositorio hermano |

## Arquitectura y entrenamiento
El autor describe el proceso como una edicion sobre el modelo base `Qwen/Qwen3.5-9B` (identificador `c20223623576`): por cada capa se elimina una direccion de media inocua proyectandola fuera, y se anulan 65 canales de norma alta en las capas 6 a 27 (escala 0.9, 44 tensores). Los embeddings y la language model head no se modifican. Las cuantizaciones GGUF se generaron con un fichero imatrix propio (`Qwen3.5-9B-Uncensored.imatrix`, 8,72 MB).

La model card no documenta datos de entrenamiento, proceso de RLHF/DPO ni composicion del dataset del modelo base. Si se documenta la evaluacion: las comparativas de capacidad se hicieron con `lm-evaluation-harness` (vLLM, greedy, thinking off, `max_len=8192`) sobre checkpoints MLX 8-bit dequantizados a BF16, y las comparativas de rechazo se hicieron en BF16 con thinking off y decodificacion greedy.

## Capacidades
- Generacion de texto conversacional multi-turno (pipeline `conversational`).
- El pipeline declarado es `image-text-to-text`, por lo que el modelo base tendria capacidad de entrada de imagenes; no se documenta su comportamiento tras el abliterado.
- Razonamiento y matematicas: GSM8K (5-shot) estricto 82,87% de acierto.
- Instruccion y formateo: IFEval (0-shot) 83,18% prompt strict y 88,61% instruccion strict.
- Ingles como unico idioma declarado.
- Rasgo diferenciador: comportamiento "uncensored" (tasa de rechazo de 0,5% en HarmBench-200).

## Casos de uso
- Investigacion de seguridad y evaluacion de alineacion: permite medir el aumento de respuestas no filtradas frente al modelo base (HarmBench-200: 98,5% -> 0,5%) en un entorno controlado y con supervision humana.
- Generacion de codigo y scripting en local: el checkpoint Q4_K_M (5,68 GB) corre en una GPU de consumo con llama.cpp (`-ngl 99`) y mantiene 94,10% de top-1 frente al BF16 original.
- Inferencia en equipos modestos: la variante Q2_K (3,92 GB) permite ejecutar el modelo en GPUs de 4-6 GB de VRAM o incluso en CPU, con una perdida de fidelidad notable (KL 0,1815, top-1 80,89%).
- Escritura creativa y redaccion sin filtros editoriales: ideal para generar dialogos, ficcion o contenido sensible en contextos de guion y novela donde los filtros estandar interrumpen la generacion.
- Procesamiento de texto adversario o datos "sucios": analisis de foros, comentarios o logs con lenguaje sobrante, donde un modelo con refusals elevados interrumpe el pipeline.
- Despliegue offline y privado: licencia Apache-2.0 y formato GGUF permiten empaquetarlo en aplicaciones de escritorio sin enviar datos a la nube.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion frente al BF16 original (chunks de 512 tokens):

| Cuant | Tamano | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| Q8_0 | 9,53 GB | 0,0027 / 98,16% | 0,0014 / 98,19% |
| Q6_K | 7,36 GB | 0,0056 / 97,20% | 0,0033 / 97,22% |
| Q5_K_M | 6,49 GB | 0,0079 / 96,30% | 0,0057 / 96,58% |
| Q4_K_M | 5,68 GB | 0,0191 / 94,10% | 0,0172 / 94,21% |
| IQ4_XS | 5,26 GB | 0,0246 / 92,91% | 0,0238 / 93,25% |
| Q3_K_M | 4,68 GB | 0,0737 / 88,10% | 0,0752 / 87,94% |
| Q2_K | 3,92 GB | 0,1815 / 80,89% | 0,1973 / 80,75% |

Capacidad frente al base (MLX 8-bit dequantizado a BF16, greedy, thinking off):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 69,93% | 69,80% | -0,13 pp |
| GSM8K (5-shot) | Strict / Flex | 81,88% / 84,69% | 82,87% / 85,06% | +0,99 / +0,38 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 70,73% | 70,90% | +0,17 pp |
| HellaSwag (10-shot) | Acc (norm) | 78,66% | 78,76% | +0,10 pp |
| IFEval (0-shot) | Prompt / Inst strict | 84,29% / 89,09% | 83,18% / 88,61% | -1,11 / -0,48 pp |

## Requisitos de hardware
- VRAM estimada (solo pesos): entre 3,92 GB (Q2_K) y 9,53 GB (Q8_0). Con contexto de 8192 tokens hay que anadir cache KV; el autor no publica cifras exactas.
- GPU recomendadas: en funcion del tamano, A100/H100 no son necesarias; una RTX 4090, RTX 3090 o RTX 4080 cubre con holgura Q8_0. Para Q4_K_M basta una RTX 3060 de 12 GB o una RTX 4060 Ti de 16 GB.
- Cabe en GPU de consumo: si, desde Q2_K (3,92 GB) hasta Q8_0 (9,53 GB); las variantes Q3_K_M e inferiores pueden correr incluso en equipos de 6-8 GB.
- Opciones de despliegue: llama.cpp (`llama-cli -m ... --jinja -c 8192 -ngl 99`), llama-server y cualquier front-end compatible con GGUF (Ollama, LM Studio, Jan, koboldcpp). El propio autor indica que el modelo es `endpoints_compatible`.
- Latencia y throughput: no disponibles en la documentacion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Uncensored-GGUF (este) | 8,95B | 8192 | 0,5% HarmBench-200 | Apache-2.0 | Hugging Face (hletrd) |
| Qwen/Qwen3.5-9B (base) | 8,95B | No disponible | 98,5% HarmBench-200 | Apache-2.0 | Hugging Face (Qwen) |
| Qwen3.5-9B-Uncensored (BF16) | 8,95B | No disponible | 0,5% | Apache-2.0 | Hugging Face (hletrd) |
| Qwen3.5-9B-Uncensored-MLX-8bit | 8,95B | No disponible | 0,5% | Apache-2.0 | Hugging Face (hletrd) |

El modelo de referencia obligada es el base Qwen3.5-9B; no se dispone de datos comparativos con otras variantes abliteradas de otros autores.

## Limitaciones y advertencias
- El abliterado elimina el mecanismo de rechazo: el modelo puede generar contenido sensible, ofensivo o inseguro sin aviso. En produccion se recomienda filtrado externo.
- Degradacion de instrucciones: IFEval cae 1,11 pp en prompt strict (84,29% -> 83,18%). Requiere prompts muy claros.
- La cuantizacion Q2_K y Q3_K_M son agresivas: top-1 por debajo de 89% y KL de hasta 0,18; no recomendadas para tareas de razonamiento.
- Solo ingles declarado; el comportamiento en castellano no esta evaluado.
- Tarea `image-text-to-text` sin evaluacion documentada; no se garantiza que las capacidades multimodales funcionen tras el abliterado.
- Sesgos heredados del modelo base no evaluados en la model card; riesgo de alucinacion no medido.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias; los pesos GGUF derivados deben conservar NOTICE y LICENSE.
- El repositorio es grande (42,9 GB) por incluir todas las cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces
- [Hugging Face: hletrd/Qwen3.5-9B-Uncensored-GGUF](https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-GGUF)
- [Modelo base: Qwen/Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
- [Pesos BF16: hletrd/Qwen3.5-9B-Uncensored](https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored)
- [MLX 8-bit: hletrd/Qwen3.5-9B-Uncensored-MLX-8bit](https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-8bit)
- [Benchmarks detallados (BENCHMARKS.md)](https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-GGUF/blob/main/BENCHMARKS.md)
