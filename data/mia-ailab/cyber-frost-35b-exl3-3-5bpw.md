# Mia-AiLab/Cyber-Frost-35B-EXL3-3.5bpw

## Resumen

Cyber-Frost-35B-EXL3-3.5bpw es una cuantizacion de 4 bits (3,50 bits por peso en las capas enrutadas) del modelo Blackfrost-AI/Cyber-Frost-35B, un derivado afinado del Qwen4-35B-A3B. La publica Mia-AiLab y su proposito es reducir el peso del modelo a unos 16,64 GiB de pesos residentes en GPU manteniendo una fidelidad muy alta respecto al original en BF16. El modelo base es una arquitectura MoE (mezcla de expertos) de la familia Qwen4, con etiqueta de pipeline image-text-to-text, lo que indica capacidades multimodales de imagen y texto.

La relevancia de esta variante concreta esta en el equilibrio entre calidad y VRAM: frente a las versiones de 2,0 y 2,5 bpw de la misma serie, la de 3,5 bpw reduce el KL de asistente de 0,05549 a 0,01577 y eleva la coincidencia Top-1 del 92,41% al 96,15%, a costa de pasar de 10,46 GiB a 16,64 GiB. Es, por tanto, la opcion intermedia-alta de la serie para quien dispone de una GPU de 24 GB y quiere minimizar la perdida de calidad en dominios exigentes como ciberseguridad, codigo y matematicas.

La cuantizacion se ha calibrado con una carga de trabajo multidisciplinar centrada en ciberseguridad y se ha evaluado directamente contra el BF16 exacto sobre 59.937 tokens de asistente retenidos en cinco dominios. El formato es EXL3 (ExLlamaV3) y el runtime recomendado es TensorFold / ExLlamaV3. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (tag `qwen4_moe`), derivada de Qwen4-35B-A3B |
| Parametros totales | 29.694.297.619 (segun safetensors del repo) |
| Parametros activos | no disponible (el nombre del base sugiere A3B, es decir, ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (ExLlamaV3) a 3,50 bpw en capas enrutadas; pesos residentes en GPU ~16,64 GiB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3, runtime ExLlamaV3 / TensorFold) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Blackfrost-AI/Cyber-Frost-35B, que a su vez desciende de Qwen/Qwen4-35B-A3B. La etiqueta `qwen4_moe` y la nomenclatura del base apuntan a una arquitectura de mezcla de expertos con enrutamiento disperso, aunque la informacion disponible no detalla el numero de expertos, la dimension oculta ni el mecanismo exacto de enrutamiento. La pipeline declarada es image-text-to-text, lo que implica que el modelo base incorpora un codificador visual y procesa entradas de imagen y texto.

El proceso de cuantizacion lo ha realizado Mia-AiLab con ExLlamaV3, calibrando con una carga de trabajo multidisciplinar orientada a ciberseguridad y evaluando contra el BF16 exacto. No se documentan en la informacion disponible los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones de decodificacion especulativa o atencion lineal. Lo que si se detalla es la metodologia de evaluacion: 59.937 tokens de asistente retenidos en los dominios `math`, `code`, `tools`, `chat` y `cyber`, midiendo perplejidad, divergencia KL y acuerdo Top-1 frente a la referencia BF16.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`).
- Razonamiento matematico: el dominio `math` concentra 22.844 tokens de evaluacion y muestra un KL de 0,01054 frente a BF16.
- Generacion de codigo: dominio `code` evaluado con 14.798 tokens y KL de 0,01980.
- Uso de herramientas y function calling: dominio `tools` con el mejor acuerdo Top-1 de la evaluacion (98,98%).
- Dominio de ciberseguridad: el modelo base esta descrito como "de-risked cyber source model", con un dominio `cyber` especifico en la evaluacion (KL 0,04691, Top-1 92,96%).
- Capacidades multimodales heredadas del base Qwen4 (imagen-texto), aunque no se detallan tareas concretas de vision en la informacion.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Analisis de codigo y asistencia a desarrolladores: el modelo mantiene un KL de 0,01980 y un 95,16% de acuerdo Top-1 en el dominio `code`, por lo que es adecuado para autocompletado, revision de parches y generacion de tests en pipelines de CI/CD con un consumo de VRAM contenido (16,64 GiB).
- Razonamiento matematico y resolucion de problemas: con 22.844 tokens evaluados en `math` y un KL de 0,01054, sirve para tutoria, verificacion de calculos y generacion de explicaciones paso a paso.
- Orquestacion de herramientas y function calling: el 98,98% de acuerdo Top-1 en `tools` lo hace idoneo para agentes que invocan APIs, consultas a bases de datos o flujos de automatizacion.
- Asistencia en ciberseguridad defensiva: el modelo base esta orientado a este dominio y la cuantizacion se calibro con esa carga; puede emplearse en triaje de alertas, resumen de informes de vulnerabilidades y apoyo a analistas SOC, siempre con supervision humana.
- Atencion al cliente automatizada: la etiqueta `conversational` y el rendimiento en `chat` (KL 0,01484, Top-1 95,54%) permiten conversaciones multi-turno, aunque la longitud de contexto no esta documentada.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, puede extraer y resumir informacion de capturas, formularios escaneados o diagramas combinados con texto.
- Despliegue en estaciones de trabajo con una sola GPU de 24 GB: con 16,64 GiB de pesos residentes, cabe en tarjetas consumer de gama alta y permite prototipado local sin infraestructura de servidor.

## Benchmarks y rendimiento

Resultados de la cuantizacion frente al BF16 de referencia (Blackfrost-AI/Cyber-Frost-35B) sobre 59.937 tokens de asistente:

| Dominio | Tokens asistente | PPL BF16 | PPL EXL3 | KL vs BF16 | Acuerdo Top-1 |
|---|---:|---:|---:|---:|---:|
| tools | 3.918 | 1,332 | 1,333 | 0,00625 | 98,98% |
| math | 22.844 | 1,566 | 1,567 | 0,01054 | 97,20% |
| chat | 14.812 | 2,785 | 2,777 | 0,01484 | 95,54% |
| code | 14.798 | 2,308 | 2,294 | 0,01980 | 95,16% |
| cyber | 3.565 | 5,454 | 5,444 | 0,04691 | 92,96% |
| Overall | 59.937 | 2,117 | 2,113 | 0,01577 | 96,15% |

Comparativa dentro de la serie EXL3 de Mia-AiLab:

| Variante | BPW enrutado | VRAM GPU | KL asistente | Top-1 | Cyber KL / Top-1 |
|---|---:|---:|---:|---:|---:|
| EXL3-2.0bpw | 2,00 | 10,46 GiB | 0,05549 | 92,41% | 0,12468 / 88,33% |
| EXL3-2.5bpw | 2,50 | 12,37 GiB | 0,03443 | 93,99% | 0,08665 / 89,99% |
| EXL3-16GB | 2,67 | 12,99 GiB | 0,02917 | 94,41% | 0,07566 / 90,91% |
| EXL3-3.0bpw | 3,00 | 14,71 GiB | 0,02063 | 95,45% | 0,05596 / 91,92% |
| EXL3-3.5bpw (esta) | 3,50 | 16,64 GiB | 0,01577 | 96,15% | 0,04691 / 92,96% |
| EXL3-24GB | 4,00 | 18,51 GiB | 0,01196 | 96,62% | 0,03388 / 93,88% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 16,64 GiB de pesos residentes en GPU, mas overhead de contexto y cache KV; en la practica requiere una GPU de 24 GB para margen suficiente.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 5090, A6000, L40S, A100 y H100. En estas ultimas el modelo ocupa una fraccion pequena de la memoria y deja espacio para lotes grandes.
- Cabe en GPU consumer: si, en tarjetas de 24 GB (RTX 3090, 4090, 5090) con contexto moderado; no cabe con holgura en tarjetas de 16 GB.
- Opciones de despliegue: ExLlamaV3 y TensorFold son los runtimes indicados por el autor; el formato EXL3 no es compatible con llama.cpp, Ollama ni vLLM de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / BPW | VRAM | Licencia |
|---|---|---|---|---|---|
| Cyber-Frost-35B-EXL3-3.5bpw | 29,69B totales | no disponible | EXL3, 3,50 bpw | 16,64 GiB | Apache 2.0 |
| Cyber-Frost-35B-EXL3-3.0bpw | 29,69B totales | no disponible | EXL3, 3,00 bpw | 14,71 GiB | Apache 2.0 |
| Cyber-Frost-35B-EXL3-24GB | 29,69B totales | no disponible | EXL3, 4,00 bpw | 18,51 GiB | Apache 2.0 |
| Blackfrost-AI/Cyber-Frost-35B (BF16) | 29,69B totales | no disponible | BF16 | ~59 GB | Apache 2.0 |

No se dispone de datos de benchmarks estandar para comparar con modelos de otras familias; la comparacion dentro de la serie EXL3 se detalla en la seccion de benchmarks.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad respecto al BF16: el KL global es 0,01577 y el acuerdo Top-1 global del 96,15%, con el dominio `cyber` como el mas afectado (KL 0,04691, Top-1 92,96%).
- El modelo base esta descrito como "de-risked", pero se desconoce el alcance real de ese filtrado y los sesgos residuales; no hay informacion sobre evaluaciones de sesgo.
- Riesgo de alucinacion inherente a los modelos generativos, no cuantificado en la informacion disponible.
- No se documentan los idiomas soportados ni la longitud de contexto, lo que impide garantizar un comportamiento multilingue o conversaciones de contexto largo.
- El formato EXL3 limita el despliegue a ExLlamaV3 y TensorFold; no es portable a ecosistemas GGUF, vLLM u Ollama sin reconversion.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y del Qwen4 original antes de un uso comercial en produccion.
- El modelo esta orientado a ciberseguridad; su uso en tareas ofensivas o sin supervision humana conlleva riesgos que la licencia no restringe pero que deben gestionarse a nivel organizativo.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-3.5bpw
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Formato ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Variantes de la serie: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-2.0bpw, https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-2.5bpw, https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-16GB, https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-3.0bpw, https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-24GB
- Perfil del autor: https://huggingface.co/Mia-AiLab
