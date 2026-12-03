# masahiroid/llm-jp-4.1-32b-a3b-thinking-Pyrite-2bit-MLX

## Resumen

llm-jp-4.1-32b-a3b-thinking-Pyrite-2bit-MLX es una cuantizacion de precision mixta de 2 y 3 bits, en formato MLX, del modelo llm-jp-4.1-32b-a3b-thinking desarrollado por el centro LLMC del Instituto Nacional de Informatica de Japon (NII). El modelo original es un transformer de mezcla de expertos (MoE) de 32.100 millones de parametros totales con unos 3.000 millones activos por token, orientado a generacion de texto y razonamiento en japones e ingles. Esta version reduce el peso de 64,3 GB en BF16 a 10,53 GB, lo que permite ejecutarlo integramente en la GPU de un Mac con 16 GB de memoria unificada.

La relevancia de esta ficha es practica: demuestra que un MoE de 32B puede caber en hardware de consumo Apple Silicon manteniendo una fidelidad razonable respecto al modelo de referencia. La cuantizacion no es uniforme: combina 2 y 3 bits por capa segun la sensibilidad de cada experto, con atencion, embeddings y cabeza de salida en 4 bits y el router en 8 bits. El resultado iguala en tamano a una cuantizacion uniforme de 2 bits pero con menor divergencia KL en japones, ingles y codigo.

Es un modelo "thinking": genera primero un razonamiento interno (etiquetas think) y despues la respuesta final, lo que alarga las generaciones tipicamente entre 1.000 y 3.000 tokens. La licencia es Apache 2.0, igual que el modelo base, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) |
| Parametros totales | 32.139.028.992 (~32,1B) |
| Parametros activos | ~3B (a3b, segun el nombre del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (la evaluacion usa 4.096 tokens) |
| Tipos de cuantizacion | Mezcla por capas: 2-bit y 3-bit (expertos), 4-bit grupo 64 (embeddings, LM head, atencion), 8-bit grupo 64 (router) |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 10,5 GB; pesos reales 9,81 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 128 expertos por capa segun la receta de cuantizacion descrita (cada capa almacena sus 128 expertos en un unico tensor). Los parametros totales ascienden a 32.139.028.992 y el sufijo a3b indica aproximadamente 3.000 millones de parametros activos por token. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

La innovacion tecnica de esta version es la cuantizacion por capas con precision mixta. Los expertos gate_proj y up_proj se almacenan en 2 bits con grupo 128, lo que libera espacio; ese espacio se reinvierte en elevar a 3 bits los tensores down_proj de 16 capas concretas (capas 14-16 y 19-31). La seleccion de esas 16 capas se hizo con una puntuacion de sensibilidad que combina la frecuencia de enrutamiento de cada experto, la norma de su salida y la reduccion del error de cuantizacion al pasar de 2 a 3 bits. La calibracion se realizo con texto generado por el propio modelo (chat y prosa en japones, ingles, codigo, uso de herramientas, traduccion y matematicas), y se compararon cuatro recetas candidatas sobre un conjunto de validacion separado.

## Capacidades

- Generacion de texto y razonamiento en japones e ingles.
- Modo de razonamiento explicito: escribe el razonamiento en el canal analysis y la respuesta en el canal final (etiquetas think).
- Generacion de codigo, con evaluacion especifica sobre secuencias de codigo.
- Razonamiento matematico y logico (incluido en los conjuntos de calibracion y en las pruebas de generacion).
- Uso de herramientas y tool calling (cubierto en la calibracion).
- Traduccion entre japones e ingles.
- Conversacion multi-turno mediante plantilla de chat.
- Capacidad de ejecucion integra en GPU de Apple Silicon gracias al formato MLX.

## Casos de uso

- Asistente conversacional en japones sobre hardware de consumo: un Mac con 16 GB de memoria unificada puede servir respuestas multi-turno con un pico de 10,1 GiB a 4.096 tokens de contexto, sin necesidad de GPU dedicada.
- Prototipado local de agentes con razonamiento: el modo thinking permite encadenar pasos de razonamiento y tool calling en un portatil, util para validar flujos antes de desplegar en servidor.
- Generacion y revision de codigo en local: el modelo mantiene buena fidelidad en codigo (KL de 0,353 y top-1 del 76,9 % frente a BF16), adecuado para autocompletado y explicacion de fragmentos en entornos sin conexion.
- Traduccion japones-ingles en pipelines editoriales: el modelo cubre ambos idiomas y puede integrarse en flujos de pre-traduccion con revision humana posterior.
- Educacion y divulgacion en japones: generacion de explicaciones de ciencia, historia o literatura, con la advertencia de que al ser 2 bits aumenta el riesgo de errores factuales.
- Investigacion sobre cuantizacion: sirve como referencia reproducible para estudiar el impacto de la precision mixta por capas en MoE, comparando con recetas uniformes y GGUF IQ1_M/IQ2_XXS.
- Despliegue en estaciones de trabajo Apple para tareas internas de bajo volumen donde el coste de GPU en nube no se justifica.

## Benchmarks y rendimiento

Evaluacion frente al modelo BF16 original sobre las mismas secuencias (32x256 tokens en japones, 16x256 en ingles y 16x256 en codigo). KL mide divergencia respecto a BF16 (menor es mejor); Top-1 mide coincidencia del token mas probable.

| Modelo | Tamano | KL ja / en / code | PPL ja / en / code | Top-1 ja / en / code |
|---|---|---|---|---|
| BF16 (referencia) | 64,3 GB | 0 | 5,77 / 5,52 / 4,63 | 100 % |
| Este modelo (Pyrite 2-bit MLX) | 10,53 GB | 0,416 / 0,435 / 0,353 | 6,99 / 6,42 / 5,56 | 73,9 % / 74,8 % / 76,9 % |
| MLX uniforme 2-bit/g64 | 10,53 GB | 0,435 / 0,462 / 0,378 | 7,14 / 6,59 / 5,71 | 73,2 % / 74,3 % / 76,3 % |
| GGUF IQ1_M | 10,86 GB | 0,520 / 0,529 / 0,450 | 7,19 / 6,57 / 5,80 | 72,1 % / 73,5 % / 74,5 % |
| GGUF IQ2_XXS | 11,66 GB | 0,442 / 0,445 / 0,385 | 7,00 / 6,28 / 5,59 | 74,4 % / 77,0 % / 77,9 % |

Los dos ficheros GGUF proceden de FieldMouse-AI/llm-jp-4.1-32b-a3b-Sakura-Sovereign-Series y se evaluaron con llama-cpp-python. Frente a la cuantizacion uniforme de 2 bits del mismo tamano, este modelo reduce la KL entre un 4 y un 7 % en cada dominio y mejora la perplejidad en todos ellos. Frente a IQ1_M es menor y mejor en todas las metricas; frente a IQ2_XXS tiene menor KL y la misma PPL en japones, aunque IQ2_XXS obtiene mejor top-1 y mejor PPL en ingles y codigo.

Prueba de generacion: 20 prompts fijos en japones (ciencia, historia, codigo, logica, matematicas, literatura, etica y otros) con decodificacion greedy. Las 20 respuestas alcanzaron el canal final, ninguna mostro repeticion y 16 terminaron en 1.024 tokens o menos; las otras 4 necesitaron entre 1.038 y 2.685 tokens. Velocidad medida en un Apple M2 Pro de 16 GB: 20-38 tokens por segundo, con mediana de 20,8. No se han publicado resultados de benchmarks downstream (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Peso en disco y en memoria: 9,81 GiB (10,53 GB); pico de 10,1 GiB con contexto de 4.096 tokens.
- Cabe integramente en la GPU de un Mac con 16 GB de memoria unificada; en la misma prueba, IQ2_XXS agoto la memoria de GPU con todas las capas descargadas y hubo que medirlo con 24 de 32 capas en GPU.
- GPU recomendadas: Apple Silicon de 16 GB o mas (el M2 Pro de 16 GB es el caso medido). No esta pensado para CUDA; al ser formato MLX, requiere hardware Apple.
- Alternativa de despliegue: mlx-lm estandar, sin codigo personalizado. No aplica vLLM, llama.cpp, Ollama ni TGI para estos pesos MLX.
- Latencia y throughput: 20-38 tokens/s en M2 Pro de 16 GB, mediana de 20,8. Al ser un modelo thinking, una respuesta completa puede requerir entre 1.000 y 3.000 tokens, por lo que conviene fijar max_tokens generoso.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Este modelo (Pyrite 2-bit MLX) | ~32,1B (MoE, ~3B activos) | 10,53 GB | No disponible | Apache 2.0 | MLX | Mejor KL que uniforme 2-bit y que IQ1_M |
| MLX uniforme 2-bit/g64 | ~32,1B (MoE) | 10,53 GB | No disponible | Apache 2.0 | MLX | Misma receta de base, sin mezcla por capas |
| GGUF IQ1_M (Sakura Sovereign) | ~32,1B (MoE) | 10,86 GB | No disponible | Apache 2.0 | GGUF | Peor en todas las metricas que este modelo |
| GGUF IQ2_XXS (Sakura Sovereign) | ~32,1B (MoE) | 11,66 GB | No disponible | Apache 2.0 | GGUF | Mejor top-1 y PPL en ingles/codigo; mayor tamano |
| Base BF16 llm-jp-4.1-32b-a3b-thinking | ~32,1B (MoE) | 64,3 GB | No disponible | Apache 2.0 | safetensors | Referencia de calidad; no cabe en 16 GB |

## Limitaciones y advertencias

- Es una cuantizacion de 2 bits: cabe esperar mas errores factuales y razonamiento largo mas debil que el original. El token mas probable coincide con BF16 en torno a tres de cada cuatro veces (73,9-76,9 % segun dominio).
- La evaluacion cubre secuencias cortas (256 tokens) y una prueba de 20 prompts; no hay puntuaciones de benchmarks downstream publicadas.
- Riesgo de alucinacion incrementado respecto al modelo BF16, especialmente en tareas de conocimiento factual y matematicas complejas.
- Idiomas limitados a japones e ingles; el rendimiento en castellano no esta evaluado ni documentado.
- La longitud de contexto del modelo base no se detalla en la informacion disponible; la evaluacion usa 4.096 tokens.
- El formato MLX restringe el despliegue a Apple Silicon; no es directamente portable a CUDA ni a servidores x86 con GPU NVIDIA.
- El modo thinking alarga las respuestas y consume muchos tokens; hay que dimensionar max_tokens y presupuesto de latencia en produccion.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda validar la calidad en el dominio concreto antes de sustituir al modelo BF16 en tareas criticas.
- La cuantizacion la realiza el proyecto Pyrite (autor masahiroid), no el equipo del modelo base; conviene citar ambos en trabajos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/llm-jp-4.1-32b-a3b-thinking-Pyrite-2bit-MLX
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.1-32b-a3b-thinking
- Serie GGUF de comparacion: https://huggingface.co/FieldMouse-AI/llm-jp-4.1-32b-a3b-Sakura-Sovereign-Series
- README en japones: https://huggingface.co/masahiroid/llm-jp-4.1-32b-a3b-thinking-Pyrite-2bit-MLX/blob/main/README.ja.md
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
