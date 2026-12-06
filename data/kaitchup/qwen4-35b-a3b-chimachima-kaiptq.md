# kaitchup/Qwen4-35B-A3B-chimachima-kaiPTQ

## Resumen

Qwen4-35B-A3B-chimachima-kaiPTQ es una familia de cuantizaciones de baja precision del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario kaitchup bajo licencia Apache 2.0. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros nominales y unos 3.000 millones activos por token, orientado a generacion de texto, razonamiento y codigo. Esta version concreta no es un modelo nuevo, sino un conjunto de checkpoints GGUF optimizados para el runtime kaiLLM del mismo autor.

La innovacion principal es el metodo kaiPTQ: los expertos enrutados se codifican con trellis codes y pequenos compensadores en BF16, mientras que el resto de capas usan formatos GGUF de precision mixta ajustados de extremo a extremo contra el modelo en BF16. El resultado son checkpoints de entre 7,98 GB y 15,98 GB que, segun las mediciones del autor, mantienen una fidelidad notablemente superior a alternativas como dondon o las versiones UD de Unsloth a igual tamano de archivo.

Es relevante ahora porque permite ejecutar un modelo MoE de 35B con capacidades de razonamiento avanzado (GPQA Diamond cercano al BF16 en la variante Q3_K_S) en hardware de gama alta para consumidores o en una sola GPU profesional, algo impensable con los 70 GB del checkpoint BF16. La contrapartida es que depende de un runtime especifico (kaiLLM) y de una tabla Engram externa que no se incluye en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con vision encoder y MTP drafter |
| Parametros totales | 10.409.671.808 (safetensors del checkpoint cuantizado); modelo base nominal 35B-A3B |
| Parametros activos | Aproximadamente 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | 262.144 tokens (usado en la evaluacion del autor) |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, Q2_K_S, Q3_K_S (precision mixta por capa con kaiPTQ en expertos) |
| Idiomas soportados | No disponible (la model card menciona texto web ingles y multilingue en la evaluacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (checkpoints principales), BF16 para el vision encoder y el MTP drafter |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas de mezcla de expertos: de los 35.000 millones de parametros totales, solo unos 3.000 millones se activan por token, lo que reduce el coste computacional en inferencia manteniendo una capacidad de representacion alta. Incluye un encoder de vision (mmproj) y un drafter MTP (multi-token prediction) para decodificacion especulativa, ambos distribuidos como archivos GGUF separados en este repositorio (0,90 GB y 2,01 GB respectivamente). Tambien incorpora una tabla n-gram por capa compartida denominada Engram, que no se duplica en el repo y debe descargarse aparte.

El proceso de cuantizacion es el elemento diferencial: kaiPTQ aplica trellis codes a los expertos enrutados con compensadores BF16 de baja dimension, y asigna precision mixta GGUF al resto de capas mediante una busqueda end-to-end contra las salidas del modelo en BF16. El autor reporta que esta asignacion por capas se optimiza minimizando la divergencia KL respecto a BF16 sobre datos de calibracion que cubren razonamiento, codigo, matematicas, seguimiento de instrucciones, conversacion, libros y texto web en ingles y multilingue. No se detalla el volumen de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO; esa informacion no esta disponible en la model card.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de hasta 262.144 tokens.
- Razonamiento avanzado, incluyendo modo de esfuerzo de razonamiento `xhigh` usado en la evaluacion con GPQA Diamond.
- Codigo y matematicas: la evaluacion cubre dominios de codigo y matematicas en el conjunto held-out.
- Vision: incluye encoder mmproj en BF16, por lo que el modelo base soporta entrada de imagenes.
- Decodificacion especulativa mediante MTP drafter (multi-token prediction), con speedup de 1,22x a 1,35x a batch 1.
- Capacidades multilingues: la evaluacion incluye texto web multilingue, aunque no se enumeran los idiomas concretos.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integracion con APIs de inferencia tipo Hugging Face.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento cientifico en local: con el checkpoint Q3_K_S (15,98 GB) se obtiene un 87,6% en GPQA Diamond, practicamente identico al BF16 (87,4%), lo que permite ejecutar evaluaciones cientificas en una sola GPU de 24 GB o mas sin depender de la nube.
- Asistente de codigo en estaciones de trabajo: el modelo cubre dominios de codigo en la evaluacion held-out y cabe en GPUs consumer de gama alta con cuantizacion IQ2_XS (9,98 GB), adecuado para autocompletado y revision en entornos con requisitos de privacidad.
- Analisis de documentos largos: la ventana de 262.144 tokens permite procesar informes, expedientes o bases de codigo extensas en una sola pasada, usando el checkpoint Q2_K_S (11,98 GB) como equilibrio entre calidad y memoria.
- Despliegue en servidores con una sola GPU profesional: en una RTX PRO 6000 Blackwell (96 GiB) el autor mide throughput con MTP K=3 y CUDA graphs, lo que habilita servir el modelo a varios usuarios con latencia controlada.
- Prototipado de agentes con vision: el encoder mmproj en BF16 permite construir pipelines que combinan imagenes y texto (por ejemplo, extraccion de datos de capturas o diagramas) sin cargar el modelo completo en BF16.
- Investigacion sobre cuantizacion: los checkpoints y los heatmaps de precision por capa publicados sirven como referencia para estudiar el impacto de la asignacion de bits en modelos MoE, comparando KL@10 y EAR@10 entre configuraciones.
- Evaluacion comparativa de runtimes: al existir una variante dondon compatible con llama.cpp y esta variante para kaiLLM, se puede medir el coste real de fidelidad frente a portabilidad en un mismo modelo base.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. KL@10 y EAR@10 miden la concordancia con BF16; GPQA Diamond se evaluo con 396 muestras (198 preguntas x 2 ejecuciones), contexto de 262.144 tokens, KV cache BF16, temperature 1.0, top_p 0.95, top_k 20 y MTP BF16 K=3.

| Checkpoint | GB (sin Engram ni MTP) | KL@10 (menor mejor) | EAR@10 (%) | GPQA Diamond (%) |
|---|---:|---:|---:|---:|
| chimachima IQ2_XXS | 7,98 | 0,2127 | 85,18 | 74,8 |
| chimachima IQ2_XS | 9,98 | 0,1586 | 87,62 | 79,8 |
| chimachima Q2_K_S | 11,98 | 0,1173 | 89,71 | 83,1 |
| chimachima Q3_K_S | 15,98 | 0,0754 | 92,04 | 87,6 |
| dondon IQ2_XXS | 7,99 | 0,3354 | 80,42 | 69,4 |
| dondon IQ2_XS | 9,98 | 0,2405 | 83,92 | 81,3 |
| dondon Q2_K_S | 11,98 | 0,1759 | 86,67 | 85,1 |
| dondon Q3_K_S | 15,98 | 0,0984 | 90,55 | 88,4 |
| unsloth UD-IQ1_S | 9,27 (9,75 con MTP) | 0,3634 | 80,97 | 78,5 |
| unsloth UD-IQ2_XXS | 11,39 (11,88 con MTP) | 0,2524 | 84,69 | 83,8 |
| unsloth UD-Q2_K_XL | 15,67 (16,16 con MTP) | 0,1306 | 89,59 | 88,1 |
| unsloth UD-Q4_K_XL | 24,13 (24,72 con MTP) | 0,0684 | 93,37 | 88,9 |
| Qwen4-35B-A3B BF16 | 70,13 | - | - | 87,4 |

El error estandar emparejado frente a BF16 en GPQA Diamond es de 1,6 a 2,2 puntos. El autor senala que IQ2_XXS queda claramente por debajo de BF16 (-12,6 puntos), IQ2_XS tambien (-7,6) y Q2_K_S (-4,3), mientras que Q3_K_S esta dentro del ruido (+0,3). Cambiar de engram-BF16 a engram-IQ4_NL altera KL@10 como maximo entre 0,001 y 0,002.

## Requisitos de hardware

- VRAM estimada: entre 8 GB (IQ2_XXS) y 16 GB (Q3_K_S) solo para los pesos; hay que sumar la tabla Engram externa (11,52 GB en IQ4_NL, 15,36 GB en Q5_1, 21,76 GB en Q8_0, 40,96 GB en BF16), el MTP drafter (2,01 GB) y el vision encoder (0,90 GB) si se usan.
- Configuracion minima practica: IQ2_XXS (7,98 GB) mas Engram IQ4_NL (11,52 GB) supera los 19 GB, por lo que no cabe en GPUs consumer de 16 GB; si en GPUs de 24 GB (RTX 4090, RTX 3090) con margen ajustado.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GiB) es la plataforma usada por el autor para medir throughput; A100 80 GB y H100 permiten cargar el modelo con Engram en BF16 y contexto largo.
- Cabe en consumer GPU: si, en RTX 4090/3090 (24 GB) con IQ2_XXS o IQ2_XS y Engram IQ4_NL; Q3_K_S requiere 16 GB solo de pesos y deja poco margen para KV cache en contexto largo.
- Opciones de despliegue: kaiLLM (runtime de referencia, con soporte de CUDA graphs y MTP); llama.cpp solo para el MTP drafter y para la variante dondon; vLLM, TGI y Ollama no estan confirmados para estos checkpoints en la informacion disponible.
- Latencia y throughput: el autor reporta un speedup de 1,22x a 1,35x con MTP K=3 frente a no-MTP a batch 1 en una RTX PRO 6000 Blackwell, con PP8192 y mediana de 3 ejecuciones; no se publican valores absolutos de tokens por segundo en el texto disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | Licencia | Runtime |
|---|---|---|---|---|---|
| chimachima Q3_K_S (este) | 35B-A3B (10,4B en safetensors cuantizado) | 262.144 | 87,6% | Apache 2.0 | kaiLLM |
| dondon Q3_K_S | 35B-A3B | 262.144 | 88,4% | Apache 2.0 | llama.cpp y kaiLLM |
| unsloth UD-Q4_K_XL | 35B-A3B | 262.144 | 88,9% | Apache 2.0 | llama.cpp |
| Qwen4-35B-A3B BF16 | 35B-A3B | 262.144 | 87,4% | Apache 2.0 | Multiples runtimes |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks frente a modelos de otros desarrolladores en la informacion proporcionada. A igual tamano (Q3_K_S, 15,98 GB), chimachima obtiene un KL@10 de 0,0754 frente a 0,0984 de dondon (23,4% menor), aunque dondon logra mejor GPQA Diamond (88,4% frente a 87,6%) dentro del margen de error. Frente a Unsloth UD-Q2_K_XL (15,67 GB), chimachima Q3_K_S tiene menor KL@10 (0,0754 frente a 0,1306) pero peor GPQA (87,6% frente a 88,1%).

## Limitaciones y advertencias

- Dependencia de runtime: los checkpoints estan disenados para kaiLLM; para llama.cpp hay que usar la variante dondon del mismo autor, con mayor KL a igual tamano.
- Tabla Engram externa: no se incluye en el repositorio y debe descargarse de la carpeta `engram/` de Unsloth; sin ella el modelo no funciona correctamente.
- Perdida de fidelidad en cuantizaciones bajas: IQ2_XXS pierde 12,6 puntos en GPQA Diamond frente a BF16 y no es recomendable para tareas de razonamiento exigentes.
- Riesgo de alucinacion: no se documenta en la model card; al ser una cuantizacion, hereda los sesgos y errores del modelo base, que no se detallan.
- Idiomas: no se enumeran los idiomas soportados; la evaluacion solo menciona texto web ingles y multilingue sin especificar cobertura.
- Tool calling y agentes: no hay confirmacion en la informacion disponible de soporte de function calling ni de razonamiento multi-paso con herramientas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de la tabla Engram de Unsloth, que pueden tener terminos propios.
- Version en desarrollo: el autor anuncia una v2 con mejor asignacion de bits por capa, por lo que estos checkpoints pueden quedar obsoletos a corto plazo.
- Repositorio con 0 likes y 1.372 descargas en el momento de la consulta: adopcion limitada, sin validacion independiente de los numeros publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kaitchup/Qwen4-35B-A3B-chimachima-kaiPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante compatible con llama.cpp (dondon): https://huggingface.co/kaitchup/Qwen4-35B-A3B-dondon-GGUF
- Runtime kaiLLM: https://github.com/the-kaitchup/kaiLLM
- Tabla Engram (carpeta de Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/engram
- Newsletter del autor: https://kaitchup.substack.com/subscribe
- Apoyo al autor: https://buymeacoffee.com/kaitchup
- Paper de referencia 1: https://arxiv.org/abs/2505.22988
- Paper de referencia 2: https://arxiv.org/abs/2406.11235
