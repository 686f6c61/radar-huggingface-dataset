# au-ai-soc/EscarpmentLLM-100M

## Resumen

EscarpmentLLM-100M es un modelo de lenguaje en ingles de 100.279.936 parametros desarrollado por The Australian AI Society (cuenta de Hugging Face `au-ai-soc`) y entrenado desde cero sobre hardware Apple silicon. Emplea una arquitectura de tipo transformer con mezcla de expertos (mixture-of-experts) y una innovacion estructural poco comun: reutiliza los mismos ocho bloques dos veces, de modo que cada token atraviesa 16 bloques de computo. La longitud de contexto es de 512 tokens.

El modelo se distribuye en dos etapas, `base` (completado de frases) y `chat` (respuestas cortas), y en formatos SafeTensors y GGUF en F32, con soporte de ejecucion mediante MLX y una implementacion en Rust. Su proposito declarado es la investigacion: servir como banco de pruebas reproducible de entrenamiento e inferencia en Apple silicon, con scripts, manifiesto de checksums y resultados de evaluacion publicados.

Su relevancia es limitada en terminos de rendimiento: en las cuatro pruebas de opcion multiple publicadas (ARC-Easy, ARC-Challenge, PIQA y HellaSwag) queda por debajo de SmolLM-135M y SmolLM2-135M en todos los casos, y el propio autor advierte de errores factuales, como responder "Sydney" a la pregunta sobre la capital de Australia. Es interesante como referencia metodologica de un pipeline completo de entrenamiento y evaluacion en un entorno de silicio de Apple, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mixture-of-experts; ocho bloques reutilizados dos veces (16 bloques de computo por token) |
| Parametros totales | 100.279.936 |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | F32 (GGUF); SafeTensors en el checkpoint original |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | SafeTensors, GGUF, MLX |

Nota: el recuento de parametros aparece sin verificar en los metadatos de Hugging Face; el dato de 100.279.936 procede de la model card. El tamano del repositorio es de 2,2 GB, dato que no debe usarse para inferir el tamano de los pesos de un checkpoint concreto.

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos que reutiliza el mismo conjunto de ocho bloques en dos pasadas, lo que duplica la profundidad efectiva de computo (16 bloques por token) sin duplicar el numero de parametros. El modelo fue entrenado desde cero en Apple silicon por The Australian AI Society, con un presupuesto de entrenamiento y una tokenizacion que el autor reconoce distintos de los de los modelos de comparacion.

Los datos de entrenamiento declarados en los metadatos son `wikimedia/wikipedia`, `manu/project_gutenberg` y `HuggingFaceTB/smol-smoltalk`. No se especifica el numero total de tokens ni la composicion exacta del dataset. El checkpoint `chat` se obtiene por ajuste por instrucciones sobre el modelo base: segun la model card, la perplejidad de las respuestas del asistente cae de 42,12 a 10,58 en 11.176 conversaciones reservadas, mientras que la perplejidad sobre texto en prosa sube de 34,60 a 50,71. No se menciona el uso de RLHF ni de DPO.

## Capacidades

- Generacion de texto en ingles: completado de frases en la variante `base` y respuestas breves en la variante `chat`.
- Razonamiento y conocimiento factual muy limitados: el modelo comete errores factuales, como responder "Sydney" ante "The capital of Australia is".
- Codigo, matematicas, vision y audio: no disponible; no se declaran capacidades de este tipo.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidad especial: memoria de contexto muy corta; en una prueba diagnostica de recuperacion de cuatro colores tras un hueco de 384 tokens, ambos checkpoints obtuvieron 4/16, es decir, el nivel del azar.
- Compatible con endpoints (etiqueta `endpoints_compatible` en los metadatos de Hugging Face).

## Casos de uso

- Investigacion sobre entrenamiento desde cero en Apple silicon: el repositorio incluye codigo de entrenamiento, implementacion en Rust y MLX, manifiesto de checksums y resultados de evaluacion, lo que permite reproducir el pipeline completo y estudiar el efecto de la reutilizacion de bloques en un modelo de 100M.
- Estudio de mezcla de expertos en modelos diminutos: sirve para analizar el comportamiento de una arquitectura MoE con pesos compartidos entre pasadas en un regimen de parametros muy bajo.
- Banco de pruebas de herramientas de evaluacion: con 15.428 preguntas de opcion multiple y dos metodos de puntuacion (exactitud bruta y normalizada por longitud), el modelo y sus scripts son utiles para validar implementaciones de LM Evaluation Harness en MLX y en Rust.
- Comparacion de metodologias de ajuste por instrucciones: las curvas de perplejidad publicadas (respuestas del asistente frente a prosa y libros de Project Gutenberg) permiten estudiar el compromiso entre seguir instrucciones y conservar capacidad de modelado del lenguaje en modelos pequenos.
- Prototipado educativo de inferencia local en Mac: con 100M de parametros, los checkpoints se ejecutan en MLX en equipos Apple sin GPU dedicada, lo que resulta adecuado para demostraciones de tokenizacion, muestreo y generacion en cursos o talleres.
- Completado de texto experimental en ingles: la variante `base` puede emplearse en tareas de autocompletado de frases cortas dentro de experimentos controlados, siempre que se acepte su baja precision y su ventana de 512 tokens.
- Pruebas de regresion de infraestructura: la verificacion de digests SHA-256 contra el manifiesto y la descarga selectiva de pesos hacen del modelo un caso de prueba para pipelines de distribucion de artefactos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 15.428 preguntas de opcion multiple, sin ejemplos ni plantilla de chat. Las columnas de ARC-Challenge y HellaSwag usan exactitud normalizada por longitud en caracteres; ARC-Easy y PIQA usan exactitud bruta.

| Checkpoint | ARC-Easy | ARC-Challenge | PIQA | HellaSwag |
|---|---:|---:|---:|---:|
| EscarpmentLLM 100M base | 33,38% | 22,53% | 55,01% | 26,57% |
| EscarpmentLLM 100M chat | 33,59% | 22,35% | 55,06% | 26,78% |
| SmolLM-135M | 61,62% | 28,67% | 68,61% | 42,60% |
| SmolLM2-135M | 64,44% | 29,61% | 68,44% | 43,12% |

Ambos metodos de puntuacion (exactitud bruta / normalizada por longitud):

| Checkpoint | ARC-Easy | ARC-Challenge | PIQA | HellaSwag |
|---|---:|---:|---:|---:|
| V1 base | 33,38 / 32,53 | 18,26 / 22,53 | 55,01 / 52,56 | 26,32 / 26,57 |
| V1 chat | 33,59 / 31,73 | 18,52 / 22,35 | 55,06 / 52,83 | 26,35 / 26,78 |
| SmolLM-135M | 61,62 / 56,48 | 26,02 / 28,67 | 68,61 / 68,12 | 35,18 / 42,60 |
| SmolLM2-135M | 64,44 / 58,59 | 28,07 / 29,61 | 68,44 / 68,50 | 35,52 / 43,12 |

Efecto del ajuste por instrucciones (perplejidad y diagnosticos):

| Evaluacion | Base | Chat |
|---|---:|---:|
| Perplejidad en texto mixto | 34,60 | 50,71 |
| Perplejidad en Wikipedia en ingles sencillo | 21,93 | 32,82 |
| Perplejidad en Wikipedia en ingles | 37,60 | 56,07 |
| Perplejidad en Project Gutenberg | 68,28 | 102,25 |
| Perplejidad en respuestas del asistente | 42,12 | 10,58 |
| Capitales correctas como primera palabra | 0/9 | 1/9 |
| Recuerdo de cuatro colores tras 384 tokens | 4/16 | 4/16 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada. Con 100.279.936 parametros, una copia en F32 ocupa aproximadamente 0,4 GB solo en pesos (cifra calculada a partir del recuento de parametros de la model card, no del tamano del repositorio), a la que hay que sumar el estado de la cache KV para 512 tokens y el overhead del runtime.
- GPU recomendadas: el autor no publica requisitos de GPU. El entrenamiento y la evaluacion se realizaron en Apple silicon; los formatos suministrados son MLX, SafeTensors y GGUF F32.
- Cabe en GPU de consumo: si, por tamano de pesos cabe en cualquier GPU de consumo moderna; el autor no publica mediciones en GPU NVIDIA ni AMD.
- Opciones de despliegue: MLX mediante los scripts `run.py` incluidos en el repositorio (`--stage base|chat`, `--format F32`), e inferencia con llama.cpp u Ollama a partir del GGUF F32. La model card no documenta despliegue con vLLM ni TGI.
- Latencia y throughput: no disponible; no se publican mediciones de tokens por segundo.
- Nota de ejecucion: los scripts se instalan con Python 3.12 y `huggingface_hub>=1,<2`, y verifican el digest SHA-256 de los pesos frente a `checksums.json`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ARC-Easy | PIQA | HellaSwag | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---:|---|---|
| EscarpmentLLM-100M base | 100,3M | 512 | 33,38% | 55,01% | 26,57% | no disponible | Hugging Face, MLX y GGUF |
| SmolLM-135M | 135M | no disponible en la informacion | 61,62% | 68,61% | 42,60% | no disponible en la informacion | Hugging Face |
| SmolLM2-135M | 135M | no disponible en la informacion | 64,44% | 68,44% | 43,12% | no disponible en la informacion | Hugging Face |

Los dos modelos de SmolLM superan a EscarpmentLLM-100M en las cuatro tareas evaluadas. El autor atribuye las diferencias a los datos de entrenamiento, al presupuesto de entrenamiento y a la tokenizacion, y senala que no se comprobo si existe solapamiento entre el material de preentrenamiento y las preguntas de los benchmarks.

## Limitaciones y advertencias

- Errores factuales: el propio autor documenta respuestas incorrectas, como "Sydney" ante la pregunta por la capital de Australia; en la prueba de capitales solo 1 de 9 respuestas fue correcta en la variante `chat` y 0 de 9 en `base`.
- Ventana de contexto de solo 512 tokens, insuficiente para conversaciones largas, documentos o tareas de recuperacion.
- Sin capacidad de recuperacion a distancia: en la prueba de colores tras 384 tokens ambos checkpoints rindieron al nivel del azar (4/16).
- Rendimiento inferior a modelos de tamano comparable: entre 10 y 28 puntos porcentuales por debajo de SmolLM2-135M en ARC-Easy, PIQA y HellaSwag.
- El ajuste por instrucciones degrada el modelado de lenguaje general: la perplejidad en Project Gutenberg pasa de 68,28 a 102,25 y en Wikipedia de 37,60 a 56,07, mientras mejora solo en respuestas del asistente.
- Sesgos conocidos: no disponible; el autor no publica analisis de sesgos.
- Riesgo de alucinacion: alto en terminos relativos, dado el tamano, el contexto y los errores factuales reportados.
- Idioma: exclusivamente ingles; no se declara soporte de otros idiomas.
- Licencia: no disponible en los metadatos de Hugging Face ni en la model card, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Advertencia sobre el recuento de parametros: los metadatos de Hugging Face indican que el recuento no esta verificado.
- En produccion: no se recomienda su uso en aplicaciones de cara al usuario; su proposito declarado es la investigacion.
- La fila `chat` de los benchmarks mide completado en las mismas condiciones que `base`, por lo que no informa sobre la capacidad real de seguir instrucciones en conversacion.

## Enlaces

- Hugging Face: https://huggingface.co/au-ai-soc/EscarpmentLLM-100M
- Repositorio de entrenamiento en GitHub: https://github.com/ausaisoc/modelTrainingSample
- Implementacion en Rust y MLX: https://github.com/ausaisoc/modelTrainingSample/tree/main/rust-mlx
- Resultados de evaluacion (evaluation.json): https://huggingface.co/au-ai-soc/EscarpmentLLM-100M/blob/main/evaluation.json
- Checksums de ficheros: https://huggingface.co/au-ai-soc/EscarpmentLLM-100M/blob/main/checksums.json
- Benchmarks V1 y codigo de entrenamiento: https://github.com/ausaisoc/modelTrainingSample#v1-benchmarks
- SmolLM-135M (modelo de comparacion): https://huggingface.co/HuggingFaceTB/SmolLM-135M
- SmolLM2-135M (modelo de comparacion): https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- ARC (dataset): https://huggingface.co/datasets/allenai/ai2_arc
- PIQA (dataset): https://huggingface.co/datasets/baber/piqa
- HellaSwag (dataset): https://huggingface.co/datasets/Rowan/hellaswag
- LM Evaluation Harness: https://github.com/EleutherAI/lm-evaluation-harness/tree/main/lm_eval/tasks
