# KanakMalpani/sys1-qwen35-9b-sys15

## Resumen

sys1-qwen35-9b-sys15 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.5-9B, desarrollado por KanakMalpani como participacion en la System One Extraction Challenge, un certamen organizado por Lossfunk, Interfaze, Modal y Google DeepMind en Bengaluru (13 de diciembre de 2026). El modelo esta especializado en extraccion estructurada de informacion y generacion de JSON, tareas en las que la salida debe ceñirse a un esquema predefinido y ser consumible de forma programatica.

Arquitectonicamente es un transformer causal de tipo `Qwen3_5ForCausalLM` de solo texto, con 8.953.803.264 parametros en precision bf16 y una ventana maxima de 262.144 posiciones. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia es acotada: se trata de un artefacto de competicion con cero descargas y cero likes en el momento de la consulta, publicado en diciembre de 2026. Resulta interesante como referencia de la tecnica de ajuste empleada (un "ledger" de razonamiento siempre activo con etiquetas think, entrenado mediante SFT con PiDoRA sobre una mezcla de tres conjuntos de datos) y por sus resultados en las pruebas internas del desafio, no como un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal, `Qwen3_5ForCausalLM` (solo texto) |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 posiciones maximas |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato nativo de transformers en bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer causal de solo texto con 8,95 mil millones de parametros y 262.144 posiciones de contexto maximo. Sobre esa base se aplica un ajuste fino supervisado (SFT) con la receta denominada "sys15_ledger_sft": un esquema de "System 1.5" con un ledger de razonamiento siempre abierto mediante etiquetas think, entrenado con PiDoRA sobre una mezcla de datos llamada soup_3way_40_40_20 (proporciones 40/40/20 de tres conjuntos de datos no detallados en la informacion disponible).

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron etapas de RLHF o DPO. La innovacion tecnica declarada es el uso de un ledger de razonamiento persistente (etiquetas think siempre presentes) combinado con PiDoRA, orientado a mejorar la precision en tareas de extraccion estructurada manteniendo una latencia baja (1,33 s en la prueba E2E reportada).

## Capacidades

- Generacion de texto y extraccion estructurada de informacion con salida JSON conforme a esquema.
- Razonamiento intermedio mediante etiquetas think en modo ledger siempre activo.
- Procesamiento de entradas multimodales segun las pruebas del desafio: los resultados reportados incluyen subpuntuaciones para Texto (0,903), Imagen (0,756) y Audio (0,507), aunque la arquitectura declarada es de solo texto.
- Generacion de JSON valido para pipelines de datos y APIs.
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades especiales: modo de razonamiento con etiquetas think, orientado a extraccion.

## Casos de uso

- Extraccion de campos estructurados desde documentos: el modelo convierte texto libre en JSON conforme a un esquema, aprovechando su entrenamiento especifico en structured-extraction para tareas de parsing de facturas, contratos o formularios.
- Enriquecimiento de pipelines de datos: integrado como etapa de normalizacion que transforma registros no estructurados en objetos JSON validables antes de cargarlos en una base de datos.
- Procesamiento de documentos con contexto largo: sus 262.144 posiciones permiten pasar actas, informes o expedientes completos sin troceado, reduciendo errores de perdida de contexto entre fragmentos.
- Extraccion sobre capturas o material escaneado: la subpuntuacion de imagen (0,756) sugiere uso en escenarios donde la entrada incluye contenido visual ademas de texto, siempre que el pipeline proporcione la transcripcion o representacion adecuada.
- Transcripcion estructurada de audio: la subpuntuacion de audio (0,507) indica un rendimiento limitado, por lo que resulta adecuado solo en flujos con tolerancia a errores o con revision humana posterior.
- Generacion de salidas JSON para APIs internas: su naturaleza determinista hacia esquema lo hace util para servicios que requieren respuestas parseables por maquinas, con latencia E2E reportada de 1,33 s.
- Prototipado de sistemas de extraccion en investigacion: como referencia reproducible de la receta PiDoRA con ledger de razonamiento para experimentos academicos.

## Benchmarks y rendimiento

Resultados reportados por el autor en las pruebas internas del desafio (pesos en bruto, evaluador SOB):

| Prueba | Puntuacion |
|---|---|
| holdout25 (global) | 0,7494 |
| holdout25 - Texto | 0,903 |
| holdout25 - Imagen | 0,756 |
| holdout25 - Audio | 0,507 |
| holdout25 - E2E (latencia) | 1,33 s |
| synthval300 | 0,8386 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18 GB solo para pesos (2 bytes por parametro sobre 8,95 B), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB.
- Cuantizacion a 8 bits: en torno a 9-10 GB de pesos; a 4 bits: en torno a 5-6 GB, aunque no se confirman cuantizaciones publicadas para este modelo.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 262.144 posiciones; RTX 4090 (24 GB) suficiente para bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con bf16 y contexto reducido, o en GPUs de 16 GB con cuantizacion de 8 bits.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servido de alto rendimiento; llama.cpp u Ollama solo si se generan pesos GGUF, no disponibles en la informacion proporcionada.
- Latencia y throughput: latencia E2E de 1,33 s reportada en la prueba del desafio; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sys1-qwen35-9b-sys15 | 8,95 B | 262.144 | Extraccion estructurada (fine-tuning) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B (base) | 8,95 B | 262.144 | Proposito general | no disponible en esta ficha | Hugging Face |
| Otros participantes del System One Extraction Challenge | no disponible | no disponible | Extraccion estructurada | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de competicion: sin descargas ni validacion externa; su rendimiento fuera de las pruebas del desafio no esta verificado.
- Rendimiento desequilibrado por modalidad: la puntuacion de audio (0,507) es notablemente inferior a la de texto (0,903); no es fiable para extraccion sobre audio sin revision humana.
- Arquitectura declarada de solo texto frente a subpuntuaciones de imagen y audio: existe una inconsistencia entre la especificacion tecnica y los resultados reportados que conviene aclarar antes de usarlo en produccion multimodal.
- Riesgo de alucinacion inherente a los modelos generativos; en extraccion estructurada puede producir campos inventados o JSON invalido, por lo que se recomienda validacion de esquema en el consumidor.
- Idiomas soportados no declarados: no se garantiza un comportamiento correcto fuera del idioma o idiomas de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-9B puede tener condiciones propias que conviene revisar en su model card.
- El ledger de razonamiento siempre activo incrementa el numero de tokens generados y, por tanto, el coste y la latencia frente a un modelo sin modo de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/KanakMalpani/sys1-qwen35-9b-sys15
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- System One Extraction Challenge (Lossfunk x Interfaze x Modal x Google DeepMind): no disponible URL directa en la informacion proporcionada
