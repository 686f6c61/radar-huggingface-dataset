# Kiyobo/aillm-student-wiki-100m

## Resumen

`Kiyobo/aillm-student-wiki-100m` es un modelo de lenguaje causal en japones de aproximadamente 97 millones de parametros (96.612.864 exactos), desarrollado por Kiyobo como material didactico para el capitulo 12 del libro "AI Textbook: How LLMs Work" de Kiyoto Eto. Se trata de un modelo "estudiante" obtenido por destilacion de conocimiento (knowledge distillation) a partir de `llm-jp/llm-jp-3-3.7b` como profesor, entrenado desde inicializacion aleatoria sobre 60 millones de tokens de Wikipedia en japones.

El modelo emplea una arquitectura transformer decoder-only de estilo Llama con componentes estandar de los LLM modernos: RMSNorm, RoPE, GQA (8 cabezas de atencion y 2 cabezas KV), SwiGLU y pesos de entrada/salida compartidos. Al tener la misma forma que Llama, puede cargarse directamente como `LlamaForCausalLM`. Su relevancia es fundamentalmente educativa y de investigacion: demuestra que la destilacion de logits permite obtener un modelo pequeno con calidad notablemente superior al entrenamiento desde cero con los mismos datos, y sirve como referencia reproducible para estudiar el funcionamiento interno de un LLM.

No es un modelo de instrucciones ni un asistente: es un modelo de continuacion de texto entrenado unicamente con objetivo de modelado de lenguaje. No esta afiliado al proyecto LLM-jp ni es una version ligera oficial de LLM-jp-3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (RMSNorm, RoPE, GQA, SwiGLU, weight tying entrada/salida) |
| Parametros totales | 96.612.864 (de los cuales 50.987.008 corresponden a embeddings y salida compartidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | 32 bits (safetensors original), 4 bits Q4_K_M (GGUF) |
| Idiomas soportados | Japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `model.safetensors` (32 bits, transformers), `student.pt` (para el script del libro, ~386 MB), `gguf/main60_Q4_K_M.gguf` (4 bits, 68 MiB) |

Datos adicionales de arquitectura: 12 capas, `d_model` = 512, 8 cabezas de atencion, 2 cabezas KV, FFN de 2.048. Vocabulario del tokenizador de llm-jp-3 con 99.574 tokens (matriz de embeddings de 99.584 filas). Tamano del repositorio en el Hub: 0,8 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con las piezas habituales de los LLM actuales: normalizacion RMSNorm, embeddings posicionales rotatorios (RoPE), atencion con query grouping (GQA, 8 cabezas Q y 2 cabezas KV), capa feed-forward SwiGLU de dimension 2.048 y comparticion de pesos entre la matriz de embedding de entrada y la proyeccion de salida. Los pesos se inicializaron de forma aleatoria y se entrenaron desde cero; no se reutilizaron pesos del profesor.

El entrenamiento consistio en destilacion de logits desde `llm-jp/llm-jp-3-3.7b` en bf16 sin cuantizar. La funcion de perdida combina 0,5 x perdida de destilacion (sobre las 32 probabilidades mas altas del profesor, temperatura T=1) mas 0,5 x entropia cruzada contra el token correcto. Los datos son articulos de `wikimedia/wikipedia` `20231101.ja` (revision b04c8d1c) con mas de 200 caracteres, seleccionados aleatoriamente: 23.345 articulos, 60.000.000 tokens, una sola pasada (epoch). El entrenamiento uso pasos de 16.384 tokens (3.663 pasos), tasa de aprendizaje 1e-3 con 100 pasos de warmup y decaimiento coseno hasta 1e-4, optimizador AdamW con weight decay 0,1 y semilla 20261126. Todo el proceso se ejecuto en un Mac mini con Apple M6 de 24 GB usando PyTorch MPS.

## Capacidades

- Generacion de texto en japones por continuacion de prompt (modelado de lenguaje puro).
- Capacidad de modelado estadistico del japones derivada de Wikipedia: sintaxis, estilo enciclopedico y vocabulario general.
- No dispone de modo de instrucciones ni de ajuste por RLHF/DPO: no sigue ordenes ni mantiene rol de asistente.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso guiado ni comportamiento de agente.
- No dispone de modo "thinking" ni de etiquetas think.
- No tiene capacidades de vision, audio ni multimodalidad.
- Multilingue limitado: el entrenamiento es exclusivamente en japones; no hay datos en otros idiomas.
- Ventana de contexto de 1.024 tokens, adecuada solo para fragmentos cortos.

## Casos de uso

- Material didactico para ensenar el funcionamiento interno de un LLM: el modelo permite inspeccionar pesos, activaciones y logits de un transformer completo en un portatil, ya que 97M de parametros caben en CPU y en GPUs de consumo.
- Estudio de destilacion de conocimiento: sirve como caso de referencia para comparar curvas de perplejidad entre un estudiante destilado y uno entrenado desde cero con los mismos 60M de tokens (47,36 frente a 57,41 en Wikipedia).
- Experimentos de investigacion sobre modelos pequenos en japones: linea base reproducible para probar tecnicas de tokenizacion, inicializacion o regularizacion con presupuesto de computo minimo.
- Generacion de texto de continuacion en japones para demos y pruebas de infraestructura: util para validar pipelines de transformers, llama.cpp o TGI con un modelo de 68 MiB en cuantizacion Q4_K_M.
- Benchmarking de herramientas de inferencia en CPU: con 340 tokens/s en un Core i5-1240P y 125 MiB de memoria maxima, es adecuado para medir latencias y throughput de llama.cpp en hardware modesto.
- Educacion y talleres: permite que estudiantes entrenen, cuantizen y desplieguen un LLM completo de principio a fin en un equipo personal, algo inviable con modelos de miles de millones de parametros.
- Pruebas de cuantizacion: comparar la perdida de calidad entre el original en 32 bits y el GGUF Q4_K_M, que segun el autor es practicamente nula.

## Benchmarks y rendimiento

El autor publica valores de perplejidad (menor es mejor) medidos sobre un conjunto de validacion no visto durante el entrenamiento: 82 articulos de Wikipedia y 81 textos legales, con 200 ventanas de 1.024 tokens cada uno.

| Modelo | Perplejidad Wikipedia | Perplejidad textos legales |
|---|---|---|
| Este modelo (destilado, 60M tokens) | 47,36 | 25,26 |
| Mismo entrenamiento sin destilacion (60M tokens) | 57,41 | 32,61 |
| llm-jp-3-150m (oficial, 2,1 billones de tokens) | 27,92 | 5,36 |
| llm-jp-3-440m (oficial) | 18,37 | 4,07 |
| llm-jp-3-3.7b (profesor) | 10,29 | 2,84 |

La destilacion mejora la perplejidad frente al entrenamiento desde cero con los mismos datos, pero el modelo queda lejos de los modelos oficiales de LLM-jp, cuya diferencia principal es la cantidad de tokens de entrenamiento (2,1 billones frente a 60 millones). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

Rendimiento de inferencia medido por el autor: en Windows con un Core i5-1240P y 8 hilos de CPU, la version GGUF Q4_K_M genera aproximadamente 340 tokens por segundo con un uso maximo de memoria de unos 125 MiB.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en 32 bits (pesos de ~386 MB) y unos 68 MiB para el GGUF Q4_K_M; con overhead de ejecucion, menos de 0,5 GB en cualquier configuracion.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo no requiere A100, H100 ni RTX 4090. Funciona en CPU sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna, incluidas integradas, y tambien en CPU.
- Opciones de despliegue: transformers (`LlamaForCausalLM`), llama.cpp (GGUF Q4_K_M), Ollama (via GGUF), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en el Hub). El script `s08_generate.py` del libro usa `student.pt`.
- Latencia y throughput estimados: ~340 tokens/s en CPU Intel Core i5-1240P con 8 hilos y Q4_K_M; en GPU el throughput sera mayor, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad Wikipedia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 96,6M | 1.024 | 47,36 | CC BY-SA 4.0 | Hugging Face (safetensors, GGUF, .pt) |
| llm-jp-3-150m | ~150M | no disponible en la informacion | 27,92 | Apache 2.0 (modelo oficial LLM-jp) | Hugging Face |
| llm-jp-3-440m | ~440M | no disponible en la informacion | 18,37 | Apache 2.0 (modelo oficial LLM-jp) | Hugging Face |
| llm-jp-3-3.7b (profesor) | 3,7B | no disponible en la informacion | 10,29 | Apache 2.0 | Hugging Face |

La comparacion directa con los modelos oficiales de LLM-jp no es equivalente en presupuesto de entrenamiento: este modelo uso 60M de tokens frente a 2,1 billones del llm-jp-3-150m. Frente a un modelo del mismo tamano entrenado sin destilacion y con los mismos datos, la ventaja es clara (47,36 frente a 57,41 de perplejidad).

## Limitaciones y advertencias

- Alucinacion alta: el autor advierte explicitamente que el modelo escribe con frecuencia afirmaciones falsas y que su salida no debe usarse como fuente de hechos.
- Conocimiento temporal limitado: entrenado con Wikipedia en japones a fecha de noviembre de 2023.
- No es un modelo de instrucciones: no sigue ordenes, no mantiene conversaciones ni responde preguntas de forma dirigida; solo continua texto.
- Contexto muy corto (1.024 tokens), insuficiente para documentos largos o conversaciones multi-turno.
- Solo japones: no hay soporte para castellano ni otros idiomas.
- Licencia CC BY-SA 4.0: obliga a atribucion y a compartir obras derivadas bajo la misma licencia; puede ser restrictiva para uso comercial propietario. Ademas, los datos de entrenamiento (Wikipedia en japones) incluyen material bajo CC BY-SA 3.0 y GFDL.
- El tokenizador proviene de llm-jp-3 bajo Apache 2.0, con lo que coexisten dos licencias en el artefacto.
- No afiliado a LLM-jp: no debe presentarse como version ligera oficial del proyecto.
- Calidad muy inferior a modelos oficiales del mismo orden de magnitud: la brecha de perplejidad frente a llm-jp-3-150m (47,36 frente a 27,92) es sustancial.
- No apto para produccion en tareas que requieran fiabilidad factual, seguimiento de instrucciones o soporte multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kiyobo/aillm-student-wiki-100m
- Modelo profesor: https://huggingface.co/llm-jp/llm-jp-3-3.7b
- Dataset de entrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia
- Pagina de soporte del libro (script `s08_generate.py`): https://ai-books.jp/aillm/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
