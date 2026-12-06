# ambitionmagician/drbrentallenjensen-hunting

## Resumen

drbrentallenjensen-hunting es un ajuste fino por LoRA del modelo base SmolLM2-1.7B de Hugging Face, publicado por el autor ambitionmagician bajo la marca "Dr. Brent Allen Jensen — Radical Blueprinting Research". El modelo esta especializado en conocimiento practico historico sobre caza mayor en Estados Unidos, extraido de clasicos de dominio publico de finales del siglo XIX y principios del XX: obras de Theodore Roosevelt, George Bird Grinnell y Ernest Thompson Seton, incluyendo los libros del Boone and Crockett Club. El autor afirma que, hasta donde puede verificar, es el primer modelo de lenguaje publicado sobre esta materia.

La relevancia del modelo es acotada: no compite en capacidades generales, sino que demuestra un flujo de trabajo de especializacion sobre un modelo pequeno (1.700 millones de parametros) mediante un conjunto de datos curado de 1.024 pares pregunta-respuesta de entrenamiento y 182 de validacion, con auditoria de fuga de datos contra un examen sellado de 50 preguntas. La mejora medida sobre el modelo base es modesta pero verificable: F1 por conjuntos de tokens de 0,3082 frente a 0,2324 del base.

Se distribuye unicamente como cuantizacion GGUF Q4_K_M (1.055.608.896 bytes) y esta disponible tambien en Ollama. El formato de uso es instruccion-respuesta plano, no formato de chat, lo que condiciona su integracion en aplicaciones conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la del modelo base SmolLM2-1.7B no se detalla en la model card) |
| Tipos de cuantizacion | Q4_K_M (unico artefacto publicado) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 (pesos); textos fuente en dominio publico; compilacion, pack de entrenamiento y entrenamiento (c) Dr. Brent Allen Jensen / Radical Blueprinting Research |
| Formato de pesos | GGUF (hunting-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-1.7B, un transformer decoder-only de 1.700 millones de parametros, y se ajusta mediante LoRA con rango 8 aplicado a las proyecciones q y v. El adaptador se fusiona con el modelo base y se convierte a GGUF Q4_K_M mediante el pipeline de publicacion del autor. No se documentan cambios en la arquitectura, en la tokenizacion ni en la ventana de contexto respecto al base.

El conjunto de entrenamiento se construye a partir de ocho obras en dominio publico obtenidas de Project Gutenberg: *The Wilderness Hunter* (1893) y *Hunting the Grisly and Other Sketches* (1902) de Roosevelt; *American Big-Game Hunting: The Book of the Boone and Crockett Club* (1893) y *Hunting in Many Lands* (1895), editados por Roosevelt y Grinnell; *American Big Game in Its Haunts* (1904), editado por Grinnell; y *Wild Animals I Have Known* (1898) y *Johnny Bear, and Other Stories from Lives of the Hunted* (1901) de Seton. El pack resultante contiene 1.024 pares de entrenamiento y 182 de validacion, minados con el pipeline "QA Miner" del autor y sometidos a una auditoria de fuga con solapamiento cero contra el examen sellado. No se menciona uso de RLHF ni DPO, ni se detalla el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto en ingles sobre temas especializados: caza mayor, rastreo de animales, rifles, campamento y vida salvaje segun las fuentes historicas.
- Respuesta a preguntas factuales y practicas extraidas de las obras de Roosevelt, Grinnell y Seton.
- Estilo y vocabulario de la prosa cinegetica estadounidense de finales del siglo XIX.
- Formato de instruccion-respuesta plano (no chat): requiere la plantilla `Instruction: <pregunta>` / `Response:`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue: solo ingles.
- No se documenta modo de razonamiento extendido, vision ni audio.

## Casos de uso

- Consulta historica especializada: responder preguntas sobre practicas de caza mayor descritas por Roosevelt, Grinnell o Seton, usando el modelo como indice semantico sobre el corpus de dominio publico. Su ajuste sobre ese material concreto lo hace mas preciso que el base en terminologia y detalles de la epoca.
- Investigacion genealogica o documental sobre la cultura cinegetica estadounidense: generar resumenes o explicaciones de pasajes y conceptos de los libros del Boone and Crockett Club para apoyar a historiadores o divulgadores.
- Educacion y divulgacion: producir material didactico sobre historia de la conservacion y la caza deportiva en EE. UU. a partir de fuentes primarias citables.
- Prototipado de bajo coste en local: al pesar aproximadamente 1 GB en Q4_K_M, sirve para experimentar con ajuste fino especializado en equipos sin GPU dedicada, por ejemplo en un portatil con CPU.
- Base para nuevos ajustes: su licencia Apache 2.0 y su tamano reducido lo hacen util como punto de partida para especializaciones tematicas adicionales sobre corpus historicos.
- Demostracion de pipeline de curacion de datos: el flujo documentado (minado de QA, auditoria de fuga, examen sellado, comparacion de checkpoints) sirve como referencia metodologica para equipos que quieran replicar un ajuste especializado controlado.

## Benchmarks y rendimiento

Examen sellado de 50 preguntas retenidas, metrica F1 por conjuntos de tokens, protocolo del autor (se puntua primero el modelo base y despues cada checkpoint candidato):

| Modelo | Puntuacion F1 |
|---|---|
| SmolLM2-1.7B (base) | 0,2324 |
| ckpt-200 | 0,3079 |
| ckpt-225 | 0,3071 |
| ckpt-250 | 0,3070 |
| ckpt-275 (este modelo) | 0,3082 |
| ckpt-300 | 0,3027 |

El umbral fijado por el autor era base + 0,05 (0,2824) sin que ningun libro fuente puntuara por debajo del base; el modelo lo supera en todos los criterios. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para el artefacto Q4_K_M publicado (1.055.608.896 bytes); en la practica, entre 1,5 y 2,5 GB contando contexto y overhead del runtime.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien funciona en CPU.
- Cabe holgadamente en GPU consumer y en dispositivos de gama baja; es viable en Raspberry Pi 5 o portatiles sin GPU dedicada con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (el autor publica `ambitionmagician/drbrentallenjensen-hunting`), y cualquier runtime compatible con GGUF. No se documenta soporte de vLLM ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-hunting | 1,7 B | no disponible | Caza mayor historica en EE. UU. | Apache 2.0 | GGUF Q4_K_M, Ollama |
| SmolLM2-1.7B (base) | 1,7 B | no disponible | Generica | Apache 2.0 | Safetensors, GGUF, multiples runtimes |
| Qwen2.5-1.5B | 1,5 B | 32.768 tokens (segun documentacion publica del modelo) | Generica, multilingue | Apache 2.0 | Safetensors, GGUF, Ollama |
| Llama 3.2 1B | 1,2 B | 128.000 tokens (segun documentacion publica del modelo) | Generica, multilingue | Llama 3.2 Community License | Safetensors, GGUF, Ollama |

La comparacion relevante es frente al base: el ajuste mejora el F1 en el dominio especifico en 0,0758 puntos absolutos, a costa de perder capacidades generales y multilingues. Frente a alternativas genericas del mismo tamano, este modelo solo tiene sentido si la tarea es exactamente la consulta sobre el corpus cinegetico historico.

## Limitaciones y advertencias

- Especializacion muy estrecha: fuera del dominio de la caza mayor historica estadounidense, su rendimiento sera inferior al del modelo base.
- Solo ingles; no hay soporte documentado de otros idiomas.
- Formato de instruccion plano, no chat: usarlo con plantillas conversacionales produce respuestas degradadas.
- Riesgo de alucinacion: al ser un modelo de 1,7 B ajustado sobre un corpus pequeno, puede inventar detalles, citas o atribuciones erroneas a las fuentes.
- Sesgos historicos: el corpus refleja actitudes y vocabulario de finales del siglo XIX sobre animales, culturas y practicas de caza; puede reproducir contenido desactualizado u ofensivo.
- Conjunto de entrenamiento pequeno (1.024 pares) y examen sellado de solo 50 preguntas: la mejora medida es estadisticamente fragil.
- Unico artefacto publicado en Q4_K_M; no hay pesos completos ni otras cuantizaciones, lo que limita la evaluacion independiente.
- Uso comercial: los pesos son Apache 2.0, pero la model card reserva derechos sobre la compilacion, el pack de entrenamiento y el entrenamiento; conviene revisar esa clausula antes de explotarlo comercialmente.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-hunting
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Ollama: `ambitionmagician/drbrentallenjensen-hunting` (referenciado en la model card)
- Project Gutenberg (fuentes de los textos): https://www.gutenberg.org
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios ni demos adicionales.
