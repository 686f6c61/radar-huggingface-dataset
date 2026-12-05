# elrashid/gemma-2-2b-it-AWQ-4bit

## Resumen

`elrashid/gemma-2-2b-it-AWQ-4bit` es una cuantizacion de 4 bits mediante AWQ (Activation-aware Weight Quantization) del modelo instructivo `google/gemma-2-2b-it` de Google DeepMind. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion de pesos orientada a reducir el espacio en disco y la memoria de inferencia del modelo original, manteniendo la licencia Gemma del modelo fuente.

El modelo base Gemma 2 2B es un transformer decoder-only de aproximadamente 2.600 millones de parametros con una ventana de contexto de 8.192 tokens, disenado para tareas de generacion de texto, razonamiento y codigo en un rango de tamano que cabe en GPU de consumo. Esta version AWQ agrupa los pesos en grupos de 128 y los cuantiza a 4 bits, lo que reduce el peso en disco a aproximadamente 1,5-2 GB frente a los ~5 GB en bfloat16.

La relevancia de esta ficha es acotada: el repositorio tiene cero descargas y cero likes en el momento de la consulta, fue creado en diciembre de 2026 y no incluye evaluaciones de calidad ni datos de rendimiento. Se trata de un artefacto de cuantizacion de un tercero, no de un modelo oficial, por lo que debe evaluarse con cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base: Gemma 2 2B) |
| Parametros totales | ~2.600 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (modelo base; no verificado en esta cuantizacion) |
| Tipos de cuantizacion | AWQ 4 bits, group size 128 |
| Idiomas soportados | no disponible |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | safetensors (formato AWQ, no GGUF) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo `google/gemma-2-2b-it`: un transformer decoder-only con atencion por ventanas alternada y atencion global, normalizacion RMSNorm, activacion GeGLU y embeddings de gran tamano relativos al numero de parametros. El modelo base fue entrenado por Google con datos web, codigo y material multilingue, y posteriormente ajustado con instrucciones y tecnicas de alineacion (SFT y RLHF) para producir la variante `-it`. No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens de entrenamiento ni de la composicion del dataset.

Esta version concreta no entrena ni modifica el comportamiento del modelo: aplica cuantizacion AWQ de 4 bits con group size 128 usando GPTQModel 7.12.2, torch 2.13.0 y transformers 5.20.2. El texto de calibracion es `mit-han-lab/pile-val-backup` en la revision `2f5e46ae6a69cf0dce4b12f78241c408936ca0e4` con semilla 42. El autor indica que el archivo `calibration_record.txt` contiene el numero de piezas de calibracion y la hora de la cuantizacion. No se documenta ninguna innovacion adicional ni tecnica de decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo instructivo Gemma 2 2B.
- Generacion de codigo y resolucion de tareas de matematicas basicas, segun las capacidades del modelo base.
- Soporte de conversacion multi-turno mediante plantilla de chat instructiva del modelo original.
- Capacidades multilingues: el modelo base declara soporte de varios idiomas, aunque esta ficha no dispone de la lista concreta para esta cuantizacion.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion proporcionada.
- No se documentan capacidades de vision ni audio.
- El comportamiento exacto tras la cuantizacion AWQ no ha sido evaluado por el autor en la model card.

## Casos de uso

- Prototipado local en GPU de consumo: la version de 4 bits permite ejecutar el modelo en tarjetas con 6-8 GB de VRAM, adecuado para pruebas de concepto y demos sin infraestructura dedicada.
- Asistentes conversacionales ligeros: el modelo puede gestionar dialogos multi-turno con hasta 8.192 tokens de contexto, suficiente para conversaciones de atencion al cliente de complejidad media.
- Generacion de texto en lote sobre CPU o GPU modestas: al reducir el peso a aproximadamente 1,5-2 GB, permite procesar volumenes moderados de texto en entornos con recursos limitados.
- Experimentacion academica con tecnicas de cuantizacion: sirve como caso de estudio para comparar la calidad de AWQ 4 bits frente al modelo en bfloat16 en tareas concretas.
- Clasificacion y extraccion de informacion: tareas de resumen, etiquetado y extraccion de entidades en documentos de hasta 8.000 tokens.
- Base para fine-tuning con QLoRA: al ser un checkpoint cuantizado, puede servir de punto de partida para adaptaciones de bajo rango, aunque requiere verificar compatibilidad con las herramientas de entrenamiento.
- Generacion de codigo asistida en entornos de desarrollo local: adecuado para autocompletado y explicacion de fragmentos en un IDE, sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye evaluaciones de MMLU, HumanEval, GSM8K ni ninguna otra metrica, ni compara la calidad de la version AWQ 4 bits con el modelo original en bfloat16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB solo para pesos en 4 bits; con overhead de activaciones y cache KV, entre 2,5 y 4 GB para contextos moderados.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en el segmento profesional, A10, L4 o A100 para despliegues con concurrencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 6 GB o mas de VRAM.
- Opciones de despliegue: el formato AWQ es compatible con vLLM, AutoAWQ y TGI; no es directamente compatible con llama.cpp u Ollama, que requieren formato GGUF.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del backend, y no han sido medidos por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/gemma-2-2b-it-AWQ-4bit | ~2.600 M | 8.192 (base) | AWQ 4 bits | Gemma | Repositorio de terceros, 0 descargas |
| google/gemma-2-2b-it | ~2.600 M | 8.192 | bfloat16 | Gemma | Repositorio oficial de Google |
| Qwen2.5-1.5B-Instruct | ~1.500 M | 32.768 | bfloat16, GPTQ, AWQ, GGUF | Apache 2.0 | Amplia disponibilidad de cuantizaciones |
| Llama-3.2-1B-Instruct | ~1.200 M | 131.072 | bfloat16, GPTQ, AWQ, GGUF | Llama 3.2 Community | Amplia disponibilidad de cuantizaciones |

La comparativa se limita a parametros y contexto porque no hay datos de rendimiento publicados para esta cuantizacion concreta. Frente a las alternativas, la principal diferencia es la licencia Gemma, mas restrictiva que Apache 2.0, y la ausencia de cuantizaciones GGUF oficiales para este repositorio.

## Limitaciones y advertencias

- La cuantizacion AWQ 4 bits puede degradar la calidad del modelo respecto al original en bfloat16, especialmente en tareas de razonamiento matematico y generacion de codigo; no hay evaluaciones que cuantifiquen esta perdida.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano, agravado por la falta de validacion de la cuantizacion.
- El repositorio tiene cero descargas y cero likes, sin historial de uso ni validacion por parte de la comunidad.
- La licencia Gemma impone restricciones de uso comercial y requiere aceptar los terminos de Google; el autor indica que los archivos conservan la licencia del modelo fuente.
- El formato AWQ no es compatible con llama.cpp ni Ollama, lo que limita las opciones de despliegue en CPU.
- No se dispone de la lista de idiomas soportados ni de evaluaciones multilingues para esta version.
- La fecha de creacion del repositorio (diciembre de 2026) y la ausencia de documentacion adicional impiden verificar la reproducibilidad de la cuantizacion mas alla de los datos de calibracion indicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/elrashid/gemma-2-2b-it-AWQ-4bit
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Dataset de calibracion: https://huggingface.co/datasets/mit-han-lab/pile-val-backup
- Herramienta de cuantizacion GPTQModel: https://github.com/ModelCloud/GPTQModel
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
