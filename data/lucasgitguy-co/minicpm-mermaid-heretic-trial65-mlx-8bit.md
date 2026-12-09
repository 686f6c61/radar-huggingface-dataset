# Lucasgitguy-co/minicpm-mermaid-heretic-trial65-MLX-8bit

## Resumen

minicpm-mermaid-heretic-trial65-MLX-8bit es una cuantizacion en 8 bits para el framework MLX del modelo minicpm-mermaid-heretic-trial65, publicado por el usuario Lucasgitguy-co. Se trata de un modelo multimodal de la familia MiniCPM-V (la etiqueta de arquitectura del repo es `minicpmv4_7`), convertido al formato MLX mediante `mlx_vlm.convert` con la herramienta lvw-calibrate. El modelo base parece ser un ajuste fino orientado a la generacion de diagramas Mermaid, segun sugiere el nombre, aunque la model card no detalla el proceso de entrenamiento original.

El interes de esta ficha radica en que documenta una variante cuantizada de un modelo pequeno (1.554 millones de parametros en total, segun los pesos safetensors) pensada para ejecutarse en hardware Apple Silicon. La cuantizacion en 8 bits mantiene una divergencia KL muy baja respecto al modelo BF16 original (0,0014 de media), lo que la hace atractiva cuando se necesita fidelidad casi completa con un footprint reducido.

No obstante, la informacion publicada es escasa: no hay datos de benchmarks estandar (MMLU, HumanEval, GSM8K), ni idiomas declarados, ni pipeline asignado. Esta ficha recoge lo que la model card y los metadatos permiten afirmar, y marca explicitamente como "no disponible" todo lo que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM-V 4.7 (tag `minicpmv4_7`); transformer multimodal, detalles no disponibles |
| Parametros totales | 1.554.476.272 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el repo hermano GGUF ofrece Q4_K_M estatico y dinamico |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia MiniCPM-V, segun el tag `minicpmv4_7` de los metadatos, lo que implica una arquitectura transformer multimodal con un codificador visual y un modelo de lenguaje. El nombre "mermaid" sugiere un ajuste fino orientado a la generacion de diagramas en sintaxis Mermaid, y "heretic" podria referirse a un proceso de ablacion de rechazos (uncensoring) habitual en la comunidad, aunque la model card no lo confirma. No se publican detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion documentada es el proceso de cuantizacion: la conversion a 8 bits MLX se realizo con `mlx_vlm.convert` y la herramienta lvw-calibrate, que incluye un conjunto de calibracion y un conjunto de validacion (`calibration/heldout.txt`). El repo contiene ademas un directorio `training/` que, segun el autor, explica como se entreno el modelo y como reajustarlo, aunque su contenido no se detalla en la model card. La validacion de la cuantizacion se hizo midiendo divergencia KL sobre 32 fragmentos de 512 tokens (8.160 tokens puntuados), siguiendo el metodo de llama-perplexity para GGUF.

## Capacidades

- Generacion de texto y respuesta a preguntas factuales, segun el smoke test incluido ("The capital of France is").
- Generacion de diagramas Mermaid, inferida del nombre del modelo base; no verificada en la model card.
- Capacidades multimodales (procesamiento de imagenes) por su pertenencia a la familia MiniCPM-V; el autor advierte que la calidad de lectura de diagramas en imagenes no se midio en esta cuantizacion.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no confirmado en la informacion proporcionada.

## Casos de uso

- Generacion de diagramas Mermaid en documentacion tecnica: el modelo, presuntamente ajustado para esta tarea, permitiria convertir descripciones en lenguaje natural a diagramas de flujo, secuencia o clases directamente en Markdown, integrándose en pipelines de documentacion.
- Asistencia local en Mac con Apple Silicon: al ser una cuantizacion MLX de 8 bits, puede ejecutarse en un M4 con 16 GB a unos 75,7 tok/s, lo que lo hace adecuado para prototipado offline en portatiles.
- Prototipado de asistentes multimodales: su naturaleza MiniCPM-V permite experimentar con entrada de imagenes y texto en entornos de desarrollo sin GPU dedicada.
- Evaluacion de tecnicas de cuantizacion: el repo incluye datos de KLD y scripts de calibracion, por lo que sirve como caso de estudio para comparar 8 bits frente a 4 bits en MLX.
- Educacion e investigacion: al tener licencia Apache 2.0 y pesos abiertos, es util para experimentos academicos sobre ajuste fino y cuantizacion.
- Generacion de codigo auxiliar en entornos de documentacion: podria emplearse para producir bloques Mermaid dentro de ficheros README o wikis, aunque no hay evidencia publicada de su rendimiento en codigo general.
- Despliegue en entornos con restricciones de memoria: el repo ocupa 2,8 GB, lo que permite incluirlo en imagenes de contenedor o dispositivos con poca RAM.

## Benchmarks y rendimiento

La unica tabla publicada mide divergencia KL respecto al modelo BF16 y velocidad de generacion en un Apple M4 con 16 GB:

| Variante | KLD media | Percentil 99 | Mismo token top | tok/s |
|---|---:|---:|---:|---:|
| MLX 8 bits (este repo) | 0,0014 | 0,009 | 98,1% | 75,7 |
| MLX 4 bits | 0,0818 | 0,637 | 87,2% | 86,2 |

Como referencia, el autor cita la tabla GGUF medida con llama.cpp sobre el mismo texto: Q4_K_M estatico 0,0714 y dinamico 0,0339. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repo pesa 2,8 GB; en 8 bits MLX el modelo cabe holgadamente en 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4); el benchmark se realizo en un M4 con 16 GB.
- Cabe en GPU consumer: si, en cualquier Mac con memoria unificada suficiente; no se documenta soporte CUDA.
- Opciones de despliegue: `mlx_vlm` (libreria oficial), con el comando `mlx_vlm.generate`; tambien podria usarse desde scripts Python con MLX. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI en esta variante MLX (existe una variante GGUF separada).
- Latencia y throughput: 75,7 tok/s en generacion greedy de 128 tokens sobre M4 de 16 GB; la variante 4 bits alcanza 86,2 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| minicpm-mermaid-heretic-trial65-MLX-8bit | 1.554 M | no disponible | MLX safetensors | Apache 2.0 | KLD 0,0014; 75,7 tok/s en M4 |
| minicpm-mermaid-heretic-trial65-MLX-4bit | 1.554 M (aprox.) | no disponible | MLX safetensors | Apache 2.0 | KLD 0,0818; 86,2 tok/s en M4 |
| minicpm-mermaid-heretic-trial65-GGUF (Q4_K_M) | 1.554 M (aprox.) | no disponible | GGUF | Apache 2.0 | KLD 0,0714 estatico; 0,0339 dinamico |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; el sufijo "heretic" podria implicar una reduccion de rechazos, lo que incrementa el riesgo de contenido inapropiado si se confirma.
- Riesgo de alucinacion no cuantificado; el smoke test muestra una respuesta correcta a una pregunta trivial, sin mas evidencia.
- La calidad multimodal (lectura de diagramas en imagenes) no se ha medido en esta cuantizacion; solo se valido el paso por el modelo de lenguaje.
- No se declaran idiomas soportados; no hay garantia de buen rendimiento en castellano.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento no estan documentados, por lo que conviene revisar la procedencia antes de un despliegue en produccion.
- El repo tiene muy pocas descargas (35) y ningun like, lo que sugiere escasa validacion por parte de la comunidad.
- El modelo esta pensado para MLX; no es directamente portable a CUDA sin reconversion.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-trial65-MLX-8bit
- Modelo base: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-trial65
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-trial65-GGUF
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Script de benchmark KLD: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
