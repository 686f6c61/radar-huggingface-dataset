# abacusai/Smaug-gemma-4-31B-it-faithful-MLX-4bit

## Resumen

Smaug-gemma-4-31B-it-faithful-MLX-4bit es la version cuantizada a 4 bits para MLX del modelo Smaug-gemma-4-31B-it-faithful de Abacus.AI, un ajuste de `google/gemma-4-31B-it` en el que se ha fusionado un DIAL (Dynamic Inference-Time Activation Levels): un fichero pequeño de niveles de activacion que modifica el comportamiento del modelo sin necesidad de fine-tuning adicional, adaptador ni prompt de sistema.

El modelo esta orientado a reducir la tasa de alucinacion en tareas de resumen y respuesta condicionada a un pasaje. La model card reporta una tasa de alucinacion HHEM sobre el conjunto publico de Vectara que pasa del 6,58% al 0,20% en los pesos bf16 del repositorio principal (en esta build MLX de 4 bits: 0,20%, 2 de 1006, frente al 6,57%, 66 de 1004, del modelo sin modificar en el mismo formato).

Esta build concreta esta pensada para Macs con Apple silicon: emplea la libreria MLX, ocupa 18,42 GB en disco y mantiene los pesos de vision en bf16. Su pipeline es `image-text-to-text`, por lo que admite tanto texto como imagenes de entrada en conversaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de google/gemma-4-31B-it; no se detalla en la informacion proporcionada) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits afin, group size 64 (pesos de vision en bf16) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `google/gemma-4-31B-it` ni el volumen o composicion de los datos de entrenamiento. Lo que si se documenta es el mecanismo DIAL (Dynamic Inference-Time Activation Levels): un fichero de niveles de activacion que se fusiona en los pesos del modelo base y altera su comportamiento en inferencia sin requerir fine-tuning, adaptador ni system prompt. El resultado es `Smaug-gemma-4-31B-it-faithful`, sobre el que se construye esta version.

Esta build MLX-4bit se cuantizo desde los pesos bf16 del repositorio principal con mlx-vlm 0.8.6 y MLX 0.33.0, usando cuantizacion afin de 4 bits con group size 64. Los pesos de vision se conservan en bf16. La model card indica que el modelo se cargo y respondio a peticiones de prueba (con thinking activado y desactivado, una llamada a herramienta y una imagen) con MLX sobre Linux con GPU NVIDIA, pero no se probo en un Mac. El pico de memoria en esa prueba corta fue de 18,717 GB.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (idiomas exactos no disponibles).
- Entrada de imagenes (`image-text-to-text`): descripcion y analisis de imagenes junto con texto.
- Modo thinking activable y desactivable; la model card indica que los numeros de cabecera se obtuvieron con thinking desactivado (`--no-enable-thinking`).
- Soporte de tool calling / function calling (se menciona una llamada a herramienta entre las pruebas realizadas).
- Reduccion de alucinacion en tareas condicionadas a un pasaje: HHEM 0,20% en esta build frente al 6,57% del modelo sin modificar en el mismo formato.
- Resumen extractivo fiel a una fuente dada ("Summarize using only the passage").
- Compatible con servidor OpenAI-compatible mediante `mlx_vlm.server`.

## Casos de uso

- Resumen fiel de documentos: el modelo esta optimizado para resumir usando solo el pasaje proporcionado, con una tasa de alucinacion HHEM de 0,20% en esta build, lo que lo hace adecuado para resumenes de informes financieros o legales donde no se toleran datos inventados.
- Extraccion de informacion condicionada a fuente: en pipelines de RAG donde se requiere responder exclusivamente con el contexto recuperado, el reduction de alucinacion respecto al modelo base (6,57% -> 0,20%) reduce la necesidad de validadores posteriores.
- Asistencia sobre imagenes en Mac: al ser una build MLX con pesos de vision en bf16, permite describir o analizar imagenes en local en Apple silicon sin depender de APIs externas.
- Automatizacion con llamadas a herramientas: el soporte de tool calling permite integrarlo en agentes que consultan APIs o ejecutan acciones estructuradas.
- Despliegue local con servidor OpenAI-compatible: `mlx_vlm.server` expone una interfaz compatible con clientes OpenAI, facilitando la sustitucion de un endpoint en prototipos.
- Comparacion de comportamiento DIAL: sirve para evaluar en local el efecto de los niveles de activacion DIAL frente al modelo gemma-4-31B-it sin modificar, usando el mismo formato MLX.

## Benchmarks y rendimiento

| Benchmark | Smaug-gemma-4-31B-it-faithful-MLX-4bit | Modelo base sin modificar (mismo formato MLX) |
|---|---|---|
| HHEM hallucination rate (Vectara, conjunto publico) | 0,20% (2 de 1006) | 6,57% (66 de 1004) |

La model card indica ademas una cifra de cabecera de 6,58% -> 0,20% medida sobre los pesos bf16 del repositorio principal en sus propias ejecuciones. No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- Talla en disco de esta build: 18,42 GB (el repo ocupa 18,5 GB).
- Pico de memoria observado en una prueba corta con MLX sobre Linux con GPU NVIDIA: 18,717 GB; la model card advierte que sera mayor con entradas largas.
- Pensada para Macs con Apple silicon (MLX); no se ha probado en un Mac segun la model card.
- GPU recomendadas: no disponible de forma especifica; se menciona una prueba con GPU NVIDIA y MLX en Linux.
- Opciones de despliegue: mlx-vlm (`mlx_vlm.generate`, `mlx_vlm.server` con API OpenAI-compatible). Existen builds GGUF para llama.cpp, Ollama y LM Studio en el repositorio Smaug-gemma-4-31B-it-faithful-GGUF, y una build MLX-8bit de 33,77 GB.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-gemma-4-31B-it-faithful-MLX-4bit | No disponible | No disponible | 4 bits MLX | apache-2.0 | Hugging Face (repo actual) |
| Smaug-gemma-4-31B-it-faithful-MLX-8bit | No disponible | No disponible | 8 bits MLX | apache-2.0 | Hugging Face, 33,77 GB |
| Smaug-gemma-4-31B-it-faithful (bf16) | No disponible | No disponible | bf16 | apache-2.0 | Hugging Face (modelo base del ajuste) |
| google/gemma-4-31B-it | No disponible | No disponible | bf16 | No disponible en esta informacion | Hugging Face (modelo de partida) |

No hay datos de parametros, contexto ni benchmarks comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta los sesgos del modelo ni la composicion de los datos de entrenamiento.
- Aunque el DIAL reduce la tasa de alucinacion HHEM, persiste el riesgo de alucinacion fuera de las condiciones medidas; los numeros de cabecera se obtuvieron con thinking desactivado.
- Esta build no se ha probado en un Mac, pese a estar destinada a Apple silicon; solo se ha validado en Linux con GPU NVIDIA y MLX.
- El pico de memoria de 18,717 GB corresponde a una prueba corta; con entradas largas el consumo aumentara.
- No se especifican idiomas soportados, por lo que el comportamiento multilingue no esta verificado.
- No se especifica la longitud de contexto, lo que dificulta planificar despliegues con documentos largos.
- La licencia apache-2.0 se hereda del repositorio principal; conviene revisar `LICENSE` y `NOTICE` del repo principal para las obligaciones de atribucion.
- El recuento de parametros del repo no esta verificado; no debe inferirse el tamano de pesos o de VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-faithful-MLX-4bit
- Modelo base: https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-faithful
- Build MLX-8bit: https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-faithful-MLX-8bit
- Builds GGUF: https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-faithful-GGUF
- Entrada de blog de lanzamiento de DIAL: https://blog.abacus.ai/blog/2027/01/01/introducing-dial-dynamic-inference-time-activation-levels
- Coleccion DIAL: https://huggingface.co/collections/abacusai/dial-6b353c2f974cf8ff5e4c7860
- Abacus.AI: https://abacus.ai
